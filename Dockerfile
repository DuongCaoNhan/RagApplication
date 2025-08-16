# Use Python 3.9 slim image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Ollama
RUN curl -fsSL https://ollama.com/install.sh | sh

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create directory for vector store
RUN mkdir -p demo_vectorstore

# Set environment variables
ENV EMBEDDINGS_MODEL=mxbai-embed-large
ENV CHAT_MODEL=llama3:8b
ENV DATABASE_NAME=rag_local_llm_db
ENV CONTAINER_NAME=docs
ENV EMBEDDING_DIMENSIONS=1024
ENV TOP_K=5
ENV USE_EMULATOR=false

# Expose port for potential web interface
EXPOSE 8000

# Create startup script
RUN echo '#!/bin/bash\n\
# Start Ollama service\n\
ollama serve &\n\
sleep 10\n\
\n\
# Pull required models\n\
echo "Pulling Ollama models..."\n\
ollama pull mxbai-embed-large\n\
ollama pull llama3:8b\n\
\n\
# Load demo data if vector store doesn'\''t exist\n\
if [ ! -d "demo_vectorstore" ] || [ -z "$(ls -A demo_vectorstore)" ]; then\n\
    echo "Loading demo data..."\n\
    python load_demo_data.py\n\
fi\n\
\n\
# Start the RAG application\n\
echo "Starting RAG application..."\n\
python demo_rag_chain.py' > /app/start.sh

RUN chmod +x /app/start.sh

# Default command
CMD ["/app/start.sh"]
