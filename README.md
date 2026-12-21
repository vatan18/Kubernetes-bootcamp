# Vatan18 Kubernetes Engineering Bootcamp

**Learn · Build · Secure · Ship**

A practical learning platform with three guided tracks, downloadable field guides, visual walkthroughs, hands-on labs and a Flask/PostgreSQL daily tracker.

## Learning paths

| Path | Modules | Focus |
|---|---:|---|
| [Kubernetes Internals](https://k8sbootcamp.vatan18.in/learn/kubernetes-internals) | 21 | Architecture, API, control loops, Pods, workloads, scheduling, networking, storage, security and operations |
| [GitOps Engineering Project](https://k8sbootcamp.vatan18.in/learn/gitops-project) | 11 | K3s, Flask/PostgreSQL, Docker Hub, GitHub Actions, Argo CD, Traefik and Cloudflare Tunnel |
| [CKS Security Practice](https://k8sbootcamp.vatan18.in/learn/cks) | 11 | RBAC, ServiceAccounts, Pod Security, host hardening, network controls, supply chain and runtime investigation |

Each module includes a plain-language explanation, key ideas, a practical lab and example commands. The Kubernetes Internals path includes CRI, CNI and CSI as part of a wider curriculum—not as the only topics.

## Website features

- Responsive Vatan18 learning hub with animated visual elements.
- Dedicated learning page for each of the three tracks.
- Interactive Pod-startup, GitOps-release and security-layer diagrams.
- Searchable module lists and copyable command examples.
- Official documentation links alongside the learning material.
- Downloadable DOCX guides discovered from `app/resources/`.
- Existing Daily Tracker at `/tracker`.

## Repository structure

```text
Kubernetes-bootcamp/
├── .github/workflows/
│   └── build-push-image.yaml
├── app/
│   ├── app.py
│   ├── learning_content.py
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── templates/
│   │   ├── bootcamp.html
│   │   ├── learning_path.html
│   │   └── index.html
│   ├── static/
│   │   ├── css/bootcamp.css
│   │   └── js/bootcamp.js
│   ├── resources/
│   │   ├── kubernetes-internals/
│   │   ├── gitops-project/
│   │   └── cks/
│   ├── deploy/
│   └── tmpl/
├── argocd/
├── DOCUMENT_LIBRARY.md
└── THIRD_PARTY_NOTICES.md
```

## Local development

From the `app/` directory:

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

Open `http://localhost:8080`.

The learning pages can be opened directly:

- `/learn/kubernetes-internals`
- `/learn/gitops-project`
- `/learn/cks`

The landing page is `/`; the existing daily tracker remains `/tracker`.

## Docker

From the repository root:

```bash
docker build -t vatan18/kubernetes-bootcamp:dev ./app
docker run --rm -p 8080:8080 \
  -e DB_USERNAME=goals_user \
  -e DB_PASSWORD='replace-me' \
  -e DB_HOST=host.docker.internal \
  -e DB_PORT=5432 \
  -e DB_NAME=goals_database \
  -e FLASK_SECRET_KEY='replace-with-a-long-random-secret' \
  vatan18/kubernetes-bootcamp:dev
```

Use a database hostname reachable from the container in your environment.

## Documents

Place learning documents in the matching folder:

- `app/resources/kubernetes-internals/`
- `app/resources/gitops-project/`
- `app/resources/cks/`

The home page and each learning path discover supported documents from these folders at runtime. Rebuild and deploy the image after adding or updating documents.

## GitOps release flow

The GitHub Actions workflow is tag-triggered (`v*.*.*`) or can be run manually with a release tag:

1. Build the Flask application image.
2. Push the versioned image to Docker Hub.
3. Render `app/tmpl/deploy.j2` with the new image tag.
4. Commit the updated `app/deploy/deploy.yaml` to `main`.
5. Argo CD observes the Git change and reconciles the Kubernetes resources.

Required GitHub repository secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Never put real Kubernetes Secret values, Cloudflare Tunnel tokens, database passwords or private keys in Git.

## Kubernetes curriculum references

The Kubernetes Internals path is organized around the official Kubernetes documentation:

- [Concepts](https://kubernetes.io/docs/concepts/)
- [Cluster architecture](https://kubernetes.io/docs/concepts/architecture/)
- [Components](https://kubernetes.io/docs/concepts/overview/components/)
- [Pods](https://kubernetes.io/docs/concepts/workloads/pods/)
- [Workloads](https://kubernetes.io/docs/concepts/workloads/)
- [Services and networking](https://kubernetes.io/docs/concepts/services-networking/)
- [Storage](https://kubernetes.io/docs/concepts/storage/)
- [Configuration](https://kubernetes.io/docs/concepts/configuration/)
- [Security](https://kubernetes.io/docs/concepts/security/)
- [Scheduling and eviction](https://kubernetes.io/docs/concepts/scheduling-eviction/)
- [Resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
- [Monitoring, logging and debugging](https://kubernetes.io/docs/tasks/debug/)

Distribution- and provider-specific behavior (K3s, EKS, GKE, AKS, CNI and CSI drivers) should always be checked against the relevant versioned vendor documentation.

## Deployment notes

The refreshed pages are served by the existing Flask application. The Dockerfile already copies the application directory, so the new Python curriculum data, templates, CSS and JavaScript are included in the image build.

Before releasing:

```bash
python -m compileall app
```

Then build, tag and push a new image using the repository's existing release workflow. Review the generated deployment manifest and confirm Argo CD reports the expected revision as Synced and Healthy.

## Attribution and licensing

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The supplied archive did not contain an upstream license file, so verify the original source and licensing terms before redistributing derivative code.
