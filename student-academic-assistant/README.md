# 🎓 Student Academic Assistant - LLM-Powered Chatbot

## 📋 Problem Statement

### Problem
University students face significant challenges in accessing academic information quickly and efficiently. Critical information about courses, prerequisites, academic policies, registration deadlines, and campus resources is often scattered across multiple documents, handbooks, and websites. Students waste valuable time searching through lengthy PDFs and navigating complex university portals to find simple answers.

### Target Users
- **Primary**: University students (undergraduate and graduate)
- **Secondary**: Academic advisors, prospective students, parents

### Why This Problem?
This problem was chosen because:
1. **Real Impact**: Every student faces this challenge multiple times per semester
2. **Time-Critical**: Missing deadlines or prerequisites can delay graduation
3. **Scalable Solution**: One chatbot can serve thousands of students 24/7
4. **Clear Use Case**: Well-defined domain with structured data
5. **Measurable Value**: Reduces advisor workload and improves student experience

### Solution Approach
An AI-powered chatbot using Retrieval-Augmented Generation (RAG) that:
- Provides instant, accurate answers to academic questions
- Searches through structured academic data using semantic search
- Generates natural language responses with source attribution
- Available 24/7 without human intervention

---

## 🏗️ Architecture Overview

### RAG (Retrieval-Augmented Generation) Flow

```
User Query → Embedding Model → Vector Search → Document Retrieval → LLM Context → Generated Response
```

**Detailed Flow:**
1. **Data Ingestion**: Academic data (courses, policies) loaded from CSV files
2. **Embedding Creation**: Documents converted to vector embeddings using SentenceTransformers
3. **Vector Storage**: Embeddings indexed using FAISS for fast similarity search
4. **Query Processing**: User queries embedded and matched against document index
5. **Context Retrieval**: Most relevant documents retrieved based on similarity scores
6. **Response Generation**: LLM generates contextual responses using retrieved documents

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed diagrams and technical flow.

---

## 🤖 AI Services and Models Used

### Core AI Components

#### 1. Embedding Model
- **Model**: `all-MiniLM-L6-v2` (SentenceTransformers)
- **Purpose**: Convert text to semantic vector embeddings
- **Dimensions**: 384-dimensional vectors
- **Why**: Fast, efficient, runs locally, good for semantic search

#### 2. Vector Database
- **Technology**: FAISS (Facebook AI Similarity Search)
- **Purpose**: Efficient similarity search and retrieval
- **Algorithm**: Cosine similarity with normalized vectors
- **Why**: Fast, no external dependencies, perfect for small-medium datasets

#### 3. Large Language Model (LLM)
- **Primary**: Azure OpenAI Service (GPT-3.5-turbo)
- **Fallback**: OpenAI API (GPT-3.5-turbo)
- **Purpose**: Generate natural language responses from retrieved context
- **Why**: Enterprise-grade, reliable, cost-effective

### Cloud Services Integration

#### Azure OpenAI Service (Preferred)
- Enterprise-grade LLM deployment
- Better security and compliance
- Integrated with Azure ecosystem
- API version: 2024-02-01

#### OpenAI API (Fallback)
- Direct OpenAI integration
- Easy setup for development
- Widely supported

### RAG Implementation Details

**Semantic Search:**
- Cosine similarity matching for document retrieval
- Top-3 most relevant documents selected
- Similarity scores used for relevance filtering

**Context Window Management:**
- Retrieved documents formatted as structured context
- System prompt guides LLM behavior
- User query combined with context for accurate responses

**Hybrid Responses:**
- RAG-enhanced responses when relevant documents found
- Fallback to general knowledge when no matches
- Demo mode for testing without API keys

---

## ✨ Features

✅ **Real-time Chat Interface**: Clean, responsive web UI  
✅ **Semantic Search**: Find relevant information using natural language  
✅ **Course Information**: Prerequisites, credits, descriptions, departments  
✅ **Academic Policies**: GPA requirements, deadlines, withdrawal policies  
✅ **Source Attribution**: Shows which documents informed the response  
✅ **Fallback Handling**: Graceful degradation when information isn't available  
✅ **Demo Mode**: Works without API keys for testing  

---

## 📁 Project Structure

```
student-academic-assistant/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # Project documentation
├── ARCHITECTURE.md       # Detailed architecture diagrams
├── VIDEO_SCRIPT.md       # Video explanation outline
├── QUICKSTART.md         # Quick setup guide
├── data/                 # Academic data sources (BONUS)
│   ├── courses.csv       # Course catalog data
│   └── policies.csv      # Academic policies data
├── src/                  # Core application modules
│   ├── rag_system.py     # RAG implementation
│   └── llm_service.py    # LLM integration
├── templates/            # Web interface
│   └── index.html        # Chat interface
└── static/              # Static assets (if needed)
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- OpenAI API key OR Azure OpenAI credentials
- 2GB RAM minimum (for embedding model)

### 1. Clone Repository
```bash
git clone <repository-url>
cd student-academic-assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment

**Option A: Using OpenAI**
```bash
cp .env.example .env
# Edit .env and add:
OPENAI_API_KEY=your_openai_api_key_here
```

**Option B: Using Azure OpenAI (Recommended)**
```bash
cp .env.example .env
# Edit .env and add:
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your_azure_api_key_here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-35-turbo
```

### 4. Run Application
```bash
python app.py
```

### 5. Access Chatbot
Open your browser and navigate to: `http://localhost:5000`

