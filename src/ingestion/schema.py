from dataclasses import dataclass, field
from typing import Any

from src.config import DEFAULT_WORKSPACE


@dataclass
class DocumentSection:
    """Standardized unit of extracted text from any document format.

    Examples of `location`:
      - PDF: "page 3"
      - PPTX: "slide 5"
      - XLSX: "sheet: Q1_Sales"
      - Plain text / code: "full_text"
    """

    content: str
    source_file: str
    file_path: str
    file_type: str
    workspace: str = DEFAULT_WORKSPACE
    location: str = "full_text"
    extra_metadata: dict[str, Any] = field(default_factory=dict)

    def to_metadata(self) -> dict[str, str | int | float | bool]:
        """Return flat metadata compatible with vector databases like ChromaDB."""
        metadata: dict[str, str | int | float | bool] = {
            "source_file": self.source_file,
            "file_path": self.file_path,
            "file_type": self.file_type,
            "workspace": self.workspace,
            "location": self.location,
        }
        for key, value in self.extra_metadata.items():
            if isinstance(value, (str, int, float, bool)):
                metadata[key] = value
            else:
                metadata[key] = str(value)
        return metadata