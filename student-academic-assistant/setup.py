#!/usr/bin/env python3
"""
Setup script for Student Academic Assistant
Initializes the RAG system and tests basic functionality
"""

import os
import sys
sys.path.append('src')

from rag_system import RAGSystem
from llm_service import LLMService

def main():
    print("🎓 Student Academic Assistant - Setup")
    print("=" * 50)
    
    # Initialize RAG system
    print("1. Initializing RAG system...")
    rag = RAGSystem()
    
    try:
        # Load data
        documents = rag.load_data()
        print(f"   ✅ Loaded {len(documents)} documents")
        
        # Create embeddings
        rag.create_embeddings()
        print("   ✅ Created embeddings and FAISS index")
        
        # Save index
        rag.save_index()
        print("   ✅ Saved index to disk")
        
        # Test search
        test_query = "What are the prerequisites for computer science courses?"
        results = rag.search(test_query, top_k=2)
        print(f"   ✅ Test search returned {len(results)} results")
        
    except Exception as e:
        print(f"   ❌ RAG setup failed: {e}")
        return False
    
    # Test LLM service
    print("\n2. Testing LLM service...")
    try:
        llm = LLMService()
        print("   ✅ LLM service initialized")
        
        # Test simple response
        response = llm.generate_simple_response("Hello, can you help me?")
        print(f"   ✅ Test response generated ({len(response)} chars)")
        
    except Exception as e:
        print(f"   ❌ LLM service failed: {e}")
        print("   ⚠️  Make sure to set your API keys in .env file")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Configure your API keys in .env file")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    
    return True

if __name__ == "__main__":
    main()