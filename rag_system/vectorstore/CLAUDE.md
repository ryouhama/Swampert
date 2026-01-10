# vectorstore

ChromaDBを使用したベクトルストアモジュール。

## 概要

ドキュメントをベクトル化してChromaDBに保存し、類似度検索を行う。

## ファイル構成

| ファイル | 役割 |
|---------|------|
| `chroma_store.py` | `ChromaStore`クラス - ベクトルストア管理 |

## ChromaStore クラス

ChromaDBのラッパークラス。HuggingFace埋め込みモデルを使用してドキュメントをベクトル化する。

### 初期化パラメータ

- `persist_directory`: データ永続化ディレクトリ（デフォルト: `Config.CHROMA_PERSIST_DIR`）
- `collection_name`: コレクション名（デフォルト: `Config.CHROMA_COLLECTION_NAME`）

### メソッド

| メソッド | 説明 |
|---------|------|
| `add_documents(documents)` | ドキュメントをベクトル化して追加 |
| `similarity_search(query, k)` | 類似ドキュメントを検索 |
| `as_retriever(k)` | LangChain Retrieverとして取得 |
| `delete_collection()` | コレクションを削除 |

### 埋め込みモデル

`HuggingFaceEmbeddings`を使用。デフォルトモデルは`sentence-transformers/all-MiniLM-L6-v2`。

## 設定

環境変数で設定可能:
- `CHROMA_PERSIST_DIR`: 永続化ディレクトリ（デフォルト: `./chroma_db`）
- `CHROMA_COLLECTION_NAME`: コレクション名（デフォルト: `documents`）
- `RETRIEVER_K`: 検索時の取得数（デフォルト: `4`）
- `EMBEDDING_MODEL`: 埋め込みモデル

## 使用例

```python
from rag_system.vectorstore import ChromaStore

store = ChromaStore()

# ドキュメント追加
store.add_documents(documents)

# 類似検索
results = store.similarity_search("検索クエリ", k=5)

# Retrieverとして使用
retriever = store.as_retriever()
```
