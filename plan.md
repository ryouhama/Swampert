# RAGシステム設計書

## 概要
PythonでLangChainを使用したRAG（Retrieval-Augmented Generation）システムを構築する。

## 技術スタック
| コンポーネント | 選定技術 |
|---------------|---------|
| LLM | Anthropic Claude |
| ベクトルDB | ChromaDB |
| フレームワーク | LangChain |
| 埋め込みモデル | OpenAI Embeddings または HuggingFace |

## ディレクトリ構成
```
rag_system/
├── main.py              # エントリーポイント
├── config.py            # 設定管理
├── requirements.txt     # 依存関係
├── .env.example         # 環境変数テンプレート
├── loaders/
│   ├── __init__.py
│   ├── pdf_loader.py    # PDF読み込み
│   ├── text_loader.py   # テキスト/Markdown読み込み
│   └── web_loader.py    # Webページ読み込み
├── vectorstore/
│   ├── __init__.py
│   └── chroma_store.py  # ChromaDB操作
├── chains/
│   ├── __init__.py
│   └── qa_chain.py      # QAチェーン構築
└── utils/
    ├── __init__.py
    └── text_splitter.py # テキスト分割
```

## コンポーネント設計

### 1. ドキュメントローダー (`loaders/`)
複数形式のドキュメントを統一的に読み込む。

```python
# サポートするローダー
- PyPDFLoader: PDF文書
- TextLoader: プレーンテキスト
- UnstructuredMarkdownLoader: Markdownファイル
- WebBaseLoader: Webページ
```

### 2. テキスト分割 (`utils/text_splitter.py`)
```python
# RecursiveCharacterTextSplitter を使用
- chunk_size: 1000文字
- chunk_overlap: 200文字
```

### 3. ベクトルストア (`vectorstore/chroma_store.py`)
```python
# ChromaDB による永続化
- persist_directory: ./chroma_db
- collection_name: documents
```

### 4. QAチェーン (`chains/qa_chain.py`)
```python
# RetrievalQA チェーン構成
- retriever: ChromaDB (k=4)
- llm: ChatAnthropic (claude-sonnet-4-20250514)
- chain_type: stuff
```

## 必要なパッケージ
```
langchain>=0.1.0
langchain-anthropic>=0.1.0
langchain-community>=0.0.10
chromadb>=0.4.0
pypdf>=3.0.0
unstructured>=0.10.0
python-dotenv>=1.0.0
```

## 実装手順
1. プロジェクト構造の作成
2. 設定ファイルの実装 (`config.py`)
3. ドキュメントローダーの実装
4. テキスト分割ユーティリティの実装
5. ChromaDBベクトルストアの実装
6. QAチェーンの実装
7. メインエントリーポイントの実装
8. 動作確認

## 使用例
```python
from rag_system import RAGSystem

# 初期化
rag = RAGSystem()

# ドキュメント追加
rag.add_documents("./docs/")

# 質問応答
answer = rag.query("この文書の主なポイントは何ですか？")
print(answer)
```
