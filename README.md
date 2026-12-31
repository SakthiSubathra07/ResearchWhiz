# ResearchWhiz

Search agent (DuckDuckGo) → summary agent (Gemini) → report agent (Gemini), with a Gradio UI.

## Run (Windows PowerShell)

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    copy .env.example .env     # then paste your key from https://aistudio.google.com
    python app.py

Open http://127.0.0.1:7860. On the free tier, Google may use prompts to improve its products.
Check important claims against the cited sources.
