# Third-Party Notices

Generated from `stable.toml` by `tools/ghost_deps.py notices`. Do not edit by hand.

Ghost itself is AGPL-3.0-or-later. The components below are separate works
fetched from their upstream projects at install time; Ghost does not vendor
their binaries in its own source tree. Each entry records provenance and the
artifact hashes the runtime verifies before installing.

| Component | Version | License (SPDX) | Upstream | Optional | Proven on |
|---|---|---|---|---|---|
| `zluda` | 7-preview.25 | Apache-2.0 | https://github.com/vosen/ZLUDA/releases/tag/v7-preview.25 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `hipinfo` | 10.2.0 | MIT | https://github.com/ROCm/rocm-systems/tree/develop/projects/hip-tests/samples/1_Utils/hipInfo | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (standalone via System32 amdhip64_7.dll) |
| `7zip` | 26.06 | LGPL-2.1-or-later | https://github.com/ip7z/7zip/releases/tag/26.06 | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (portable extraction test) |
| `7zip-extra` | 26.06 | LGPL-2.1-or-later | https://github.com/ip7z/7zip/releases/tag/26.06 | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (7zr + extra pack extraction test) |
| `rocm-core` | 10.2.0 | MIT AND Apache-2.0 | https://github.com/ROCm/TheRock/releases/tag/therock-10.2 | yes | - |
| `hipify` | amd-develop | MIT | https://github.com/ROCm/HIPIFY | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `oidn` | 2.5.1 | Apache-2.0 | https://github.com/RenderKit/oidn/releases/tag/v2.5.1 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `slang-glslang` | 2026.22.1 | Apache-2.0 WITH LLVM-exception | https://github.com/shader-slang/slang/releases/tag/v2026.22.1 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `optiscaler-opennr` | 0.7.1-opennr | GPL-3.0-only | https://github.com/MatheusFerreiraS/OpenNR-OptiScaler/releases/tag/v0.7.1-opennr | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 0.7.1-opennr hashes) |
| `opennr-rr` | 0.1.8 | GPL-3.0-or-later | https://github.com/zmodelerlover/OpenNR-Installer | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 0.1.8 hashes) |
| `opennr-rr-gfx11` | 0.1.8 | GPL-3.0-or-later | https://github.com/zmodelerlover/OpenNR-Installer | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 0.1.8 hashes) |
| `opennr-dlssd` | 310.9.1 | LicenseRef-NVIDIA-DLSS | https://huggingface.co/datasets/zmodelerlover/amd-nr | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 310.9.1 hash) |
| `lmxxf-runtime` | 0.7.0-opennr | MIT | https://github.com/lmxxf/dlss5-on-amd-9070xt-porting | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 0.7.0-opennr hashes) |
| `lmxxf-gfx1200` | 0.6.8-opennr | MIT | https://github.com/lmxxf/dlss5-on-amd-9070xt-porting | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (local payload matches 0.6.8-opennr hashes) |
| `perl` | 5.42.3.1 | Artistic-1.0-Perl OR GPL-1.0-or-later | https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/tag/SP_54231_64bit | yes | - |
| `nvrtc` | 12.9.86 | LicenseRef-NVIDIA-Proprietary | https://pypi.org/project/nvidia-cuda-nvrtc-cu12/12.9.86/ | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 (upstream wheel 12.9.86, downloaded on demand) |

## Component details

### zluda 7-preview.25

- **License (SPDX):** `Apache-2.0`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/vosen/ZLUDA/releases/tag/v7-preview.25
- **Commit:** e9959efe
- **Ghost target:** `.ghost/zluda`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** CUDA runtime translation layer (nvcuda.dll, zluda.exe, helper libraries)
- **Optional:** no
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `zluda-windows-e9959ef.zip`, SHA-256 `ac2ab1b6797482c57502900665a07de8dbe68d50fc077533d6df2322ece11149`, URL https://github.com/vosen/ZLUDA/releases/download/v7-preview.25/zluda-windows-e9959ef.zip
  - `linux.x64` — file `zluda-linux-e9959efe.tar.gz`, SHA-256 `dfa450736c64dd67d15c0b1d6cac4c293e80b6eb673789a0716c8bc8cd565c12`, URL https://github.com/vosen/ZLUDA/releases/download/v7-preview.25/zluda-linux-e9959efe.tar.gz

### hipinfo 10.2.0

