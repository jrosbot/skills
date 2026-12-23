---
name: convert-pdf-to-markdown
description: Convert PDF files to Markdown with the markitdown command-line tool. Use when a user asks to convert an accessible PDF file to .md, extract a PDF into Markdown, or save the Markdown output to a chosen path.
---

# Convert PDF to Markdown

Convert the user's PDF with `markitdown` and return the generated Markdown file.

## Workflow

1. Find the actual PDF path in the workspace or use the path the user provided. Do not pass placeholder text such as `path-to-file.pdf` to the command. If the PDF is only mentioned but is not accessible, ask the user to attach it or provide an accessible path.
2. Use the requested output path when provided. Otherwise, write a `.md` file next to the PDF using the same basename. Do not overwrite an existing file: choose the first unused numbered name (for example, `document-1.md`) and report that path.
3. Check that the input is readable, the output directory is writable, and `uv --version` succeeds. If the default output directory is not writable, choose the task output directory and report it. Run MarkItDown in a one-off environment with its PDF extra and quoted paths:

   ```bash
   uv run --no-project --with "markitdown[pdf]" markitdown "/path/to/input.pdf" -o "/path/to/output.md"
   ```

   Before conversion, validate the PDF structure in the same environment. Resolve the validator path relative to this skill directory:

   ```bash
   uv run --no-project --with "markitdown[pdf]" python "/path/to/this-skill/scripts/check_pdf.py" "/path/to/input.pdf"
   ```

   Run this validation before the MarkItDown command above. Stop if validation fails; request a repaired or readable PDF and report the error. MarkItDown may otherwise accept a malformed PDF through a non-PDF fallback and return exit code zero. With an existing converter or isolated virtual environment, run the validator with that environment's Python before converting. Do not treat a zero converter exit code alone as proof of a valid PDF.

   The PDF extra is required for a clean environment. Do not first try plain `uv run markitdown`. `--no-project` avoids changing project dependencies but does not prevent package downloads. Respect the environment's network and installation permissions.

   If `uv` is unavailable, try an existing `markitdown` executable with the same arguments. If none works, and installing Python packages is supported and permitted, use an isolated virtual environment with `python -m pip install "markitdown[pdf]"` (using that environment's Python), then invoke its MarkItDown executable. Do not change global packages or bypass network restrictions. If no conversion route works, explain the missing prerequisite rather than claiming success. Do not send the PDF to an external service without authorization.

4. Verify that the converter succeeded and the output contains actual extracted text, not just whitespace. For scanned/image-only or otherwise unextractable PDFs, explain that OCR may be needed. If conversion fails, report the relevant error and do not claim success.
5. Return the output path or a clickable file link when available. Keep the final response brief.
