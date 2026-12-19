# build/

Maintainer and CI helpers. `build/ci.ps1` runs the full gate:

1. `python tools/ghost_deps.py check` (stable, warnings allowed for deferred entries)
2. `python tools/ghost_deps.py check --manifest manifest/candidate.toml`
3. `python tools/ghost_deps.py verify-lock`
4. `python -m unittest discover -s tests -v`

There is no compilation step here: artifacts are built and released upstream.
