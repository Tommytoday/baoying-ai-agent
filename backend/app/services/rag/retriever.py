from llama_index.core import VectorStoreIndex
from llama_index.core.schema import Document
from llama_index.vector_stores.milvus import MilvusVectorStore

from app.core.config import settings


def build_milvus_store() -> MilvusVectorStore:
    return MilvusVectorStore(
        uri=settings.milvus_uri,
        token=settings.milvus_token or None,
        collection_name=settings.milvus_collection,
        dim=1024,
        overwrite=False,
    )


def search_knowledge(query: str, top_k: int = 4) -> list[str]:
    # Placeholder retrieval flow; in production use shared index lifecycle.
    vector_store = build_milvus_store()
    index = VectorStoreIndex.from_vector_store(vector_store=vector_store)
    retriever = index.as_retriever(similarity_top_k=top_k)
    nodes = retriever.retrieve(query)
    return [node.text for node in nodes]


def bootstrap_demo_documents() -> list[Document]:
    return [
        Document(text="葆婴体重管理包含轻赢99、智能体脂秤与饮食运动指导。"),
        Document(text="精准营养方案围绕PQQ与InCelligence细胞科技。"),
        Document(text="支持定期自动订货、周结周发服务。"),
        Document(text="产品线覆盖保健食品、普通食品、CELAVIVE护肤、妈妈加油组合。"),
    ]
