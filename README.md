# Private Document Assistant

A 100% local, privacy-first Retrieval-Augmented Generation (RAG) assistant for querying any personal, academic, or enterprise document without sending sensitive data to external APIs.

## Key Capabilities (Planned)
- **Universal Document Ingestion:** Dedicated parsers for rich formats (PDF, DOCX, PPTX, XLSX, CSV, HTML, EPUB) plus automatic UTF-8 fallback for any text-based format (TXT, MD, JSON, logs, code)
- **Dynamic Workspaces:** Organize and filter documents by any user-defined tag or domain
- **Local Embeddings & Vector Store:** CPU-friendly embeddings (`BAAI/bge-small-en-v1.5`) + ChromaDB
- **High-Accuracy Retrieval & Generation:** Hybrid search + reranking + local LLM via Ollama with exact source citations
- **RAG Evaluation:** Quantitative retrieval and faithfulness benchmarking
- **UI:** Local Streamlit web interface
