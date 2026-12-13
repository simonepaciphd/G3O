# procurement/ — G3O procurement pipeline

Code for the G3O procurement evidence channel: one shared core (`pipeline/core/`) and one thin adapter per source (`pipeline/adapters/{api,bulk,scrape}/`). Migrated from the Drive subproject `G3O/subprojects/procurement-pipeline/` on 2026-10-11, byte-identical (code sha256 `398167e275c48445391a0b64ae4ff3f916837b2524487b4cc198c88f293bbeaa`). The fingerprint is printed in every run manifest; it changes whenever any `pipeline/**/*.py` file changes.

Code only. Specs, codebook, protocols, the handoff index, outputs, run caches and logs stay on Drive. Start from `agent-workspace/2026-10-07-handoff-index.md` there.

## Branches

- `procurement/main` — the shared core. Core fixes land here first, then merge down into every country branch.
- `procurement/<country>` (`uruguay`, `brazil`, `italy`) — long-lived, one per country. Adapter, config and fixture work for that country.
- `procurement/main` → `main` by PR, at least once per sprint.

## Setup and run

Run everything from this folder (`procurement/`); imports are `pipeline.*`.

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/pytest -q tests
python -m pipeline.cli sources --mode api --ocds
python -m pipeline.cli run <source_id> --limit 5 --since YYYY-MM --until YYYY-MM \
    --cache-dir data_cache/runs/<run_id> --out-dir outputs/runs/<run_id> \
    [--match --master <path>/master_institutions.csv --ledger <path>/institution_key_ledger.csv]
```

A row in `config/sources.yaml` may carry an optional `blocked` field (`date`, `finding`, `evidence`, optional `ruling`) when the source's terms forbid automation or its host blocks automated requests. `run` refuses a blocked source and has no flag to override that; the source is collected manually. `python -m pipeline.cli sources --blocked` lists the blocked sources, and the normal listing marks them `BLOCKED`.

The default `--master`/`--ledger` paths assume the Drive layout and do not resolve from this repo; pass them explicitly. `data_cache/` and `outputs/` are git-ignored; archive run outputs on Drive.

## CI

`.github/workflows/procurement.yml` runs `pytest -q tests` from this folder on every push to a `procurement/*` branch and every PR into `main` or a `procurement/*` branch (Ubuntu and Windows, Python 3.11/3.12), and prints the code fingerprint. The root CI does not test this folder, and the root `ruff` config excludes it.
