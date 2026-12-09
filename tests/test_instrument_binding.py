"""Binding checks use real signed builders and no provider client."""
from __future__ import annotations

import json
from dataclasses import replace

import pytest

from g3o.common.instrument import load_instrument, sha256_text
from g3o.extract import pass2_support, request_v27
from g3o.run.presweep import instrument_binding as binding
from tests.test_pass2_support import base_page, two_activity_page


def settings():
    return binding.RuntimeSettings(
        jev_model="explicit-test-jev", extractor_model="explicit-test-extractor",
        extractor_effort="medium", extractor_max_tokens=1234, reserved_tokens=25,
        reference_year=2026, approval_reference="Offline test of the signed builders; no live approval",
        x35_model="explicit-test-x35",
    )


def test_real_jobs_and_coders_use_same_instrument_settings(tmp_path):
    bound = binding.bind_runtime(tmp_path, settings())
    record = load_instrument(tmp_path / "final" / "instruments", bound.instrument_id)
    payload = record["payload"]
    assert bound.page_config.setup_pointer == bound.activity_config.setup_pointer == bound.instrument_id
    assert bound.page_config.configured_model == bound.activity_config.configured_model == payload["configured_jev_model"]
    assert bound.page_config.reserved_tokens == 25
    assert bound.activity_config.reference_year == 2026
    assert payload["producer_code_revision"].startswith("package-sha256:")
    page = base_page()
    p2 = two_activity_page()
    jobs = (bound.pass1_job(page, request_v27.select_requests(page)),
            bound.pass2_job(p2, pass2_support.select_requests(p2)))
    for job, key in zip(jobs, ("pass1", "pass2"), strict=True):
        assert job.params["model"] == payload["extractor_model_id"] == settings().extractor_model
        assert job.params["max_tokens"] == payload["extractor_configuration"]["max_tokens"] == 1234
        assert job.params["output_config"]["effort"] == "medium"
        assert sha256_text(job.params["system"]) == payload["prompt_hashes"][key]
        assert job.metadata["setup_pointer"] == bound.instrument_id
    assert binding.bind_runtime(tmp_path, settings()).instrument_id == bound.instrument_id
    assert len(list((tmp_path / "final" / "instruments").glob("*.json"))) == 1


@pytest.mark.parametrize("change", [
    {"jev_model": "other"}, {"extractor_model": "other"}, {"extractor_effort": "high"},
    {"extractor_max_tokens": 2345}, {"reserved_tokens": 30}, {"reference_year": 2027},
    {"approval_reference": "Different approval"}, {"x35_model": "other"},
])
def test_resume_refuses_changed_configuration_before_publishing(tmp_path, change):
    binding.bind_runtime(tmp_path, settings())
    before = {p: p.read_bytes() for p in tmp_path.rglob("*.json")}
    with pytest.raises(ValueError, match="resume instrument differs"):
        binding.bind_runtime(tmp_path, replace(settings(), **change))
    assert {p: p.read_bytes() for p in tmp_path.rglob("*.json")} == before


def test_interruption_after_instrument_creation_resumes_without_new_identity(tmp_path, monkeypatch):
    real_write = binding.write_instrument
    created = []

    def interrupted(*args):
        created.append(real_write(*args))
        raise KeyboardInterrupt

    monkeypatch.setattr(binding, "write_instrument", interrupted)
    with pytest.raises(KeyboardInterrupt):
        binding.bind_runtime(tmp_path, settings())
    assert not (tmp_path / "instrument-binding.json").exists()
    monkeypatch.setattr(binding, "write_instrument", real_write)
    resumed = binding.bind_runtime(tmp_path, settings())
    assert resumed.instrument_id == created[0]["instrument_id"]
    assert len(list((tmp_path / "final" / "instruments").glob("*.json"))) == 1


def test_tampered_immutable_instrument_refuses(tmp_path):
    bound = binding.bind_runtime(tmp_path, settings())
    path = tmp_path / "final" / "instruments" / f"{bound.instrument_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["payload"]["configured_jev_model"] = "not-the-executed-model"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="immutable instrument"):
        binding.bind_runtime(tmp_path, settings())


def test_unapproved_installed_matcher_refuses_before_writing(tmp_path, monkeypatch):
    monkeypatch.setattr(binding, "version", lambda _: "0.0")
    with pytest.raises(ValueError, match="RapidFuzz"):
        binding.bind_runtime(tmp_path, settings())
    assert not list(tmp_path.iterdir())

def test_codebook_mismatch_names_the_signed_r17_release(tmp_path, monkeypatch):
    monkeypatch.setattr(binding, "CODEBOOK_SHA256", "0" * 64)
    with pytest.raises(ValueError, match="signed r17"):
        binding.bind_runtime(tmp_path, settings())
    assert not list(tmp_path.iterdir())


