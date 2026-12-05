"""Service layer package for StudyMate AI."""

from services.ai_service import AIRequest, AIResponse, StudyMateAIService, get_ai_service
from services.document_service import (
    MAX_FILE_SIZE_BYTES,
    MAX_FILE_SIZE_MB,
    SUPPORTED_EXTENSIONS,
    DocumentExtractionResult,
    extract_document_text,
    format_file_size,
)

__all__ = [
    "AIRequest",
    "AIResponse",
    "DocumentExtractionResult",
    "MAX_FILE_SIZE_BYTES",
    "MAX_FILE_SIZE_MB",
    "SUPPORTED_EXTENSIONS",
    "StudyMateAIService",
    "extract_document_text",
    "format_file_size",
    "get_ai_service",
]