---

## 💡 Usage Examples

**Sample Questions:**
- "What are the prerequisites for CS201?"
- "What is the minimum GPA requirement?"
- "When is the registration deadline for fall semester?"
- "Can I withdraw from a course after week 8?"
- "How many transfer credits can I apply?"
- "What courses are available in computer science?"

---

## 🎁 Bonus: External Data Integration

This project integrates with **external data sources** (CSV files) to enhance chatbot responses:

### Data Sources

#### 1. Course Catalog (`data/courses.csv`)
- **Fields**: Course Code, Name, Credits, Prerequisites, Description, Department
- **Records**: 10 courses across multiple departments
- **Purpose**: Provide accurate course information

#### 2. Academic Policies (`data/policies.csv`)
- **Fields**: Policy Name, Description, Details
- **Records**: 10 key academic policies
- **Purpose**: Answer policy-related questions

### Data Flow

```
CSV Files → Pandas DataFrame → Text Documents → Embeddings → FAISS Index → Search Results → LLM Context
```

**Integration Details:**
1. **Clean Structure**: CSV format for easy updates and maintenance
2. **Meaningful Use**: Data directly answers student questions
3. **Semantic Search**: Vector embeddings enable natural language queries
4. **Source Attribution**: Responses cite which data informed the answer

**Why CSV?**
- Simple to update and maintain
- No database setup required
- Version control friendly
- Easy to extend with more data

---

## 🛠️ Technical Implementation

### RAG System (`src/rag_system.py`)
- Document loading and preprocessing
- Embedding generation using SentenceTransformers
- FAISS index creation and management
- Similarity search with configurable top-k results
- Index persistence for fast startup

### LLM Service (`src/llm_service.py`)
- Multi-provider support (OpenAI + Azure OpenAI)
- Context-aware prompt engineering
- Error handling and fallback responses
- Token optimization for cost efficiency
- Demo mode for testing without API keys

### Web Application (`app.py`)
- RESTful API endpoints for chat functionality
- Real-time response streaming
- Health check endpoints
- Error handling and logging

---

## 📊 Performance Optimizations

- **Embedding Caching**: Pre-computed embeddings saved to disk
- **Index Persistence**: FAISS index serialization for fast startup
- **Batch Processing**: Efficient document processing
- **Memory Management**: Optimized vector operations
- **Top-K Limiting**: Only retrieve most relevant documents

---

## 🔒 Security Considerations

- Environment variable management for API keys
- Input validation and sanitization
- Rate limiting considerations (implement as needed)
- CORS configuration for production deployment
- No sensitive data in version control

---

## 🚢 Deployment Notes

### Local Development
```bash
python app.py  # Runs on http://localhost:5000
```

### Production Deployment
- Use WSGI server (Gunicorn, uWSGI)
- Configure reverse proxy (Nginx)
- Set production environment variables
- Implement proper logging and monitoring
- Enable HTTPS

---

## 🎥 Project Explanation Video

**Video Link**: [Add your video link here]

**Video Outline** (5-10 minutes):
1. Problem statement and motivation
2. Architecture walkthrough
3. RAG flow demonstration
4. Live demo of chatbot
5. AI services and models used
6. Key learnings and challenges

See [VIDEO_SCRIPT.md](VIDEO_SCRIPT.md) for detailed outline.

---

## 📚 Key Learnings

### Technical Learnings
1. **RAG Implementation**: Understanding retrieval-augmented generation
2. **Vector Embeddings**: Semantic search with SentenceTransformers
3. **FAISS**: Efficient similarity search at scale
4. **Prompt Engineering**: Crafting effective LLM prompts
5. **Azure OpenAI**: Enterprise LLM deployment

### Challenges Faced
1. **Context Window**: Balancing context size vs response quality
2. **Relevance Scoring**: Tuning similarity thresholds
3. **Error Handling**: Graceful degradation without API keys
4. **Data Structure**: Optimal document formatting for embeddings
5. **UI/UX**: Creating intuitive chat interface

### Solutions Implemented
1. Top-k document selection with relevance scoring
2. Demo mode for testing without API keys
3. Hybrid cloud approach (Azure + OpenAI)
4. Structured data format for easy updates
5. Modern, responsive web interface

---

## 🔮 Future Enhancements

- **Multi-modal Support**: Image and document upload
- **Conversation Memory**: Chat history and context retention
- **Advanced Analytics**: Usage tracking and query analysis
- **Real-time Data**: Integration with live academic systems
- **Multi-language Support**: Internationalization capabilities
- **Voice Interface**: Speech-to-text integration
- **Mobile App**: Native iOS/Android applications

---

## 🤝 Contributing

This project was built as part of an AI/ML internship assessment. Feedback and suggestions are welcome!

---

## 📄 License

This project is created for educational and assessment purposes.

---

## 👨‍💻 Author

**Built with ❤️ using modern AI tools and best practices**

- Followed "vibe coding" philosophy
- Used AI assistants for rapid development
- Focused on practical, working solutions
- Emphasized clean code and documentation

---

## 📞 Contact

[Add your contact information here]

---

**Assessment Submission Checklist:**
- ✅ Problem statement clearly defined
- ✅ RAG architecture documented
- ✅ AI services and models explained
- ✅ Setup instructions provided
- ✅ External data sources integrated (Bonus)
- ✅ Code is clean and well-structured
- ✅ README is comprehensive
- ✅ Video explanation prepared
- ✅ GitHub repository ready