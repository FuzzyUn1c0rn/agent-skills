---
name: thebrain-local-api
description: Use TheBrain desktop's local HTTP API to inspect Brains, thoughts, notes and attachments, investigate BRZ recovery, or perform requested API actions.
---

# TheBrain Local API

Read the API address from **Settings > User > Local API** in the running
desktop app. Some versions label the settings page **Local API Key**. Use the
displayed loopback address, including its `/api` path. The desktop address
can change between releases. [TheBrain setup guide](https://thebrain.com/blog/thebrain-api-local)

Authenticate with a local API key from `THE_BRAIN_LOCAL_API_KEY` using the
`Authorization: Bearer` header. If the key is unavailable, ask the user to
make it available in the environment. Keep credentials out of tool output,
logs, and artifacts. Disable redirects for authenticated requests and send
the key only to the verified desktop origin.

Inspect the relevant method and response schema in the installed app's API
documentation. The documented installation used `GET /api/v1/docs.json`
for OpenAPI JSON. For offline lookup, use a saved schema for the relevant
desktop version and identify it as a snapshot. Read
[PowerShell requests and interpretation](references/requests.md) for schema
lookup, note extraction, downloads, and app control.

## Read and identify content

The following GET paths are relative to the `/api` base. The path keys in
the OpenAPI schema include `/api` already.

| Path | Purpose |
| --- | --- |
| `/brains` | Resolve Brain names, IDs, and Home thought IDs |
| `/app/state` | Read current desktop state without navigating |
| `/thoughts/{brainId}/{thoughtId}` | Read thought identity and metadata |
| `/notes/{brainId}/{thoughtId}` | Read the thought note, including its `markdown` field |
| `/notes/{brainId}/{thoughtId}/html` | Read a note's `html` field |
| `/notes/{brainId}/{thoughtId}/text` | Read a note's `text` field |
| `/thoughts/{brainId}/{thoughtId}/attachments` | List thought attachment records |
| `/attachments/{brainId}/{attachmentId}/metadata` | Read attachment metadata |
| `/attachments/{brainId}/{attachmentId}/file-content` | Download attachment file bytes |

Match Brain and object IDs before interpreting or retrieving content. Extract
the requested note field from its JSON wrapper. Save file downloads as raw
bytes in the requested destination. For writes and desktop state changes, use
the installed schema and stay within the user's requested actions.

## Compare with a BRZ archive

Match the archive's `meta.json` `BrainId` to the live Brain ID. Match notes by
thought ID and attachments by archive `Id` and `SourceId` against API `id`
and `sourceId`. Use the first result to check identity and content before
batching requests.

Record the HTTP outcome, actual byte length, and SHA-256 for each retrieved
attachment. Compare with archived bytes when available. Metadata and declared
length are clues. A successful content response establishes what the local
desktop could retrieve at the time. A local 404 establishes the outcome of
that request. Claims about historical equivalence or cloud availability need
separate evidence. Preserve the source archives and original content.
