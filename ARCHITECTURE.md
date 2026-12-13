# Architecture

Python hunter.py (scoring/filter/drafts) + SQLite tracker (app/tracker.py) + FastAPI dashboard (app/dashboard.py) + config.json preferences. Daily scheduled search (10 AM ET) feeds jobs.json from authorized sources only; Gmail summary 6:10 PM ET. No application is sent without Sam's approval. Secrets stay in Secure Vault, never in code.

## Roadmap
1 Requirements/architecture ✓ 2 Profile/resume ✓ 3 Search integrations (daily agent search; APIs added per source terms) 4 Matching ✓ 5 Documents ✓ 6 Tracking ✓ 7 Dashboard ✓ 8 Scheduling ✓ 9 Security/testing ✓ 10 Deployment: run locally or push to GitHub.

## Install
```bash
pip install fastapi uvicorn pytest
python3 hunter.py
uvicorn app.dashboard:app --reload
pytest -q
```
