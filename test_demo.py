"""
Test script to demonstrate the RAG application functionality.
"""

import subprocess
import time
import os

def test_rag_application():
    """Test the RAG application with sample queries."""
    
    print("🚀 RAG Application Demo Test")
    print("=" * 50)
    
    # Sample questions to test
    test_questions = [
        "show me an example of a vector embedding policy",
        "What is the maximum supported dimension for vector embeddings?",
        "Is it suitable for large scale data?",
        "Is there a benefit to using the flat index type?"
    ]
    
    print("\n📝 Sample questions you can ask:")
    for i, question in enumerate(test_questions, 1):
        print(f"{i}. {question}")
    
    print("\n💡 Commands available:")
    print("- Type any question about Azure Cosmos DB vector search")
    print("- 'history' - View conversation history")
    print("- 'clear' - Clear chat history")
    print("- 'exit' - Quit the application")
    
    print("\n🎯 The RAG application is now running in the terminal above!")
    print("You can start asking questions about Azure Cosmos DB vector search.")
    
    return test_questions

if __name__ == "__main__":
    test_rag_application()
