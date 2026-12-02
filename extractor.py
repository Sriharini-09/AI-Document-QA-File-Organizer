from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_text(file_path: str):
    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(
            f"File does not exist: {file}"
        )

    if not file.is_file():
        raise ValueError(
            f"Path is not a file: {file}"
        )

    extension = file.suffix.lower()

    if extension == ".pdf":
        text = extract_pdf(file)

    elif extension == ".docx":
        text = extract_docx(file)

    elif extension == ".txt":
        text = extract_txt(file)

    else:
        raise ValueError(
            f"Text extraction not supported for: "
            f"{extension or 'no extension'}"
        )

    if not text.strip():
        raise ValueError(
            f"No readable text found in: {file.name}"
        )

    return text.strip()


def extract_pdf(file):
    try:
        reader = PdfReader(file)

        text_parts = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text_parts.append(page_text)

        return "\n".join(text_parts).strip()

    except Exception as error:
        raise RuntimeError(
            f"Failed to extract PDF text from "
            f"{file.name}: {error}"
        ) from error


def extract_docx(file):
    try:
        document = Document(file)

        text_parts = []

        # Read normal paragraphs
        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:
                text_parts.append(text)

        # Read tables
        for table in document.tables:

            for row in table.rows:

                row_text = []

                for cell in row.cells:

                    cell_text = cell.text.strip()

                    if cell_text:
                        row_text.append(cell_text)

                if row_text:
                    text_parts.append(
                        " | ".join(row_text)
                    )

        return "\n".join(text_parts).strip()

    except Exception as error:
        raise RuntimeError(
            f"Failed to extract DOCX text from "
            f"{file.name}: {error}"
        ) from error


def extract_txt(file):
    try:
        return file.read_text(
            encoding="utf-8",
            errors="replace"
        ).strip()

    except Exception as error:
        raise RuntimeError(
            f"Failed to read TXT file "
            f"{file.name}: {error}"
        ) from error