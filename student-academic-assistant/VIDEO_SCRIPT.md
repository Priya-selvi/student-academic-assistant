# Video Script Outline - Student Academic Assistant

## Video Duration: 5-10 minutes

### 1. Introduction (1 minute)
- "Hi! I'm presenting my Student Academic Assistant chatbot for the AI/ML internship assessment"
- Problem statement: Students struggle to find academic information quickly
- Target users: University students needing instant access to course and policy information

### 2. Problem Definition & Approach (1.5 minutes)
- Real-world problem: Information scattered across multiple documents
- Why this matters: Students waste time searching through handbooks
- Solution approach: RAG-powered chatbot for instant, accurate answers
- Technology choice: Azure OpenAI + custom RAG implementation

### 3. Architecture Walkthrough (2.5 minutes)
- Show the RAG flow diagram in README
- Explain the pipeline:
  * Data ingestion from CSV files
  * Embedding creation with SentenceTransformers
  * Vector storage with FAISS
  * Query processing and similarity search
  * LLM response generation with context

### 4. Live Demo (2-3 minutes)
- Open the web interface
- Ask sample questions:
  * "What are the prerequisites for CS201?"
  * "What is the withdrawal policy?"
  * "When is registration deadline?"
- Show how sources are displayed
- Demonstrate fallback for unknown queries

### 5. Technical Implementation (1.5 minutes)
- Code structure overview
- Key components:
  * RAG system with FAISS indexing
  * LLM service with Azure OpenAI integration
  * Flask web application
- Data sources: Course catalog and academic policies

### 6. AI Services Used (1 minute)
- Embedding model: all-MiniLM-L6-v2 for semantic search
- Vector database: FAISS for efficient retrieval
- LLM: Azure OpenAI GPT-3.5-turbo for response generation
- Integration approach: Hybrid cloud setup

### 7. Key Learnings & Challenges (1 minute)
- Learning: RAG implementation complexity and embedding optimization
- Challenge: Balancing context window size vs. response quality
- Solution: Top-k document selection with relevance scoring
- Future improvements: Real-time data integration

### 8. Conclusion (30 seconds)
- Working solution with clean architecture
- Practical application solving real student problems
- Ready for production deployment with proper scaling
- Thank you for reviewing my submission

## Demo Script Notes:
- Keep explanations clear and concise
- Show actual code snippets briefly
- Focus on practical implementation over theory
- Be authentic - it's okay to pause and think
- Highlight the RAG flow and AI integration clearly