from flask import Flask, render_template, request, jsonify
import os
import sys
from dotenv import load_dotenv

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rag_system import RAGSystem
from llm_service import LLMService

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize services
rag_system = RAGSystem()
llm_service = LLMService()

# Initialize RAG system on startup
print("Initializing RAG system...")
try:
    if not rag_system.load_index():
        rag_system.create_embeddings()
        rag_system.save_index()
    print("RAG system ready!")
except Exception as e:
    print(f"Error initializing RAG system: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_query = data.get('message', '').strip()
        
        if not user_query:
            return jsonify({'error': 'Please provide a message'}), 400
        
        # Search for relevant documents
        relevant_docs = rag_system.search(user_query, top_k=3)
        
        # Generate response using LLM with context
        if relevant_docs:
            response = llm_service.generate_response(user_query, relevant_docs)
        else:
            response = llm_service.generate_simple_response(user_query)
        
        return jsonify({
            'response': response,
            'sources': [doc['document'][:100] + '...' for doc in relevant_docs[:2]]
        })
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'rag_ready': rag_system.index is not None})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)