def test_x35_model_is_pinned_in_the_instrument_and_a_different_one_is_refused(tmp_path):
    """RC-D-033 C1 a: the X35 model is in the payload (bound by the setup pointer); a runtime
    X35 model other than the pinned one is refused, and an absent one cannot be bound."""
    from tests.test_stage6_quote import FakeEntail, FakeExtractor

    bound = binding.bind_runtime(tmp_path, settings())
    payload = load_instrument(tmp_path / "final" / "instruments", bound.instrument_id)["payload"]
    assert payload["extractor_configuration"]["x35_model"] == "explicit-test-x35"
    step = bound.stage6_quote_fn(FakeExtractor(), FakeEntail(), x35_model="explicit-test-x35")
    assert step.x35_model == "explicit-test-x35" and step.bound_instrument_id == bound.instrument_id
    with pytest.raises(ValueError, match="pinned in the instrument"):
        bound.stage6_quote_fn(FakeExtractor(), FakeEntail(), x35_model="another-x35")
    for absent in ("", "  "):
        with pytest.raises(ValueError, match="x35_model must be explicitly supplied"):
            replace(settings(), x35_model=absent)
    with pytest.raises(TypeError):
        binding.RuntimeSettings(jev_model="j", extractor_model="e", extractor_effort="low", extractor_max_tokens=1,
                                reserved_tokens=0, reference_year=2026, approval_reference="a")


def test_archive_host_list_version_is_recorded_in_the_instrument(tmp_path):
    """PI ruling A2.1 a (2026-11-11): the archive-host list version is recorded in the setup."""
    from g3o.common import archive_hosts

    bound = binding.bind_runtime(tmp_path, settings())
    payload = load_instrument(tmp_path / "final" / "instruments", bound.instrument_id)["payload"]
    recorded = payload["extractor_configuration"]["archive_host_list"]
    assert recorded == archive_hosts.setup_record()
    assert recorded["version"] == "g3o.archive_hosts.v2" and recorded["strip_www"] is True
    assert recorded["path_prefixes"] == {"archive.org": ["/details/"]} and "archive.fo" in recorded["hosts"]


def test_language_id_pin_is_recorded_in_the_instrument(tmp_path):
    from importlib.metadata import version

    from g3o.common import language_id

    bound = binding.bind_runtime(tmp_path, settings())
    payload = load_instrument(tmp_path / "final" / "instruments", bound.instrument_id)["payload"]
    lid = payload["extractor_configuration"]["language_id"]
    assert lid == language_id.configuration()
    assert lid["library"] == "lingua-language-detector"
    assert lid["library_version"] == version("lingua-language-detector") == "2.2.0"
    assert lid["version"] == language_id.LANGUAGE_ID_VERSION
    assert lid["min_main_text_chars"] == language_id.MIN_MAIN_TEXT_CHARS
    assert lid["mul_share"] == 0.5 and lid["mul_share_comparison"] == "strictly_greater"


def test_unpinned_installed_lingua_refuses_before_writing(tmp_path, monkeypatch):
    real = binding.version
    monkeypatch.setattr(binding, "version",
                        lambda name: "2.1.1" if name == "lingua-language-detector" else real(name))
    with pytest.raises(ValueError, match="lingua"):
        binding.bind_runtime(tmp_path, settings())
    assert not list(tmp_path.iterdir())


# --- Def6 (calibration defect 6, PI ruling B 2026-11-20): the extractor cap stays under the sync maximum ---
# Every v2.7 run makes non-streaming Messages calls with this one cap (the per-page stage's live calls in every
# extractor mode: follow-ups, PI-released re-asks, requests over the batch byte guard; and the Stage 6 quote
# step), and anthropic 2.3.0 refuses a non-streaming call whose max_tokens implies more than 10 minutes
# (3600 s * max_tokens / 128,000 > 600 s, i.e. above 21,333). A cap above that is refused at binding,
# before any call, rather than by the SDK on the first long page.


@pytest.mark.parametrize("cap", [16_000, 21_000, 21_333])
def test_extractor_cap_up_to_the_non_streaming_maximum_binds(cap):
    assert replace(settings(), extractor_max_tokens=cap).extractor_max_tokens == cap


@pytest.mark.parametrize("cap", [21_334, 32_000, 64_000])
def test_extractor_cap_above_the_non_streaming_maximum_is_refused(cap):
    with pytest.raises(ValueError, match="non-streaming maximum"):
        replace(settings(), extractor_max_tokens=cap)


def test_non_streaming_maximum_is_the_sdk_ten_minute_bound():
    from g3o.extract import anthropic_client

    assert anthropic_client.SYNC_MAX_TOKENS == 21_333 == int(600 * 128_000 / 3600)


def test_non_streaming_maximum_matches_the_installed_sdk():
    anthropic = pytest.importorskip("anthropic")
    from g3o.extract import anthropic_client

    client = anthropic.Anthropic(api_key="offline-test-not-a-key")  # never sends: the check is local
    client._calculate_nonstreaming_timeout(anthropic_client.SYNC_MAX_TOKENS, None)
    with pytest.raises(ValueError, match="Streaming is required"):
        client._calculate_nonstreaming_timeout(anthropic_client.SYNC_MAX_TOKENS + 1, None)


def test_the_character_limit_and_the_transient_retry_policy_are_in_the_instrument_rc_d_053(tmp_path):
    """RC-D-053 (RULINGS-1209 s66, Q8): the per-page pre-send character limit and the journaled retry policy
    are recorded in ``extractor_configuration``."""
    bound = binding.bind_runtime(tmp_path, settings())
    cfg = load_instrument(tmp_path / "final" / "instruments", bound.instrument_id)["payload"]["extractor_configuration"]
    assert cfg["max_request_chars"] == 900_000
    retry = cfg["transient_retry"]
    assert (retry["attempts"], retry["base_s"], retry["cap_s"], retry["retry_after_cap_s"]) == (6, 15, 300, 300)
    assert retry["jitter"] == "equal" and retry["stop_after_consecutive_holds"] == 25
