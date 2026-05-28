import csv
import io
import json
import os
from pathlib import Path

from config import SUPPORTED_EXTENSIONS


def extract_text(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type '{ext}'. Supported: {SUPPORTED_EXTENSIONS}")

    if ext == ".txt" or ext == ".md":
        return _extract_plain(path)
    elif ext == ".html":
        return _extract_html(path)
    elif ext == ".pdf":
        return _extract_pdf(path)
    elif ext == ".docx":
        return _extract_docx(path)
    elif ext == ".csv":
        return _extract_csv(path)
    elif ext == ".json":
        return _extract_json(path)

    raise ValueError(f"No extractor implemented for '{ext}'")


def _extract_plain(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").strip()


def _extract_html(path: Path) -> str:
    try:
        from html.parser import HTMLParser

        class _TextCollector(HTMLParser):
            def __init__(self):
                super().__init__()
                self.pieces = []
                self._skip = False

            def handle_starttag(self, tag, attrs):
                if tag in ("script", "style"):
                    self._skip = True

            def handle_endtag(self, tag):
                if tag in ("script", "style"):
                    self._skip = False

            def handle_data(self, data):
                if not self._skip:
                    stripped = data.strip()
                    if stripped:
                        self.pieces.append(stripped)

        collector = _TextCollector()
        collector.feed(path.read_text(encoding="utf-8", errors="replace"))
        return " ".join(collector.pieces)
    except Exception as exc:
        raise RuntimeError(f"HTML extraction failed: {exc}") from exc


def _extract_pdf(path: Path) -> str:
    try:
        import pypdf

        reader = pypdf.PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages).strip()
    except ImportError:
        raise ImportError("pypdf is required for PDF extraction: pip install pypdf")
    except Exception as exc:
        raise RuntimeError(f"PDF extraction failed: {exc}") from exc


def _extract_docx(path: Path) -> str:
    try:
        import docx

        doc = docx.Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    except ImportError:
        raise ImportError("python-docx is required for DOCX extraction: pip install python-docx")
    except Exception as exc:
        raise RuntimeError(f"DOCX extraction failed: {exc}") from exc


def _extract_csv(path: Path) -> str:
    rows = []
    with path.open(newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f)
        for row in reader:
            rows.append(", ".join(row))
    return "\n".join(rows)


def _extract_json(path: Path) -> str:
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return json.dumps(data, indent=2)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc
