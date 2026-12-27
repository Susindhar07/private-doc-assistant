# Private Document Assistant

A 100% local, privacy-first Retrieval-Augmented Generation (RAG) assistant for querying multi-format corporate and academic documents (PDF, DOCX, PPTX, TXT) without sending sensitive data to external APIs.

## Planned Architecture
- **Document Ingestion:** Multi-format parsing with metadata (filename, page/slide number)
- **Embeddings & Vector Store:** Local CPU embeddings (`BAAI/bge-small-en-v1.5`) + ChromaDB
- **Retrieval & Generation:** Hybrid search + reranking + local LLM via Ollama
- **Evaluation:** Quantitative retrieval & faithfulness metrics
- **UI:** Local Streamlit web interface