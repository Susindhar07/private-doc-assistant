from pathlib import Path

from src.config import DEFAULT_WORKSPACE, MAX_FILE_SIZE_MB
from src.ingestion.schema import DocumentSection
from src.logger import get_logger

logger = get_logger(__name__)

# Printable whitespace control bytes allowed in text files (\t, \n, \f, \r)
ALLOWED_CONTROL_BYTES = {9, 10, 12, 13}


def validate_file(file_path: Path) -> Path:
    """Ensure the file exists, is a regular file, and stays within the RAM-safe size limit."""
    resolved = Path(file_path).resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"File not found: {resolved}")
    if not resolved.is_file():
        raise ValueError(f"Path is not a file: {resolved}")

    size_mb = resolved.stat().st_size / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise ValueError(
            f"File '{resolved.name}' is {size_mb:.1f} MB, exceeding limit of {MAX_FILE_SIZE_MB} MB."
        )
    return resolved


def is_binary_file(file_path: Path, sample_size: int = 8192) -> bool:
    """Heuristically detect binary files by checking for null bytes or heavy control characters."""
    with file_path.open("rb") as f:
        sample = f.read(sample_size)

    if not sample:
        return False
    if b"\x00" in sample:
        return True

    control_bytes = sum(1 for byte in sample if byte < 32 and byte not in ALLOWED_CONTROL_BYTES)
    return (control_bytes / len(sample)) > 0.30


def load_text_file(
    file_path: str | Path,
    workspace: str = DEFAULT_WORKSPACE,
) -> list[DocumentSection]:
    """Load any plain-text or code file into a standardized DocumentSection."""
    path = validate_file(Path(file_path))

    if is_binary_file(path):
        logger.warning("Skipping '%s': appears to be a binary file, not plain text.", path.name)
        return []

    # Try UTF-8 first (covers modern text & international scripts), fall back cleanly if needed
    text = ""
    for encoding in ("utf-8", "utf-8-sig", "cp1252", "latin-1"):
        try:
            text = path.read_text(encoding=encoding)
            break
        except UnicodeDecodeError:
            continue

    cleaned_text = text.strip()
    if not cleaned_text:
        logger.warning("Skipping '%s': file is empty.", path.name)
        return []

    section = DocumentSection(
        content=cleaned_text,
        source_file=path.name,
        file_path=str(path),
        file_type=path.suffix.lower() or ".txt",
        workspace=workspace,
        location="full_text",
    )
    logger.info("Loaded text file '%s' (%d chars) into workspace '%s'.", path.name, len(cleaned_text), workspace)
    return [section]


if __name__ == "__main__":
    # Smoke test using our own README.md
    sections = load_text_file("README.md", workspace="project-docs")
    for idx, doc in enumerate(sections, start=1):
        print(f"\n--- Section {idx} ---")
        print("Metadata:", doc.to_metadata())
        print("Preview :", doc.content[:200].replace("\n", " "), "...")