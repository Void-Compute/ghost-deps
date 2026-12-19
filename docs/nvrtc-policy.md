# NVRTC policy — not bundled, host-provided

Ghost does **not** ship or require an `nvrtc64_112_0.real.dll`. NVRTC is
NVIDIA proprietary software governed by the CUDA EULA; it is not a Ghost
dependency and is absent from `manifest/stable.toml`.

What Ghost still does:

- It can compile a small forwarding shim, `.ghost/nvrtc_build/nvrtc64_112_0.dll`.
- `deploy_nvrtc_tee` only installs that shim into a target directory when that
  directory (or the user via `GHOST_NVRTC_REAL`) already provides a real
  NVRTC compiler, which is renamed to `nvrtc64_112_0.real.dll` next to it.
- If no NVRTC exists, Ghost skips the shim silently; nothing in Ghost's core
  bootstrap, OptiX bridge, ZLUDA, PhysX or Isaac startup depends on it.
- `.ghost/nvrtc/` is no longer created or required at bootstrap. An existing
  `nvrtc64_112_0.real.dll` left over from older builds may be deleted.

Runtime components (Warp, PhysX, Isaac, PyTorch) resolve whichever NVRTC the
target application already ships (`nvrtc64_120_0.dll`, etc.) through their own
loaders; Ghost only routes/wraps when a `nvrtc64_112_0.dll` lookup happens in
a directory where the host already supplied a real compiler.
