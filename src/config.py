from pathlib import Path
import os
from dotenv import load_dotenv

# Load optional local overrides from a .env file (never committed to GitHub)
load_dotenv()

# --- Project Paths ---
# pathlib handles Windows (\) and Mac/Linux (/) paths automatically
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CHROMA_DIR = BASE_DIR / "chroma_db"
LOGS_DIR = BASE_DIR / "logs"

# --- Logging Settings ---
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# --- Document Ingestion Settings ---
# Formats handled by dedicated parsers (preserving pages, slides, tables, etc.)
RICH_DOCUMENT_EXTENSIONS = (
    ".pdf",
    ".docx",
    ".pptx",
    ".xlsx",
    ".csv",
    ".html",
    ".htm",
    ".epub",
)

# If True, any other text-based file (.txt, .md, .json, .xml, .log, code, etc.)
# is automatically detected and ingested as UTF-8 text
ENABLE_TEXT_FALLBACK = True

# Guardrail so huge binary files don't freeze an 8 GB RAM machine
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "50"))

# Default workspace/tag when none is provided (users can create any custom label)
DEFAULT_WORKSPACE = os.getenv("DEFAULT_WORKSPACE", "default")

# --- Chunking Settings (we will experiment & tune these later) ---
# Chunk size = max characters per piece of text stored in the database
# Chunk overlap = shared characters between adjacent chunks so context isn't cut off
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))

# --- Local AI Models (tuned for 8 GB RAM / CPU laptops) ---
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "BAAI/bge-small-en-v1.5")
OLLAMA_MODEL_NAME = os.getenv("OLLAMA_MODEL_NAME", "qwen2.5:1.5b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# --- Retrieval Settings ---
TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "5"))


def ensure_directories() -> None:
    """Create required local storage folders if they do not exist yet."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    ensure_directories()
    print(f"Base directory     : {BASE_DIR}")
    print(f"Data directory     : {DATA_DIR}")
    print(f"Vector DB dir      : {CHROMA_DIR}")
    print(f"Rich formats       : {RICH_DOCUMENT_EXTENSIONS}")
    print(f"Text fallback      : {ENABLE_TEXT_FALLBACK}")
    print(f"Default workspace  : {DEFAULT_WORKSPACE}")
    print(f"Max file size (MB) : {MAX_FILE_SIZE_MB}")
    print(f"Embedding model    : {EMBEDDING_MODEL_NAME}")
    print(f"Local LLM          : {OLLAMA_MODEL_NAME}")