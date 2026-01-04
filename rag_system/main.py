from pathlib import Path

from .config import Config
from .loaders import DocumentLoader
from .vectorstore import ChromaStore
from .chains import QAChain
from .utils import split_documents


class RAGSystem:
    """Main RAG system class."""

    def __init__(self):
        Config.validate()
        self.loader = DocumentLoader()
        self.store = ChromaStore()
        self._qa_chain: QAChain | None = None

    @property
    def qa_chain(self) -> QAChain:
        """Get the QA chain (lazy initialization)."""
        if self._qa_chain is None:
            self._qa_chain = QAChain(self.store.as_retriever())
        return self._qa_chain

    def add_documents(self, path: str | Path) -> int:
        """Add documents from a file or directory."""
        path = Path(path)

        if path.is_file():
            docs = self.loader.load_file(path)
        elif path.is_dir():
            docs = self.loader.load_directory(path)
        else:
            raise ValueError(f"Path does not exist: {path}")

        chunks = split_documents(docs)
        self.store.add_documents(chunks)
        self._qa_chain = None  # Reset chain to use updated store
        return len(chunks)

    def add_url(self, url: str) -> int:
        """Add documents from a URL."""
        docs = self.loader.load_url(url)
        chunks = split_documents(docs)
        self.store.add_documents(chunks)
        self._qa_chain = None
        return len(chunks)

    def query(self, question: str) -> str:
        """Ask a question and get an answer."""
        return self.qa_chain.query(question)

    async def aquery(self, question: str) -> str:
        """Async version of query."""
        return await self.qa_chain.aquery(question)

    def search(self, query: str, k: int | None = None) -> list[str]:
        """Search for similar documents without generating an answer."""
        docs = self.store.similarity_search(query, k=k)
        return [doc.page_content for doc in docs]

    def reset(self) -> None:
        """Reset the vector store."""
        self.store.delete_collection()
        self._qa_chain = None


def main():
    """CLI entry point for testing."""
    import sys

    rag = RAGSystem()

    if len(sys.argv) > 1:
        path = sys.argv[1]
        print(f"Loading documents from: {path}")
        count = rag.add_documents(path)
        print(f"Added {count} chunks to the vector store.")

    print("\nRAG System ready. Enter your questions (Ctrl+C to exit):")
    try:
        while True:
            question = input("\n> ")
            if question.strip():
                answer = rag.query(question)
                print(f"\n{answer}")
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
