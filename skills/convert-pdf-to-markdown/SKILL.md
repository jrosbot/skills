---
name: convert-pdf-to-markdown
description: Convert PDF files to Markdown with the markitdown command-line tool. Use when a user asks to convert an accessible PDF file to .md, extract a PDF into Markdown, or save the Markdown output to a chosen path.
---

# Convert PDF to Markdown

Convert the user's PDF with MarkItDown and return the generated Markdown file.

## Workflow

1. Find the actual readable PDF in the workspace or use the supplied path. If it is inaccessible, ask for the file or an accessible path. Never use placeholder paths.
2. Use the requested output path, or a `.md` file next to the PDF with the same basename. Preserve existing files by choosing the first unused numbered name. If that directory is not writable, use the task output directory and report it.
3. With uv available, validate the PDF first. Resolve the validator relative to this skill directory and substitute the actual input path:

   ```bash
   uv run --no-project --script "/path/to/this-skill/scripts/check_pdf.py" "/path/to/input.pdf"
   ```

   The validator declares `pdfminer-six` in its inline script metadata. uv installs that dependency in an isolated script environment; no global installation is needed. Stop if validation fails and report the error. MarkItDown can otherwise treat malformed PDFs as plain text and return exit code zero.
4. Only after validation succeeds, convert with the PDF extra explicitly requested:

   ```bash
   uvx --from "markitdown[pdf]" markitdown "/path/to/input.pdf" -o "/path/to/output.md"
   ```

   uvx installs MarkItDown and its PDF dependencies in an isolated tool environment. Do not rely on an earlier command's installed packages or use plain `uvx markitdown` without the PDF extra. uvx is also available as `uv tool run`. Package downloads may require network access; respect installation permissions and offline restrictions.

   If uv is unavailable, use an existing environment only after checking that its Python can import both `markitdown` and `pdfminer`. Otherwise, where permitted, create an isolated virtual environment and install `"markitdown[pdf]" pdfminer-six` with that environment's pip. Run the validator with that same Python, then its MarkItDown executable. Inline script metadata is not installed automatically by plain Python. Do not modify global packages, bypass network restrictions or send the PDF to an external service without authorization. If no route works, explain the missing prerequisite.
5. Check the converter's exit status and verify that the output contains actual extracted text, not just whitespace. For scanned, image-only or unextractable PDFs, explain that OCR may be needed. Never claim success after a failed validation/conversion or empty extraction.
6. Return the actual output path or clickable file link. Keep the final response brief.