- **License (SPDX):** `MIT`
- **Copyright:** Copyright (c) Advanced Micro Devices, Inc.
- **Upstream source:** https://github.com/ROCm/rocm-systems/tree/develop/projects/hip-tests/samples/1_Utils/hipInfo
- **Commit:** n/a
- **Ghost target:** `.ghost/hipinfo`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** Tiny hipInfo probe: identifies the GPU GFX target via the Adrenalin driver's amdhip64*.dll before downloading the full ROCm/HIP runtime
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `hipInfo.exe`, SHA-256 `a7f55bc2dd97c08d3ccaa29ec56f6af636d5082a080eed1e297164340561eccd`, URL https://raw.githubusercontent.com/Void-Compute/ghost-deps/main/artifacts/hipinfo/hipInfo.exe

### 7zip 26.06

- **License (SPDX):** `LGPL-2.1-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ip7z/7zip/releases/tag/26.06
- **Commit:** n/a
- **Ghost target:** `.ghost/7zip`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** Portable 7-Zip console (7zr.exe) fetched on demand when no system 7-Zip is installed
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `7zr.exe`, SHA-256 `e80db2dad715a6c5adabe292d31ed54e11f4e9b99ca349827b50573b175891bc`, URL https://github.com/ip7z/7zip/releases/download/26.06/7zr.exe

### 7zip-extra 26.06

- **License (SPDX):** `LGPL-2.1-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ip7z/7zip/releases/tag/26.06
- **Commit:** n/a
- **Ghost target:** `.ghost/7zip`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** Portable 7-Zip x64 console + DLLs (7za.exe) from the official extra pack; fallback extractor for tar/zip/7z when Windows tar.exe or system 7-Zip is unavailable
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `7z2606-extra.7z`, SHA-256 `396c180f12d2247c24b0b1fcd482c6fc2a2700f61211ffede1061dd971f5e104`, URL https://github.com/ip7z/7zip/releases/download/26.06/7z2606-extra.7z

### rocm-core 10.2.0

