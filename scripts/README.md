# Scripts

Small Python utilities for the Kubo‑cmd project. All scripts run locally – no external accounts, no cloud calls.

- `render_assets.py` – rebuild the approved Hermes terminal card and thread‑keeper banner.
- `mosaic_source.py` – generate a mosaic from source images (used for avatar/terminal‑card assets).
- `validate.py` – greps the repo for accidental token‑like strings (`sk-`, `token`, `secret`) and exits non‑zero if found; useful as a quick “no‑secret” check.

**Usage**

```bash
# From the repo root
make render      # rebuild the Hermes terminal card
make mosaic      # regenerate the mosaic avatar
make validate    # run the secret‑pattern check
```