#!/bin/bash
# Environment variables for RAG Application

# For local development with Cosmos DB Emulator
export USE_EMULATOR="true"
export DATABASE_NAME="rag_local_llm_db"
export CONTAINER_NAME="docs"
export EMBEDDINGS_MODEL="mxbai-embed-large"
export EMBEDDING_DIMENSIONS="1024"
export CHAT_MODEL="llama3:8b"
export TOP_K="5"

# For cloud deployment, uncomment and set:
# export COSMOS_DB_URL="https://your-account.documents.azure.com:443/"
# export USE_EMULATOR="false"

echo "Environment variables set for RAG application"
