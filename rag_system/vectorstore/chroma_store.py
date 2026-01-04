from pathlib import Path
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStoreRetriever

from ..config import Config


class ChromaStore:
    """ChromaDB vector store wrapper."""

    def __init__(
        self,
        persist_directory: str | None = None,
        collection_name: str | None = None,
    ):
        self.persist_directory = persist_directory or Config.CHROMA_PERSIST_DIR
        self.collection_name = collection_name or Config.CHROMA_COLLECTION_NAME
        self.embeddings = HuggingFaceEmbeddings(
            model_name=Config.EMBEDDING_MODEL,
        )
        self._vectorstore: Chroma | None = None

    @property
    def vectorstore(self) -> Chroma:
        """Get or create the vector store."""
        if self._vectorstore is None:
            Path(self.persist_directory).mkdir(parents=True, exist_ok=True)
            self._vectorstore = Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embeddings,
                persist_directory=self.persist_directory,
            )
        return self._vectorstore

    def add_documents(self, documents: list[Document]) -> list[str]:
        """Add documents to the vector store."""
        return self.vectorstore.add_documents(documents)

    def similarity_search(self, query: str, k: int | None = None) -> list[Document]:
        """Search for similar documents."""
        return self.vectorstore.similarity_search(query, k=k or Config.RETRIEVER_K)

    def as_retriever(self, k: int | None = None) -> VectorStoreRetriever:
        """Get a retriever for the vector store."""
        return self.vectorstore.as_retriever(
            search_kwargs={"k": k or Config.RETRIEVER_K}
        )

    def delete_collection(self) -> None:
        """Delete the collection."""
        self.vectorstore.delete_collection()
        self._vectorstore = None
