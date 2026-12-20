# NVRTC policy - fetched on demand, never bundled

Ghost does **not** bundle or redistribute NVRTC in its release package.
NVRTC is NVIDIA proprietary software governed by the CUDA EULA, so it is not
shipped inside `ghost_amd.exe` or the portable `.ghost` archive.

What Ghost does:

- `nvrtc` is an optional `ghost-deps` dependency (`manifest/stable.toml`)
  fetched on first run from NVIDIA's upstream PyPI wheel
  (`nvidia-cuda-nvrtc-cu12`), SHA-256 verified, and extracted into
  `.ghost/nvrtc/`. The fetched wheel is cached under `.ghost/deps/cache/`.
  Because the download is from upstream PyPI, Ghost never redistributes the
  DLL and can update the pinned version without shipping a new binary.
- After extraction the `nvrtc` post-install hook renames
  `nvrtc64_120_0.dll` to `nvrtc64_112_0.real.dll`; the matching
  `nvrtc-builtins64_*.dll` and upstream `License.txt` stay beside it.
- Ghost compiles a small forwarding shim, `.ghost/nvrtc_build/nvrtc64_112_0.dll`.
- Deploying into a target tree:
  - If the application already ships its own real `nvrtc64_112_0.dll`
    (`GHOST_NVRTC_REAL` also works), Ghost preserves it as
    `nvrtc64_112_0.real.dll` and installs the tee shim next to it.
  - If the application ships no NVRTC (for example a fresh Blender folder),
    Ghost installs the fetched real compiler as `nvrtc64_112_0.real.dll`, copies
    its matching `nvrtc-builtins64_*.dll`, and places the tee shim as
    `nvrtc64_112_0.dll` in the target root. `GHOST_NVRTC_PATH` /
    `GHOST_NVRTC_REAL` point at `.ghost/nvrtc/nvrtc64_112_0.real.dll` so child
    executables in subdirectories resolve it without extra copies.
- If the download is unavailable (offline first run) and the host has no
  NVRTC, Ghost reports the dependency as failed/skipped; the rest of the
  bootstrap continues. Backend H/C logs a clear NVRTC-unavailable error instead
  of emitting a merged module with missing dispatch definitions.

Runtime components (Warp, PhysX, Isaac, PyTorch) resolve whichever NVRTC the
target application already ships (`nvrtc64_120_0.dll`, etc.) through their own
loaders; Ghost only routes/wraps when a `nvrtc64_112_0.dll` lookup happens in
a directory where Ghost deployed the tee pair.

`.ghost/nvrtc/` is populated by `ghost-deps` on first run, not shipped in the
release archive. Running `ghost clean` removes it along with the rest of
`.ghost`.
