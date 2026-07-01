# 🤖 Intelligent Customer Support System

An AI-powered customer support system with ML intent classification, RAG (Retrieval-Augmented Generation), and multi-LLM fallback architecture.

## 🎯 Features

- **ML Intent Classification**: Logistic Regression model trained on 600+ samples
- **Rule-Based Responses**: Consistent, detailed answers for common queries
- **RAG System**: FAISS vector search + Gemini for documentation-based answers
- **LLM Fallback**: GPT-4o-mini for general queries
- **Redis Caching**: Fast repeated query responses
- **Response Validation**: Safety filters and quality checks
- **Beautiful UI**: Modern glassmorphic design with source badges

## 📁 Project Structure

```
customer-support-system/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── router.py            # Query routing logic
│   ├── rules.py             # Rule-based responses (ENHANCED!)
│   ├── cache.py             # Redis caching
│   ├── rag.py               # RAG system (FIXED!)
│   ├── rag_index.py         # FAISS indexing (FIXED!)
│   ├── llm_client.py        # LLM API client
│   ├── gemini_client.py     # Gemini API client
│   ├── validator.py         # Response validation
│   ├── intent_model.pkl     # Trained ML model
│   └── vectorizer.pkl       # TF-IDF vectorizer
├── frontend/
│   ├── index.html           # UI
│   ├── script.js            # Frontend logic
│   └── style.css            # Styles
├── docs/                    # Documentation for RAG (ENHANCED!)
│   ├── password_reset.txt   # Comprehensive password guide
│   ├── billing.txt          # Billing & refunds guide
│   ├── technical.txt        # Technical troubleshooting
│   ├── pricing.txt          # Pricing information
│   └── general.txt          # General support info
├── dataset/
│   └── customer_support_dataset.csv  # Training data (600+ samples!)
├── faiss_index/             # Vector database (auto-generated)
│   ├── faiss_index.bin      # FAISS index file
│   └── index_meta.pkl       # Document metadata
├── train.py                 # ML model training (FIXED!)
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
└── README.md                # This file

```

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8+
- Redis (optional, for caching)
- API Keys:
  - Gemini API: https://makersuite.google.com/app/apikey
  - OpenRouter: https://openrouter.ai/keys

### 2. Installation

```bash
# Clone or extract the project
cd customer-support-system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API keys
# nano .env  (or use any text editor)
```

Example `.env`:
```
GEMINI_API_KEY_1=AIzaSyXXXXXXXXXXXXXXXXXX
OPENROUTER_API_KEY_1=sk-or-XXXXXXXXXXXXXXXXXX
OPENROUTER_API_KEY_2=sk-or-YYYYYYYYYYYYYYYYYY
OPENROUTER_API_KEY_3=sk-or-ZZZZZZZZZZZZZZZZZZ
```

### 4. Train ML Model

```bash
# Train intent classification model
python train.py
```

Expected output:
```
=======================================================================
TRAINING INTENT CLASSIFICATION MODEL
=======================================================================
...
Test Accuracy: 0.9500 (95.00%)
✓ Saved model to: backend/intent_model.pkl
✓ Saved vectorizer to: backend/vectorizer.pkl
```

### 5. Index Documents (RAG)

```bash
# Build FAISS vector index from documentation
python backend/rag_index.py
```

Expected output:
```
============================================================
STARTING INDEXING PROCESS
============================================================
...
✓ Successfully loaded 250+ chunks from 5 files
✓ Saved FAISS index to: faiss_index/faiss_index.bin
```

### 6. Start Redis (Optional)

```bash
# Install Redis (if not installed)
# On Ubuntu/Debian:
sudo apt-get install redis-server

# On Mac (using Homebrew):
brew install redis

# On Windows: Download from https://redis.io/download

# Start Redis
redis-server

# Or run in background:
redis-server --daemonize yes
```

If you skip Redis, caching will be disabled (non-critical).

### 7. Start Backend Server

```bash
# Start FastAPI server
python backend/main.py
```

Expected output:
```
============================================================
STARTING CUSTOMER SUPPORT SYSTEM
============================================================
✓ ML models loaded successfully
✓ RAG system ready
✓ Found 3 OpenRouter API key(s)
============================================================
SERVER READY
============================================================
API endpoint: http://127.0.0.1:8000/chat
```

### 8. Open Frontend

```bash
# Open in browser
# On Windows:
start frontend/index.html

# On Mac:
open frontend/index.html

# On Linux:
xdg-open frontend/index.html
```

Or simply double-click `frontend/index.html`

## 📊 System Architecture

### Query Flow

```
User Message
    ↓
Preprocessing (lowercase, remove stopwords)
    ↓
ML Intent Classification (Logistic Regression)
    ↓
Router Decision:
    1. RULE Match? → Static detailed response ✓
    2. CACHE Hit? → Cached response (fast!)
    3. Technical/Billing? → RAG (FAISS + Gemini)
    4. Low Confidence? → LLM (GPT-4o-mini)
    5. Default → LLM
    ↓
Response Validation (safety, length)
    ↓
Cache Response (Redis, 1hr TTL)
    ↓
Return to User with Source Badge
```

### Key Improvements in This Version

#### 1. **Enhanced Rules (rules.py)**
- ✅ All password reset variations → SAME detailed step-by-step guide
- ✅ Consistent responses every time
- ✅ No more short answers vs long answers for same question
- ✅ 15+ rule patterns with full documentation

