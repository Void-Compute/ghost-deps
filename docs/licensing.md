# Licensing and credits

- `THIRD_PARTY_NOTICES.md` is generated from `manifest/stable.toml`:
  name, version, SPDX license, copyright note, upstream URL, commit, SHA-256,
  usage and patch links.
- Permissive components (ZLUDA Apache-2.0, OIDN Apache-2.0, Slang Apache-2.0
  with LLVM exception, MIT components) may be redistributed with notices;
  `LICENSES/` is reserved for their full license texts when a release bundles
  them. The tiny `hipinfo` probe (`artifacts/hipinfo/hipInfo.exe`, ROCm/HIP
  MIT) is bundled here; see `LICENSES/MIT-ROCm-HIP.txt`.
- GPL and proprietary components are **fetched from upstream, not
  redistributed** by Ghost: OpenNR / OpenRR (GPL-3.0), OptiScaler (GPL-3.0),
  lmxxf modules (upstream terms), NVIDIA NVRTC (CUDA EULA, host-provided).
- Patches are published in `patches/`; if a GPL dependency is patched, the
  patch is part of the source offer.
- This is a packaging and provenance policy, not legal advice. Personal /
  student use and later enterprise distribution are separate questions.
