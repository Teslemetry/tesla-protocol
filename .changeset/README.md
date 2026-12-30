# Changesets

Every PR that changes `proto/` (or the published packages) adds a changeset:

```sh
pnpm changeset
```

CI fails a PR that changes `packages/typescript` with no changeset. Regenerating after
a `proto/` change normally does; a Python-only or Go-only change is not checked. If
nothing needs releasing, run `pnpm changeset --empty`.

Changesets tracks the npm package `@teslemetry/tesla-protocol` only; the
PyPI package `tesla-protocol` gets the identical version copied into its
`pyproject.toml` (and the Go module its `/vN` path suffix) by
`scripts/sync-versions.mjs` during `pnpm run version`, so one Version PR always
bumps and releases all three packages in lockstep; the Go module is published
by the `go/vX.Y.Z` tag the release workflow pushes.

Bump rules: a change that breaks generated code in any published language (a
rename, retype, removal or move into a oneof) = major; anything else = patch
by default, or minor when it is worth announcing. Do not deliberate between
patch and minor. Tag renumbering is forbidden (CI `buf breaking` gate). Do
not use changesets prerelease mode - `-next.N` versions are not valid PEP
440.
