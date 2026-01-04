from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document


def load_web(url: str) -> list[Document]:
    """Load a web page and return a list of documents."""
    loader = WebBaseLoader(url)
    return loader.load()
