# 🧠 Chain-of-Thought GeoLLM System

This project performs intelligent spatial analysis using Chain-of-Thought reasoning and GIS automation.

## 🚀 Setup

```bash
git clone <repo>
cd COT_LLM_disastermanagement
pip install -r backend/requirements.txt
```

## 🔧 Run the project

1. Activate the virtual environment:

```powershell
cd C:\PROJECTS\COT_LLM_disastermanagement
.\venv\Scripts\Activate.ps1
```

2. Create or update `.env` in the project root with your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

3. Start the backend server:

```powershell
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

4. Start the frontend Streamlit app in a separate terminal:

```powershell
streamlit run frontend\streamlit_app.py
```

5. Open the Streamlit URL shown in the terminal (usually `http://localhost:8501`) and use the app.

## ✅ Notes

- Make sure the backend is running before using the frontend.
- The backend listens on `http://127.0.0.1:8000`.
- The frontend sends requests to `http://localhost:8000/analyze/`.
