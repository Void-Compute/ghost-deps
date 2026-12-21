#!/usr/bin/env python3
"""ghost-deps manifest / lockfile / provenance tooling.

Stdlib-only (Python 3.11+). Run `python tools/ghost_deps.py --help`.

Commands:
  check        Validate one manifest; --strict fails on any unpinned artifact.
  lock         Write lock/<set>.lock.json from a manifest.
  notices      Generate THIRD_PARTY_NOTICES.md from a manifest.
  verify-lock  Compare a lockfile against a manifest.
  hash         Download a URL (or hash a local file) and print its SHA-256.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import re
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEX64 = re.compile(r"^[0-9a-f]{64}$")
VALID_INSTALL = {"flatten", "extract", "members", "file"}
VALID_POST = {"zluda", "oidn", "opennr", "nvrtc", None}
VALID_FORMAT = {"zip", "tar.gz", "tar.xz", "7z", "file", None}


def load_manifest(path: Path) -> dict:
    with path.open("rb") as fh:
        return tomllib.load(fh)


def is_pinned(value: object) -> bool:
    return isinstance(value, str) and bool(HEX64.match(value))


def artifact_entries(dep: dict):
    """Yield (platform, variant, artifact) for all artifacts in a dependency."""
    for platform, variants in (dep.get("artifacts") or {}).items():
        if not isinstance(variants, dict):
            continue
        for variant, art in variants.items():
            if isinstance(art, dict):
                yield platform, variant, art


def validate(manifest: dict, *, strict: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if manifest.get("schema") != 1:
        errors.append("schema must be 1")
    if manifest.get("set") not in {"stable", "candidate"}:
        errors.append("set must be 'stable' or 'candidate'")
    deps = manifest.get("dependency") or []
    if not deps:
        errors.append("no [[dependency]] entries")
    names = set()
    for i, dep in enumerate(deps):
        tag = f"dependency[{i}] {dep.get('name', '?')}"
        name = dep.get("name")
        if not isinstance(name, str) or not name:
            errors.append(f"{tag}: missing name")
        elif name in names:
            errors.append(f"{tag}: duplicate name")
        else:
            names.add(name)
        for key in ("version", "source", "license", "target", "usage", "install"):
            if not isinstance(dep.get(key), str) or not dep.get(key):
                errors.append(f"{tag}: missing {key}")
        target = dep.get("target", "")
        if isinstance(target, str):
            t = target.replace("\\", "/")
            if t.startswith("/") or t.startswith("C:") or ".." in t.split("/"):
                errors.append(f"{tag}: unsafe target '{target}'")
            elif not t.startswith(".ghost/") and t != ".ghost":
                errors.append(f"{tag}: target must be under .ghost/ (got '{target}')")
        install = dep.get("install")
        if install is not None and install not in VALID_INSTALL:
            errors.append(f"{tag}: invalid install '{install}'")
        if dep.get("post_install") not in VALID_POST:
            errors.append(f"{tag}: invalid post_install '{dep.get('post_install')}'")
        if dep.get("skip_if") not in (None, "system-hip", "system-7zip"):
            errors.append(f"{tag}: invalid skip_if '{dep.get('skip_if')}'")
        min_rocm = dep.get("min_rocm")
        if min_rocm is not None and not (min_rocm == "none" or re.match(r"^\d+\.\d+(?:\.\d+)?$", str(min_rocm))):
            errors.append(f"{tag}: invalid min_rocm '{min_rocm}' (use 'none' or a version like '10.2.0')")
        mwb = dep.get("min_windows_build")
        if mwb is not None and (not isinstance(mwb, int) or isinstance(mwb, bool) or mwb <= 0):
            errors.append(f"{tag}: invalid min_windows_build '{mwb}'")
        if install == "members" and not dep.get("members"):
            errors.append(f"{tag}: install='members' requires members = [...]")
        if not isinstance(dep.get("proven_on", []), list):
            errors.append(f"{tag}: proven_on must be an array")
        if dep.get("env") is not None and not isinstance(dep.get("env"), dict):
            errors.append(f"{tag}: env must be a table")
        arts = list(artifact_entries(dep))
        if not arts:
            errors.append(f"{tag}: no artifacts")
        for platform, variant, art in arts:
            atag = f"{tag} [{platform}.{variant}]"
            if platform not in {"windows", "linux"}:
                errors.append(f"{atag}: platform must be windows or linux")
            if not isinstance(art.get("file"), str) or not art.get("file"):
                errors.append(f"{atag}: missing file")
            sha = art.get("sha256")
            if not is_pinned(sha):
                warnings.append(f"{atag}: sha256 is not pinned ({sha!r})")
                if strict:
                    errors.append(f"{atag}: sha256 not pinned (promotion gate)")
            if not isinstance(art.get("url"), str) or not art.get("url") or art.get("url") == "TBD":
                warnings.append(f"{atag}: url is not pinned")
                if strict:
                    errors.append(f"{atag}: url not pinned (promotion gate)")
            fmt = art.get("format")
            if fmt is not None and fmt not in VALID_FORMAT:
                errors.append(f"{atag}: invalid format '{fmt}'")
        if strict and not dep.get("proven_on"):
            warnings.append(f"{tag}: proven_on is empty")
    return errors, warnings


def build_lock(manifest: dict, manifest_name: str, ghost_version: str = "10.9.0") -> dict:
    deps = []
    for dep in manifest.get("dependency") or []:
        entry = {
            "name": dep.get("name"),
            "version": dep.get("version"),
            "source": dep.get("source"),
            "commit": dep.get("commit"),
            "license": dep.get("license"),
            "target": dep.get("target"),
            "abi": dep.get("abi"),
            "usage": dep.get("usage"),
            "optional": bool(dep.get("optional", False)),
            "install": dep.get("install"),
            "post_install": dep.get("post_install"),
            "skip_if": dep.get("skip_if"),
            "min_rocm": dep.get("min_rocm"),
            "min_windows_build": dep.get("min_windows_build"),
            "env": dep.get("env") or {},
            "proven_on": dep.get("proven_on") or [],
            "artifacts": {},
        }
        for platform, variant, art in artifact_entries(dep):
            entry["artifacts"].setdefault(platform, {})[variant] = {
                "file": art.get("file"),
                "sha256": art.get("sha256"),
                "url": art.get("url"),
                "format": art.get("format"),
                "pinned": is_pinned(art.get("sha256")) and art.get("url") not in (None, "", "TBD"),
            }
        deps.append(entry)
    return {
        "lock_version": 1,
        "set": manifest.get("set", "stable"),
        "manifest": manifest_name,
        "generated": manifest.get("generated") or _dt.date.today().isoformat(),
        "ghost_version": ghost_version,
        "dependencies": deps,
    }


def verify_lock(manifest: dict, lock: dict) -> list[str]:
    problems: list[str] = []
    m = {d.get("name"): d for d in (manifest.get("dependency") or [])}
    l = {d.get("name"): d for d in (lock.get("dependencies") or [])}
    for name in sorted(set(m) | set(l)):
        if name not in m:
            problems.append(f"{name}: in lock but not in manifest")
            continue
        if name not in l:
            problems.append(f"{name}: in manifest but not in lock")
            continue
        if m[name].get("version") != l[name].get("version"):
            problems.append(f"{name}: version mismatch ({l[name].get('version')} != {m[name].get('version')})")
        for key in ("min_rocm", "min_windows_build"):
            if m[name].get(key) != l[name].get(key):
                problems.append(f"{name}: {key} mismatch ({l[name].get(key)} != {m[name].get(key)})")
        for platform, variant, art in artifact_entries(m[name]):
            lent = ((l[name].get("artifacts") or {}).get(platform) or {}).get(variant)
            if not lent:
                problems.append(f"{name}: lock missing artifact {platform}.{variant}")
            elif lent.get("sha256") != art.get("sha256"):
                problems.append(f"{name}: hash mismatch for {platform}.{variant}")
    return problems


def render_notices(manifest: dict) -> str:
    deps = manifest.get("dependency") or []
    out = [
        "# Third-Party Notices",
        "",
        "Generated from `%s` by `tools/ghost_deps.py notices`. Do not edit by hand." % manifest.get("manifest_name", "manifest"),
        "",
        "Ghost itself is AGPL-3.0-or-later. The components below are separate works",
        "fetched from their upstream projects at install time; Ghost does not vendor",
        "their binaries in its own source tree. Each entry records provenance and the",
        "artifact hashes the runtime verifies before installing.",
        "",
        "| Component | Version | License (SPDX) | Upstream | Optional | Proven on |",
        "|---|---|---|---|---|---|",
    ]
    for dep in deps:
        proven = "; ".join(dep.get("proven_on") or []) or "-"
        opt = "yes" if dep.get("optional") else "no"
        out.append(
            f"| `{dep.get('name')}` | {dep.get('version')} | {dep.get('license')} | {dep.get('source')} | {opt} | {proven} |"
        )
    out.append("")
    out.append("## Component details")
    for dep in deps:
        out += [
            "",
            f"### {dep.get('name')} {dep.get('version')}",
            "",
            f"- **License (SPDX):** `{dep.get('license')}`",
            f"- **Copyright:** {dep.get('copyright', 'See upstream project and bundled license files')}",
            f"- **Upstream source:** {dep.get('source')}",
            f"- **Commit:** {dep.get('commit', 'n/a')}",
            f"- **Ghost target:** `{dep.get('target')}`",
            f"- **Minimum ROCm/HIP:** `{dep.get('min_rocm', 'unspecified')}`",
            f"- **Minimum Windows build:** {dep.get('min_windows_build', 'n/a')}",
            f"- **Usage:** {dep.get('usage', 'n/a')}",
            f"- **Optional:** {'yes' if dep.get('optional') else 'no'}",
            f"- **Patches:** {', '.join(dep.get('patches') or []) or 'none'}",
            "- **Artifacts:**",
        ]
        for platform, variant, art in artifact_entries(dep):
            sha = art.get("sha256") or "TBD"
            url = art.get("url") or "TBD"
            out.append(f"  - `{platform}.{variant}` — file `{art.get('file')}`, SHA-256 `{sha}`, URL {url}")
    out += [
        "",
        "## NVRTC / NVIDIA binaries",
        "",
        "Ghost does not bundle NVRTC or other NVIDIA proprietary binaries. NVRTC",
        "is either host-provided (an NVRTC already present in the target application",
        "or supplied by the user via `GHOST_NVRTC_REAL`) or fetched on demand from",
        "the upstream NVIDIA PyPI wheel (never redistributed by Ghost) when the",
        "target application ships none. Ghost's optional tee wraps the real compiler",
        "as `nvrtc64_112_0.real.dll` next to its shim. See `docs/nvrtc-policy.md`.",
        "",
    ]
    return "\n".join(out)


def cmd_hash(args: argparse.Namespace) -> int:
    src = args.target
    if re.match(r"^https?://", src):
        h = hashlib.sha256()
        req = urllib.request.Request(src, headers={"User-Agent": "ghost-deps/1"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            while chunk := resp.read(1 << 20):
                h.update(chunk)
        print(h.hexdigest())
    else:
        p = Path(src)
        h = hashlib.sha256()
        with p.open("rb") as fh:
            while chunk := fh.read(1 << 20):
                h.update(chunk)
        print(h.hexdigest())
    return 0


def resolve_paths(args: argparse.Namespace, default_rel: str) -> Path:
    if args.manifest:
        return Path(args.manifest)
    return ROOT / default_rel


def cmd_check(args: argparse.Namespace) -> int:
    path = resolve_paths(args, "manifest/stable.toml")
    manifest = load_manifest(path)
    errors, warnings = validate(manifest, strict=args.strict)
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    deps = manifest.get("dependency") or []
    pinned = sum(1 for dep in deps for _, _, a in artifact_entries(dep) if is_pinned(a.get("sha256")))
    total = sum(1 for dep in deps for _ in artifact_entries(dep))
    print(f"{path.name}: {len(deps)} dependencies, {pinned}/{total} artifacts pinned, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def cmd_lock(args: argparse.Namespace) -> int:
    path = resolve_paths(args, "manifest/stable.toml")
    manifest = load_manifest(path)
    manifest["manifest_name"] = path.name
    lock = build_lock(manifest, path.name)
    out = Path(args.out) if args.out else ROOT / "lock" / f"{manifest.get('set', 'stable')}.lock.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(lock, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(lock['dependencies'])} dependencies)")
    return 0


def cmd_notices(args: argparse.Namespace) -> int:
    path = resolve_paths(args, "manifest/stable.toml")
    manifest = load_manifest(path)
    manifest["manifest_name"] = path.name
    out = Path(args.out) if args.out else ROOT / "THIRD_PARTY_NOTICES.md"
    out.write_text(render_notices(manifest), encoding="utf-8")
    print(f"wrote {out}")
    return 0


def cmd_verify_lock(args: argparse.Namespace) -> int:
    manifest = load_manifest(resolve_paths(args, "manifest/stable.toml"))
    lock = json.loads(Path(args.lockfile).read_text(encoding="utf-8"))
    problems = verify_lock(manifest, lock)
    for p in problems:
        print(f"ERROR: {p}")
    print(f"verify-lock: {len(problems)} problem(s)")
    return 1 if problems else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("check", help="validate a manifest")
    p.add_argument("--manifest")
    p.add_argument("--strict", action="store_true", help="fail if any artifact is unpinned")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("lock", help="write lock JSON from a manifest")
    p.add_argument("--manifest")
    p.add_argument("--out")
    p.set_defaults(func=cmd_lock)

    p = sub.add_parser("notices", help="generate THIRD_PARTY_NOTICES.md")
    p.add_argument("--manifest")
    p.add_argument("--out")
    p.set_defaults(func=cmd_notices)

    p = sub.add_parser("verify-lock", help="compare lock JSON against manifest")
    p.add_argument("--manifest")
    p.add_argument("--lockfile", default=str(ROOT / "lock" / "stable.lock.json"))
    p.set_defaults(func=cmd_verify_lock)

    p = sub.add_parser("hash", help="SHA-256 of a URL or local file")
    p.add_argument("target")
    p.set_defaults(func=cmd_hash)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
