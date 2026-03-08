# Joke Bot

A chatbot application that tells jokes using RAG (Retrieval-Augmented Generation) with ChromaDB and LLM integration.

## Prerequisites

- Docker installed on your machine
- OpenRouter API key

## Setup

1. Create a `.env` file in the project root with your API key:
```
OPENROUTER_API_KEY=your_api_key_here
```

2. Generate the jokes dataset:
```bash
python retreive_data.py
```
This script fetches jokes from the JokeAPI and stores them in `jokes_db.csv`. By default, it retrieves 100 jokes.

3. Create the ChromaDB vector database:
```bash
python chunker.py
```
This script reads the `jokes_db.csv` file, processes each joke into searchable chunks with metadata, and stores them in the ChromaDB vector database for retrieval.

4. Build the Docker image:
```bash
docker build -t joke_bot .
```

5. Run the container:
```bash
docker run -p 5000:5000 --env-file .env joke_bot
```

6. Open your browser and navigate to:
```
http://localhost:5000
```

## Persisting Data

To persist ChromaDB data between container restarts, mount the chroma directory:
```bash
docker run -p 5000:5000 --env-file .env -v ./chroma:/app/chroma joke_bot
```

## Features

- Interactive chat interface
- Markdown formatting support (bold, italic, code blocks)
- Context-aware responses using vector search
- Chat history tracking

## Troubleshooting

- If the page doesn't load, ensure port 5000 is not already in use
- Check that your `.env` file contains a valid OPENROUTER_API_KEY
- View container logs with: `docker logs <container_id>`
