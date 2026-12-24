# Convert PDF to Markdown

Convert a text-based PDF into a Markdown file you can save and edit. The upcoming 1.1.0 connects the existing PDF2MD MCP service; the published 1.0.1 supports local conversion.

## Download the plugin

[pdf-to-markdown-1.0.1.zip](https://github.com/jrosbot/skills/releases/download/v1.0.1/pdf-to-markdown-1.0.1.zip)

Download this asset to upload the plugin to OpenAI Platform. The [release page](https://github.com/jrosbot/skills/releases/tag/v1.0.1) includes its checksum. Platform submission and publication are separate steps.

## MCP connection in 1.1.0

The package includes `mcp.json` for the existing service at:

`https://pdf2md.the-ducks-in-0685.chatgpt.site/mcp`

Connect PDF2MD through the host's supported OAuth flow. PDFs converted with the MCP tool are sent to PDF2MD for processing. The host must support transferring the actual file; a local file path alone is not a remote upload.

This version is a development draft. The MCP tool was tested on a synthetic text PDF. Public-directory preparation still needs verified OAuth authorization/token/client-registration metadata, review cases, a recorded demo, and confirmation that the published privacy policy covers this service. The existing Site, its audience and installed plugin have not been changed.

## Install the standalone skill

You can also install the skill into your own agent environment:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main
```

For Codex across projects:

```bash
gh skill install jrosbot/skills convert-pdf-to-markdown@main --agent codex --scope user
```

The commands above use the current skill source from `main`.

## Use

Give your agent access to the PDF and ask:

> Convert this PDF to Markdown.

Or choose the output filename:

> Convert this PDF to Markdown and save it as notes.md.

The skill checks the input, preserves existing output files and verifies that text was extracted before reporting success.

## Requirements and limitations

- For MCP conversion: a connected PDF2MD tool, authorized service access and a host that can transfer the PDF.
- For local conversion: a compatible code execution environment with uv, plus permission to install conversion dependencies when needed.
- Text-based PDFs. Scanned or image-only documents may require OCR.
- Extracted Markdown may not reproduce the PDF's exact visual layout.
- No payment is required. The MCP connection uses ChatGPT sign-in; local conversion does not need the PDF2MD service.

## Support

[Contact The ducks in a row](https://www.thediar.com/es/contact/) · [Privacy and terms](https://www.thediar.com/es/legal/)

For repository development and packaging, see [CONTRIBUTING.md](../../CONTRIBUTING.md).
