# RAG System

PythonでLangChainを使用したRAG（Retrieval-Augmented Generation）システム。

## 技術スタック

| コンポーネント | 技術 |
|---------------|------|
| LLM | Anthropic Claude |
| ベクトルDB | ChromaDB |
| フレームワーク | LangChain |
| 埋め込みモデル | HuggingFace (all-MiniLM-L6-v2) |

## セットアップ

```bash
make install  # 依存パッケージのインストール
make setup    # .envファイルの作成
```

`.env`ファイルを編集してAPIキーを設定:

```
ANTHROPIC_API_KEY=your_api_key_here
```

## 使用方法

### Pythonから使用

```python
from rag_system import RAGSystem

# 初期化
rag = RAGSystem()

# ドキュメントの追加（ファイル）
rag.add_documents("./path/to/document.pdf")

# ドキュメントの追加（ディレクトリ）
rag.add_documents("./docs/")

# Webページの追加
rag.add_url("https://example.com/page")

# 質問応答
answer = rag.query("この文書の主なポイントは何ですか？")
print(answer)

# 類似ドキュメントの検索（回答生成なし）
results = rag.search("検索キーワード", k=5)
for content in results:
    print(content)

# ベクトルストアのリセット
rag.reset()
```

### CLIから使用

```bash
# ドキュメントを読み込んで対話モードで起動
make run DOCS=./docs/

# 対話モードで質問を入力
> この文書の要約を教えてください
```

### 非同期での使用

```python
import asyncio
from rag_system import RAGSystem

async def main():
    rag = RAGSystem()
    rag.add_documents("./docs/")
    answer = await rag.aquery("質問内容")
    print(answer)

asyncio.run(main())
```

## 対応フォーマット

- PDF (`.pdf`)
- テキスト (`.txt`)
- Markdown (`.md`, `.markdown`)
- Webページ (URL)

## 設定

環境変数で以下の設定が可能:

| 変数名 | デフォルト値 | 説明 |
|--------|-------------|------|
| `ANTHROPIC_API_KEY` | - | Anthropic APIキー（必須） |
| `CHROMA_PERSIST_DIR` | `./chroma_db` | ChromaDBの永続化ディレクトリ |
| `CHROMA_COLLECTION_NAME` | `documents` | コレクション名 |
| `CHUNK_SIZE` | `1000` | テキスト分割のチャンクサイズ |
| `CHUNK_OVERLAP` | `200` | チャンク間のオーバーラップ |
| `RETRIEVER_K` | `4` | 検索時の取得ドキュメント数 |
| `LLM_MODEL` | `claude-sonnet-4-20250514` | 使用するClaudeモデル |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 埋め込みモデル |

## ディレクトリ構成

```
.
├── pyproject.toml       # プロジェクト設定・依存パッケージ
├── Makefile             # コマンド定義
├── .env.example         # 環境変数テンプレート
├── README.md
└── rag_system/          # Pythonパッケージ
    ├── __init__.py
    ├── main.py          # RAGSystemクラス、エントリーポイント
    ├── config.py        # 設定管理
    ├── loaders/         # ドキュメントローダー
    │   ├── pdf_loader.py
    │   ├── text_loader.py
    │   ├── web_loader.py
    │   └── document_loader.py
    ├── vectorstore/     # ベクトルストア
    │   └── chroma_store.py
    ├── chains/          # LLMチェーン
    │   └── qa_chain.py
    └── utils/           # ユーティリティ
        └── text_splitter.py
```
