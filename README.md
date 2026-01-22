# Reporeader

**Reporeader** is a FastAPI-based service that ingests a GitHub repository, analyzes its entire codebase, and makes it searchable and retrievable in structured chunks — enabling downstream use cases like LLM-powered code understanding, Q&A, and repo exploration.

This project is designed as the **backend engine** for tools that help developers quickly understand unfamiliar repositories.

---

## Features

* Ingest any public GitHub repository via URL
* Flatten entire codebase into a single digest file
* Chunk repository content for semantic search
* Retrieve relevant code/documentation chunks via keyword or query
* LLM-ready architecture (retrieved chunks can be sent to an AI model)

---

## Tech Stack

* **FastAPI**
* **Python 3.10+**
* **Uvicorn**
* File-based repo ingestion & chunking
* JSON-based chunk indexing

---

## Default Configuration

* **Server Port:** `9000`
* **Base URL:** `http://localhost:9000`

---

## Setup

### 1. Create a virtual environment

```sh
python3 -m venv .venv
```

### 2. Activate virtual environment

**Linux / macOS**

```sh
source .venv/bin/activate
```

**Windows**

```sh
.venv\Scripts\activate
```

### 3. Install dependencies

```sh
pip install -r requirements.txt
```

### 4. Environment variables

Create a `.env` file from the sample:

```sh
cp .env.sample .env
```

Update values as needed.

### 5. Start the server

```sh
python main.py
```

Server will start on:

```
http://localhost:9000
```

---

## How It Works

Reporeader works in **two main stages**:

1. **Repository Ingestion**
2. **Chunk Retrieval**

---

## 1️⃣ Repository Ingestion

### Endpoint

```http
POST /ingest
```

### Payload

```json
{
  "repo_url": "https://github.com/owner/repository"
}
```

### What happens internally

* The repository is cloned
* All files are read and flattened into a single text digest
* The digest is chunked into smaller sections
* Metadata and profiling info are generated
* All artifacts are stored in a temporary directory

---

### Ingestion Response

```json
{
  "message": "Repository ingested successfully",
  "digest_path": "temp/repo_e66b989a/repo_ingest.txt",
  "chunks_info": {
    "json_filepath": "temp/repo_e66b989a/repo_chunks.json"
  },
  "profiler": {
    "...": "repo metadata and stats"
  }
}
```

#### Key Outputs

* **Digest file**
  A single `.txt` file containing the entire repository content.
* **Chunks JSON**
  Structured chunks used for searching and retrieval.
* **Profiler**
  Repository-level metadata (files, size, structure, etc).

---

## 2️⃣ Chunk Retrieval (Search)

After ingestion, users can search the repository content using queries.

### Endpoint

```http
POST /retrieve
```

### Parameters

* `repo_chunks_path` – Path to `repo_chunks.json`
* `query` – Search keyword or phrase
* `top_k` – Number of results to return (default: `5`)

---

### Example Implementation

```python
@chunk_router.post("/retrieve")
def return_repo_chunks(
    repo_chunks_path: str,
    query: str,
    top_k: int = 5
):
    """
    Retrieve relevant chunks from a repo based on a query
    """
```

---

### Example Request

```json
{
  "repo_chunks_path": "temp/repo_e66b989a/repo_chunks.json",
  "query": "database",
  "top_k": 5
}
```

---

### Example Response

```json
{
  "query": "database",
  "matches": 5,
  "results": [
    {
      "file_path": "setup.md",
      "chunk_index": 0,
      "chunk": "# Setting FastAPI Environment\n\n## Step1:\nCreate your project folder..."
    }
  ]
}
```

Each result includes:

* Source file path
* Chunk index
* Extracted content

These chunks are **ready to be sent to an LLM** for answering user questions about the repository.

---

## Use Cases

* Understanding large or unfamiliar GitHub repositories
* AI-powered repo assistants
* Developer onboarding tools
* Automated documentation analysis
* OSS contribution discovery

---

## Project Status

🚧 **Active development**

Planned improvements:

* Vector-based semantic search
* LLM chat endpoint
* Repo summarization
* Web UI
* Authentication & rate limiting

---

## License

MIT License

---

