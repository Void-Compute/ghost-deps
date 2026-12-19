# Promotion workflow (`[DECISION]`)

No automatic updates. "Only update when proven" is enforced by this gate.

1. **Candidate** — add the new upstream version to `manifest/candidate.toml`
   (file, URL, license, source link, target, ABI, usage, `proven_on = []`).
2. **Fetch + verify** — compute and pin hashes:
   ```powershell
   python tools/ghost_deps.py hash https://upstream/asset.zip
   ```
   Fill `sha256` and `url`, confirm the license text and source link. Run
   `python tools/ghost_deps.py check --manifest manifest/candidate.toml --strict`.
   `--strict` fails on any `TBD` hash/URL or missing `proven_on`.
3. **Smoke test** — on a real target GPU install using the candidate manifest
   (`GHOST_DEPS_URL` pointing at a local checkout, or run the artifact directly):
   - load the component and call a known export / entry point;
   - run a tiny workload and compare output with the current stable version;
   - confirm it works across the GFX family it declares (or narrow the
     artifact variants to the families actually tested).
4. **Promote** — move the entry from `candidate.toml` to `stable.toml` with the
   proven `proven_on` labels and `generated` date updated. Tag the deps repo
   `known-good-<set>-<date>`.
5. **Lock** — regenerate the lockfile and notices; commit them together:
   ```powershell
   python tools/ghost_deps.py lock
   python tools/ghost_deps.py verify-lock
   python tools/ghost_deps.py notices
   python -m unittest discover -s tests -v
   ```
   Bug reports must name the lock set / commit so the dependency set is
   reproducible.

## Promotion gate in CI

`tools/ghost_deps.py check --strict` is the gate. A stable manifest can still
contain `TBD` entries for dependencies that were not pinned yet (they are
skipped by the runtime and marked "needs promotion"); to promote a *new*
version, its candidate entry must pass `--strict` first and the stable
manifest should not gain any new `TBD` entries.

## Guardrails

- No vendored binaries or upstream source in the ghost-deps repository.
- No GPL or proprietary binaries inside Ghost's own `dist`.
- Patches published in `patches/`; if a GPL dependency is patched the patch is
  part of the source offer.
- No dependency becomes a hard requirement of Ghost's core.
