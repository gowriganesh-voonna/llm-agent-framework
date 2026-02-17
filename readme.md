# 🚀 Agentic AI Assistant (Full Stack)

A full-stack AI assistant built using **FastAPI, LangGraph, Google Gemini, Tavily Web Search, and React.js**.

This project demonstrates an **Agentic AI workflow** with planning, web search, context processing, and structured response generation.

---

## 🧠 Architecture Overview

The system follows an Agentic workflow:

User Question  
→ Planner Agent  
→ (Conditional) Web Search Agent (Tavily)  
→ Raw Context Processing Agent (Gemini)  
→ Responder Agent  
→ Structured JSON Output  

Frontend (React) renders the response in a ChatGPT-style UI with Markdown support.

---

## 🏗️ Project Structure

```
coding_assignment/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── planner_agent.py
│   │   │   ├── web_scrapping_agent.py
│   │   │   ├── raw_context_processing_agent.py
│   │   │   └── responder_agent.py
│   │   │
│   │   ├── config/
│   │   │   ├── google_config.py
│   │   │   └── tavily_config.py
│   │   │
│   │   ├── models.py
│   │   ├── agent_workflow.py
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── tests/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Sidebar.jsx
│   │   │   ├── ChatWindow.jsx
│   │   │   ├── ChatInput.jsx
│   │   │   └── MessageBubble.jsx
│   │   ├── App.js
│   │   └── App.css
│   │
│   └── package.json
```

---

## ⚙️ Backend Setup (FastAPI + LangGraph)

### 1️⃣ Create Conda Environment

```bash
conda create -n zennial_pro_env python=3.10
conda activate zennial_pro_env
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Create `.env` File (Project Root)

```
GEMINI_API_KEY=your_gemini_key
TAVILY_API_KEY=your_tavily_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=agentic-ai-project
```

### 4️⃣ Run Backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

## 🎨 Frontend Setup (React + Vite)

### 1️⃣ Install Dependencies

```bash
cd frontend
npm install
```

### 2️⃣ Run Frontend

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

## 💬 API Endpoint

### POST `/ask`

### Request

```json
{
  "question": "What is Agentic AI?"
}
```

### Response

```json
{
  "answer": "... detailed markdown response ...",
  "steps": [
    "Received question",
    "Planning step",
    "Web search executed",
    "Raw context processed",
    "Responder step completed"
  ]
}
```

---

## 🔍 Features

- Agentic multi-step workflow
- Conditional routing using LangGraph
- Tavily web search integration
- Google Gemini reasoning
- Structured state management
- Markdown-rendered AI responses
- ChatGPT-style UI
- CORS-enabled API
- Ready for pytest testing
- LangSmith tracing support

---

## 🧪 Testing (Planned)

Backend supports pytest for:

- API endpoint validation
- Agent logic testing
- Workflow validation

Run tests:

```bash
pytest
```

---

## 🛡️ Security

- API keys stored in `.env`
- `.env` ignored via `.gitignore`
- No secrets committed to repository

---

## 🚀 Future Enhancements

- Multi-chat history
- Conversation persistence
- Streaming responses
- Token optimization
- Deployment (Render / Vercel / Docker)
- Advanced logging & monitoring

---

## 📌 Tech Stack

### Backend

- FastAPI
- LangChain
- LangGraph
- Google Gemini
- Tavily API
- FAISS
- LangSmith

### Frontend

- React.js
- Vite
- Axios / Fetch
- React Markdown

---

## 👩‍💻 Author

Built as part of a coding assignment demonstrating Agentic AI architecture and full-stack integration.
