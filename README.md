# ghost-deps

Dependency manifests, lockfiles, provenance and promotion gate for **Ghost**.

This repository is intentionally **not** a vendored binary dump. It pins what
Ghost may fetch, where it comes from, what license it carries and which exact
bytes are expected, while binaries are downloaded from upstream at install time.

## Layout

```
ghost-deps/
  manifest/
    stable.toml          # what Ghost clients resolve by default
    candidate.toml       # staged upstream bumps; never served as stable
  lock/
    stable.lock.json     # frozen snapshot generated from manifest/stable.toml
  patches/               # patch files applied to upstream dependencies
  build/                 # helper scripts for maintainers / CI
  tests/                 # manifest, lockfile and notices tests
  tools/
    ghost_deps.py        # validate, lock, notices, verify-lock, hash
  docs/
    manifest-format.md   # schema + runtime artifact selection rules
    promotion.md         # candidate -> fetch/verify -> smoke -> promote -> lock
    licensing.md
    nvrtc-policy.md
    host-prerequisites.md
  LICENSES/              # license texts for redistributable components
  THIRD_PARTY_NOTICES.md # generated from the manifest
```

## Model (`[DECISION]`)

- **Manifest + lockfile + promotion gate**, not a vendored dump.
- Ghost fetches `manifest/stable.toml` (and `lock/stable.lock.json`) at runtime
  from the repository base URL, verifies artifacts with SHA-256, and installs
  only the artifact matching the host platform and detected GFX family.
- If the repository cannot be reached, Ghost uses its cached manifest and then
  its embedded copy of `manifest/stable.toml` (the source build embeds this
  repository's stable manifest). Already-installed payloads always work offline.
- **No automatic updates.** A new upstream version only reaches `stable.toml`
  after it passes `docs/promotion.md` on a target GPU.
- **No hard requirement on optional dependencies.** Missing optional deps
  degrade features (with a status warning) instead of breaking Ghost.
- **NVRTC is not bundled.** See `docs/nvrtc-policy.md`.
- **Proprietary / GPL components** (OpenNR, OptiScaler, lmxxf modules, NVRTC)
  are fetched from their upstream distribution or provided by the target
  application; Ghost never redistributes them in its own `dist`.

## Runtime configuration

| Env var | Meaning |
|---|---|
| `GHOST_DEPS_URL` | Base URL or local directory of this repo. Expected files: `manifest/stable.toml`, `lock/stable.lock.json`. Overrides config and the built-in default. |
| `GHOST_DEPS_MODE` | `selected` (default): download only the artifact matching the detected GFX target. `all`: download every artifact for the platform, install the selected one, then prune the rest from the cache. |
| `GHOST_DEPS_OFFLINE` | `1` forbids network fetch/download; only installed/cached payloads are used. |

Runtime status, per-GFX selection and provenance are written to
`<.ghost>/deps/state.json` and shown by `ghost deps status`.

## Maintainer commands

```powershell
python tools/ghost_deps.py check                        # validate stable manifest
python tools/ghost_deps.py check --manifest manifest/candidate.toml
python tools/ghost_deps.py check --strict               # promotion gate
python tools/ghost_deps.py lock                         # regenerate lock/stable.lock.json
python tools/ghost_deps.py notices                       # regenerate THIRD_PARTY_NOTICES.md
python tools/ghost_deps.py verify-lock
python tools/ghost_deps.py hash https://upstream/asset  # prompt for sha256
python -m unittest discover -s tests -v
```

`sha256 = "TBD"` / `url = "TBD"` entries are explicit "not pinned yet" markers.
The runtime refuses to download them automatically; `check --strict` reports
them as promotion-gate errors. As of 2026-12-19 every artifact in
`manifest/stable.toml` is pinned (13 dependencies, 25/25 artifacts; DOOM/music easter eggs removed; includes the tiny `hipinfo` bootstrap probe) and
`check --strict` passes with zero errors; `candidate.toml` still carries
unpinned staged versions.

Published repository: `https://github.com/Void-Compute/ghost-deps` (branch
`main`). The default runtime base URL is
`https://raw.githubusercontent.com/Void-Compute/ghost-deps/main`; override with
`GHOST_DEPS_URL` or config `deps.repo`.
