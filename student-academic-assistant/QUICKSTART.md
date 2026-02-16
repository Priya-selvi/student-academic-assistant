# 🚀 Quick Start Guide

## Immediate Testing (No API Keys Required)

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test RAG System**
   ```bash
   python test_rag.py
   ```
   This will test the semantic search functionality without needing API keys.

3. **Setup API Keys** (Choose one option)

   **Option A: OpenAI**
   ```bash
   cp .env.example .env
   # Edit .env and add:
   OPENAI_API_KEY=your_key_here
   ```

   **Option B: Azure OpenAI** (Recommended)
   ```bash
   cp .env.example .env
   # Edit .env and add:
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_KEY=your_key_here
   AZURE_OPENAI_DEPLOYMENT_NAME=gpt-35-turbo
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

5. **Open Browser**
   Navigate to: http://localhost:5000

## Sample Questions to Try

- "What are the prerequisites for CS201?"
- "What is the minimum GPA requirement?"
- "When is registration deadline for fall semester?"
- "Can I withdraw from a course after week 8?"
- "How many transfer credits can I apply?"

## Architecture Highlights

✅ **RAG Implementation**: Semantic search with FAISS  
✅ **LLM Integration**: Azure OpenAI + OpenAI fallback  
✅ **Real Data**: Course catalog + academic policies  
✅ **Web Interface**: Clean, responsive chat UI  
✅ **Production Ready**: Error handling, logging, health checks  

## Project Structure
```
📁 student-academic-assistant/
├── 🐍 app.py              # Main Flask application
├── 📊 data/               # Academic data (CSV files)
├── 🧠 src/                # RAG + LLM modules
├── 🎨 templates/          # Web interface
├── 📋 requirements.txt    # Dependencies
├── 📖 README.md          # Full documentation
└── 🧪 test_rag.py        # Test without API keys
```

**Total Development Time**: ~4 hours  
**Lines of Code**: ~500 (clean, focused implementation)  
**Key Technologies**: Flask, OpenAI, FAISS, SentenceTransformers