#### 2. **Comprehensive Documentation (docs/)**
- ✅ 5 detailed .txt files (40KB+ content!)
- ✅ password_reset.txt: Complete password reset guide
- ✅ billing.txt: Full refund/invoice/payment info
- ✅ technical.txt: Error troubleshooting (502, crashes, etc.)
- ✅ pricing.txt: All pricing plans & discounts
- ✅ general.txt: Support contacts & getting started

#### 3. **Better Dataset (dataset/customer_support_dataset.csv)**
- ✅ 600+ training samples (up from 376)
- ✅ Natural language variations
- ✅ Covers all intents evenly
- ✅ Real-world phrasing

#### 4. **Fixed RAG System (rag.py, rag_index.py)**
- ✅ Proper file paths
- ✅ Better error handling
- ✅ Relevance threshold filtering
- ✅ Clearer logging
- ✅ Proper fallback to LLM

#### 5. **Fixed Router (router.py)**
- ✅ RULE priority FIRST (ensures consistency)
- ✅ Then cache
- ✅ Then intent-based routing
- ✅ Proper fallback chain

## 🧪 Testing

### Test Different Intents

#### Password Reset:
```
"forgot password"
"I need to reset my password"
"can't login to my account"
"reset my passcode"
```
Expected: Full step-by-step instructions (consistent every time)

#### Billing:
```
"need a refund"
"invoice not received"
"payment failed"
```
Expected: Billing documentation-based answer (RAG)

#### Technical:
```
"error 502"
"dashboard frozen"
"app not loading"
```
Expected: Technical troubleshooting guide (RAG)

#### Pricing:
```
"how much does it cost"
"pricing information"
"what are your plans"
```
Expected: Detailed pricing (Rule or LLM)

#### General:
```
"hello"
"thank you"
"how are you"
```
Expected: Friendly general response (LLM)

### Check Source Badges

The frontend shows colored badges indicating response source:
- 🔵 **RULE** - Blue (consistent, detailed)
- 🟠 **CACHE** - Orange (fast repeat)
- 🟣 **RAG** - Purple (documentation-based)
- 🟢 **LLM** - Green (AI-generated)

## 🐛 Troubleshooting

### ML Models Not Loading
```
⚠ ML models not found!
```
**Solution**: Run `python train.py` first

### RAG System Failed
```
⚠ RAG system failed to load
```
**Solution**: Run `python backend/rag_index.py` first

### Redis Connection Error
```
Redis is down, fail silently (Cache Miss)
```
**Solution**: Start Redis with `redis-server` or skip caching (non-critical)

### API Errors
```
Error: Failed to generate response from both Gemini and OpenRouter
```
**Solution**: Check your `.env` file and ensure API keys are valid

### Port Already in Use
```
ERROR: [Errno 48] Address already in use
```
**Solution**: 
```bash
# Find process using port 8000
lsof -i :8000
# Kill it
kill -9 <PID>
# Or use different port
uvicorn main:app --port 8001
```

## 📈 Performance Metrics

- **ML Accuracy**: ~95% on test set
- **Cache Hit Rate**: ~30-40% (depends on query patterns)
- **Response Time**:
  - Rule: <50ms
  - Cache: <100ms
  - RAG: 1-3 seconds
  - LLM: 2-5 seconds

## 🔒 Security

- API keys stored in `.env` (never commit!)
- Response validation filters harmful content
- Safe error handling (no sensitive info leaked)
- Input sanitization via preprocessing

## 🛠️ Customization

### Add More Rules

Edit `backend/rules.py`:
```python
rules = {
    "your keyword": """Your detailed response here...""",
    # Add more rules
}
```

### Add More Documentation

Add `.txt` files to `docs/` folder, then run:
```bash
python backend/rag_index.py
```

### Improve ML Model

Add more training samples to `dataset/customer_support_dataset.csv`:
```csv
text,intent
new query example,password_reset
another example,technical_issue
```

Then retrain:
```bash
python train.py
```

## 📝 API Documentation

### Endpoint: `POST /chat`

**Request:**
```json
{
  "message": "forgot my password"
}
```

**Response:**
```json
{
  "original": "forgot my password",
  "cleaned": "forgot password",
  "intent": "password_reset",
  "confidence": 0.98,
  "route": "rule",
  "source": "rule",
  "reply": "To reset your password, please follow these steps:\n\n1. Go to..."
}
```

### Health Check: `GET /health`

```json
{
  "status": "healthy",
  "ml_models_loaded": true,
  "rag_system_loaded": true
}
```

## 🤝 Contributing

Issues found? Want to improve?
1. Document the issue
2. Propose solution
3. Test thoroughly
4. Submit changes

## 📜 License

MIT License - Feel free to use for personal or commercial projects

## 🙏 Acknowledgments

- FastAPI for excellent web framework
- FAISS for vector search
- Sentence Transformers for embeddings
- Gemini & OpenRouter for LLM APIs
- scikit-learn for ML models

## 💡 Tips for Best Results

1. **Always run in this order**:
   - Install dependencies
   - Train ML model
   - Index documents
   - Start server

2. **For production**:
   - Use environment variables
   - Enable Redis caching
   - Monitor API usage
   - Set up logging

3. **For better accuracy**:
   - Add more training data
   - Expand documentation
   - Fine-tune confidence thresholds
   - Add more rules for common queries

## 📞 Support

Having issues? Check:
1. This README troubleshooting section
2. Console logs (very detailed!)
3. API documentation at http://127.0.0.1:8000/docs

---

**Built with ❤️ for excellent customer support experiences**
