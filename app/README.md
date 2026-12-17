# Kubernetes Bootcamp — Vatan Daily Tracker

A Flask + PostgreSQL sample application for practising Kubernetes deployment workflows. The refreshed interface is branded **Kubernetes Bootcamp** and **Vatan Daily Tracker**, with a daily **Goals & Reminders** view.

## What changed in this customized version

- Reworked the UI into a responsive, modern dark dashboard.
- Added goal completion, deletion, target dates, and reminder-time fields.
- Added automatic, backward-compatible PostgreSQL column migration for the existing `goals` table.
- Improved database error handling and health checks.
- Updated the container build and GitHub Actions workflow to use your Docker Hub username as a GitHub Actions secret.
- Added project and third-party attribution notes.

## Application stack

- Python / Flask
- PostgreSQL
- Docker
- Kubernetes Deployment, Service, Ingress, HPA and ConfigMap examples
- GitHub Actions image build and push

## Run locally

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

Open `http://localhost:8080`. The app creates the `goals` table if needed and adds the tracker columns when it connects to PostgreSQL.

## Build and run with Docker

```bash
docker build -t vatan-kubernetes-bootcamp:latest ./app
docker run --rm -p 8080:8080 \
  -e DB_USERNAME=goals_user \
  -e DB_PASSWORD='replace-me' \
  -e DB_HOST=host.docker.internal \
  -e DB_PORT=5432 \
  -e DB_NAME=goals_database \
  -e FLASK_SECRET_KEY='replace-with-a-long-random-secret' \
  vatan-kubernetes-bootcamp:latest
```

Use a database hostname reachable from the container in your environment; `host.docker.internal` is a local-development example.

## Kubernetes deployment notes

1. Install a PostgreSQL operator/database or provision PostgreSQL separately.
2. Create the database and credentials.
3. Create/update the database Secret and `tracker-app-secrets` Secret used by the Deployment. Do not commit real passwords or base64-encoded credentials:

```bash
kubectl create secret generic my-postgresql-credentials \\
  --from-literal=username='YOUR_DB_USER' \\
  --from-literal=password='YOUR_DB_PASSWORD' \\
  --dry-run=client -o yaml | kubectl apply -f -

kubectl create secret generic tracker-app-secrets \\
  --from-literal=flask-secret-key="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')" \\
  --dry-run=client -o yaml | kubectl apply -f -
```
4. Update the image in `app/deploy/deploy.yaml` or generate it from `app/tmpl/deploy.j2`.
5. Apply the manifests:

```bash
kubectl apply -f app/postgres-cluster.yaml
kubectl apply -f app/deploy/deploy.yaml
kubectl apply -f app/service.yaml
kubectl apply -f app/ingress.yaml
kubectl get pods,svc,ingress
```

Review the manifests before applying them. The sample ingress hostname, issuer email, storage settings, and database service name are placeholders and must be adapted to your cluster. The `health` endpoint now checks database connectivity, so configure readiness/liveness probes with that dependency in mind.

## GitHub Actions

Configure these repository secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN` (a Docker Hub access token, not your account password)

The workflow builds `app/`, pushes `kubernetes-bootcamp` tags to Docker Hub, and renders the deployment template. Ensure the repository's Actions `GITHUB_TOKEN` has contents write permission if you keep the optional manifest-commit step enabled.

## Important production considerations

- Set a strong `FLASK_SECRET_KEY` through a Kubernetes Secret.
- Use Kubernetes Secrets or an external secret manager for database credentials.
- Configure TLS, ingress hostnames, resource requests/limits, replicas and autoscaling for your environment.
- Add authentication and authorization before exposing a personal tracker publicly.
- Reminder date/time values are stored with each goal; this demo does not send push notifications, emails, or background reminder alerts.

## Attribution

This repository is a modified derivative of a project that was already present in the supplied archive. The supplied archive contained third-party code and references. The active application branding, image namespace, and ingress hostname in this refreshed version use your own placeholders (`YOUR_DOCKERHUB_USERNAME` and `tracker.example.com`). The original source attribution and licensing note are retained in `../THIRD_PARTY_NOTICES.md`; do not remove legally required notices. Replace placeholders with accounts and domains you control before deployment.


## Before first deployment

- Replace `YOUR_DOCKERHUB_USERNAME` with your own Docker Hub username.
- Replace `tracker.example.com` with a domain or subdomain you control.
- Replace `YOUR_EMAIL@example.com` with your email for Let's Encrypt certificate registration.
- Create GitHub repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`.
- Create the PostgreSQL and Flask application Kubernetes Secrets as described above.
- Install/configure Argo CD in the target cluster and point an Argo CD Application at your GitOps repository.


