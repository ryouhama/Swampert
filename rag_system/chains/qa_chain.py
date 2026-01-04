from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import VectorStoreRetriever

from ..config import Config


class QAChain:
    """Question-answering chain using RAG."""

    DEFAULT_PROMPT = """以下のコンテキストを使用して質問に答えてください。
コンテキストに答えが含まれていない場合は、「この情報はドキュメントに含まれていません」と回答してください。

コンテキスト:
{context}

質問: {question}

回答:"""

    def __init__(self, retriever: VectorStoreRetriever, prompt: str | None = None):
        self.retriever = retriever
        self.llm = ChatAnthropic(
            model=Config.LLM_MODEL,
            api_key=Config.ANTHROPIC_API_KEY,
        )
        self.prompt = ChatPromptTemplate.from_template(prompt or self.DEFAULT_PROMPT)
        self._chain = self._build_chain()

    def _format_docs(self, docs: list) -> str:
        """Format retrieved documents into a single string."""
        return "\n\n---\n\n".join(doc.page_content for doc in docs)

    def _build_chain(self):
        """Build the RAG chain."""
        return (
            {
                "context": self.retriever | self._format_docs,
                "question": RunnablePassthrough(),
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    def query(self, question: str) -> str:
        """Ask a question and get an answer."""
        return self._chain.invoke(question)

    async def aquery(self, question: str) -> str:
        """Async version of query."""
        return await self._chain.ainvoke(question)
