# LLM RAG Assistant: HousePrice MLOps Project

A Retrieval-Augmented Generation (RAG) API that answers questions about my House Price Prediction MLOps project (BentoML, Docker, Kubernetes, Prometheus, Grafana). Answers are generated only from the project documents, with the source files returned alongside each answer.

## Overview

The project documents are split into chunks, embedded, and stored in a vector database. When a question arrives, the most relevant chunks are retrieved and passed to a local LLM, which writes the answer. Every request is traced in Langfuse.

## Features

- Question answering over project documents with source citations
- Fully local LLM and embeddings (no paid API)
- FastAPI service with `/ask` and `/health` endpoints
- Request tracing with Langfuse (latency, tokens, prompts)
- Packaged as a Docker image and tested in a running container

## Tech Stack

| Component | Tool |
|---|---|
| LLM | Ollama, qwen2.5:1.5b |
| Embeddings | Ollama, nomic-embed-text |
| RAG framework | LangChain |
| Vector database | Chroma |
| API | FastAPI, Uvicorn |
| Observability | Langfuse |
| Packaging | Docker |
| Prototyping | Google Colab |

## Architecture

![Architecture](architecture/architecture.png)

The system has two parts:

- **Indexing (run once):** `ingest.py` loads the documents from `data/`, splits them into chunks, embeds them with Ollama (`nomic-embed-text`), and stores them in Chroma (`chroma_db`). This folder is copied into the Docker image at build time.
- **Query path (at runtime):** The client calls `POST /ask` on the FastAPI service running inside the Docker container. The LangChain chain retrieves the top 2 chunks from Chroma, builds a prompt, and sends it to Ollama (`qwen2.5:1.5b`) running on the host machine, which the container reaches through `host.docker.internal:11434`. The answer and its source files are returned to the client, and each run is traced in Langfuse Cloud.

## Project Structure

```
llm-rag-assistant/
├── service.py          # FastAPI app with the RAG chain
├── ingest.py           # Loads documents, chunks, embeds, stores in Chroma
├── data/               # Knowledge documents (markdown)
├── architecture/       # Architecture diagram
├── screenshots/        # API, Docker, and Langfuse screenshots
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

## How It Works

1. `ingest.py` loads the documents from `data/`, splits them into chunks (800 characters, 100 overlap), embeds them with `nomic-embed-text`, and stores them in Chroma. The current corpus is 9 files and 14 chunks.
2. `service.py` receives a question at `POST /ask` and retrieves the top 2 chunks.
3. The chunks and the question are inserted into a prompt that instructs the model to answer only from the context.
4. `qwen2.5:1.5b` generates the answer (limited to 150 tokens).
5. The answer and the source files are returned as JSON, and the full run is traced in Langfuse.

## Setup

Prerequisites: Python 3.10, Ollama, and a free Langfuse account.

```
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

python ingest.py
```

Set the Langfuse keys (Windows):

```
set "LANGFUSE_PUBLIC_KEY=your-public-key"
set "LANGFUSE_SECRET_KEY=your-secret-key"
set "LANGFUSE_HOST=https://cloud.langfuse.com"
```

Run the API:

```
uvicorn service:app --port 8000
```

Open `http://localhost:8000/docs` and call `POST /ask`:

```json
{ "question": "Which tools are used for monitoring?" }
```

## Run with Docker

Run `python ingest.py` first so the `chroma_db` folder exists, then:

```
docker build -t llm-rag-assistant:1.0 .

docker run --rm -p 8000:8000 ^
  -e "OLLAMA_URL=http://host.docker.internal:11434" ^
  -e "LANGFUSE_PUBLIC_KEY=%LANGFUSE_PUBLIC_KEY%" ^
  -e "LANGFUSE_SECRET_KEY=%LANGFUSE_SECRET_KEY%" ^
  -e "LANGFUSE_HOST=%LANGFUSE_HOST%" ^
  llm-rag-assistant:1.0
```

Ollama runs on the host machine; the container reaches it through `host.docker.internal`.

## Observability

Each request is traced in Langfuse as a chain of ChatPromptTemplate, ChatOllama, and StrOutputParser, with input, output, latency, and token counts.

Latency tuning on CPU (8 GB RAM laptop):

| Setting | Latency | Tokens |
|---|---|---|
| 4 chunks retrieved, no output limit | 5m 19s | 796 |
| 2 chunks retrieved, 150 token output limit | 2m 39s | 416 |

Reducing the retrieved chunks and the output length cut both token usage and latency, almost all of which is spent in LLM inference.

## Screenshots

API response:

![API response](screenshots/api-response.png)

Container running and serving requests:

![Docker run](screenshots/docker-run.png)

![Docker ps](screenshots/docker-ps.png)

Langfuse trace:

![Langfuse trace](screenshots/langfuse-trace.png)

## Notes

- The LLM runs on CPU, so a response takes a few minutes. A GPU would reduce this considerably.
- A 1.5B parameter model can sometimes add loosely related items to an answer, which is why source files are returned with every response.

## Author

Krishnaveni
GitHub: https://github.com/kr03012007