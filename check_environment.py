"""
Utility script to help set up and validate the RAG application environment.
"""

import os
import subprocess
import sys
from typing import List, Tuple


def check_command(command: str) -> bool:
    """Check if a command is available in the system."""
    try:
        subprocess.run([command, "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def check_ollama_models() -> List[str]:
    """Check which Ollama models are installed."""
    try:
        result = subprocess.run(["ollama", "list"], capture_output=True, text=True, check=True)
        lines = result.stdout.strip().split('\n')[1:]  # Skip header
        models = [line.split()[0] for line in lines if line.strip()]
        return models
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []


def validate_environment() -> List[Tuple[str, bool, str]]:
    """Validate the environment setup."""
    checks = []
    
    # Check Python
    python_ok = sys.version_info >= (3, 8)
    checks.append(("Python 3.8+", python_ok, f"Current: {sys.version}"))
    
    # Check Ollama
    ollama_ok = check_command("ollama")
    checks.append(("Ollama", ollama_ok, "Install from https://ollama.com/"))
    
    if ollama_ok:
        models = check_ollama_models()
        required_models = ["mxbai-embed-large", "llama3:8b"]
        
        for model in required_models:
            model_ok = any(model in m for m in models)
            checks.append((f"Model: {model}", model_ok, f"Run: ollama pull {model}"))
    
    # Check Docker (optional for emulator)
    docker_ok = check_command("docker")
    checks.append(("Docker (optional)", docker_ok, "For Cosmos DB Emulator"))
    
    # Check environment variables
    required_env_vars = [
        "DATABASE_NAME", "CONTAINER_NAME", "EMBEDDINGS_MODEL", "CHAT_MODEL"
    ]
    
    for var in required_env_vars:
        var_ok = bool(os.environ.get(var))
        checks.append((f"Env: {var}", var_ok, "Set environment variables"))
    
    return checks


def print_status():
    """Print the current environment status."""
    print("RAG Application Environment Check")
    print("=" * 40)
    
    checks = validate_environment()
    all_ok = True
    
    for name, status, note in checks:
        status_symbol = "✓" if status else "✗"
        print(f"{status_symbol} {name:<25} {note if not status else ''}")
        if not status and not name.startswith("Docker") and not name.startswith("Env:"):
            all_ok = False
    
    print("\n" + "=" * 40)
    
    if all_ok:
        print("✓ Environment looks good! You can start using the application.")
    else:
        print("✗ Some requirements are missing. Please address the issues above.")
        print("\nQuick setup commands:")
        print("1. Install Ollama: https://ollama.com/")
        print("2. Pull models: ollama pull mxbai-embed-large && ollama pull llama3:8b")
        print("3. Set environment: source setup_env.sh")


def setup_env_example():
    """Create an example environment setup."""
    env_content = """#!/bin/bash
# Environment variables for RAG Application

# For local development with Cosmos DB Emulator
export USE_EMULATOR="true"
export DATABASE_NAME="rag_local_llm_db"
export CONTAINER_NAME="docs"
export EMBEDDINGS_MODEL="mxbai-embed-large"
export EMBEDDING_DIMENSIONS="1024"
export CHAT_MODEL="llama3"
export TOP_K="5"

# For cloud deployment, uncomment and set:
# export COSMOS_DB_URL="https://your-account.documents.azure.com:443/"
# export USE_EMULATOR="false"

echo "Environment variables set for RAG application"
"""
    
    with open("setup_env.sh", "w") as f:
        f.write(env_content)
    
    print("Created setup_env.sh - run 'source setup_env.sh' to set environment variables")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "create-env":
        setup_env_example()
    else:
        print_status()
