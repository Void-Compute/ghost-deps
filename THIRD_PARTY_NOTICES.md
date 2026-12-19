# Third-Party Notices

Generated from `stable.toml` by `tools/ghost_deps.py notices`. Do not edit by hand.

Ghost itself is AGPL-3.0-or-later. The components below are separate works
fetched from their upstream projects at install time; Ghost does not vendor
their binaries in its own source tree. Each entry records provenance and the
artifact hashes the runtime verifies before installing.

| Component | Version | License (SPDX) | Upstream | Optional | Proven on |
|---|---|---|---|---|---|
| `zluda` | 7-preview.25 | Apache-2.0 | https://github.com/vosen/ZLUDA/releases/tag/v7-preview.25 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `rocm-core` | 10.2.0 | MIT AND Apache-2.0 | https://github.com/ROCm/TheRock/releases/tag/therock-10.2 | yes | - |
| `hipify` | amd-develop | MIT | https://github.com/ROCm/HIPIFY | yes | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `oidn` | 2.5.1 | Apache-2.0 | https://github.com/RenderKit/oidn/releases/tag/v2.5.1 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `slang-glslang` | 2026.22.1 | Apache-2.0 WITH LLVM-exception | https://github.com/shader-slang/slang/releases/tag/v2026.22.1 | no | RX 7800 XT / Adrenalin 26.x / Windows 11 |
| `optiscaler-opennr` | 0.9.4-final | GPL-3.0-only | https://github.com/optiscaler/OptiScaler/releases/tag/v0.9.4 | yes | - |
| `opennr-rr` | 0.1.8 | GPL-3.0-or-later | https://github.com/zmodelerlover/OpenNR-Installer/releases | yes | - |
| `lmxxf-modules` | 0.45 | LicenseRef-lmxxf-Upstream | https://github.com/lmxxf/dlss5-on-amd-9070xt-porting | yes | - |
| `perl` | 5.42.3.1 | Artistic-1.0-Perl OR GPL-1.0-or-later | https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/tag/SP_54231_64bit | yes | - |
| `doom` | 3.0.1 | GPL-2.0-or-later | https://github.com/chocolate-doom/chocolate-doom/releases/tag/chocolate-doom-3.0.1 | yes | - |
| `doom-wad` | 1.9 | LicenseRef-Doom-Shareware | https://github.com/Daivuk/PureDOOM | yes | - |
| `music` | 4 | LicenseRef-SoundHelix-Sample | https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3 | yes | - |

## Component details

### zluda 7-preview.25

- **License (SPDX):** `Apache-2.0`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/vosen/ZLUDA/releases/tag/v7-preview.25
- **Commit:** e9959efe
- **Ghost target:** `.ghost/zluda`
- **Usage:** CUDA runtime translation layer (nvcuda.dll, zluda.exe, helper libraries)
- **Optional:** no
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `zluda-windows-e9959ef.zip`, SHA-256 `ac2ab1b6797482c57502900665a07de8dbe68d50fc077533d6df2322ece11149`, URL https://github.com/vosen/ZLUDA/releases/download/v7-preview.25/zluda-windows-e9959ef.zip
  - `linux.x64` — file `zluda-linux-e9959efe.tar.gz`, SHA-256 `dfa450736c64dd67d15c0b1d6cac4c293e80b6eb673789a0716c8bc8cd565c12`, URL https://github.com/vosen/ZLUDA/releases/download/v7-preview.25/zluda-linux-e9959efe.tar.gz

### rocm-core 10.2.0

