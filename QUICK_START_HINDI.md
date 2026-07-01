# 🚀 QUICK START GUIDE (Hindi)

## Sabse Pehle Ye Karo:

### 1. API Keys Lekar Aao

**Gemini API Key** (Free):
- Website: https://makersuite.google.com/app/apikey
- Google account se login karo
- "Create API Key" click karo
- Key copy karo

**OpenRouter API Keys** (Free $1 credit):
- Website: https://openrouter.ai/keys
- Account banao
- "Create Key" click karo
- Kam se kam 1 key copy karo (3 tak add kar sakte ho backup ke liye)

### 2. Setup Karo (Ek Baar)

#### Windows:
```bash
# Folder mein jao
cd customer-support-system

# Setup script chala do (sab automatically ho jayega)
bash setup.sh
```

Ya manually:
```bash
# Virtual environment banao
python -m venv venv

# Activate karo
venv\Scripts\activate

# Dependencies install karo
pip install -r requirements.txt

# .env file banao
copy .env.example .env

# .env file edit karo aur API keys add karo
notepad .env

# Model train karo
python train.py

# Documents index karo
python backend\rag_index.py
```

#### Mac/Linux:
```bash
# Folder mein jao
cd customer-support-system

# Setup script ko executable banao
chmod +x setup.sh

# Setup script chalo
./setup.sh
```

### 3. .env File Edit Karo

File kholo:
```bash
nano .env    # Linux/Mac
notepad .env # Windows
```

Aur apni API keys add karo:
```
GEMINI_API_KEY_1=AIzaSyxxxxxxxxxxxxxxxxxx
OPENROUTER_API_KEY_1=sk-or-xxxxxxxxxxxxxxxx
```

Save karo aur close karo.

### 4. Server Start Karo

```bash
# Backend start karo
python backend/main.py
```

Ye dikhega:
```
============================================================
SERVER READY
============================================================
API endpoint: http://127.0.0.1:8000/chat
```

### 5. Frontend Kholo

**Windows:**
```bash
start frontend\index.html
```

**Mac:**
```bash
open frontend/index.html
```

**Linux:**
```bash
xdg-open frontend/index.html
```

Ya simply `frontend/index.html` file pe double-click karo!

### 6. Test Karo

Chat mein type karo:
- "forgot my password" ← Full step-by-step guide milega
- "how much does it cost" ← Pricing details
- "error 502" ← Technical help
- "need a refund" ← Billing info

## 🐛 Problems?

### Server Start Nahi Ho Raha:

**Error: No module named 'fastapi'**
```bash
# Dependencies install karo
pip install -r requirements.txt
```

**Error: Port 8000 already in use**
```bash
# Dusre port pe chalo
uvicorn main:app --port 8001
```

### API Keys Kaam Nahi Kar Rahe:

**Error: No valid API keys found**
```bash
# Check karo .env file exist karta hai
ls .env

# Check karo keys sahi se paste hui hain (no extra spaces)
cat .env
```

### Models Load Nahi Ho Rahe:

**⚠ ML models not found!**
```bash
# Model train karo
python train.py
```

**⚠ RAG system failed to load**
```bash
# Documents index karo
python backend/rag_index.py
```

### Redis Error:

**Redis ConnectionError**
- Ye non-critical hai
- System bina Redis ke bhi chalega
- Bas caching nahi hogi
- Ignore karo ya Redis install karo

## 📊 Responses Ke Types

Dekho frontend pe colored badges:

- **🔵 RULE** - Blue badge
  - Static, consistent answer
  - Password reset, pricing etc.
  
- **🟠 CACHE** - Orange badge
  - Cached from previous query
  - Bahut fast!
  
- **🟣 RAG** - Purple badge
  - Documentation se answer
  - Technical issues, billing etc.
  
- **🟢 LLM** - Green badge
  - AI-generated answer
  - General queries

## ✅ Checklist

Setup complete hai? Check karo:

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip list` se check karo)
- [ ] `.env` file banai aur API keys add kiye
- [ ] `python train.py` successfully chala
- [ ] `python backend/rag_index.py` successfully chala
- [ ] Backend server running (port 8000)
- [ ] Frontend browser mein khula
- [ ] Test query try kiya aur response mila

## 🎯 Main Features Test Karo

### Password Reset:
```
Query: "forgot password"
Expected: Full step-by-step instructions
Badge: 🔵 RULE
```

### Password Reset (different phrasing):
```
Query: "I need to reset my passcode"
Expected: SAME full step-by-step instructions
Badge: 🔵 RULE
```

### Technical Issue:
```
Query: "dashboard frozen"
Expected: Troubleshooting guide
Badge: 🟣 RAG
```

### Billing:
```
Query: "need refund"
Expected: Refund policy details
Badge: 🟣 RAG
```

### Pricing:
```
Query: "how much"
Expected: Pricing plans
Badge: 🔵 RULE or 🟢 LLM
```

## 🔄 Updates Kaise Kare

### Dataset Update:
1. `dataset/customer_support_dataset.csv` edit karo
2. Run karo: `python train.py`
3. Restart server

### Documentation Update:
1. `docs/` folder mein .txt files edit karo
2. Run karo: `python backend/rag_index.py`
3. Restart server

### Rules Update:
1. `backend/rules.py` edit karo
2. Restart server (no retraining needed!)

## 💡 Pro Tips

1. **Redis install karo** for better performance:
   ```bash
   # Ubuntu/Debian
   sudo apt-get install redis-server
   sudo service redis-server start
   
   # Mac
   brew install redis
   redis-server
   ```

2. **Multiple API keys** use karo for backup:
   - Agar ek fail ho to dusra automatically use hoga

3. **Test thoroughly** before production:
   - Different types ke queries try karo
   - Check karo responses consistent hain

4. **Monitor API usage**:
   - Gemini: https://makersuite.google.com
   - OpenRouter: https://openrouter.ai

## 📞 Help Chahiye?

1. README.md padho (detailed hai)
2. Console logs dekho (bahut helpful hain)
3. API docs dekho: http://127.0.0.1:8000/docs

## 🎉 All Done!

System ready hai! Ab maze se use karo! 🚀

Queries test karo aur dekho system kitna smart hai. Har query ke saath source badge dikhega - samjho response kahan se aaya!

Happy Customer Supporting! 😊
