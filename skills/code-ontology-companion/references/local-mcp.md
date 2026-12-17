# Optional read-only local MCP

> 0.9.0 adds the disk-partitioned pipeline, sealed policy knowledge and owner-default access controls. In 1.0.3, the complete package has **24 read-only MCP tools (12 legacy + 12 pipeline)**. The workflow below describes legacy compatibility unless a pipeline command is named; use the implementation guide for new multilingual/policy workspaces. [0.9.0](https://github.com/battle-doll/code-ontology-companion/blob/main/docs/PIPELINE_0_9_0.md)

[English](local-mcp.md) | [한국어](https://github.com/battle-doll/code-ontology-companion/blob/v1.0.3/docs/ko/references/local-mcp.md) | [日本語](https://github.com/battle-doll/code-ontology-companion/blob/v1.0.3/docs/ja/references/local-mcp.md) | [简体中文](https://github.com/battle-doll/code-ontology-companion/blob/v1.0.3/docs/zh-CN/references/local-mcp.md) | [Русский](https://github.com/battle-doll/code-ontology-companion/blob/v1.0.3/docs/ru/references/local-mcp.md)

The complete Code Ontology Companion package includes a local stdio MCP server for
querying workspaces that were explicitly initialized by the Companion CLI. It
opens no listening port, accepts registered workspace IDs rather than arbitrary
filesystem paths, and exposes read-only, idempotent tools. It never initializes
or refreshes a workspace, appends lineage, modifies target code, installs
software, uploads data, or invokes optional local-LLM enrichment.

## Use an existing connection

Only use tools already exposed in the current session. List workspaces, match the authorized target, then obtain its status. Keep the returned workspace ID and snapshot ID together. Never send arbitrary file paths as workspace IDs. If the tools are missing, use the bundled CLI against an authorized local workspace. If access is denied, preserve that denial. Do not modify host configuration.

## 0.9.0 pinned retrieval contracts

The seven existing normal-workspace tools retain their names and read boundaries. `ontology_list_workspaces` also identifies registered large parents with `mode: "large"`. Use actual exposed schemas for optional values; never substitute a filesystem path for `workspace_id`.

| Tool | Required inputs | Pin and scope |
| --- | --- | --- |
| `ontology_large_modules` | `workspace_id` | Optional `catalog_snapshot_id`; `term`, `offset`, `limit` page modules |
| `ontology_large_search` | `workspace_id`, exact `module_roots`, `term` | Optional `catalog_snapshot_id`, language/type/path filters and pagination |
| `ontology_large_neighbors` | `workspace_id`, one `module_root`, `symbol` | Optional `catalog_snapshot_id`, direction/depth/relationships/limit; paths stay within one module |
| `ontology_evidence_bundle` | normal `workspace_id`, 1–8 `requests` | Optional `snapshot_id`; each request has a unique `id`, `operation: "search"` or `"neighbors"` and that operation's selectors |

A bundle resolves one normal snapshot at the start. Each item reports `ok` or `error`, and the outer result reports `ok` or `partial`. It bounds total results to 200 and canonical structured JSON to 262144 UTF-8 bytes; duplicated protocol text/wire bytes are outside that payload budget. An oversized item becomes a safe item error rather than an unbounded response. A partial bundle is not a successful answer for a failed item. Catalog and normal snapshot IDs are distinct; do not mix them or fabricate cross-module call paths.

## 0.9.0

[0.9.0 workflow, compact pack and recovery](v090-workflow.md)
