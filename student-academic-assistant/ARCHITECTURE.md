# Architecture & RAG Flow

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface (Web)                      │
│                     Flask + HTML/CSS/JavaScript                  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Flask Application Layer                      │
│                         (app.py)                                 │
└────────────┬───────────────────────────────────┬────────────────┘
             │                                   │
             ▼                                   ▼
┌────────────────────────┐          ┌──────────────────────────┐
│   RAG System Module    │          │   LLM Service Module     │
│   (rag_system.py)      │          │   (llm_service.py)       │
└────────┬───────────────┘          └──────────┬───────────────┘
         │                                     │
         ▼                                     ▼
┌────────────────────────┐          ┌──────────────────────────┐
│  SentenceTransformers  │          │   Azure OpenAI / OpenAI  │
│  all-MiniLM-L6-v2      │          │   GPT-3.5-turbo          │
└────────┬───────────────┘          └──────────────────────────┘
         │
         ▼
┌────────────────────────┐
│   FAISS Vector Index   │
│   (Similarity Search)  │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│   Data Sources (CSV)   │
│   - courses.csv        │
│   - policies.csv       │
└────────────────────────┘
```

## RAG (Retrieval-Augmented Generation) Flow

### Step 1: Data Ingestion & Preprocessing
```
CSV Files → Pandas DataFrame → Text Documents
```
- Load academic data from structured CSV files
- Convert each row into a text document
- Combine relevant fields into searchable text

### Step 2: Embedding Generation
```
Text Documents → SentenceTransformer → Vector Embeddings (384-dim)
```
- Use `all-MiniLM-L6-v2` model for semantic embeddings
- Each document converted to 384-dimensional vector
- Captures semantic meaning of text

### Step 3: Vector Indexing
```
Vector Embeddings → FAISS Index → Persistent Storage
```
- Create FAISS IndexFlatIP for cosine similarity
- Normalize vectors for efficient search
- Save index to disk for fast startup

### Step 4: Query Processing
```
User Query → Embedding → Normalized Vector
```
- Convert user question to same embedding space
- Normalize query vector for similarity matching

### Step 5: Similarity Search
```
Query Vector → FAISS Search → Top-K Documents (k=3)
```
- Find most relevant documents using cosine similarity
- Return top 3 matches with similarity scores
- Filter by relevance threshold

### Step 6: Context Preparation
```
Retrieved Documents → Context Window → LLM Prompt
```
- Combine retrieved documents into context
- Format as structured prompt for LLM
- Include system instructions

### Step 7: Response Generation
```
Context + Query → Azure OpenAI → Natural Language Response
```
- Send context and query to GPT-3.5-turbo
- Generate contextual, accurate response
- Return to user with source attribution

## Data Flow Diagram

```
┌──────────────┐
│  User Query  │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│  1. Embed Query (SentenceTransformer)│
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  2. Search FAISS Index               │
│     (Cosine Similarity)              │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  3. Retrieve Top-3 Documents         │
│     with Similarity Scores           │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  4. Build Context Prompt             │
│     (System + Context + Query)       │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  5. Call Azure OpenAI API            │
│     (GPT-3.5-turbo)                  │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  6. Return Response + Sources        │
└──────────────────────────────────────┘
```

## Technology Stack

### AI/ML Components
- **Embedding Model**: SentenceTransformers (all-MiniLM-L6-v2)
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **LLM**: Azure OpenAI GPT-3.5-turbo / OpenAI GPT-3.5-turbo

### Cloud Services
- **Azure OpenAI Service**: Enterprise LLM deployment
- **OpenAI API**: Fallback LLM service

### Backend
- **Framework**: Flask (Python web framework)
- **Data Processing**: Pandas, NumPy
- **Environment**: Python 3.8+

### Frontend
- **UI**: HTML5, CSS3, JavaScript (Vanilla)
- **Design**: Responsive, modern gradient UI

## Key Design Decisions

1. **Hybrid Cloud Approach**: Support both Azure OpenAI and OpenAI for flexibility
2. **Local Embeddings**: Use SentenceTransformers locally to reduce API costs
3. **FAISS for Speed**: Fast similarity search without external database
4. **CSV Data Sources**: Simple, portable, easy to update
5. **Demo Mode**: Allow testing without API keys

## Performance Optimizations

- **Index Caching**: Pre-computed embeddings saved to disk
- **Batch Processing**: Efficient document embedding
- **Normalized Vectors**: Faster cosine similarity computation
- **Top-K Limiting**: Only retrieve most relevant documents