- **License (SPDX):** `MIT AND Apache-2.0`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ROCm/TheRock/releases/tag/therock-10.2
- **Commit:** n/a
- **Ghost target:** `.ghost/rocm`
- **Usage:** HIP runtime (amdhip64) and ROCm core runtime for hosts without a system HIP SDK
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx103X` — file `therock-dist-windows-gfx103X-all-10.2.0.tar.gz`, SHA-256 `TBD`, URL TBD
  - `windows.gfx110X` — file `therock-dist-windows-gfx110X-all-10.2.0.tar.gz`, SHA-256 `TBD`, URL TBD
  - `windows.gfx1151` — file `therock-dist-windows-gfx1151-10.2.0.tar.gz`, SHA-256 `TBD`, URL TBD
  - `windows.gfx120X` — file `therock-dist-windows-gfx120X-all-10.2.0.tar.gz`, SHA-256 `TBD`, URL TBD
  - `linux.multiarch` — file `therock-dist-linux-multiarch-10.2.0.tar.gz`, SHA-256 `TBD`, URL TBD

### hipify amd-develop

- **License (SPDX):** `MIT`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/ROCm/HIPIFY
- **Commit:** n/a
- **Ghost target:** `.ghost/hipify`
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
- **Usage:** GLSL -> SPIR-V compiler (slang-glslang.dll) for OptiX backend C
- **Optional:** no
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `slang-2026.22.1-windows-x86_64.zip`, SHA-256 `e72344f7b0323cec8b039c534caaf4680e7ba629489fc796ea4c7f7adb7deb68`, URL https://github.com/shader-slang/slang/releases/download/v2026.22.1/slang-2026.22.1-windows-x86_64.zip

### optiscaler-opennr 0.9.4-final

- **License (SPDX):** `GPL-3.0-only`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/optiscaler/OptiScaler/releases/tag/v0.9.4
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Usage:** OptiScaler/OpenNR core (OptiScaler.dll, OpenNrRrRuntime.dll, FSR/XeSS runtimes)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `Optiscaler_0.9.4-final.20260718._MM.7z`, SHA-256 `TBD`, URL https://github.com/optiscaler/OptiScaler/releases/download/v0.9.4/Optiscaler_0.9.4-final.20260718._MM.7z

### opennr-rr 0.1.8

- **License (SPDX):** `GPL-3.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/zmodelerlover/OpenNR-Installer/releases
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx/opennr-rr`
- **Usage:** OpenNR Ray Reconstruction runtime and per-GFX shader/kernel packs
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx11` — file `opennr-rr-0.1.8-gfx11.tar.gz`, SHA-256 `TBD`, URL TBD
  - `windows.gfx12` — file `opennr-rr-0.1.8-gfx12.tar.gz`, SHA-256 `TBD`, URL TBD
  - `linux.multiarch` — file `opennr-rr-0.1.8-linux.tar.gz`, SHA-256 `TBD`, URL TBD

### lmxxf-modules 0.45

- **License (SPDX):** `LicenseRef-lmxxf-Upstream`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/lmxxf/dlss5-on-amd-9070xt-porting
- **Commit:** n/a
- **Ghost target:** `.ghost/nvngx`
- **Usage:** lmxxf DLSS neural-rendering hsaco modules for RDNA3/RDNA4
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.gfx11` — file `lmxxf-modules-0.45.tar.gz`, SHA-256 `TBD`, URL TBD
  - `windows.gfx12` — file `lmxxf-modules-gfx1200-0.45.tar.gz`, SHA-256 `TBD`, URL TBD

### perl 5.42.3.1

- **License (SPDX):** `Artistic-1.0-Perl OR GPL-1.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/tag/SP_54231_64bit
- **Commit:** n/a
- **Ghost target:** `.ghost/perl`
- **Usage:** Portable Perl runtime for hipify-perl
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `strawberry-perl-5.42.3.1-64bit-portable.zip`, SHA-256 `TBD`, URL https://github.com/StrawberryPerl/Perl-Dist-Strawberry/releases/download/SP_54231_64bit/strawberry-perl-5.42.3.1-64bit-portable.zip

### doom 3.0.1

- **License (SPDX):** `GPL-2.0-or-later`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/chocolate-doom/chocolate-doom/releases/tag/chocolate-doom-3.0.1
- **Commit:** n/a
- **Ghost target:** `.ghost/doom`
- **Usage:** Chocolate Doom easter egg (launch_doom)
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x86` — file `chocolate-doom-3.0.1-win32.zip`, SHA-256 `f038d1db11df5984e9f6a1dd9ff554b7d09554bbc6500c247d7dae67e3dad502`, URL https://github.com/chocolate-doom/chocolate-doom/releases/download/chocolate-doom-3.0.1/chocolate-doom-3.0.1-win32.zip

### doom-wad 1.9

- **License (SPDX):** `LicenseRef-Doom-Shareware`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://github.com/Daivuk/PureDOOM
- **Commit:** n/a
- **Ghost target:** `.ghost/doom`
- **Usage:** DOOM1.WAD shareware data file
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x86` — file `doom1.wad`, SHA-256 `1d7d43be501e67d927e415e0b8f3e29c3bf33075e859721816f652a526cac771`, URL https://raw.githubusercontent.com/Daivuk/PureDOOM/master/doom1.wad

### music 4

- **License (SPDX):** `LicenseRef-SoundHelix-Sample`
- **Copyright:** See upstream project and bundled license files
- **Upstream source:** https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3
- **Commit:** n/a
- **Ghost target:** `.ghost/music`
- **Usage:** Optional ambient track played by the music command
- **Optional:** yes
- **Patches:** none
- **Artifacts:**
  - `windows.x64` — file `Ghost_Track_4.mp3`, SHA-256 `2cdc23614d64e206cc89916183e3e9555cc483a73a4e4a8e27a21a18929be810`, URL https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3

## NVRTC / NVIDIA binaries

Ghost does not bundle NVRTC or other NVIDIA proprietary binaries. NVRTC
is host-provided: Ghost's optional tee wraps an NVRTC already present in the
target application (or supplied by the user via `GHOST_NVRTC_REAL`).
See `docs/nvrtc-policy.md`.
