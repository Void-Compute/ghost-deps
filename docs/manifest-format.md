# Manifest format and runtime selection

`manifest/*.toml` contains a top-level header and one or more `[[dependency]]`
tables. `lock/*.lock.json` is generated from it and pins the same artifacts for
bug reports and provenance.

## Top level

```toml
schema = 1                 # must be 1
set = "stable"             # "stable" | "candidate"
generated = "2026-12-19"   # informational
```

## Dependency entry

```toml
[[dependency]]
name = "rocm-core"                         # unique id
version = "10.2.0"
source = "https://github.com/ROCm/TheRock/releases/tag/therock-10.2"  # provenance page
commit = "..."                             # optional pinned commit/tag
license = "MIT AND Apache-2.0"             # SPDX expression or LicenseRef-*
target = ".ghost/rocm"                     # relative to Ghost's .ghost tree; must start with ".ghost/"
abi = "hip-7.17"                           # optional ABI compatibility label
usage = "..."                              # human description
install = "extract"                        # flatten | extract | members | file
post_install = "..."                       # optional: zluda | oidn | doom
optional = true                            # missing/failed optional deps only warn
skip_if = "system-hip"                     # optional: skip artifact only when system HIP meets Ghost's minimum ROCm version
min_rocm = "10.2.0"                        # optional: minimum ROCm/HIP version this dependency needs ("none" = independent)
min_windows_build = 22000                  # optional: minimum Windows build (22000 = Windows 11; Win10 max ROCm is HIP SDK 6.4.2)
prune_variants = false                     # remove non-selected variant paths (below)
prune_paths = { gfx11 = ["shaders-gfx11"], gfx12 = ["shaders-gfx12"] }  # optional
check = ["bin/amdhip64.dll"]               # files under target proving an installed copy
env = { HIP_PATH = "{target}" }            # optional env applied to launched apps
proven_on = ["RX 7800 XT / Adrenalin 26.x / Windows 11"]
patches = []                               # patch filenames in patches/

[dependency.artifacts.windows]
gfx103X = { file = "...", sha256 = "...", url = "https://..." }
gfx110X = { file = "...", sha256 = "...", url = "https://..." }
gfx1151 = { file = "...", sha256 = "...", url = "https://..." }
gfx120X = { file = "...", sha256 = "...", url = "https://..." }

[dependency.artifacts.linux]
multiarch = { file = "...", sha256 = "...", url = "https://..." }
```

### Artifacts

