
"""FastAPI dashboard: pip install fastapi uvicorn; uvicorn app.dashboard:app --reload"""
try:
    from fastapi import FastAPI
    from fastapi.responses import HTMLResponse
except ImportError:
    FastAPI=None
from .tracker import list_all
if FastAPI:
    app=FastAPI(title="AI Chef Job Hunter")
    @app.get("/",response_class=HTMLResponse)
    def home():
        rows=list_all()
        items="".join(f"<li><b>{r['title']}</b> — {r['location']} — {r['salary']} — score {r['score']} — {r['status']}</li>" for r in rows) or "<li>No jobs yet. Run hunter.py after the daily search.</li>"
        return f"<meta name=viewport content='width=device-width,initial-scale=1'><h1>AI Chef Job Hunter</h1><p>Sami Chebbi — first interview by Jan 31, 2027</p><ul>{items}</ul>"
    @app.get("/api/jobs")
    def jobs(): return list_all()
