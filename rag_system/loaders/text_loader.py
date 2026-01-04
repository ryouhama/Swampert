from pathlib import Path
from langchain_community.document_loaders import TextLoader, UnstructuredMarkdownLoader
from langchain_core.documents import Document


def load_text(file_path: str | Path) -> list[Document]:
    """Load a text file and return a list of documents."""
    loader = TextLoader(str(file_path), encoding="utf-8")
    return loader.load()


def load_markdown(file_path: str | Path) -> list[Document]:
    """Load a markdown file and return a list of documents."""
    loader = UnstructuredMarkdownLoader(str(file_path))
    return loader.load()
