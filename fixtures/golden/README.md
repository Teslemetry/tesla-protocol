# Golden wire-format fixtures

Hex-encoded, language-neutral cases that confirm the wire format across
packages. `packages/typescript/test/`, `packages/python/tests/` and
`go/golden_test.go` consume them, asserting that every encoder produces
identical bytes and every decoder round-trips.

Add a new fixture file per confirmed command instead of growing one file without
bound.
