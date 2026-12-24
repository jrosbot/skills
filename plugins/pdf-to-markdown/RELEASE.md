# Convert PDF to Markdown 1.1.0 — development draft

## Changes

- Connect the existing PDF2MD MCP service at `https://pdf2md.the-ducks-in-0685.chatgpt.site/mcp`.
- Guide agents through the connected `convert_pdf_to_markdown` tool and host-supported file transfer.
- Preserve the local MarkItDown workflow and its explicit uv/uvx dependencies.
- Include MCP configuration in ZIPs and reject embedded credentials and fixed authorization headers.
- Preserve the 1024 × 1024 icon, publisher identity, countries and commerce settings.

## Verification

A synthetic PDF containing `PDF2MD MCP integration check` was converted through the already-connected PDF2MD tool, which returned that text as Markdown. This verifies the existing connected tool, not a fresh installation from this ZIP or access by external/Free users. Automated package checks verify the archive and endpoint credential handling.

## Public submission gaps

The Site reports the MCP endpoint and OAuth resource, but the OAuth authorization, token and client-registration metadata have not been retrieved and verified. Do not invent these URLs or declare the server unauthenticated. The portable configuration records OAuth as the authentication type and relies on host discovery for runtime connection; it is not complete public-submission authentication metadata.

MCP review cases, a recorded demo and service-specific policy coverage must also be completed before submission. No new OpenAI Platform submission has been created. The Site's source, canonical App/plugin, deployment and audience are unchanged.

The public 1.0.1 release remains available and unchanged. This 1.1.0 release is prepared as a draft.
