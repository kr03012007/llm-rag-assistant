import os
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

try:
    from langfuse.langchain import CallbackHandler
except ImportError:
    from langfuse.callback import CallbackHandler

OLLAMA = os.getenv("OLLAMA_URL", "http://localhost:11434")
db = Chroma(persist_directory="chroma_db",
            embedding_function=OllamaEmbeddings(model="nomic-embed-text", base_url=OLLAMA))
retriever = db.as_retriever(search_kwargs={"k": 2})
llm = ChatOllama(model="qwen2.5:1.5b", base_url=OLLAMA, temperature=0, num_predict=150)
prompt = ChatPromptTemplate.from_template(
    "Answer only from the context. If not found, say you don't know.\n\n"
    "Context:\n{context}\n\nQuestion: {question}")

app = FastAPI(title="LLM RAG Assistant")

class Ask(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(body: Ask):
    docs = retriever.invoke(body.question)
    ctx = "\n\n".join(d.page_content for d in docs)
    answer = (prompt | llm | StrOutputParser()).invoke(
        {"context": ctx, "question": body.question},
        config={"callbacks": [CallbackHandler()]})
    return {"answer": answer, "sources": [d.metadata.get("source") for d in docs]}