"""Export individual comparison PDFs after compiling both main documents."""
from pathlib import Path
import pymupdf as pdf
import yaml

root = Path(__file__).resolve().parent
pages = yaml.safe_load((root / "metadata.yaml").read_text(encoding="utf8"))["pages"]


def export(language, field):
    with pdf.open(root / f"main_{language}.pdf") as book:
        if len(book) != len(pages):
            raise ValueError("Page count differs from metadata. Check for overflow.")
        for i, page in enumerate(pages):
            target = root / page[field]
            side = {"left": ("sol", "links"), "right": ("sağ", "rechts"),
                    "full": ("", "")}[page["side"]][language == "de"]
            label = f"Scan {page['scan']} {side}".strip()
            if label not in book[i].get_text():
                raise ValueError(f"Missing {label} on PDF page {i+1}")
            with pdf.open() as single:
                single.insert_pdf(book, from_page=i, to_page=i)
                if target.exists():
                    with pdf.open(target) as old:
                        if len(old)==1 and old[0].get_pixmap().samples == single[0].get_pixmap().samples and old[0].get_text()==single[0].get_text():
                            continue
                single.save(target, garbage=4, deflate=True)


if __name__ == "__main__":
    export("tr", "transcription_pdf")
    export("de", "translation_pdf")
