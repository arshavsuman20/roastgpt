# RoastGPT

RoastGPT is a fun yet practical AI-powered web application that **roasts your code**, highlights real technical issues, and explains how an interviewer would judge it.
The goal of this project was to learn **full-stack development + AI integration** by building and debugging a real product end-to-end.
---

## Features
- Sarcastic but intelligent code roasting  
- Real technical issue detection  
- Clean rewritten code suggestions  
- Interview-style feedback  
- FastAPI backend  
- LLaMA 3.1 via Groq (100% free, no billing)  
- Simple HTML + Jinja2 UI  
---

## Tech Stack
- **Backend:** FastAPI (Python)
- **Frontend:** HTML, CSS, Jinja2
- **LLM:** LLaMA 3.1 (Groq API)
- **Server:** Uvicorn
- **Environment:** Python Virtual Environment
---

## How It Works
1. User pastes code into the UI
2. Code is sent to FastAPI backend
3. Backend sends a prompt to LLaMA 3.1 via Groq
4. Model responds with:
   - Roast
   - Technical issues
   - Clean rewritten code
   - Interview feedback
5. Result is rendered back in the browser
---

## Supported Languages
- Java  
- Python  
- JavaScript  
---

## ⚙️ Setup Instructions

### 1️. Clone the repository
```bash
git clone https://github.com/<your-username>/roastgpt.git
cd roastgpt
```

### 2. Create & activate virtual environment
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get a FREE Groq API key
1) Go to 👉 https://console.groq.com/
2) Sign in with Google/GitHub
3) Create an API key (no credit card required)
Set the key: 
```bash
$env:GROQ_API_KEY="your_groq_api_key"
```

### 5. Run the application
```bash
uvicorn main:app --port 8001
```
Open in browser: http://127.0.0.1:8001

## Learning Outcomes
- Built a complete FastAPI web application
- Integrated a free LLM API (Groq + LLaMA 3.1)
- Learned prompt engineering for structured output
- Debugged real-world issues (env vars, models, forms, performance)
- Understood end-to-end AI product flow

## Future Improvements
- Resume Roast mode
- Roast intensity slider
- Better UI/UX (loading states, sections)
- Deployment to free hosting