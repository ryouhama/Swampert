from pathlib import Path
from langchain_core.documents import Document

from .pdf_loader import load_pdf
from .text_loader import load_text, load_markdown
from .web_loader import load_web


class DocumentLoader:
    """Unified document loader for multiple file formats."""

    SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md", ".markdown"}

    def load_file(self, file_path: str | Path) -> list[Document]:
        """Load a single file based on its extension."""
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == ".pdf":
            return load_pdf(path)
        elif extension == ".txt":
            return load_text(path)
        elif extension in {".md", ".markdown"}:
            return load_markdown(path)
        else:
            raise ValueError(f"Unsupported file extension: {extension}")

    def load_url(self, url: str) -> list[Document]:
        """Load a web page from URL."""
        return load_web(url)

    def load_directory(self, directory_path: str | Path) -> list[Document]:
        """Load all supported files from a directory."""
        path = Path(directory_path)
        documents: list[Document] = []

        for ext in self.SUPPORTED_EXTENSIONS:
            for file_path in path.glob(f"**/*{ext}"):
                try:
                    docs = self.load_file(file_path)
                    documents.extend(docs)
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")

        return documents
