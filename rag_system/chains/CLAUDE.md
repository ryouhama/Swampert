# chains

LangChain LCELを使用した質問応答チェーンモジュール。

## 概要

Retrieverから取得したドキュメントをコンテキストとして、Claude LLMで質問に回答するRAGチェーンを提供する。

## ファイル構成

| ファイル | 役割 |
|---------|------|
| `qa_chain.py` | `QAChain`クラス - 質問応答チェーン |

## QAChain クラス

LangChain Expression Language (LCEL) を使用したRAGチェーン。

### 処理フロー

```
質問 → Retriever → ドキュメント取得 → プロンプト構築 → Claude LLM → 回答
```

### チェーン構成

```python
chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)
```

### デフォルトプロンプト

日本語で質問応答を行う。コンテキストに答えがない場合は「この情報はドキュメントに含まれていません」と回答。

### メソッド

| メソッド | 説明 |
|---------|------|
| `query(question)` | 同期的に質問応答 |
| `aquery(question)` | 非同期で質問応答 |

### カスタムプロンプト

初期化時に`prompt`パラメータでカスタムプロンプトを指定可能。
プロンプトには`{context}`と`{question}`プレースホルダーが必要。

## 使用ライブラリ

- `ChatAnthropic`: Claude LLMクライアント
- `ChatPromptTemplate`: プロンプトテンプレート
- `RunnablePassthrough`: LCEL パススルー
- `StrOutputParser`: 文字列出力パーサー

## 使用例

```python
from rag_system.chains import QAChain

chain = QAChain(retriever)

# 同期
answer = chain.query("質問内容")

# 非同期
answer = await chain.aquery("質問内容")
```