## K3s + Cloudflare + Argo CD deployment

Target hostname: `k8sbootcamp.vatan18.in`

### K3s assumptions

- K3s is installed and `kubectl` can reach the cluster.
- K3s default Traefik ingress controller remains enabled.
- Traefik is reachable on public TCP ports 80 and 443.
- A persistent-volume provisioner is available (K3s ships with local-path-provisioner by default).
- Install the CloudNativePG operator and cert-manager before syncing the application. The database cluster custom resource and cert-manager issuer require their CRDs to exist first.

### Cloudflare DNS

Create an `A` record:
- Name: `k8sbootcamp`
- IPv4 address: your K3s node's public IP (or the public IP of the load balancer in front of K3s)
- Initially set Proxy status to **DNS only** (grey cloud) while issuing the first Let's Encrypt HTTP-01 certificate.
- Ensure inbound TCP 80 and 443 reach Traefik.

After HTTPS is issued and verified, Cloudflare proxy can be evaluated. If you enable it, use Full (strict) SSL/TLS mode.

### Create secrets outside Git

```bash
kubectl create secret generic my-postgresql-credentials \\
  --namespace default \\
  --from-literal=username='goals_user' \\
  --from-literal=password='REPLACE_WITH_A_LONG_RANDOM_DATABASE_PASSWORD'

kubectl create secret generic tracker-app-secrets \\
  --namespace default \\
  --from-literal=flask-secret-key="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
```

Do not commit these Secret values to Git.

### Install prerequisites

Install the CloudNativePG operator and cert-manager using their current official installation instructions. Confirm their CRDs/controllers are ready before proceeding. Keep K3s Traefik enabled; the Ingress uses `ingressClassName: traefik`.

### GitOps bootstrap

1. Replace `YOUR_GITHUB_USERNAME/YOUR_REPOSITORY` in `argocd/application.yaml`.
2. Install Argo CD in the cluster and connect it to your GitHub repository.
3. Apply `argocd/application.yaml` after the prerequisites and Secrets are ready:

```bash
kubectl apply -f argocd/application.yaml
```

Argo CD watches `app/deploy`. It manages the PostgreSQL Cluster custom resource and the application Deployment, Service, ClusterIssuer and Ingress. The GitHub Actions workflow builds/pushes a SHA-tagged image and commits the updated deployment manifest; Argo CD then syncs it.

### GitHub repository secrets

- `DOCKERHUB_USERNAME`: your Docker Hub username
- `DOCKERHUB_TOKEN`: Docker Hub access token with write permission

Enable Actions read/write access for repository contents so the workflow can commit the updated manifest.

### Verify

```bash
kubectl get pods,svc,ingress
kubectl get cluster -n default
kubectl get certificate -n default
kubectl -n argocd get applications
kubectl describe certificate vatan-daily-tracker-tls
```

Open `https://k8sbootcamp.vatan18.in` after DNS and certificate issuance complete.

### Important

The GitOps manifest deliberately contains no Kubernetes Secret data. The database and Flask Secrets must exist before Argo CD syncs the application. The sample PostgreSQL configuration uses one database instance for a learning/bootcamp deployment, not high availability.
