#!/bin/bash

# Setup script for RAG Application
echo "Setting up RAG Application with LangChain and Ollama..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found"

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "Error: Ollama is not installed."
    echo "Please install Ollama from https://ollama.com/"
    echo "For macOS: brew install ollama"
    echo "For Linux: curl -fsSL https://ollama.com/install.sh | sh"
    exit 1
fi

echo "✓ Ollama found"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install requirements
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "✓ Dependencies installed"

# Pull required Ollama models
echo "Downloading Ollama models (this may take several minutes)..."
echo "Pulling mxbai-embed-large model..."
ollama pull mxbai-embed-large

echo "Pulling llama3:8b model..."
ollama pull llama3:8b

echo "✓ Ollama models downloaded"

# Create environment setup script
cat > setup_env.sh << 'EOF'
#!/bin/bash
# Environment variables for Azure Cosmos DB Emulator (local development)
export USE_EMULATOR="true"
export DATABASE_NAME="rag_local_llm_db"
export CONTAINER_NAME="docs"
export EMBEDDINGS_MODEL="mxbai-embed-large"
export DIMENSIONS="1024"
export CHAT_MODEL="llama3"

echo "Environment variables set for local development with Cosmos DB Emulator"
echo "To use Azure Cosmos DB in the cloud, modify COSMOS_DB_URL and remove USE_EMULATOR"
EOF

chmod +x setup_env.sh

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment: source .venv/bin/activate"
echo "2. Set environment variables: source setup_env.sh"
echo "3. Start Cosmos DB Emulator (if using local development)"
echo "4. Load data: python load_data.py"
echo "5. Run the RAG application: python rag_chain.py"
echo ""
echo "For Azure Cosmos DB Emulator setup, see:"
echo "https://learn.microsoft.com/en-us/azure/cosmos-db/emulator"
