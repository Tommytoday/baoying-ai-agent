from app.services.rag.index_builder import build_index_from_directory


if __name__ == "__main__":
    build_index_from_directory("knowledge_base/raw")
    print("Knowledge base index build finished. If raw folder is empty, demo docs are indexed.")
