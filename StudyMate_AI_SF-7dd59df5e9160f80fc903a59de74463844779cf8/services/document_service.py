"""In-memory document validation and text extraction for StudyMate AI.

Supports PDF (via pypdf), DOCX (via python-docx), and UTF-8 TXT files.
Uploaded bytes are processed strictly in memory and never stored permanently
on disk.
"""

from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from pypdf import PdfReader
from pypdf.errors import FileNotDecryptedError, PdfReadError


SUPPORTED_EXTENSIONS: tuple[str, ...] = (".pdf", ".docx", ".txt")
MAX_FILE_SIZE_MB: int = 10
MAX_FILE_SIZE_BYTES: int = MAX_FILE_SIZE_MB * 1024 * 1024


@dataclass(frozen=True)
class DocumentExtractionResult:
    """Structured result returned after validating and extracting a document."""

    success: bool
    filename: str
    file_ext: str
    file_size_bytes: int
    extracted_text: str = ""
    detail_label: str = ""
    status_message: str = ""
    error_code: str | None = None


def format_file_size(num_bytes: int) -> str:
    """Return a human-readable file size string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _extract_pdf(file_bytes: bytes, safe_name: str, size_bytes: int) -> DocumentExtractionResult:
    """Extract text from PDF bytes, handling encryption, corruption, and scanned PDFs."""
    try:
        reader = PdfReader(BytesIO(file_bytes))
    except (PdfReadError, EOFError, ValueError, OSError, KeyError, TypeError) as exc:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".pdf",
            file_size_bytes=size_bytes,
            status_message=(
                "Could not read this PDF file. It appears to be corrupted or uses an unsupported PDF structure."
            ),
            error_code="corrupted_file",
        )

    if getattr(reader, "is_encrypted", False):
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".pdf",
            file_size_bytes=size_bytes,
            status_message=(
                "This PDF is password-protected. Please unlock it or upload an unencrypted copy."
            ),
            error_code="password_protected",
        )

    try:
        pages = list(reader.pages)
    except (PdfReadError, FileNotDecryptedError, ValueError, KeyError, TypeError) as exc:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".pdf",
            file_size_bytes=size_bytes,
            status_message="Unable to inspect PDF pages. The file may be corrupted or encrypted.",
            error_code="corrupted_file",
        )

    if not pages:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".pdf",
            file_size_bytes=size_bytes,
            status_message="This PDF contains zero pages.",
            error_code="empty_file",
        )

    extracted_pages: list[str] = []
    for page in pages:
        try:
            text = page.extract_text() or ""
        except (PdfReadError, FileNotDecryptedError, ValueError, KeyError, TypeError):
            return DocumentExtractionResult(
                success=False,
                filename=safe_name,
                file_ext=".pdf",
                file_size_bytes=size_bytes,
                status_message="Failed while extracting text from a PDF page. The file may be corrupted or encrypted.",
                error_code="corrupted_file",
            )
        if text.strip():
            extracted_pages.append(text.strip())

    combined = "\n\n".join(extracted_pages).strip()
    if not combined:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".pdf",
            file_size_bytes=size_bytes,
            detail_label=f"{len(pages)} page(s)",
            status_message=(
                "No extractable text was found in this PDF. It appears to be a scanned or image-only PDF. "
                "Please run OCR on the file or paste your notes manually."
            ),
            error_code="scanned_pdf",
        )

    return DocumentExtractionResult(
        success=True,
        filename=safe_name,
        file_ext=".pdf",
        file_size_bytes=size_bytes,
        extracted_text=combined,
        detail_label=f"{len(pages)} page(s)",
        status_message=f"Extracted text from {len(pages)} PDF page(s) successfully.",
    )


def _extract_docx(file_bytes: bytes, safe_name: str, size_bytes: int) -> DocumentExtractionResult:
    """Extract paragraph and table text from DOCX bytes."""
    try:
        document = Document(BytesIO(file_bytes))
    except (PackageNotFoundError, BadZipFile, ValueError, KeyError, OSError, TypeError):
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".docx",
            file_size_bytes=size_bytes,
            status_message="Could not open this DOCX file. The document appears corrupted or invalid.",
            error_code="corrupted_file",
        )

    blocks: list[str] = []
    for para in document.paragraphs:
        text = para.text.strip()
        if text:
            blocks.append(text)

    for table in document.tables:
        for row in table.rows:
            row_cells = [cell.text.strip() for cell in row.cells if cell.text and cell.text.strip()]
            if row_cells:
                blocks.append(" | ".join(row_cells))

    combined = "\n\n".join(blocks).strip()
    if not combined:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".docx",
            file_size_bytes=size_bytes,
            status_message="This DOCX document is empty and contains no readable text.",
            error_code="empty_file",
        )

    return DocumentExtractionResult(
        success=True,
        filename=safe_name,
        file_ext=".docx",
        file_size_bytes=size_bytes,
        extracted_text=combined,
        detail_label=f"{len(blocks)} text block(s)",
        status_message=f"Extracted {len(blocks)} text block(s) from DOCX successfully.",
    )


def _extract_txt(file_bytes: bytes, safe_name: str, size_bytes: int) -> DocumentExtractionResult:
    """Decode UTF-8 TXT bytes and validate non-empty text."""
    try:
        decoded = file_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".txt",
            file_size_bytes=size_bytes,
            status_message=(
                "Unable to decode this TXT file as UTF-8. Please convert the file to UTF-8 encoding and retry."
            ),
            error_code="encoding_error",
        )

    cleaned = decoded.strip()
    if not cleaned:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=".txt",
            file_size_bytes=size_bytes,
            status_message="This TXT file is empty.",
            error_code="empty_file",
        )

    line_count = len(cleaned.splitlines())
    return DocumentExtractionResult(
        success=True,
        filename=safe_name,
        file_ext=".txt",
        file_size_bytes=size_bytes,
        extracted_text=cleaned,
        detail_label=f"{line_count} line(s)",
        status_message=f"Loaded {line_count} line(s) from UTF-8 text file successfully.",
    )


def extract_document_text(filename: str, file_bytes: bytes) -> DocumentExtractionResult:
    """Validate uploaded file metadata/size and extract text strictly in memory."""
    safe_name = Path(filename or "uploaded_file").name
    file_ext = Path(safe_name).suffix.lower()
    size_bytes = len(file_bytes)

    if file_ext not in SUPPORTED_EXTENSIONS:
        allowed = ", ".join(ext.lstrip(".").upper() for ext in SUPPORTED_EXTENSIONS)
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=file_ext,
            file_size_bytes=size_bytes,
            status_message=f"Unsupported file type '{file_ext or 'unknown'}'. Please upload {allowed} files only.",
            error_code="unsupported_type",
        )

    if size_bytes == 0:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=file_ext,
            file_size_bytes=0,
            status_message="The uploaded file is empty (0 bytes).",
            error_code="empty_file",
        )

    if size_bytes > MAX_FILE_SIZE_BYTES:
        return DocumentExtractionResult(
            success=False,
            filename=safe_name,
            file_ext=file_ext,
            file_size_bytes=size_bytes,
            status_message=(
                f"File size ({format_file_size(size_bytes)}) exceeds the {MAX_FILE_SIZE_MB} MB upload limit."
            ),
            error_code="file_too_large",
        )

    if file_ext == ".pdf":
        return _extract_pdf(file_bytes, safe_name, size_bytes)
    if file_ext == ".docx":
        return _extract_docx(file_bytes, safe_name, size_bytes)
    return _extract_txt(file_bytes, safe_name, size_bytes)
