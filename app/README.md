# Vatan18 Bootcamp Web Application

Flask application serving the Vatan18 learning hub, guided learning paths, document downloads and the PostgreSQL-backed Daily Tracker.

## Routes

| Route | Purpose |
|---|---|
| `/` | Vatan18 learning hub and three learning tracks |
| `/learn/kubernetes-internals` | 21-module Kubernetes curriculum |
| `/learn/gitops-project` | 11-module GitOps project walkthrough |
| `/learn/cks` | 11-module CKS security practice path |
| `/resources/<category>/<filename>` | Download a document from the matching resource folder |
| `/tracker` | Daily goals and reminders |
| `/health` | Database-aware health endpoint |

## Learning content

The learning curriculum is maintained in `learning_content.py`. Each module contains a summary, key points, a practical lab and example commands. The learning pages use the official Kubernetes documentation as their primary conceptual reference and link to official product documentation for K3s, Argo CD, GitHub Actions and Cloudflare Tunnel.

## Documents

Add documents to:

- `resources/kubernetes-internals/`
- `resources/gitops-project/`
- `resources/cks/`

The resource library automatically lists supported files in the home page and the matching learning path. Documents are served as downloads.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export DB_USERNAME=goals_user
export DB_PASSWORD='replace-me'
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=goals_database
export FLASK_SECRET_KEY='replace-with-a-long-random-secret'

python app.py
```

The learning pages do not require a database connection. The Daily Tracker uses PostgreSQL.

## Build

From the repository root:

```bash
docker build -t vatan18/kubernetes-bootcamp:dev ./app
```

The Dockerfile copies the complete `app/` directory, including `learning_content.py`, templates, static assets and resources.