- **License (SPDX):** `MIT AND Apache-2.0`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ROCm/TheRock/releases/tag/therock-10.2
- **Commit:** n/a
- **Ghost target:** `.ghost/rocm`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** 22000
- **Usage:** TheRock/ROCm 10.2.0 runtime distribution (HIP runtime + tools) fetched into .ghost when system ROCm is below 10.2.0; requires Windows 11 (build 22000+), Windows 10 max is HIP SDK 6.4.2
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx101X` — file `therock-dist-windows-gfx101X-dgpu-10.2.0.tar.gz`, SHA-256 `9975d24dbb0c3f80b34052ea1a1089fe4dfa0ab90115755a7c919d1f9008dacf`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx101X-dgpu-10.2.0.tar.gz
  - `windows.gfx103X` — file `therock-dist-windows-gfx103X-all-10.2.0.tar.gz`, SHA-256 `c24043260f4890bbab3dbd922dc9f7e0910f05d359d293dfbfaf9d2cdbf789a5`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx103X-all-10.2.0.tar.gz
  - `windows.gfx110X` — file `therock-dist-windows-gfx110X-all-10.2.0.tar.gz`, SHA-256 `c83ed503b77ab8aa72116d5c9236cdec387d2c7ebf4dbde8bcd90676f7e458e1`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx110X-all-10.2.0.tar.gz
  - `windows.gfx1150` — file `therock-dist-windows-gfx1150-10.2.0.tar.gz`, SHA-256 `56b063a660383c638937cbe13ece5ba1c9858a19d10f10e21aa028b7755a08e3`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx1150-10.2.0.tar.gz
  - `windows.gfx1151` — file `therock-dist-windows-gfx1151-10.2.0.tar.gz`, SHA-256 `aced4ff1733a08992140de463276512b27fb4ec0d4602a5e50e91fabd36df109`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx1151-10.2.0.tar.gz
  - `windows.gfx1152` — file `therock-dist-windows-gfx1152-10.2.0.tar.gz`, SHA-256 `3d63c978a875d5020150e08e61debbf5197470cb234bc168ca6859f4b5e1aa0f`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx1152-10.2.0.tar.gz
  - `windows.gfx1153` — file `therock-dist-windows-gfx1153-10.2.0.tar.gz`, SHA-256 `1768bc5e0fd594e570f1867edccd642fc0084de8073d5a218cbded9bff240b4a`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx1153-10.2.0.tar.gz
  - `windows.gfx120X` — file `therock-dist-windows-gfx120X-all-10.2.0.tar.gz`, SHA-256 `59a4485e6800656e2d4f964c1e043d7ddeb53a49418fbfdae70d216af151361c`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-windows-gfx120X-all-10.2.0.tar.gz
  - `linux.multiarch` — file `therock-dist-linux-multiarch-10.2.0.tar.gz`, SHA-256 `6ac0b54de1a410b9727c37607c4c2cb6b4795c3db0a9b01393bccc8d8d01e87b`, URL https://stable.repo.amd.com/rocm/core/tarball/therock-dist-linux-multiarch-10.2.0.tar.gz

### hipify amd-develop

- **License (SPDX):** `MIT`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ROCm/HIPIFY
- **Commit:** n/a
- **Ghost target:** `.ghost/hipify`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** AMD HIPIFY Perl converter used by the translate command
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `hipify-perl`, SHA-256 `2c96c2cc625193612bda8f4b7c6bdd10a98cfe399ca74b6a35b64325c3774af9`, URL https://raw.githubusercontent.com/ROCm/HIPIFY/amd-develop/bin/hipify-perl
  - `linux.x64` — file `hipify-perl`, SHA-256 `2c96c2cc625193612bda8f4b7c6bdd10a98cfe399ca74b6a35b64325c3774af9`, URL https://raw.githubusercontent.com/ROCm/HIPIFY/amd-develop/bin/hipify-perl

### oidn 2.5.1

- **License (SPDX):** `Apache-2.0`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/RenderKit/oidn/releases/tag/v2.5.1
- **Commit:** n/a
- **Ghost target:** `.ghost/zluda/oidn`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** GPU Open Image Denoise backend used by Ghost's OptiX bridge
- **Optional:** no
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `oidn-2.5.1.x64.windows.zip`, SHA-256 `f11f91bc072a5e3a564515724cb72ab8fcfbc445c84a84c197ff9b16cc01396f`, URL https://github.com/RenderKit/oidn/releases/download/v2.5.1/oidn-2.5.1.x64.windows.zip
  - `linux.x64` — file `oidn-2.5.1.x86_64.linux.tar.gz`, SHA-256 `743c3e2aff8c220d5d70fe6cb970fb3d36f2702d2693c61d1d148e404cf37cd6`, URL https://github.com/RenderKit/oidn/releases/download/v2.5.1/oidn-2.5.1.x86_64.linux.tar.gz

### slang-glslang 2026.22.1

- **License (SPDX):** `Apache-2.0 WITH LLVM-exception`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/shader-slang/slang/releases/tag/v2026.22.1
- **Commit:** n/a
- **Ghost target:** `.ghost/slang`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** GLSL -> SPIR-V compiler (slang-glslang.dll) for OptiX backend C
- **Optional:** no
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `slang-2026.22.1-windows-x86_64.zip`, SHA-256 `e72344f7b0323cec8b039c534caaf4680e7ba629489fc796ea4c7f7adb7deb68`, URL https://github.com/shader-slang/slang/releases/download/v2026.22.1/slang-2026.22.1-windows-x86_64.zip

### optiscaler-opennr 0.7.1-opennr

- **License (SPDX):** `GPL-3.0-only`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/MatheusFerreiraS/OpenNR-OptiScaler/releases/tag/v0.7.1-opennr
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** OpenNR OptiScaler fork core (OptiScaler.dll, FSR/XeSS runtimes, configs)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `OptiScaler-0.7.1-opennr.zip`, SHA-256 `a624b85acbfb448798ffe5b8d8d7568c7af047571a36fe32fa3a0e1df2194d14`, URL https://github.com/MatheusFerreiraS/OpenNR-OptiScaler/releases/download/v0.7.1-opennr/OptiScaler-0.7.1-opennr.zip

### opennr-rr 0.1.8

- **License (SPDX):** `GPL-3.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/zmodelerlover/OpenNR-Installer
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** OpenRR ray-reconstruction runtime (OpenNrRrRuntime.dll) and base shader/ACO kernel sets
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx11` — file `openrr-0.1.8.zip`, SHA-256 `5c97d3d7a59cfbd94120a24480be25036fac12c7445dda2a4b6c8c01bf7485c5`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/openrr/0.1.8/openrr-0.1.8.zip
  - `windows.gfx12` — file `openrr-0.1.8.zip`, SHA-256 `5c97d3d7a59cfbd94120a24480be25036fac12c7445dda2a4b6c8c01bf7485c5`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/openrr/0.1.8/openrr-0.1.8.zip

### opennr-rr-gfx11 0.1.8

- **License (SPDX):** `GPL-3.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/zmodelerlover/OpenNR-Installer
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** OpenRR per-GFX kernel pack for RDNA3 / gfx11 (opennr-rr/shaders-gfx11)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx11` — file `openrr-gfx11-0.1.8.zip`, SHA-256 `96b86bdb2b494715f6d7017287c12ec12a5745ac8edddba602f857749d0a9f94`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/openrr/0.1.8/openrr-gfx11-0.1.8.zip

### opennr-dlssd 310.9.1

- **License (SPDX):** `LicenseRef-NVIDIA-DLSS`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://huggingface.co/datasets/zmodelerlover/amd-nr
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx/opennr-rr`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** NVIDIA nvngx_dlssd.dll 310.9.1 needed by OpenRR to build its network (fetched, never redistributed by Ghost)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `nvngx_dlssd.dll`, SHA-256 `4bc7ea5fcb2f32cf86bc2cb072e8d2860914a0be511cbdcb2fc206c1d9d83b80`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/openrr-dlssd/310.9.1/nvngx_dlssd.dll

