# Project agent memory

Project-intrinsic agent knowledge: build, test, release, architecture and sharp-edge notes that should travel with the code. CI's gate list is `.github/workflows/ci.yml`; the contributor workflow is README "Contributing".

## Generated code

- `proto/` is the only hand-edited code; everything under `packages/typescript/src`, `packages/python/tesla_protocol/*/` and `go/*/` is generated (`pnpm install && pnpm generate`). CI fails on any diff, so never edit generated files directly.
- Run every repo Python script and test with `.venv/bin/python`, never system `python3` (it has no protobuf). `.venv` does not exist until `pnpm install && pnpm generate` has run in the checkout. Run buf as `pnpm exec buf`.
- Each `proto/<group>/` compiles as an isolated `--proto_path` root (`GROUPS_LIST` in `scripts/generate.sh`); there is no cross-group `import`. Structurally identical types therefore exist independently in several groups on purpose. Do not "de-duplicate" across groups.

## Toolchain pins and the gencode stamp

The codegen toolchain is fully pinned (`scripts/requirements.txt`, ts-proto in root `package.json`, protoc-gen-go via the `google.golang.org/protobuf` version in `go/go.mod`); changing a pin changes generated output and is a coordinated, changeset-worthy change. Read the `grpcio-tools` comment in `scripts/requirements.txt` before changing that pin.

- The gencode stamp is a *minimum runtime requirement*, so RAISING it breaks every consumer below it. The stamp and the `protobuf>=…` floor in `pyproject.toml` move together, in one major-bump changeset, or not at all. One wheel serves every runtime; do NOT split the package by protoc version.

## Upstream sync

- `upstream.json` pins the commit and per-file sha256 that `proto/command/` and `proto/telemetry/` are reconciled against. Run `scripts/upstream_coverage.py --mode pinned` before pushing proto changes; its module docstring documents the modes, the delta outcome classes, the upstream-wins/`Void {}` rule and how to pin a not-yet-merged upstream change.
- Local additions inside upstream-tracked files must carry a `TESLEMETRY-EXT` marker (trailing comment or `BEGIN`/`END` fence).
- Never push a fix to the `upstream-reconcile` branch of `upstream-drift.yml`; the workflow force-pushes it.

## Proto content rules

- `buf breaking` (`WIRE_JSON`) fails every rename, renumber, retype and oneof move, even a wire-correct fix with hard evidence that a published tag or type is wrong. Never make one without a maintainer decision. Once one is approved, the release that carries it adds a temporary `breaking.ignore_only` block to `buf.yaml` that names only the rules that fired and only the files they fired on (buf scopes an ignore by file, not by field), merged with any block already there. Delete that block in the first PR after the release is published. For a single field, the other option is to reserve the old number and name and add a differently-named field at the correct number.
- A symbol not yet seen on a live vehicle carries `UNCONFIRMED: not yet confirmed on a live vehicle`, plus `name not recovered` when its name is a placeholder (e.g. `field_3`); drop the marker once wire-confirmed. Published text (protos, changesets, PR bodies, docs) never narrates where a schema came from.
- Several `energy_device` fields and `MessageEnvelope` payload tags reference types from sibling proto packages this repo does not publish; they stay unmodelled behind a short inline comment rather than being guessed at or vendored in.
- `proto/charging/` has no BLE or Fleet API wire path but is published anyway because it describes the vehicle-charging product domain: a narrow, deliberate exception, not precedent for publishing other app-only namespaces.

## Release

- Versions follow pragmatic versioning (BIGRELEASE.ANNOUNCE.INCREMENT, https://raw.githubusercontent.com/seveibar/pragmaticversioning/refs/heads/main/README.md), not strict semver: INCREMENT is the default for any ordinary contribution - don't deliberate over whether an addition "counts" as a feature. ANNOUNCE is for a substantial incompatible change or a user-visible feature set; BIGRELEASE for a marketed milestone.
- The publish flow, its `ci.yml` gate and interrupted-publish recovery (always re-run the failed job, never fix the registry by hand) are in README "Releases".
- The `production` GitHub environment's required reviewer and main-only branch policy are configured on the environment, not in-repo; inspect via `gh api repos/Teslemetry/tesla-protocol/environments/production`.

## Maintaining this file

Keep this file for knowledge useful to almost every future agent session in this project.
Do not repeat what the codebase already shows; point to the authoritative file or command instead.
Prefer rewriting or pruning existing entries over appending new ones.
When updating this file, preserve this bar for all agents and keep entries concise.
