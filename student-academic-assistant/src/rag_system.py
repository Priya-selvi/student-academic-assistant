import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import os
import pickle

class RAGSystem:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.embeddings = None
        
    def load_data(self):
        """Load and process data from CSV files"""
        documents = []
        
        # Load courses data
        courses_path = os.path.join(self.data_dir, 'courses.csv')
        if os.path.exists(courses_path):
            courses_df = pd.read_csv(courses_path)
            for _, row in courses_df.iterrows():
                doc = f"Course: {row['Course Code']} - {row['Course Name']}. Credits: {row['Credits']}. Prerequisites: {row['Prerequisites']}. Description: {row['Description']}. Department: {row['Department']}"
                documents.append(doc)
        
        # Load policies data
        policies_path = os.path.join(self.data_dir, 'policies.csv')
        if os.path.exists(policies_path):
            policies_df = pd.read_csv(policies_path)
            for _, row in policies_df.iterrows():
                doc = f"Policy: {row['Policy']}. {row['Description']} Details: {row['Details']}"
                documents.append(doc)
        
        self.documents = documents
        return documents
    
    def create_embeddings(self):
        """Create embeddings for all documents"""
        if not self.documents:
            self.load_data()
        
        print(f"Creating embeddings for {len(self.documents)} documents...")
        self.embeddings = self.model.encode(self.documents)
        
        # Create FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(self.embeddings)
        self.index.add(self.embeddings)
        
        print("Embeddings created and indexed successfully!")
    
    def save_index(self, filepath="rag_index.pkl"):
        """Save the RAG index and documents"""
        data = {
            'documents': self.documents,
            'embeddings': self.embeddings,
            'index': faiss.serialize_index(self.index)
        }
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
    
    def load_index(self, filepath="rag_index.pkl"):
        """Load the RAG index and documents"""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                data = pickle.load(f)
            self.documents = data['documents']
            self.embeddings = data['embeddings']
            self.index = faiss.deserialize_index(data['index'])
            return True
        return False
    
    def search(self, query, top_k=3):
        """Search for relevant documents"""
        if self.index is None:
            if not self.load_index():
                self.create_embeddings()
        
        # Encode query
        query_embedding = self.model.encode([query])
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding, top_k)
        
        results = []
        for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
            if idx < len(self.documents):
                results.append({
                    'document': self.documents[idx],
                    'score': float(score),
                    'rank': i + 1
                })
        
        return results