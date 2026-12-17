# Vatan18 Bootcamp Document Library

Add your learning materials to the matching folder below. Supported formats: PDF, DOC, DOCX, Markdown, TXT, PPT, PPTX, XLSX and ZIP.

## Document folders

1. `app/resources/kubernetes-internals/` — Kubernetes Internals Deep Dive
2. `app/resources/gitops-project/` — GitOps Project: K3s + Argo CD + Cloudflare Tunnel + GitHub Actions
3. `app/resources/cks/` — Certified Kubernetes Security Specialist (CKS)

## How to publish a document

1. Copy your document into the relevant folder.
2. Commit and push the change to `main`.
3. Create a version tag (for example `v1.0.2`) to run the existing image build workflow.
4. GitHub Actions builds and pushes the updated application image. Argo CD syncs the updated manifests from Git.

The Bootcamp home page (`/`) automatically lists supported documents found in these folders. The Daily Tracker remains available at `/tracker`.

Do not place passwords, Kubernetes Secrets, private keys or other credentials in these folders.

© Vatan18. All rights reserved.
