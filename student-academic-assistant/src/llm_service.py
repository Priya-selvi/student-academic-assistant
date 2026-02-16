import openai
import os
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        self.setup_client()
    
    def setup_client(self):
        """Setup LLM client (OpenAI or Azure OpenAI)"""
        azure_endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
        azure_key = os.getenv('AZURE_OPENAI_API_KEY')
        
        if azure_endpoint and azure_key:
            try:
                self.client = openai.AzureOpenAI(
                    azure_endpoint=azure_endpoint,
                    api_key=azure_key,
                    api_version="2024-02-01"
                )
                self.deployment_name = os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-35-turbo')
                self.is_azure = True
                self.demo_mode = False
                print("Using Azure OpenAI")
                return
            except Exception:
                pass
        
        openai_key = os.getenv('OPENAI_API_KEY')
        if openai_key and openai_key.strip() and not openai_key.startswith('sk-...'):
            try:
                self.client = openai.OpenAI(api_key=openai_key)
                self.deployment_name = "gpt-3.5-turbo"
                self.is_azure = False
                self.demo_mode = False
                print("Using OpenAI API")
                return
            except Exception:
                pass
        
        print("WARNING: Running in DEMO MODE - No valid API keys found")
        print("   Add valid API keys to .env file for full functionality")
        self.client = None
        self.demo_mode = True
    
    def generate_response(self, query, context_documents):
        """Generate response using LLM with RAG context"""
        if self.demo_mode:
            return self._generate_demo_response(query, context_documents)
        
        # Prepare context from retrieved documents
        context = "\n\n".join([doc['document'] for doc in context_documents])
        
        prompt = f"""You are a helpful academic assistant for university students.
Use the provided context to answer questions about courses, policies, and academic information.
If the information is not in the context, say so clearly.
Be concise but comprehensive in your responses.

Context Information:
{context}

Student Question: {query}

Please provide a helpful answer based on the context above."""

        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=[
                    {"role": "system", "content": "You are a helpful academic assistant for university students."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception:
            self.demo_mode = True
            self.client = None
            return self._generate_demo_response(query, context_documents)
    
    def generate_simple_response(self, query):
        """Generate response without RAG context (fallback)"""
        if self.demo_mode:
            return "I'm running in demo mode. Please add your API keys to the .env file to enable full AI responses. However, I can still search through the academic database using the RAG system!"
        
        prompt = f"""You are a helpful academic assistant for university students.
Answer questions about general academic topics, study tips, and university life.
Be helpful and encouraging.

Student Question: {query}"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=[
                    {"role": "system", "content": "You are a helpful academic assistant for university students."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception:
            self.demo_mode = True
            self.client = None
            return "I'm running in demo mode. Please add valid API keys to the .env file to enable full AI responses. However, I can still search through the academic database using the RAG system!"
    
    def _generate_demo_response(self, query, context_documents):
        """Generate demo response using context without LLM"""
        if not context_documents:
            return "I couldn't find relevant information in the academic database for your question. Please try rephrasing or ask about courses, policies, deadlines, or academic requirements."
        
        # Create a simple response based on retrieved context
        response = "Based on the academic information I found:\n\n"
        
        for i, doc in enumerate(context_documents[:2], 1):
            doc_text = doc['document']
            response += f"{i}. {doc_text}\n\n"
        
        response += "\n(Demo Mode: Add API keys to .env file for AI-generated responses)"
        return response