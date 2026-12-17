# Privacy operations — 0.9.0

[English](privacy-operations.md) | [한국어](https://github.com/battle-doll/code-ontology-companion/blob/main/docs/ko/PRIVACY_OPERATIONS.md) | [日本語](https://github.com/battle-doll/code-ontology-companion/blob/main/docs/ja/PRIVACY_OPERATIONS.md) | [简体中文](https://github.com/battle-doll/code-ontology-companion/blob/main/docs/zh-CN/PRIVACY_OPERATIONS.md) | [Русский](https://github.com/battle-doll/code-ontology-companion/blob/main/docs/ru/PRIVACY_OPERATIONS.md)

## Keep private identifiers local

The supported generated ontology artifacts, local MCP results and offline HTML use local privacy checks. A configured private profile can reject specified personal names and emails; generic checks also reject email-like private values. Public code, fixtures, package metadata, reports and test output must not contain actual personal values. Keep the skill publisher distinct from the owners of analyzed code.

`CODE_ONTOLOGY_PRIVACY_FILE` selects a private profile outside the protected source/output roots. The profile stores a private key and HMAC-SHA256 fingerprints with bounded lengths, not the original identity text. It is private material: do not commit, upload, print or embed its key or fingerprints in HTML/JSON/MCP output. The loader reads the file afresh, rejects links/reparse points and malformed or oversized profiles, and requires mode `0600` on POSIX. Windows now checks the owner and DACL of the actual open profile handle before and after reading: only the current user, Local System and built-in Administrators may have effective grants; null DACLs, unsupported ACEs or unverifiable access fail closed. Native Windows execution still requires separate verification; POSIX or mocked tests do not establish that result. Use the actual runtime contract instead of inventing a setup command.

In 0.9.0 public export requires a protected, nonempty identity profile; ordinary local exploration retains optional-profile behavior. The public artifact manifest excludes the private source manifest, parse-cache key and run receipts. File-level incremental analysis uses a private authenticated cache when available and falls back to full parsing if safe cache access cannot be established. Windows cache persistence is currently disabled until private directory/key provisioning is verified; full parsing remains available. This is distinct from the implemented Windows profile DACL check.

Runtime failures expose a category, not a matched private value. A missing optional profile does not provide personal-name protection, and no profile can discover every unknown name. Supported JSON/HTML entity/percent/unicode-escape decoding is bounded to three rounds; a still-decodable value is rejected with `encoding_depth`. Normalization remains bounded; arbitrary binary metadata, visual text, third-party output and every possible encoding are outside this guarantee. Do not convert a local PASS into a promise of zero personal data everywhere.

## Output boundaries

Inspect exports locally before sharing. A local path, an email address or even a symbol may identify a person or private project. Keep sensitive results on the authorized device. Do not forward material to a hosted model, tool, issue tracker or public repository without explicit authorization. A failed check must stop the export.

The upstream [maintainer documentation](https://github.com/battle-doll/code-ontology-companion/blob/v1.0.3/docs/PRIVACY_OPERATIONS.md) describes the separate release process. This skill does not publish repositories or alter account settings.
