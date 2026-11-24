"""Render one-page vector figure PDFs as README-friendly PNG previews.

The source PDF is preserved next to the preview. By default, every PDF under
``assets/figures/paper`` is rendered at 220 DPI. Existing PNGs are overwritten
only when ``--force`` is supplied.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pymupdf


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "directory",
        nargs="?",
        type=Path,
        default=Path("assets/figures/paper"),
        help="Directory containing one-page figure PDFs.",
    )
    parser.add_argument("--dpi", type=int, default=220)
    parser.add_argument("--force", action="store_true")
    return parser.parse_args()


def render(pdf_path: Path, dpi: int, force: bool) -> Path:
    output_path = pdf_path.with_suffix(".png")
    if output_path.exists() and not force:
        raise FileExistsError(f"Refusing to overwrite {output_path}; use --force")

    with pymupdf.open(pdf_path) as document:
        if document.page_count != 1:
            raise ValueError(
                f"Expected a one-page figure PDF, got {document.page_count}: {pdf_path}"
            )
        pixmap = document[0].get_pixmap(dpi=dpi, alpha=False)
        pixmap.save(output_path)
    return output_path


def main() -> None:
    args = parse_args()
    directory = args.directory.resolve()
    pdf_paths = sorted(directory.glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError(f"No PDFs found in {directory}")

    for pdf_path in pdf_paths:
        output_path = render(pdf_path, args.dpi, args.force)
        print(f"rendered {pdf_path.name} -> {output_path.name}")


if __name__ == "__main__":
    main()