- Platform keys: `windows`, `linux`.
- Variant keys inside a platform are free-form. The runtime selects one in
  this order (first key present in the dependency's platform table wins):
  1. exact detected GFX target, e.g. `gfx1101`
  2. GFX family, e.g. `gfx110X` (for `gfx1100`–`gfx1104`)
  3. generic keys: `multiarch`, `x64`, `x86`, `all`, `universal`, `any`
  4. if the platform table has exactly one key, that key
- Artifact fields: `file` (cache filename), `sha256` (64 lowercase hex, or
  `TBD`), `url` (download URL, or `TBD`), optional `format`
  (`zip`, `tar.gz`, `tar.xz`, `7z`, `file`; inferred from `file` otherwise).
- An artifact with `sha256 = "TBD"` or `url = "TBD"` is **not pinned**:
  Ghost refuses to auto-download it and reports "needs promotion".

### Install modes

| `install` | Meaning |
|---|---|
| `flatten` | Extract archive (zip/tar.*) and place every file directly in `target`. |
| `extract` | Extract archive preserving its directory hierarchy in `target`. `.7z` uses an external 7-Zip tool when available. |
| `members` | Extract only paths listed in `members = [...]`; with `flatten_members = true` strip directories (e.g. `bin/slang-glslang.dll` → `slang-glslang.dll`). |
| `file` | Copy the downloaded file to `target/<dest_filename or file>`. |

`post_install` hooks:
- `zluda` — flatten mode: promotes the largest `nvcuda.dll` / `zluda.exe` to target root.
- `oidn` — flatten mode: copies the largest `OpenImageDenoise.dll` to `LibOpenImageDenoise.dll` and sibling DLLs next to it.
- `opennr` — moves OpenNR payload folders into Ghost's layout:
  `opennr-rr.<rest>/` → `opennr-rr/<rest with dots as folders>/` (e.g.
  `opennr-rr.aco.gfx1200.openrr-d3d12-v1/` → `opennr-rr/aco/gfx1200/openrr-d3d12-v1/`;
  `opennr-rr.shaders-gfx11/` → `opennr-rr/shaders-gfx11/`), while
  `OpenNrRrRuntime.dll` stays at the target root (`.ghost/nvngx`).
- `nvrtc` - renames an extracted upstream `nvrtc64_120_0.dll` to
  `nvrtc64_112_0.real.dll` so Ghost's tee shim can wrap it; the matching
  `nvrtc-builtins64_*.dll` stays beside it and the upstream license text is
  kept in the target directory. NVRTC is fetched from NVIDIA's PyPI wheel on
  demand and never bundled in Ghost's release.

### Runtime conditions

- `skip_if = "system-hip"`: honored only when the capability probe found a
  system HIP runtime (`amdhip64*.dll`) whose ROCm marketing version meets
  Ghost's minimum (`10.2.0`). Status is then `present-system` with provenance
  `system-hip`. If system ROCm is below `10.2.0` (e.g. 6.4.2 or 7.2), Ghost
  does **not** skip `rocm-core`: it fetches ROCm 10.2.0 into `.ghost/rocm`
  and overrides `HIP_PATH`/`ROCM_PATH` for the Ghost run.
- `skip_if = "system-7zip"`: used by the portable `7zip` and `7zip-extra`
  dependencies. If 7-Zip is found in `Program Files\7-Zip`,
  `Program Files (x86)\7-Zip`, or on `PATH`, both entries are
  `present-system` and nothing is downloaded. Otherwise Ghost fetches the
  standalone `7zr.exe` first, then the official `7z2606-extra.7z` pack and
  extracts it with `7zr.exe` into `.ghost/7zip/x64/` (`7za.exe` + DLLs), used
  as the fallback extractor for `.tar.gz`/`.tar.xz`/`.zip`/`.7z` artifacts
  when Windows `tar.exe` is unavailable.
- `min_rocm`: declared minimum ROCm/HIP version per dependency (`"none"` when
  the dependency is ROCm-independent). Exposed in `ghost deps status/json` and
  used to list exactly which dependencies/features are missing when the active
  ROCm is older than required.
- `min_windows_build`: Windows-only OS gate. `rocm-core` 10.2.0 sets
  `22000` (Windows 11); on Windows 10 the artifact is marked `unavailable`
  instead of downloading an unsupported pack, because the maximum available
  for Windows 10 is legacy HIP SDK 6.4.2 (system-provided).
- A single-variant artifact is only chosen as a fallback when the GFX target
  is unknown. With a known GFX target, a pack for a different family (for
  example `opennr-rr-gfx11` on a gfx12 card) is not selected.

### Selection and fetching

- The platform is `windows` on Windows (`cfg!(windows)`), else `linux`.
- The GFX target comes from Ghost's runtime capability probe (HIP/`hipInfo.exe`
  or GPU-name fallback). If unknown, only generic variant keys are eligible.
- `GHOST_DEPS_MODE=selected` (default) downloads only the selected artifact.
- `GHOST_DEPS_MODE=all` downloads every artifact for the current platform into
  `<.ghost>/deps/cache/`, installs only the selected one, and then deletes
  cached archives that do not belong to the selected variant (the explicit
  `deps prune` shell command does the same on demand). With
  `prune_variants = true` and `prune_paths = { <variant> = ["relative/path", ...] }`,
  Ghost also removes target-relative files/directories belonging to every
  non-selected variant (e.g. per-GFX kernel packs).
- Each download is verified against `sha256` before extraction; a mismatch
  deletes the file and retries once, then records an error.
- Before downloading, Ghost checks the manifest's `check = [...]` paths under
  `target`; if they already exist, the dependency is considered installed
  (legacy/manual installs are reported as "present, unverified provenance").
  This lets an existing `.ghost` tree keep working offline.
- `env` entries are applied to Ghost's child environment when the dependency
  is installed/present; `{target}` expands to the absolute target directory.
  Existing non-Ghost environment variables are not overwritten except Ghost's
  own defaults.

## Runtime state

`<.ghost>/deps/state.json` records for each dependency: name, version, license,
source, target, selected artifact, sha256, install status, and whether the
manifest was loaded from embedded/cache/repo. `ghost deps status` and
`ghost caps --json` expose the same data.
