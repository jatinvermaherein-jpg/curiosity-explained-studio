---
name: spec-contract-authoring
description: Use when adding or changing any spec/JSON contract (motion-spec, layer.json, Score) or the code that reads it.
---
A spec key must be read by code and covered by a test. Procedure: (1) write the schema first (types, enums, ranges, required, unknown = error); (2) implement the reader to use exactly those keys; (3) run `spec_coverage.py spec src… --fail`; (4) add negative cases; (5) version the spec (`spec_version`) and stamp generator + input hashes in generated specs; (6) never let a generator overwrite a shipped spec (`--out` required).
