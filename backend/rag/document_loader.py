from pathlib import Path
import re

from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".txt"}


def load_document_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {suffix}")
    if suffix == ".pdf":
        return _load_pdf(path)
    return _load_txt(path)


def clean_text(text: str) -> str:
    normalized = text.encode("ascii", errors="ignore").decode("ascii")
    normalized = re.sub(r"\s+", " ", normalized)
    return normalized.strip()


def _load_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        if page_text.strip():
            pages.append(page_text)
    return clean_text(" ".join(pages))


def _load_txt(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    return clean_text(text)
