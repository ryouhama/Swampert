# rag_system

LangChainを使用したRAG（Retrieval-Augmented Generation）システムのPythonパッケージ。

## 概要

このパッケージは、ドキュメントを読み込み、ベクトル化して保存し、質問応答を行うRAGパイプラインを提供する。

## アーキテクチャ

```
RAGSystem (main.py)
    ├── DocumentLoader (loaders/)    # ドキュメント読み込み
    ├── ChromaStore (vectorstore/)   # ベクトル保存・検索
    ├── QAChain (chains/)            # 質問応答チェーン
    └── split_documents (utils/)     # テキスト分割
```

## 主要コンポーネント

| ファイル | 役割 |
|---------|------|
| `main.py` | `RAGSystem`クラス - 全体を統合するメインクラス |
| `config.py` | `Config`クラス - 環境変数からの設定読み込み |
| `loaders/` | 各種フォーマット（PDF, Text, Markdown, Web）のローダー |
| `vectorstore/` | ChromaDBを使用したベクトルストア |
| `chains/` | LangChain LCEL を使用した質問応答チェーン |
| `utils/` | テキスト分割などのユーティリティ |

## 処理フロー

1. **ドキュメント読み込み**: `DocumentLoader`がファイル/URLからドキュメントを読み込む
2. **テキスト分割**: `split_documents`でチャンクに分割
3. **ベクトル化・保存**: `ChromaStore`がHuggingFace埋め込みでベクトル化しChromaDBに保存
4. **質問応答**: `QAChain`がRetrieverで関連ドキュメントを取得し、Claude LLMで回答生成

## 設定（Config）

環境変数で設定可能な項目:
- `ANTHROPIC_API_KEY`: Anthropic APIキー（必須）
- `CHROMA_PERSIST_DIR`: ChromaDB永続化ディレクトリ（デフォルト: `./chroma_db`）
- `CHUNK_SIZE` / `CHUNK_OVERLAP`: テキスト分割設定
- `RETRIEVER_K`: 検索時の取得数
- `LLM_MODEL`: 使用するClaudeモデル
- `EMBEDDING_MODEL`: 埋め込みモデル

## 使用例

```python
from rag_system import RAGSystem

rag = RAGSystem()
rag.add_documents("./docs/")
answer = rag.query("質問内容")
```
