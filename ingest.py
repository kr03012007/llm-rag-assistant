from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

docs = DirectoryLoader("data", glob="**/*.md", loader_cls=TextLoader,
                       loader_kwargs={"encoding": "utf-8"}).load()
chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)
Chroma.from_documents(chunks, OllamaEmbeddings(model="nomic-embed-text"),
                      persist_directory="chroma_db")
print(len(docs), "files,", len(chunks), "chunks indexed")