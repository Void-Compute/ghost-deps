# Host prerequisites (not ghost-deps artifacts)

Ghost dynamically detects these at startup and reports them in
`ghost caps` / `ghost status`. Missing items degrade specific subsystems
rather than aborting the bootstrap where possible.

| Component | Used for | If missing |
|---|---|---|
| Windows 10/11 x64 | OS baseline | unsupported |
| Administrator token (optional) | writing System32 stubs, HKLM Vulkan registration | warn; use `run as Administrator` for full install |
| AMD Vulkan driver (AMDVLK / Adrenalin) | RTX ray tracing via Vulkan | RT unavailable; capability report flags `vk_rt=false` |
| AMD HIP runtime (`amdhip64*.dll`) or `rocm-core` dep | HIP/CUDA interop, chip detection | Minimum ROCm 10.2.0. Windows 11: system below 10.2 triggers on-demand fetch of ROCm 10.2.0 into `.ghost/rocm` and `HIP_PATH` override. Windows 10: max available is legacy HIP SDK 6.4.2 (system-provided); ROCm 10.2-only features are disabled and a warning is printed before launch. |
| MSVC Build Tools (`cl.exe`, vcvars64.bat) | compiling Ghost's embedded payload stubs at first run | critical payload rebuild skipped with diagnostics; existing compiled `.ghost` payloads still load |
| PowerShell + WMI/CIM | GPU/driver discovery fallback | capabilities degrade to Vulkan/HIP-only reports |
| Python 3 (system) | NVML stub helper generation (`generate_nvml_stub`) | nvml stub build skipped with warning |
| `tar.exe` (Windows 10+ bsdtar) | extracting `.tar.gz` / `.tar.xz` artifacts (incl. ROCm) | portable `7za.exe` from ghost-deps `7zip-extra` is used as fallback |
| 7-Zip (`7z.exe`), optional | extracting `.7z` artifacts and fallback tar/zip extraction | Ghost fetches portable `7zr.exe` + `7zip-extra` (`7za.exe`) into `.ghost/7zip` on demand; `skip_if = "system-7zip"` when installed |
| NVRTC (target-shipped) | optional NVRTC tee | tee skipped silently |
| `hipInfo.exe` (ROCm bin), optional | exact GFX target probing | GPU-name / Vulkan fallback mapping |
