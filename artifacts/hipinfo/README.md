# hipInfo probe artifact

`hipInfo.exe` is the ROCm HIP sample utility used by Ghost as a tiny bootstrap
probe before the full ROCm/HIP runtime is downloaded.

- Source: `https://github.com/ROCm/rocm-systems/tree/develop/projects/hip-tests/samples/1_Utils/hipInfo`
- Taken from: ROCm 10.2.0 (`C:\Program Files\AMD\ROCm\10.2\bin\hipInfo.exe`)
- License: MIT (see `LICENSES/MIT-ROCm-HIP.txt`)
- SHA-256: `a7f55bc2dd97c08d3ccaa29ec56f6af636d5082a080eed1e297164340561eccd`

It imports `amdhip64_7.dll` (plus MSVC runtime / `rocm_kpack.dll`). Consumer
AMD Adrenalin drivers ship `amdhip64_6.dll`, `amdhip64_7.dll` and
`rocm_kpack.dll` in `C:\Windows\System32`, so `hipInfo.exe` runs standalone on
those hosts without a HIP SDK. When it cannot load, Ghost falls back to its GPU
name map and still installs the full `rocm-core` dependency as needed.
