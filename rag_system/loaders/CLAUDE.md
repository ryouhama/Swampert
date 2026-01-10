# loaders

各種フォーマットのドキュメントを読み込むローダーモジュール。

## 概要

PDF、テキスト、Markdown、Webページからドキュメントを読み込み、LangChainの`Document`オブジェクトとして返す。

## ファイル構成

| ファイル | 役割 |
|---------|------|
| `document_loader.py` | `DocumentLoader`クラス - 統合ローダー |
| `pdf_loader.py` | `load_pdf()` - PDFファイル読み込み |
| `text_loader.py` | `load_text()`, `load_markdown()` - テキスト/Markdown読み込み |
| `web_loader.py` | `load_web()` - Webページ読み込み |

## DocumentLoader クラス

統合ローダークラス。ファイル拡張子に応じて適切なローダーを選択する。

### 対応フォーマット

```python
SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md", ".markdown"}
```

### メソッド

- `load_file(file_path)`: 単一ファイルを読み込み
- `load_url(url)`: URLからWebページを読み込み
- `load_directory(directory_path)`: ディレクトリ内の対応ファイルを再帰的に読み込み

## 使用ライブラリ

- `PyPDFLoader`: PDF読み込み（langchain_community）
- `TextLoader`: テキストファイル読み込み
- `UnstructuredMarkdownLoader`: Markdown読み込み
- `WebBaseLoader`: Webページ読み込み

## 使用例

```python
from rag_system.loaders import DocumentLoader

loader = DocumentLoader()

# 単一ファイル
docs = loader.load_file("document.pdf")

# ディレクトリ
docs = loader.load_directory("./docs/")

# URL
docs = loader.load_url("https://example.com")
```
