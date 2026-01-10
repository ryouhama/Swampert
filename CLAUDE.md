# Swampert - RAG System

LangChainを使用したRAG（Retrieval-Augmented Generation）システム。

## プロジェクト概要

ドキュメント（PDF、テキスト、Markdown、Webページ）を読み込み、ベクトル化して保存し、自然言語での質問応答を行うRAGパイプライン。

## 技術スタック

| コンポーネント | 技術 |
|---------------|------|
| LLM | Anthropic Claude |
| ベクトルDB | ChromaDB |
| フレームワーク | LangChain |
| 埋め込みモデル | HuggingFace (all-MiniLM-L6-v2) |
| パッケージ管理 | uv |
| 評価 | RAGAS |

## ディレクトリ構成

```
.
├── rag_system/          # メインのPythonパッケージ
│   ├── main.py          # RAGSystemクラス、エントリーポイント
│   ├── config.py        # 設定管理（環境変数）
│   ├── loaders/         # ドキュメントローダー（PDF, Text, Markdown, Web）
│   ├── vectorstore/     # ChromaDBベクトルストア
│   ├── chains/          # LangChain LCELによる質問応答チェーン
│   └── utils/           # テキスト分割ユーティリティ
├── evaluation/          # RAGAS評価スクリプト
│   ├── run_evaluation.py
│   └── eval_dataset.json
├── documents/           # 評価用ドキュメント格納場所
├── pyproject.toml       # プロジェクト設定・依存パッケージ
├── Makefile             # コマンド定義
└── .env.example         # 環境変数テンプレート
```

## セットアップ

```bash
make install  # uv sync で依存パッケージをインストール
make setup    # .env.example から .env を作成
```

`.env`ファイルに`ANTHROPIC_API_KEY`を設定する。

## 主要コマンド

| コマンド | 説明 |
|---------|------|
| `make install` | 依存パッケージのインストール |
| `make setup` | .envファイルの作成 |
| `make run DOCS=./docs/` | 対話モードで起動 |
| `make eval` | RAGASによる精度評価を実行 |
| `make clean` | キャッシュとDBをクリーン |

## 基本的な使い方

```python
from rag_system import RAGSystem

rag = RAGSystem()
rag.add_documents("./docs/")    # ドキュメント追加
answer = rag.query("質問内容")   # 質問応答
results = rag.search("検索語")   # 類似検索のみ
rag.reset()                      # ベクトルストアをリセット
```

## 設定（環境変数）

| 変数名 | デフォルト | 説明 |
|--------|-----------|------|
| `ANTHROPIC_API_KEY` | - | Anthropic APIキー（必須） |
| `CHROMA_PERSIST_DIR` | `./chroma_db` | ChromaDB永続化ディレクトリ |
| `CHROMA_COLLECTION_NAME` | `documents` | コレクション名 |
| `CHUNK_SIZE` | `1000` | テキスト分割のチャンクサイズ |
| `CHUNK_OVERLAP` | `200` | チャンク間のオーバーラップ |
| `RETRIEVER_K` | `4` | 検索時の取得ドキュメント数 |
| `LLM_MODEL` | `claude-sonnet-4-20250514` | 使用するClaudeモデル |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 埋め込みモデル |

## 処理フロー

```
ドキュメント → DocumentLoader → split_documents → ChromaStore（ベクトル化・保存）
                                                        ↓
質問 → Retriever（類似検索） → QAChain（プロンプト構築） → Claude LLM → 回答
```

## 評価（RAGAS）

`make eval`で以下のメトリクスを評価:
- **Faithfulness**: 回答がコンテキストに忠実か（幻覚がないか）
- **ResponseRelevancy**: 回答が質問に関連しているか
- **ContextPrecision**: 取得したコンテキストの精度
- **ContextRecall**: 必要な情報が取得できているか

評価データは`evaluation/eval_dataset.json`に定義。

## 対応フォーマット

- PDF (`.pdf`)
- テキスト (`.txt`)
- Markdown (`.md`, `.markdown`)
- Webページ (URL)

## 開発時の注意

- Python 3.10〜3.13 対応
- `uv`を使用したパッケージ管理
- ChromaDBのデータは`./chroma_db/`に永続化される
- `rag.reset()`でベクトルストアを初期化可能
