from pathlib import Path

from llama_index.core import SimpleDirectoryReader, StorageContext, VectorStoreIndex

from app.services.rag.retriever import bootstrap_demo_documents, build_milvus_store


def build_index_from_directory(doc_dir: str) -> None:
    data_path = Path(doc_dir)
    if not data_path.exists():
        raise FileNotFoundError(f"Knowledge folder not found: {doc_dir}")

    valid_files = [p for p in data_path.rglob("*") if p.is_file() and not p.name.startswith(".")]
    if valid_files:
        documents = SimpleDirectoryReader(input_dir=str(data_path)).load_data()
    else:
        # First-run fallback so empty knowledge folders don't break startup.
        documents = bootstrap_demo_documents()

    vector_store = build_milvus_store()
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    VectorStoreIndex.from_documents(documents, storage_context=storage_context)
