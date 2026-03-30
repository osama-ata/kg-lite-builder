# kg-lite-builder

A lightweight knowledge graph extractor backed by FastAPI + Neo4j, now maintained in <https://github.com/osama-ata/kg-lite-builder.git>.

Repository: <https://github.com/osama-ata/kg-lite-builder.git>

## Requirements

- Python 3.12+
- Neo4j running (bolt/neo4j://localhost:7687)
- `.env` with Neo4j credentials

## Install

```powershell
uv sync
```

## Environment

Set your `.env` values (example):

```dotenv
PORT=8001
NEO4J_URI="neo4j://localhost:7687"
NEO4J_USERNAME="neo4j"
NEO4J_PASSWORD="password123"
NEO4J_DATABASE="neo4j"
AUTHENTICATION_REQUIRED="false"

```

> **Security Warning:** This repository is intended for local development and testing. Do not use this `.env` style or store plaintext credentials in production. In production, use a secure secret manager or vault and avoid checking secret files into version control.

## Run backend

```powershell
uv run uvicorn score:app --reload --port 8001
```

### Health

```powershell
curl -i http://127.0.0.1:8001/health
```

### `sources_list`

```powershell
curl -i -X POST "http://127.0.0.1:8001/sources_list" \
  -F "uri=neo4j://localhost:7687" \
  -F "userName=neo4j" \
  -F "password=password123" \
  -F "database=neo4j" \
  -F "email=you@example.com"
```

### `extract` (local file mode)

1. place file in `merged_files/` (or use Streamlit UI to upload)
2. call:

```powershell
curl -i -X POST "http://127.0.0.1:8001/extract" \
  -F "uri=neo4j://localhost:7687" \
  -F "userName=neo4j" \
  -F "password=password123" \
  -F "database=neo4j" \
  -F "email=you@example.com" \
  -F "source_type=local file" \
  -F "file_name=source.md" \
  -F "model=all-minilm" \
  -F "embedding_provider=ollama" \
  -F "embedding_model=all-minilm"
```

## Streamlit UI

```powershell
uv run streamlit run streamlit_app.py
```

Open `http://localhost:8501` and upload a file; the app saves to `merged_files/` and calls `/extract`.

## Notes

- `/url/scan` currently returns `source_type is other than accepted source` for non-local source types due to code path.
- `SourceScanExtractParams` requires `model`.
