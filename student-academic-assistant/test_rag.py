#!/usr/bin/env python3
"""
Test script for Student Academic Assistant
Tests RAG functionality without requiring API keys
"""
import os
import sys
sys.path.append('src')

from rag_system import RAGSystem

def test_rag_system():
    print("Testing RAG System")
    print("=" * 30)
    
    # Initialize RAG
    rag = RAGSystem()
    
    # Load data
    documents = rag.load_data()
    print(f"Loaded {len(documents)} documents")
    
    # Create embeddings
    rag.create_embeddings()
    print("Created embeddings")
    
    # Test queries
    test_queries = [
        "What are the prerequisites for CS201?",
        "What is the minimum GPA requirement?",
        "When is registration deadline?",
        "Can I transfer credits?",
        "What courses are available in computer science?"
    ]
    
    print("\nTesting Queries:")
    print("-" * 30)
    
    for query in test_queries:
        results = rag.search(query, top_k=2)
        print(f"\nQuery: {query}")
        print(f"Results: {len(results)} documents found")
        
        for i, result in enumerate(results, 1):
            score = result['score']
            doc_preview = result['document'][:80] + "..."
            print(f"  {i}. Score: {score:.3f} | {doc_preview}")
    
    print("\nRAG system test completed!")

if __name__ == "__main__":
    test_rag_system()