# Local API requests and interpretation

These PowerShell examples assume the desktop app is running. Replace the API
address with the value shown in the desktop settings and the IDs with values
from the target Brain.

## Connect and inspect the schema

```powershell
$brainApiUri = [uri]'PASTE_LOCAL_API_ADDRESS'
if (-not $brainApiUri.IsAbsoluteUri -or -not $brainApiUri.IsLoopback -or
    $brainApiUri.Scheme -notin @('http', 'https') -or $brainApiUri.UserInfo -or
    $brainApiUri.Query -or $brainApiUri.Fragment) {
    throw 'Use the loopback API address shown in the TheBrain desktop settings.'
}
if ([string]::IsNullOrWhiteSpace($env:THE_BRAIN_LOCAL_API_KEY)) {
    throw 'THE_BRAIN_LOCAL_API_KEY is unavailable in this environment.'
}

$brainApiBase = $brainApiUri.AbsoluteUri.TrimEnd('/')
$brainRequest = @{
    Headers = @{ Authorization = "Bearer $env:THE_BRAIN_LOCAL_API_KEY" }
    MaximumRedirection = 0
    ErrorAction = 'Stop'
}

$brainApiSpec = Invoke-RestMethod @brainRequest -Uri "$brainApiBase/v1/docs.json"
$brainApiSpec.paths.'/api/attachments/{brainId}/{attachmentId}/file-content'.get |
    ConvertTo-Json -Depth 20
$brainApiSpec.components.schemas.NotesDto | ConvertTo-Json -Depth 20
$brains = Invoke-RestMethod @brainRequest -Uri "$brainApiBase/brains"
```

If the schema URL differs, follow the OpenAPI JSON link in the desktop's local
API documentation. Keep the request options private. If retaining a schema
locally, record the retrieval date and desktop version.

## Read a note and list its attachments

```powershell
$brainId = 'BRAIN_UUID'
$thoughtId = 'THOUGHT_UUID'

$brainNote = Invoke-RestMethod @brainRequest -Uri "$brainApiBase/notes/$brainId/$thoughtId"
$brainNote.markdown

$attachmentListUri = "$brainApiBase/thoughts/$brainId/$thoughtId/attachments"
$brainAttachments = Invoke-RestMethod @brainRequest -Uri $attachmentListUri
$brainAttachments | Select-Object id, sourceId, type, isNotes, location, dataLength
```

`NotesDto` has nullable `markdown`, `html`, and `text` fields. A TXT
attachment can be a flattened document with pagination and repeated headings.
Keep its format when preserving source content. Attachment names may be null
in the API even when populated in an archive. Inspect `location` when needed.

## Save attachment bytes

```powershell
$attachmentId = 'ATTACHMENT_UUID'
$attachmentUri = "$brainApiBase/attachments/$brainId/$attachmentId"
$brainMetadata = Invoke-RestMethod @brainRequest -Uri "$attachmentUri/metadata"
$brainMetadata | Select-Object id, brainId, sourceId, type, location, dataLength

$brainPayloadPath = 'PATH_TO_NEW_OUTPUT_FILE'
if (Test-Path -LiteralPath $brainPayloadPath) {
    throw 'Choose a fresh filename for the attachment.'
}
Invoke-WebRequest @brainRequest -Uri "$attachmentUri/file-content" -OutFile $brainPayloadPath
Get-Item -LiteralPath $brainPayloadPath | Select-Object Length
Get-FileHash -LiteralPath $brainPayloadPath -Algorithm SHA256
```

On failure, record the status and treat any partial output as incomplete.
For 401, check the key and its user association. For 403, check the route and
available permissions. For 404, verify the IDs and metadata, then compare
with a known-available attachment if useful and in scope. Some type-15
attachments have been observed as TXT files. Treat the numeric type as opaque
unless the installed schema explains it.

## Resolve note images and app actions

Use image references returned by the note. Resolve relative references
against the desktop origin and consult the installed schema. The
`/api/notes-images/{brainId}/{token}/{filename}` route can use an expiring
token in the URL. Keep these URLs out of logs and shared artifacts.

Read desktop context with `GET /api/app/state`. Use documented app commands
to open a Brain or activate a thought when the user requests navigation.
For upload and update operations, inspect the installed request body and
content type, particularly for multipart uploads. Root resources such as
`/stock-icons/...` may sit outside the `/api` base. Use the complete path
from the resource reference or schema.
