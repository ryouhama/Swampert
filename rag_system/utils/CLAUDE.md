# utils

テキスト処理などのユーティリティモジュール。

## 概要

ドキュメントをチャンクに分割する機能を提供する。

## ファイル構成

| ファイル | 役割 |
|---------|------|
| `text_splitter.py` | `split_documents()` - テキスト分割 |

## split_documents 関数

`RecursiveCharacterTextSplitter`を使用してドキュメントを小さなチャンクに分割する。

### パラメータ

| パラメータ | デフォルト | 説明 |
|-----------|-----------|------|
| `documents` | - | 分割対象のDocumentリスト |
| `chunk_size` | `Config.CHUNK_SIZE` (1000) | チャンクの最大文字数 |
| `chunk_overlap` | `Config.CHUNK_OVERLAP` (200) | チャンク間のオーバーラップ文字数 |

### 分割セパレータ

以下の優先順位で分割:
1. `\n\n` - 段落区切り
2. `\n` - 改行
3. `。` - 日本語文末
4. `.` - 英語文末
5. ` ` - 空白
6. `` - 文字単位

### 設定

環境変数で設定可能:
- `CHUNK_SIZE`: チャンクサイズ（デフォルト: `1000`）
- `CHUNK_OVERLAP`: オーバーラップ（デフォルト: `200`）

## 使用例

```python
from rag_system.utils import split_documents

# デフォルト設定で分割
chunks = split_documents(documents)

# カスタム設定で分割
chunks = split_documents(documents, chunk_size=500, chunk_overlap=100)
```

## なぜチャンク分割が必要か

- LLMのコンテキストウィンドウ制限への対応
- 埋め込みベクトルの精度向上（短いテキストの方が類似検索精度が高い）
- 関連性の高い部分のみを検索結果として返すため
