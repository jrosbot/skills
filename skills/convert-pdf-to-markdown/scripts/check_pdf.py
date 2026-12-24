# /// script
# requires-python = ">=3.10"
# dependencies = ["pdfminer-six"]
# ///

"""Check that a PDF has a readable document structure before conversion."""

import argparse
from pathlib import Path
import sys

from pdfminer.pdfdocument import PDFDocument
from pdfminer.pdfparser import PDFParser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    try:
        with args.pdf.open("rb") as stream:
            PDFDocument(PDFParser(stream))
    except Exception as error:
        print(f"Cannot read PDF structure: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
