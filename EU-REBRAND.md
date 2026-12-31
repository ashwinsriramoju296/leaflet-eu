# OpenAtlas EU (EU rebrand of `Leaflet/Leaflet`)

- **Product name:** OpenAtlas EU
- **Fork:** `ashwinsriramoju296/leaflet-eu`
- **Upstream:** https://github.com/Leaflet/Leaflet
- **Buyer value:** Keeps EU-only interactive maps inside the EU extent with safe bounds, clamping and zoom helpers.
- **Licence:** BSD-2-Clause. Notice kept: Copyright (c) 2010-2026, Volodymyr Agafonkin; Copyright (c) 2010-2011, CloudMade. Upstream licence file is unchanged. This fork does not claim original authorship of the upstream code.
- **Licence class:** closed-allowed (BSD-2-Clause: closed service allowed, notice kept, no original authorship claimed)
- **What changed versus upstream:** Added EU-REBRAND.md, EU viewport helpers in eudeploy/eu_viewport.py (bounds from points, EU extent check, clamp to EU, zoom for bounds) and a unittest suite in eudeploy/test_eu_viewport.py, plus a Dockerfile. Upstream Leaflet code and licence are unchanged.
- **EU selling note:** Sold to EU public-sector and utility mapping teams that want map views restricted to EU territory; the helper runs as a small Python service next to Leaflet.

## Upgrade and test
- Module: `eudeploy/` (see file list in the commit).
- Run the test locally: `python3 -m unittest discover -s eudeploy -p "test_*.py" -v`
- `Dockerfile` is committed. It was NOT built here: no Docker daemon is available in this environment.
