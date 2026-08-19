from pathlib import Path
from backend.config import MAX_FILE_SIZE_MB, SUPPORTED_EXTENSIONS

def validate_upload(filename: str, size_bytes: int):
    ext = Path(filename).suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        return False, f"Unsupported file type: {ext}. Use TXT, PDF, or DOCX."
    if size_bytes > MAX_FILE_SIZE_MB * 1024 * 1024:
        return False, f"File exceeds the {MAX_FILE_SIZE_MB} MB limit."
    return True, ""
