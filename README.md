# ⛵ Longship Trading Co.

The cargo manifest system for a Viking trading fleet, and **your ship for SEC 460 DevSecOps**.

All quarter you will secure this app. Each week adds a new shield to its pipeline: a scan, a gate or a control. By Week 12 the Longship sails with a full DevSecOps pipeline that you built.

> **Training software.** Longship is built to be insecure. Run it only on your own machine or in GitHub Codespaces. Never deploy it to the internet.

## Launch it

**Option A: GitHub Codespaces (recommended).** Click **Code → Codespaces → Create codespace**. When it finishes building, run:

```bash
python app.py
```

Open the forwarded port 5000.

**Option B: your own machine** (Python 3.10+):

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest
python init_db.py
python app.py
```

Then browse to http://localhost:5000. Run the tests with `python -m pytest -q`.

## What's on board

| Area | What it does |
|---|---|
| `/login` | Crew sign in (try `sigrid` / `password123`) |
| `/search` | Search the cargo hold |
| `/crew/<id>` | Crew member profiles |
| `/harbor` | Check whether a port's harbor master is reachable |
| `/manifest/import` | Import a cargo manifest from another port |
| `/api/weather` | Sailing forecast from a weather provider |

## The ship's layout

```
Browser ──► Flask app (app.py) ──► SQLite (longship.db)
                 │
                 ├── config.py         settings and keys
                 ├── Dockerfile        container image
                 ├── deploy/k8s/       Kubernetes deployment
                 ├── deploy/terraform/ cloud infrastructure
                 └── .github/workflows CI pipeline
```

Use this diagram for your Week 2 threat model.