### lmxxf-runtime 0.7.0-opennr

- **License (SPDX):** `MIT`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/lmxxf/dlss5-on-amd-9070xt-porting
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** lmxxf DLSS neural-rendering runtime (LmxxfNrRuntime.dll), base hsaco modules and shaders
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `lmxxf-runtime-0.7.0-opennr.zip`, SHA-256 `99936fb7ef536000997b3aef5766cef37f787c2b291582ec98b0e30dbddd5943`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/lmxxf-runtime/0.7.0-opennr/lmxxf-runtime-0.7.0-opennr.zip

### lmxxf-gfx1200 0.6.8-opennr

- **License (SPDX):** `MIT`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/lmxxf/dlss5-on-amd-9070xt-porting
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Minimum ROCm/HIP:** `10.2.0`
- **Minimum Windows build:** n/a
- **Usage:** lmxxf per-GFX hsaco modules for RDNA4 / gfx12 (lmxxf-modules-gfx1200)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx12` — file `lmxxf-gfx1200-0.6.8-opennr.zip`, SHA-256 `757b1badefe91b7538ba719b41cd52442993350cd45ef192aa69df4916237725`, URL https://huggingface.co/datasets/zmodelerlover/amd-nr/resolve/main/lmxxf-gfx1200/0.6.8-opennr/lmxxf-gfx1200-0.6.8-opennr.zip

### perl 5.42.3.1

- **License (SPDX):** `Artistic-1.0-Perl OR GPL-1.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/tag/SP_54231_64bit
- **Commit:** n/a
- **Ghost target:** `.ghost/perl`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** Portable Perl runtime for hipify-perl
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `strawberry-perl-5.42.3.1-64bit-portable.zip`, SHA-256 `6a081a811781c30aca51dbc036afd93092af91e3297901f02c17043795a10690`, URL https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/download/SP_54231_64bit/strawberry-perl-5.42.3.1-64bit-portable.zip

### nvrtc 12.9.86

- **License (SPDX):** `LicenseRef-NVIDIA-Proprietary`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://pypi.org/project/nvidia-cuda-nvrtc-cu12/12.9.86/
- **Commit:** n/a
- **Ghost target:** `.ghost/nvrtc`
- **Minimum ROCm/HIP:** `none`
- **Minimum Windows build:** n/a
- **Usage:** NVIDIA NVRTC runtime compiler fetched on demand from upstream PyPI (never bundled by Ghost); wrapped by Ghost's tee shim when the target application ships no NVRTC
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `nvidia_cuda_nvrtc_cu12-12.9.86-py3-none-win_amd64.whl`, SHA-256 `72972ebdcf504d69462d3bcd67e7b81edd25d0fb85a2c46d3ea3517666636349`, URL https://files.pythonhosted.org/packages/52/de/823919be3b9d0ccbf1f784035423c5f18f4267fb0123558d58b813c6ec86/nvidia_cuda_nvrtc_cu12-12.9.86-py3-none-win_amd64.whl

## NVRTC / NVIDIA binaries

Ghost does not bundle NVRTC or other NVIDIA proprietary binaries. NVRTC
is either host-provided (an NVRTC already present in the target application
or supplied by the user via `GHOST_NVRTC_REAL`) or fetched on demand from
the upstream NVIDIA PyPI wheel (never redistributed by Ghost) when the
target application ships none. Ghost's optional tee wraps the real compiler
as `nvrtc64_112_0.real.dll` next to its shim. See `docs/nvrtc-policy.md`.
