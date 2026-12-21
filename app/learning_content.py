"""Structured Vatan18 Bootcamp learning paths.

Explanations are intentionally beginner-friendly. Kubernetes concepts are aligned
with the official Kubernetes documentation; project-specific steps follow the
repository's GitOps and CKS field guides.
"""

LEARNING_PATHS = {
    "kubernetes-internals": {
        "number": "01",
        "eyebrow": "Understand the platform",
        "title": "Kubernetes Internals",
        "short_title": "Kubernetes Internals Deep Dive",
        "subtitle": "From kubectl apply to a healthy application — understand every moving part, one clear step at a time.",
        "description": "A practical journey through Kubernetes architecture, API objects, controllers, scheduling, networking, storage, security and operations. CRI, CNI and CSI are included as important building blocks, not the whole story.",
        "level": "Beginner → Intermediate",
        "duration": "21 learning modules",
        "accent": "mint",
        "icon": "☸",
        "document_category": "kubernetes-internals",
        "modules": [
            {
                "title": "Kubernetes mental model",
                "tag": "FOUNDATION",
                "summary": "Kubernetes is a system that keeps checking your desired state and works to make the real cluster match it.",
                "points": ["You describe what you want in YAML or through the API.", "The API server accepts and validates the request.", "Controllers keep comparing desired state with current state.", "Kubernetes is a set of cooperating control loops, not one giant script."],
                "lab": "Create a namespace and inspect the objects Kubernetes stores.",
                "command": "kubectl create namespace learning\nkubectl get namespaces\nkubectl api-resources | head"
            },
            {
                "title": "Cluster architecture and components",
                "tag": "CONTROL PLANE",
                "summary": "A cluster has a control plane that makes decisions and worker nodes that run application Pods.",
                "points": ["kube-apiserver is the front door for Kubernetes API requests.", "etcd stores the cluster's state.", "kube-scheduler chooses a node for each unscheduled Pod.", "kube-controller-manager runs controllers; kubelet and the container runtime work on nodes.", "kube-proxy is common but optional when a CNI provides Service handling."],
                "lab": "Map the components in your K3s node and identify which processes are managed by K3s.",
                "command": "kubectl get nodes -o wide\nkubectl get pods -n kube-system -o wide\nsudo systemctl status k3s --no-pager"
            },
            {
                "title": "Kubernetes API, objects and YAML",
                "tag": "API",
                "summary": "Everything you manage is an API object with metadata, a desired specification and observed status.",
                "points": ["apiVersion and kind tell Kubernetes what object you are describing.", "metadata carries the name, namespace, labels and annotations.", "spec is the desired configuration; status reports what Kubernetes observes.", "Labels group objects; selectors connect controllers and Services to Pods.", "Use declarative files so changes can be reviewed and repeated."],
                "lab": "Create a labelled Pod, inspect it as YAML, then select it by label.",
                "command": "kubectl get pod -n default -o yaml\nkubectl get pods -l app=demo --show-labels\nkubectl explain deployment.spec"
            },
            {
                "title": "etcd and cluster state",
                "tag": "CONTROL PLANE",
                "summary": "etcd is the consistent key-value store that holds Kubernetes API data. Protecting it means protecting the cluster's memory.",
                "points": ["The API server reads and writes cluster objects through etcd.", "A healthy etcd quorum is important for a highly available control plane.", "Backups and tested restore procedures are essential for self-managed control planes.", "Do not edit etcd data directly; use the Kubernetes API."],
                "lab": "Review the K3s service and learn where its datastore is configured. Do not modify the datastore during this lab.",
                "command": "sudo systemctl status k3s\nsudo journalctl -u k3s -n 80 --no-pager\nkubectl get componentstatuses 2>/dev/null || true"
            },
            {
                "title": "Control loops, controllers and reconciliation",
                "tag": "HOW K8S THINKS",
                "summary": "A controller watches objects and takes action when the actual state does not match the desired state.",
                "points": ["A Deployment controller creates or updates ReplicaSets.", "A ReplicaSet controller creates replacement Pods when replicas are missing.", "Controllers retry; they do not rely on a one-time command.", "This is the same idea behind GitOps reconciliation with Argo CD."],
                "lab": "Delete one Pod managed by a Deployment and watch its controller create a replacement.",
                "command": "kubectl get deploy,rs,pods -n learning\nkubectl delete pod <pod-name> -n learning\nkubectl get pods -n learning -w"
            },
            {
                "title": "Pods and the Pod lifecycle",
                "tag": "WORKLOADS",
                "summary": "A Pod is the smallest deployable unit. It wraps one or more closely related containers that share networking and can share volumes.",
                "points": ["Pods are temporary; controllers replace them rather than repairing a failed Pod object.", "A Pod has a shared network identity and localhost between its containers.", "Init containers run before application containers; sidecars support the main app.", "Common phases include Pending, Running, Succeeded and Failed; Ready is a condition."],
                "lab": "Deploy a simple Pod and inspect its events, conditions and container state.",
                "command": "kubectl get pods -n learning -o wide\nkubectl describe pod <pod-name> -n learning\nkubectl get pod <pod-name> -n learning -o yaml"
            },
            {
                "title": "Workloads: Deployments, ReplicaSets and rollouts",
                "tag": "WORKLOADS",
                "summary": "Use workload controllers to keep the right number of Pods running and release new versions safely.",
                "points": ["Deployment is the usual choice for stateless applications.", "ReplicaSet maintains the requested number of matching Pods.", "Rolling updates replace old Pods gradually; rollout history supports rollback.", "DaemonSet runs a Pod on selected nodes; Job and CronJob run finite work."],
                "lab": "Scale a Deployment, change its image, watch the rollout and roll back.",
                "command": "kubectl scale deployment web --replicas=3 -n learning\nkubectl rollout status deployment/web -n learning\nkubectl rollout history deployment/web -n learning\nkubectl rollout undo deployment/web -n learning"
            },
            {
                "title": "Stateful workloads and batch jobs",
                "tag": "WORKLOADS",
                "summary": "Some applications need stable identities, ordered startup or work that finishes instead of serving forever.",
                "points": ["StatefulSet gives Pods stable names and stable volume associations.", "Headless Services are often used for StatefulSet network identity.", "Jobs run tasks to completion; CronJobs create Jobs on a schedule.", "A database on one local node is not automatically highly available."],
                "lab": "Compare a Deployment and StatefulSet manifest; run a small Job and inspect completion.",
                "command": "kubectl get statefulsets,jobs,cronjobs -A\nkubectl describe statefulset <name> -n <namespace>\nkubectl get pvc -A"
            },
            {
                "title": "Scheduling, requests, limits and node placement",
                "tag": "SCHEDULING",
                "summary": "The scheduler selects a suitable node using resource requests and placement rules. The kubelet then runs the Pod there.",
                "points": ["Requests help the scheduler decide where a Pod fits.", "Limits cap CPU and memory use; memory limit breaches can cause OOMKilled.", "Node selectors, affinity and topology spread guide placement.", "Taints repel Pods; tolerations allow matching Pods onto tainted nodes.", "Pending Pods often point to insufficient resources or unsatisfied constraints."],
                "lab": "Set CPU/memory requests and limits, then inspect scheduling events.",
                "command": "kubectl describe pod <pod-name> -n <namespace>\nkubectl top nodes\nkubectl top pods -A\nkubectl describe nodes"
            },
            {
                "title": "Health checks and container lifecycle",
                "tag": "RELIABILITY",
                "summary": "Probes tell Kubernetes whether a container has started, is alive and is ready to receive traffic.",
                "points": ["Startup probes give slow-starting applications time to initialize.", "Liveness probes detect a container that should be restarted.", "Readiness probes control whether a Pod receives Service traffic.", "Lifecycle hooks and termination grace periods help applications shut down cleanly."],
                "lab": "Add readiness and liveness probes to a web Deployment and observe endpoint changes.",
                "command": "kubectl describe pod <pod-name> -n <namespace>\nkubectl get endpointslices -n <namespace>\nkubectl get events -n <namespace> --sort-by=.lastTimestamp"
            },
            {
                "title": "Configuration, ConfigMaps and Secrets",
                "tag": "CONFIGURATION",
                "summary": "Keep environment-specific settings outside the image. Use ConfigMaps for ordinary settings and Secrets for confidential values.",
                "points": ["ConfigMaps can be injected as environment variables or mounted files.", "Secrets are intended for sensitive data, but base64 is not encryption.", "Restrict Secret access with RBAC and enable encryption at rest where appropriate.", "Changing a mounted configuration may need an application reload or Pod restart."],
                "lab": "Create a ConfigMap and Secret, mount them into a test Pod and inspect the environment.",
                "command": "kubectl create configmap app-settings --from-literal=MODE=learning -n learning\nkubectl create secret generic app-secret --from-literal=token=replace-me -n learning\nkubectl describe configmap app-settings -n learning"
            },
            {
                "title": "Services, DNS and service discovery",
                "tag": "NETWORKING",
                "summary": "Pods can be replaced and receive new IPs. A Service gives a stable name and virtual address for a group of matching Pods.",
                "points": ["ClusterIP is the common internal Service type.", "NodePort exposes a port on cluster nodes; LoadBalancer asks an integration for an external load balancer.", "CoreDNS resolves Service names such as service.namespace.svc.cluster.local.", "EndpointSlices record the backend Pod addresses selected for a Service."],
                "lab": "Expose a Deployment with a ClusterIP Service and call it from a temporary client Pod.",
                "command": "kubectl get svc,endpointslices -n learning\nkubectl get pods -o wide -n learning\nkubectl run netcheck --image=busybox:1.36 --restart=Never -n learning -- nslookup kubernetes.default"
            },
            {
                "title": "Ingress, Gateway API and external traffic",
                "tag": "NETWORKING",
                "summary": "Ingress and Gateway API provide HTTP routing into a cluster. They need a controller or Gateway implementation to do the actual work.",
                "points": ["Ingress describes host and path rules; an Ingress controller implements them.", "TLS certificates are commonly attached to an Ingress or Gateway listener.", "Gateway API provides role-oriented, more expressive routing resources.", "In this project, K3s Traefik receives traffic and routes the hostname to the Flask Service."],
                "lab": "Trace a request from the hostname to Traefik, the Ingress rule, Service and Pod.",
                "command": "kubectl get ingress -A\nkubectl describe ingress vatan-tracker -n vatan-poc\nkubectl get svc,pods -n kube-system"
            },
            {
                "title": "Network model, CNI and NetworkPolicy",
                "tag": "NETWORKING",
                "summary": "CNI plugins configure Pod networking. NetworkPolicy describes which Pod traffic should be allowed when the network plugin enforces it.",
                "points": ["Each Pod gets its own IP and containers in a Pod share its network namespace.", "A CNI plugin wires interfaces, routes and IP allocation; implementations differ.", "Overlay networks wrap packets (for example VXLAN); routed networks use the underlay; eBPF can implement fast datapaths.", "NetworkPolicy is not enforced by every CNI; verify the policy engine in your distribution.", "K3s bundles Flannel for Pod networking and an embedded kube-router network-policy controller by default; custom CNI setups may change this."],
                "lab": "Inspect Pod IPs and CNI components. If your CNI supports NetworkPolicy, test a default-deny policy in a disposable namespace.",
                "command": "kubectl get pods -A -o wide\nkubectl get networkpolicy -A\nsudo ls -lah /run/flannel/ 2>/dev/null || true"
            },
            {
                "title": "Storage: Volumes, PV, PVC and StorageClass",
                "tag": "STORAGE",
                "summary": "A PVC is an application's request for storage. Kubernetes binds it to a PV, often provisioned dynamically by a StorageClass.",
                "points": ["An ephemeral volume follows the Pod lifecycle; persistent storage has an independent lifecycle.", "PVC requests capacity and access mode; PV represents the provisioned storage.", "StorageClass describes how storage should be created.", "local-path is convenient for a single-node K3s lab but is node-local and not a backup."],
                "lab": "Trace the PostgreSQL PVC from claim to PV and StorageClass in this bootcamp project.",
                "command": "kubectl get pvc,pv -A\nkubectl get storageclass\nkubectl describe pvc postgres-data -n vatan-poc"
            },
            {
                "title": "CSI, snapshots and data protection",
                "tag": "STORAGE",
                "summary": "CSI is the standard interface that lets storage vendors provide drivers for provisioning, attaching and mounting volumes.",
                "points": ["CSI separates Kubernetes storage APIs from vendor-specific storage implementation.", "A CSI driver may have controller and node components.", "Snapshots require compatible CSI support and snapshot components.", "A snapshot is not a complete backup plan until restore is tested."],
                "lab": "Identify the provisioner behind your StorageClass and document a safe backup/restore plan for PostgreSQL.",
                "command": "kubectl get csidrivers\nkubectl get pods -A | grep -i csi\nkubectl get volumesnapshotclass 2>/dev/null || true"
            },
            {
                "title": "CRI and container runtime internals",
                "tag": "NODE RUNTIME",
                "summary": "CRI is the API between kubelet and a container runtime such as containerd or CRI-O. The runtime creates and manages containers.",
                "points": ["The runtime pulls images, creates Pod sandboxes and starts containers.", "OCI images define a portable image format; OCI runtimes such as runc create isolated processes.", "Linux namespaces isolate views; cgroups account for and limit resources.", "Docker-built images can run on containerd; Docker Engine is not required on the node.", "Use crictl and runtime logs when Kubernetes-level inspection is not enough."],
                "lab": "Inspect the runtime reported by a Pod and compare kubectl output with crictl on the node.",
                "command": "kubectl describe pod <pod-name> -n <namespace> | grep -i runtime\nsudo crictl ps\nsudo crictl pods\nsudo crictl images"
            },
            {
                "title": "Security: RBAC, ServiceAccounts and Pod Security",
                "tag": "SECURITY",
                "summary": "Kubernetes security starts with identity and least privilege, then adds admission controls and safer Pod settings.",
                "points": ["Authentication identifies the caller; authorization decides what they can do.", "RBAC uses Roles/ClusterRoles and RoleBindings/ClusterRoleBindings.", "ServiceAccounts provide identities to workloads; avoid broad default permissions.", "Pod Security Standards define Privileged, Baseline and Restricted profiles.", "Use non-root users, drop capabilities, seccomp and read-only filesystems where practical."],
                "lab": "Create a read-only ServiceAccount and check what it can do with kubectl auth can-i.",
                "command": "kubectl auth can-i get pods --as=system:serviceaccount:learning:viewer -n learning\nkubectl get role,rolebinding -n learning\nkubectl get namespace --show-labels"
            },
            {
                "title": "Admission, policies and extensibility",
                "tag": "PLATFORM",
                "summary": "Admission controllers can validate or change API requests before objects are stored. CRDs let platforms add new API types.",
                "points": ["Admission runs after authentication and authorization for write requests.", "Mutating admission can add defaults; validating admission can reject unsafe objects.", "CRDs extend the Kubernetes API with custom resource types.", "Operators combine custom resources with controllers to automate application operations."],
                "lab": "Inspect installed CRDs in K3s and identify which operator owns a custom resource.",
                "command": "kubectl get crds\nkubectl api-resources\nkubectl get validatingwebhookconfigurations,mutatingwebhookconfigurations"
            },
            {
                "title": "Observability, troubleshooting and cluster operations",
                "tag": "OPERATIONS",
                "summary": "Use events, logs, metrics and traces together. Start with the failing layer and follow the request or Pod lifecycle.",
                "points": ["Events explain scheduling, image-pull, mount and probe failures.", "Logs show what the process reported; metrics show trends and saturation.", "Metrics Server supports resource metrics; Prometheus/Grafana are common broader observability tools.", "Use ephemeral containers for debugging when a container image lacks tools.", "Check node, DNS, CNI, Service endpoints and application health as separate layers."],
                "lab": "Troubleshoot a deliberately broken image, readiness probe or Service selector in a test namespace.",
                "command": "kubectl get events -A --sort-by=.lastTimestamp\nkubectl logs <pod-name> -n <namespace> --previous\nkubectl describe node <node-name>\nkubectl get pods,svc,endpointslices -A"
            },
            {
                "title": "Autoscaling, availability and upgrades",
                "tag": "OPERATIONS",
                "summary": "Keep applications available under change and load by combining replicas, disruption budgets, autoscaling and careful upgrades.",
                "points": ["HPA changes replica counts using observed metrics; metrics must be available.", "PodDisruptionBudget limits voluntary disruptions for selected workloads.", "Readiness, multiple replicas and rolling updates reduce service interruption.", "Cluster upgrades need version-skew checks, backups and a rollback/recovery plan.", "A single-node lab is useful for learning but does not provide node-level high availability."],
                "lab": "Review an HPA example and design a rollout checklist for your Vatan18 application.",
                "command": "kubectl get hpa,pdb -A\nkubectl rollout status deployment/vatan-tracker -n vatan-poc\nkubectl get nodes"
            },
        ],
        "sources": [
            ("Kubernetes concepts overview", "https://kubernetes.io/docs/concepts/"),
            ("Cluster architecture", "https://kubernetes.io/docs/concepts/architecture/"),
            ("Kubernetes components", "https://kubernetes.io/docs/concepts/overview/components/"),
            ("Container runtimes and CRI", "https://kubernetes.io/docs/setup/production-environment/container-runtimes/"),
            ("Network plugins and CNI", "https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/"),
            ("CSI volumes", "https://kubernetes.io/docs/concepts/storage/volumes/#csi"),
            ("Pods", "https://kubernetes.io/docs/concepts/workloads/pods/"),
            ("Workloads", "https://kubernetes.io/docs/concepts/workloads/"),
            ("Services and networking", "https://kubernetes.io/docs/concepts/services-networking/"),
            ("Storage", "https://kubernetes.io/docs/concepts/storage/"),
            ("Configuration", "https://kubernetes.io/docs/concepts/configuration/"),
            ("Security", "https://kubernetes.io/docs/concepts/security/"),
            ("Scheduling and eviction", "https://kubernetes.io/docs/concepts/scheduling-eviction/"),
            ("Resource management", "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/"),
            ("Monitoring, logging and debugging", "https://kubernetes.io/docs/tasks/debug/"),
            ("Kubernetes tasks", "https://kubernetes.io/docs/tasks/"),
        ],
    },
    "gitops-project": {
        "number": "02",
        "eyebrow": "Build and ship a real platform",
        "title": "GitOps Engineering Project",
        "short_title": "K3s + GitHub Actions + Argo CD + Cloudflare Tunnel",
        "subtitle": "Follow a real change from a Git tag to a running application on your K3s cluster.",
        "description": "A practical implementation guide based on this repository: Flask and PostgreSQL, Docker Hub, tag-based GitHub Actions, Argo CD reconciliation, Traefik ingress and Cloudflare Tunnel.",
        "level": "Beginner → Intermediate",
        "duration": "11 project modules",
        "accent": "blue",
        "icon": "⇄",
        "document_category": "gitops-project",
        "modules": [
            {"title":"Architecture and GitOps principles","tag":"DESIGN","summary":"Git is the source of truth for declarative application configuration. CI builds the image; Argo CD deploys the declared state.","points":["Separate build from deployment: CI creates an artifact, GitOps changes desired state.","The repository records the image version and Kubernetes manifests.","Argo CD compares Git with the live cluster and reconciles drift.","A healthy application and a synced application are related but different signals."],"lab":"Draw the request path and deployment path for the Vatan18 project.","command":"kubectl get applications -n argocd\nkubectl get pods,svc,ingress -n vatan-poc"},
            {"title":"Repository tour and application structure","tag":"SOURCE","summary":"Understand where the Flask app, templates, resources, manifests and workflow live before changing anything.","points":["app/app.py contains Flask routes, resource discovery and PostgreSQL logic.","app/templates contains the Bootcamp landing page and tracker page.","app/resources stores the three downloadable learning guides.","app/deploy contains the manifests Argo CD watches; .github/workflows builds and updates the image."],"lab":"Trace the home route, resource download route, tracker route and Docker build context.","command":"find app -maxdepth 4 -type f | sort\nsed -n '1,220p' app/app.py"},
            {"title":"K3s cluster setup and validation","tag":"CLUSTER","summary":"K3s packages Kubernetes into a lightweight distribution that is easy to run on a laptop or small server.","points":["Validate the node, kube-system pods, Traefik and StorageClass before deploying apps.","K3s includes useful defaults such as containerd, Flannel, CoreDNS, local-path storage and Traefik unless changed.","Single-node local-path storage is node-local; it is not replicated storage.","Keep kubectl context and kubeconfig permissions safe."],"lab":"Inspect the current K3s node, system pods, ingress service and default StorageClass.","command":"kubectl get nodes -o wide\nkubectl get pods -n kube-system -o wide\nkubectl get svc -n kube-system\nkubectl get storageclass"},
            {"title":"Deploy Flask and PostgreSQL","tag":"APPLICATION","summary":"The web Deployment runs Flask; a ClusterIP Service gives it a stable in-cluster endpoint; PostgreSQL stores tracker data.","points":["Use Secrets for database credentials and the Flask secret key; do not commit real values.","Use a PVC for database persistence and inspect its StorageClass and binding.","Readiness and liveness probes should test the app's real health behavior.","Keep resource requests and limits realistic for the host."],"lab":"Trace vatan-tracker Service → selected Pod and postgres Service → PostgreSQL Pod/PVC.","command":"kubectl get deploy,pods,svc,pvc -n vatan-poc\nkubectl describe deployment vatan-tracker -n vatan-poc\nkubectl logs deployment/vatan-tracker -n vatan-poc"},
            {"title":"Tag-based GitHub Actions CI","tag":"CI","summary":"A release tag triggers a workflow that builds the image, pushes it to Docker Hub and updates the GitOps manifest.","points":["The workflow validates a semantic version tag such as v1.0.5 and derives image tag 1.0.5.","Docker Hub credentials are stored as repository Actions secrets.","The workflow builds from app/ and pushes versioned and latest tags.","The workflow renders app/tmpl/deploy.j2 and commits the generated deployment manifest to main."],"lab":"Review the workflow trigger and confirm required repository secrets without printing their values.","command":"git tag --list\nsed -n '1,240p' .github/workflows/build-push-image.yaml\ngit show --stat --oneline HEAD"},
            {"title":"Container image design and release safety","tag":"SUPPLY CHAIN","summary":"A container image is the packaged application artifact. Use immutable release tags and know exactly what is running.","points":["Build once and promote the same image through environments where possible.","Use explicit version tags or digests; avoid relying only on latest.","Keep the Docker build context small and exclude secrets and local artifacts.","Scan dependencies and images, and preserve provenance for production releases."],"lab":"Compare the tag in the Deployment with the image currently running in the Pod.","command":"kubectl get deployment vatan-tracker -n vatan-poc -o jsonpath='{.spec.template.spec.containers[0].image}{\"\\n\"}'\nkubectl get pods -n vatan-poc -o jsonpath='{range .items[*]}{.metadata.name}{\"  \"}{.status.containerStatuses[0].imageID}{\"\\n\"}{end}'"},
            {"title":"Argo CD: Application, sync and health","tag":"GITOPS","summary":"Argo CD watches a Git path and continuously compares its manifests with resources in the destination cluster.","points":["Application source defines repoURL, targetRevision and path.","Destination defines the Kubernetes API server and namespace.","Synced means the live objects match the desired manifests; Healthy describes resource health.","Automated sync, prune and self-heal change the cluster according to policy—review destructive changes first."],"lab":"Inspect the Application source, destination, conditions, resources and sync history.","command":"kubectl get applications -n argocd\nkubectl describe application trqacker-app -n argocd\nargocd app get trqacker-app"},
            {"title":"Traefik, Services and Ingress","tag":"EDGE","summary":"Traefik receives HTTP traffic and applies the Ingress host/path rule to send it to the Flask Service.","points":["The Ingress host must match the browser Host header.","The backend Service port must match the Ingress backend port.","A 404 often means no matching route; a 502/503 often means backend reachability or endpoint issues.","Check the actual LoadBalancer IP instead of relying on an old address."],"lab":"Follow one request from the browser hostname to Ingress, Service and Pod.","command":"kubectl get ingress -A\nkubectl describe ingress vatan-tracker -n vatan-poc\nkubectl get svc,endpointslices -n vatan-poc\ncurl -i -H 'Host: k8sbootcamp.vatan18.in' http://<TRAEFIK-IP>/"},
            {"title":"Cloudflare Tunnel and public hostname","tag":"CONNECTIVITY","summary":"Cloudflare Tunnel creates outbound connectivity from cloudflared to Cloudflare. It can publish a private origin without router port forwarding.","points":["The tunnel connector must be online and associated with the intended tunnel.","The public hostname route maps the hostname to the internal origin, such as http://<Traefik-IP>:80.","Public DNS, local /etc/hosts, tunnel health and origin reachability are separate checks.","Cloudflare Access can add an identity-aware gate to administrative interfaces."],"lab":"Verify the tunnel connector and hostname route; test the origin locally before testing public DNS.","command":"sudo systemctl status cloudflared --no-pager\ncloudflared tunnel info tracker\ncurl -I -H 'Host: k8sbootcamp.vatan18.in' http://<TRAEFIK-IP>/\ndig @1.1.1.1 +short k8sbootcamp.vatan18.in"},
            {"title":"Release, rollback and troubleshooting","tag":"OPERATIONS","summary":"A reliable release has a known image, a reviewed manifest change, observable rollout and a tested recovery path.","points":["Check Git tag, Actions run, image tag, GitOps commit and Argo CD sync in order.","Use kubectl rollout status and inspect events/logs when a rollout stalls.","Rollback by reverting the Git manifest to a known image version, then let Argo CD reconcile.","Back up PostgreSQL data separately; rolling back an app image does not roll back database contents."],"lab":"Write a rollback runbook for a failed Vatan18 release without deleting persistent data.","command":"kubectl rollout status deployment/vatan-tracker -n vatan-poc\nkubectl rollout history deployment/vatan-tracker -n vatan-poc\nkubectl get events -n vatan-poc --sort-by=.lastTimestamp"},
            {"title":"Security, operations and maintenance","tag":"OPERATIONS","summary":"Keep the platform maintainable: protect credentials, control access, monitor health and document changes.","points":["Do not commit Kubernetes Secret values, tunnel tokens or private keys.","Restrict Argo CD admin access; use SSO or Cloudflare Access for external access.","Pin and update dependencies, container base images and cluster components deliberately.","Document backups, restore tests, DNS ownership, TLS renewal and incident steps."],"lab":"Run a repository secret scan and review the access path to Argo CD.","command":"git status --short\ngit grep -n -I -E 'password:|token:|private_key|BEGIN .*PRIVATE KEY' -- ':!*.md' || true\nkubectl get role,rolebinding -A"},
        ],
        "sources": [
            ("K3s documentation", "https://docs.k3s.io/"),
            ("K3s networking services and policy controller", "https://docs.k3s.io/networking/networking-services"),
            ("K3s Flannel and custom CNI options", "https://docs.k3s.io/networking/basic-network-options"),
            ("K3s networking", "https://docs.k3s.io/networking"),
            ("Argo CD user guide", "https://argo-cd.readthedocs.io/en/stable/user-guide/"),
            ("Argo CD automated sync", "https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/"),
            ("GitHub Actions documentation", "https://docs.github.com/en/actions"),
            ("Docker build documentation", "https://docs.docker.com/build/"),
            ("Cloudflare Tunnel documentation", "https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/"),
            ("Kubernetes Ingress", "https://kubernetes.io/docs/concepts/services-networking/ingress/"),
        ],
    },
    "cks": {
        "number": "03",
        "eyebrow": "Secure workloads and clusters",
        "title": "CKS Security Practice",
        "short_title": "Certified Kubernetes Security Specialist — Vatan Practice",
        "subtitle": "Learn a security-first workflow: reduce risk, apply least privilege, verify controls and investigate suspicious behavior.",
        "description": "A practical security learning path based on the repository's CKS preparation guide. Use it to practise cluster hardening, network controls, supply-chain security and runtime investigation.",
        "level": "Intermediate → Advanced",
        "duration": "11 learning modules",
        "accent": "violet",
        "icon": "⬡",
        "document_category": "cks",
        "modules": [
            {"title":"CKS exam workflow and preparation","tag":"STRATEGY","summary":"The exam rewards fast, accurate work at the command line. Prepare a repeatable method before attempting a task.","points":["The CKA certification must be passed before attempting CKS; it does not need to remain active.","Read the task carefully and identify the namespace, object and required outcome.","Inspect before editing: get, describe, events, logs and existing YAML.","Make the smallest safe change, then verify the resulting state.","Practise using documentation efficiently and avoid unrequested changes."],"lab":"Take one scenario and write down the inspect → edit → verify sequence before touching the cluster.","command":"kubectl config current-context\nkubectl get nodes\nkubectl get pods -A"},
            {"title":"Cluster setup and network security","tag":"CLUSTER SECURITY","summary":"Start with a trusted cluster baseline, understand exposed endpoints and restrict unnecessary communication.","points":["Review API server, kubelet and control-plane configuration for the distribution.","Use NetworkPolicy to restrict Pod-to-Pod traffic where the CNI enforces it.","Verify ingress TLS and avoid exposing management endpoints publicly.","On managed Kubernetes, understand provider-specific security boundaries."],"lab":"Create a default-deny ingress policy in a disposable namespace, then allow only the required frontend-to-backend path.","command":"kubectl get networkpolicy -A\nkubectl get svc,ingress -A\nkubectl get pods -n kube-system -o wide"},
            {"title":"CIS benchmark and component review","tag":"BASELINE","summary":"A security benchmark provides checks for common Kubernetes and Linux configuration risks. Treat findings as evidence to review, not blind commands to run.","points":["Review control-plane and worker-node settings against a benchmark suitable for your Kubernetes version.","Understand the impact of each recommendation before changing a live cluster.","Record exceptions and compensating controls.","Re-run checks after remediation and preserve evidence."],"lab":"Build a read-only checklist of node and cluster settings; do not apply hardening blindly to a production node.","command":"kubectl get nodes -o wide\nkubectl get pods -n kube-system\nsudo systemctl status k3s --no-pager"},
            {"title":"RBAC and least privilege","tag":"IDENTITY","summary":"Give each human and workload only the permissions it needs, for only as long as it needs them.","points":["Use Role and RoleBinding for namespace-scoped permissions where possible.","Avoid wildcard verbs and resources unless there is a reviewed reason.","Bind ServiceAccounts to explicit roles; do not share powerful identities between apps.","Use kubectl auth can-i to verify effective permissions."],"lab":"Create a read-only Pod observer Role and ServiceAccount, bind them, then verify allowed and denied actions.","command":"kubectl auth can-i list pods --as=system:serviceaccount:learning:observer -n learning\nkubectl get roles,rolebindings -n learning"},
            {"title":"ServiceAccounts, API access and secrets","tag":"IDENTITY","summary":"Workloads should not receive broad API credentials by default. Protect secrets throughout creation, storage and use.","points":["Disable automatic ServiceAccount token mounting when a workload does not need API access.","Use projected, short-lived tokens and narrowly scoped RBAC when API access is required.","Kubernetes Secret data is base64-encoded; restrict access and configure encryption at rest.","Rotate credentials and keep secret values out of Git, logs and container images."],"lab":"Create a workload with automountServiceAccountToken disabled and inspect its mounted files.","command":"kubectl get serviceaccounts -A\nkubectl describe serviceaccount default -n learning\nkubectl get secrets -n learning"},
            {"title":"System hardening: Linux, seccomp and AppArmor","tag":"NODE SECURITY","summary":"Reduce the host attack surface and restrict what a container process can do to the kernel.","points":["Run containers as non-root whenever possible.", "Drop Linux capabilities and disable privilege escalation.", "Use RuntimeDefault seccomp and an appropriate AppArmor profile where supported.", "Keep nodes patched and restrict SSH and host-level access."],"lab":"Harden a Pod with runAsNonRoot, readOnlyRootFilesystem, allowPrivilegeEscalation false and drop ALL capabilities.","command":"kubectl get pod <pod-name> -n <namespace> -o yaml\nsudo aa-status 2>/dev/null || true\nuname -a"},
            {"title":"Pod Security Standards and admission","tag":"WORKLOAD SECURITY","summary":"Use admission controls to stop unsafe Pod specifications before they are created.","points":["Pod Security Standards define Privileged, Baseline and Restricted profiles.","Pod Security Admission enforces namespace-level policy using labels.","SecurityContext controls user IDs, capabilities, privilege escalation and seccomp.","Admission policies and webhooks can add organization-specific checks."],"lab":"Label a practice namespace with the restricted Pod Security profile and test a compliant workload.","command":"kubectl label namespace learning pod-security.kubernetes.io/enforce=restricted --overwrite\nkubectl get namespace learning --show-labels"},
            {"title":"Minimize microservice vulnerabilities","tag":"WORKLOAD SECURITY","summary":"Make the application itself harder to exploit by reducing privileges, writable paths and unnecessary network access.","points":["Use minimal trusted base images and keep dependencies patched.","Set resource requests/limits and read-only filesystems where compatible.","Use NetworkPolicy to reduce lateral movement between services.","Keep credentials outside images and mount only what the workload needs."],"lab":"Review the Vatan18 web Deployment for user identity, filesystem, capabilities, probes and network exposure.","command":"kubectl get deployment vatan-tracker -n vatan-poc -o yaml\nkubectl get networkpolicy -n vatan-poc"},
            {"title":"Supply-chain security and image trust","tag":"SUPPLY CHAIN","summary":"Protect the path from source code to the image that runs in the cluster.","points":["Build from reviewed source and pin base images and dependencies.","Scan images and dependencies for known vulnerabilities.","Generate an SBOM and sign release artifacts where your tooling supports it.","Deploy immutable tags or digests and verify provenance before promotion."],"lab":"Trace a running Pod's image reference and imageID back to the Git tag and CI workflow.","command":"kubectl get pods -n vatan-poc -o jsonpath='{range .items[*]}{.spec.containers[*].image}{\" | \"}{.status.containerStatuses[*].imageID}{\"\\n\"}{end}'\ngit tag --list"},
            {"title":"Audit, monitoring and runtime response","tag":"DETECTION","summary":"Use audit events, application logs and runtime signals to understand what happened and respond safely.","points":["Audit logs record API requests and are useful for identity and change investigations.","Centralize logs and metrics; keep timestamps and identities consistent.","Runtime detection tools can alert on suspicious process, file and network behavior.","For suspected compromise, preserve evidence and follow an approved isolation and incident process."],"lab":"Practise an investigation timeline using Kubernetes events, Pod logs and audit records available in your lab.","command":"kubectl get events -A --sort-by=.lastTimestamp\nkubectl logs <pod-name> -n <namespace> --previous\nkubectl describe pod <pod-name> -n <namespace>"},
            {"title":"Exam labs and repeatable troubleshooting","tag":"PRACTICE","summary":"Turn security knowledge into repeatable tasks. Verify both that the control works and that the application still works.","points":["Default-deny ingress and allow only the expected application path.","Create least-privilege observers and prove forbidden actions are denied.","Harden Pods and verify admission behavior.","Review exposed secrets, image trust and audit evidence.","After each change, check events, readiness and application behavior."],"lab":"Complete the seven labs in the Vatan18 CKS guide: NetworkPolicy, observer RBAC, restricted Pod, secret review, image supply chain, audit investigation and runtime alert triage.","command":"kubectl get pods,svc,networkpolicy -A\nkubectl auth can-i --list -n <namespace>\nkubectl get events -A --sort-by=.lastTimestamp"},
        ],
        "sources": [
            ("CNCF CKS curriculum", "https://github.com/cncf/curriculum/blob/main/cks/README.md"),
            ("Linux Foundation CKS exam page", "https://training.linuxfoundation.org/certification/certified-kubernetes-security-specialist/"),
            ("Kubernetes security concepts", "https://kubernetes.io/docs/concepts/security/"),
            ("Pod Security Standards", "https://kubernetes.io/docs/concepts/security/pod-security-standards/"),
            ("Pod Security Admission", "https://kubernetes.io/docs/concepts/security/pod-security-admission/"),
            ("RBAC authorization", "https://kubernetes.io/docs/reference/access-authn-authz/rbac/"),
            ("ServiceAccounts", "https://kubernetes.io/docs/concepts/security/service-accounts/"),
            ("NetworkPolicy", "https://kubernetes.io/docs/concepts/services-networking/network-policies/"),
            ("Secrets", "https://kubernetes.io/docs/concepts/configuration/secret/"),
            ("Admission controllers", "https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/"),
            ("Kubernetes audit logging", "https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/"),
            ("Kubernetes debugging", "https://kubernetes.io/docs/tasks/debug/"),
        ],
    },
}


# Expanded learning notes: plain-language explanations, mental models, examples,
# troubleshooting cues, knowledge checks, and topic-specific official references.
# Kept separate from the compact module index so the page remains easy to scan.
_K8S_DEEP_DIVE = {
"Kubernetes mental model": {
 "why": "Kubernetes is useful when an application must keep running even while Pods, nodes, or deployments change. You describe the outcome you want; Kubernetes controllers keep working toward that outcome.",
 "deep_dive": ["Desired state is the configuration you submit, usually in YAML. For example, a Deployment may request three copies of a web application.", "Observed state is what is actually present now. It may temporarily differ while images are downloading, Pods are starting, or a node is unavailable.", "The API server is the shared entry point. Controllers watch API objects and make changes through the API; the kubelet makes assigned Pods run on its node.", "Kubernetes is not a single process that performs every step in order. It is a collection of components that watch for changes and reconcile state continuously."],
 "flow": ["Write the desired state in a manifest.", "Submit it with kubectl; the API server validates and stores it.", "Controllers and the scheduler react to the new objects.", "Node agents start workloads and report status; controllers continue correcting drift."],
 "example": "apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: web\n  namespace: learning\nspec:\n  replicas: 3\n  selector:\n    matchLabels:\n      app: web\n  template:\n    metadata:\n      labels:\n        app: web\n    spec:\n      containers:\n        - name: web\n          image: nginx:1.27",
 "troubleshooting": ["If replicas are below the desired count, inspect the Deployment, ReplicaSet, Pod events, and node capacity.", "If a manual change is quickly reverted, check whether a controller or GitOps tool is enforcing a different desired state."],
 "check": "If a Deployment requests three replicas and one Pod is deleted, which component notices and what should happen next?",
 "references": [("Kubernetes concepts overview", "https://kubernetes.io/docs/concepts/"), ("Controllers", "https://kubernetes.io/docs/concepts/architecture/controller/")]
},
"Cluster architecture and components": {
 "why": "Knowing which component owns each responsibility makes troubleshooting faster. A Pending Pod, an API timeout, and a container crash usually point to different parts of the cluster.",
 "deep_dive": ["The control plane exposes and stores the cluster API, makes scheduling decisions, and runs controllers. Its common components are kube-apiserver, etcd, kube-scheduler, and kube-controller-manager; cloud-controller-manager is used when needed.", "Each node runs kubelet and a container runtime. kubelet receives Pod specifications assigned to that node and works to make them real.", "The container runtime runs containers. kube-proxy commonly implements Service virtual IP forwarding, but some network implementations provide Service handling without kube-proxy.", "Add-ons such as cluster DNS, metrics, ingress controllers, and storage drivers extend the cluster. Their exact packaging differs by distribution; K3s bundles several components."],
 "flow": ["kubectl sends an authenticated request to kube-apiserver.", "The API server validates the object and persists state in etcd.", "Scheduler and controllers watch API state and make decisions or create related objects.", "The selected node's kubelet coordinates the runtime, network, and storage integrations."],
 "example": "kubectl cluster-info\nkubectl get nodes -o wide\nkubectl get pods -n kube-system -o wide\nkubectl get componentstatuses  # legacy/deprecated in modern clusters; do not rely on it",
 "troubleshooting": ["API requests fail: check API endpoint reachability, certificates, authentication, and control-plane health.", "Pods fail on one node: inspect that node's kubelet/runtime logs, conditions, disk, memory, and CNI state.", "A component may be packaged as a static Pod, system service, or bundled distribution process; do not assume every component appears as a Pod."],
 "check": "Which component chooses a node, and which component on that node starts the Pod?",
 "references": [("Cluster architecture", "https://kubernetes.io/docs/concepts/architecture/"), ("Kubernetes components", "https://kubernetes.io/docs/concepts/overview/components/"), ("Nodes", "https://kubernetes.io/docs/concepts/architecture/nodes/")]
},
"Kubernetes API, objects and YAML": {
 "why": "The API is the contract between users, controllers, and cluster components. Understanding object structure helps you write reliable manifests and inspect what Kubernetes actually accepted.",
 "deep_dive": ["apiVersion selects the API group and version; kind identifies the resource type. metadata identifies the object and can include labels and annotations.", "spec describes the desired configuration. status is normally written by Kubernetes controllers and reports observed state.", "Labels are queryable key-value pairs. Selectors use labels to connect Deployments, ReplicaSets, Services, and other resources.", "Declarative workflows use files as repeatable desired-state definitions. Server-side validation and dry runs can catch mistakes before applying changes."],
 "flow": ["Write apiVersion, kind, metadata, and spec.", "Validate syntax and schema with kubectl explain and kubectl apply --dry-run=server.", "Apply the manifest; the API server stores the object.", "Read status, events, and related resources to verify the result."],
 "example": "apiVersion: v1\nkind: Pod\nmetadata:\n  name: label-demo\n  namespace: learning\n  labels:\n    app: demo\nspec:\n  containers:\n    - name: web\n      image: nginx:1.27",
 "troubleshooting": ["Unknown field or wrong apiVersion: check kubectl explain and the API version supported by your cluster.", "A Service has no backends: compare its selector with the labels on the intended Pods.", "A manifest applies but does not behave as expected: inspect the live object with kubectl get -o yaml, not only the local file."],
 "check": "What is the difference between spec and status, and who normally updates each one?",
 "references": [("Kubernetes API concepts", "https://kubernetes.io/docs/reference/using-api/"), ("Object names and IDs", "https://kubernetes.io/docs/concepts/overview/working-with-objects/names/"), ("Labels and selectors", "https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/")]
},
"etcd and cluster state": {
 "why": "etcd stores the persistent state behind the Kubernetes API. If that state is lost or cannot be read, the control plane cannot reliably know what objects should exist.",
 "deep_dive": ["etcd is a strongly consistent distributed key-value store. Kubernetes uses it as its backing store for API objects and cluster state.", "The API server is the normal interface to this data. Administrators should use Kubernetes APIs rather than editing etcd keys directly.", "In an HA etcd cluster, quorum matters: a majority of members must be available to make progress. Network latency, disk latency, and member health matter.", "Backups must be protected and restore-tested. K3s may use an embedded etcd datastore in HA mode or SQLite for a single-server default installation, depending on how it was installed."],
 "flow": ["A client sends an API request to kube-apiserver.", "The API server validates and processes the request.", "The API server persists the object to the configured datastore.", "Watchers receive changes through the API and reconcile dependent resources."],
 "example": "# Read-only inspection examples\nsudo systemctl status k3s --no-pager\nsudo journalctl -u k3s -n 100 --no-pager\n# For a K3s embedded-etcd cluster, use the supported k3s etcd-snapshot commands.",
 "troubleshooting": ["API writes time out: inspect API server logs and datastore health before changing workloads.", "Disk pressure on control-plane storage can affect etcd latency and availability; check disk usage and I/O.", "Never copy a live datastore directory as a substitute for a supported snapshot procedure."],
 "check": "Why should you use a supported snapshot and restore process instead of editing etcd data directly?",
 "references": [("etcd overview", "https://etcd.io/docs/"), ("Kubernetes operating etcd clusters", "https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/"), ("K3s backup and restore", "https://docs.k3s.io/backup-restore")]
},
"Control loops, controllers and reconciliation": {
 "why": "Controllers are the reason Kubernetes can recover from many routine failures. They repeatedly compare what should exist with what exists and take action to reduce the difference.",
 "deep_dive": ["A controller watches one or more API resource types and reacts to changes. It usually creates, updates, or deletes objects through the API server.", "A Deployment controller manages ReplicaSets; a ReplicaSet controller maintains the requested number of matching Pods. The controllers do not directly run containers.", "Reconciliation is continuous, not a one-time command. If a Pod disappears, the owning controller notices and creates a replacement.", "Argo CD uses a similar desired-versus-live comparison at the GitOps layer, but it is an external controller/application, not a built-in Kubernetes controller."],
 "flow": ["A user changes a Deployment's replica count.", "The Deployment controller updates or creates a ReplicaSet.", "The ReplicaSet controller creates or removes Pods.", "Scheduler and kubelets place and run new Pods; status flows back through the API."],
 "example": "kubectl create deployment web --image=nginx:1.27 -n learning\nkubectl scale deployment web --replicas=3 -n learning\nkubectl get deployment,replicaset,pods -n learning -w",
 "troubleshooting": ["Wrong number of Pods: inspect Deployment desired/available replicas and ReplicaSet events.", "A Pod returns after deletion: identify its ownerReferences; a controller is expected to recreate it.", "Repeated reconciliation may be blocked by invalid configuration, insufficient capacity, admission policy, or image-pull failures."],
 "check": "Why does deleting a Pod managed by a Deployment not permanently reduce the desired replica count?",
 "references": [("Controllers", "https://kubernetes.io/docs/concepts/architecture/controller/"), ("Deployments", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/")]
},
"Pods and the Pod lifecycle": {
 "why": "Pods are the unit Kubernetes schedules. Understanding their lifecycle explains why a Pod can be Pending, Running but not Ready, or repeatedly restarting.",
 "deep_dive": ["A Pod is one or more tightly coupled containers that share a network namespace and can share mounted volumes. Containers in one Pod can communicate over localhost.", "A Pod is scheduled to one node for its lifetime. If the node fails, a workload controller may create a replacement Pod; the original Pod is not moved to another node.", "Pod phase is a high-level summary such as Pending, Running, Succeeded, or Failed. Conditions such as PodScheduled, Initialized, ContainersReady, and Ready describe more specific milestones.", "Init containers run before application containers. Sidecars provide supporting behavior. Ephemeral containers can help debug an existing Pod."],
 "flow": ["The API server stores the Pod object; the scheduler binds it to a node.", "The node's kubelet admits the Pod and prepares required resources.", "The runtime creates a sandbox; networking and requested storage are prepared.", "Images are pulled, init containers and app containers start, and probes determine readiness."],
 "example": "kubectl run web --image=nginx:1.27 -n learning\nkubectl get pod web -n learning -w\nkubectl get pod web -n learning -o jsonpath='{.status.conditions[*].type}{\"\\n\"}'\nkubectl describe pod web -n learning",
 "troubleshooting": ["Pending: check scheduling events, PVC binding, quota, and node capacity.", "ContainerCreating: inspect image pulls, volume mounts, sandbox creation, and CNI events.", "Running but not Ready: inspect readiness probes, application logs, and Pod conditions.", "CrashLoopBackOff: inspect current and previous logs, exit code, command, and resource limits."],
 "check": "Is Running the same as Ready? Explain why a Service should normally send traffic only to Ready Pods.",
 "references": [("Pods", "https://kubernetes.io/docs/concepts/workloads/pods/"), ("Pod lifecycle", "https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/"), ("Pod conditions", "https://kubernetes.io/docs/concepts/workloads/pods/pod-condition/")]
},
"Workloads: Deployments, ReplicaSets and rollouts": {
 "why": "Workload controllers manage groups of Pods. They provide scaling, replacement, rolling updates, and rollback instead of requiring you to manage individual Pod objects.",
 "deep_dive": ["Use Deployments for most stateless applications. A Deployment manages ReplicaSets, and a ReplicaSet maintains a desired number of matching Pods.", "A rolling update gradually replaces old Pods with new Pods according to maxSurge and maxUnavailable. Readiness checks help prevent unready Pods from receiving Service traffic.", "DaemonSets run a Pod on selected nodes, often for node-level agents. Jobs run to completion; CronJobs create Jobs on a schedule. StatefulSets are covered in the next module.", "Rollbacks restore a previous Deployment revision, but they do not automatically reverse database schema changes or external side effects."],
 "flow": ["Update the Deployment Pod template, such as the image tag.", "Deployment creates a new ReplicaSet.", "New Pods become Ready while old Pods are scaled down according to rollout strategy.", "Verify rollout status and application behavior; roll back if required."],
 "example": "kubectl create deployment web --image=nginx:1.27 -n learning\nkubectl set image deployment/web nginx=nginx:1.28 -n learning\nkubectl rollout status deployment/web -n learning\nkubectl rollout history deployment/web -n learning",
 "troubleshooting": ["Progress deadline exceeded: inspect Pods, events, image pull, probes, and resource capacity.", "Old Pods do not terminate: check readiness, termination grace period, preStop hooks, and disruption constraints.", "Rollback fixes the container version but not incompatible data changes; plan application and database releases together."],
 "check": "What is the relationship between a Deployment, a ReplicaSet, and a Pod?",
 "references": [("Deployments", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/"), ("ReplicaSets", "https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/"), ("DaemonSets", "https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/"), ("Jobs", "https://kubernetes.io/docs/concepts/workloads/controllers/job/")]
},
"Stateful workloads and batch jobs": {
 "why": "Not every workload behaves like a stateless web server. Databases, queues, and scheduled tasks often need stable identity, persistent data, or a clear completion state.",
 "deep_dive": ["StatefulSet provides stable ordinal Pod names, stable network identity, and per-Pod storage claims when configured. It does not automatically make a database highly available; the application still needs replication and recovery design.", "A headless Service can provide stable DNS records for StatefulSet Pods. StatefulSet rollout and scaling behavior can be ordered and controlled.", "A Job creates Pods until its work completes according to its policy. A CronJob creates Jobs on a schedule and needs concurrency and missed-schedule settings considered.", "Use Deployment for replaceable stateless replicas, StatefulSet for workloads needing stable identity/storage, and Job/CronJob for finite tasks."],
 "flow": ["Choose a controller based on the workload's lifecycle requirements.", "For StatefulSet, define a governing Service and volumeClaimTemplates if persistent per-Pod data is needed.", "For Jobs, define completion and retry behavior; for CronJobs, define schedule and concurrency policy.", "Monitor completion, failures, storage claims, and application-level replication."],
 "example": "apiVersion: batch/v1\nkind: Job\nmetadata:\n  name: hello\n  namespace: learning\nspec:\n  backoffLimit: 2\n  template:\n    spec:\n      restartPolicy: Never\n      containers:\n        - name: task\n          image: busybox:1.36\n          command: [\"sh\", \"-c\", \"echo task-complete\"]",
 "troubleshooting": ["StatefulSet Pod stuck Pending: inspect its PVC, StorageClass, and scheduling constraints.", "Job repeatedly retries: inspect Pod logs, exit code, backoffLimit, and application dependencies.", "CronJob runs overlap: review concurrencyPolicy and the duration of previous Jobs."],
 "check": "Why does a StatefulSet with a PVC not by itself guarantee database high availability?",
 "references": [("StatefulSets", "https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/"), ("Jobs", "https://kubernetes.io/docs/concepts/workloads/controllers/job/"), ("CronJobs", "https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/")]
},
"Scheduling, requests, limits and node placement": {
 "why": "The scheduler decides where a new Pod can fit. Accurate resource requests and placement rules help avoid unschedulable Pods and reduce noisy-neighbor problems.",
 "deep_dive": ["The scheduler filters nodes that cannot run a Pod, then scores feasible nodes and selects one. It considers requests, node selectors, affinity, taints/tolerations, topology, and other constraints.", "CPU and memory requests describe the resources used for scheduling. Limits constrain runtime usage: CPU is throttled when limited; memory over the limit can lead to an OOM kill.", "Node affinity attracts Pods to matching nodes; pod affinity/anti-affinity expresses relationships between workloads. Topology spread constraints distribute replicas across zones or nodes.", "A toleration allows a Pod onto a node with a matching taint; it does not force the Pod onto that node."],
 "flow": ["Scheduler sees a Pod with no nodeName.", "Filter nodes that fail resource, selector, affinity, taint, or topology rules.", "Score the remaining nodes and bind the Pod to the selected node.", "Kubelet on that node attempts to run it; runtime failures happen after scheduling."],
 "example": "resources:\n  requests:\n    cpu: 100m\n    memory: 128Mi\n  limits:\n    cpu: 500m\n    memory: 256Mi\n# Add this under the Pod spec to select labelled nodes:\nnodeSelector:\n  kubernetes.io/os: linux",
 "troubleshooting": ["Pending with Insufficient cpu/memory: compare requests with allocatable capacity, not only current usage.", "Pod does not tolerate taint: inspect node taints and Pod tolerations.", "OOMKilled: inspect memory limit, working set, application behavior, and node pressure.", "A Pod is scheduled but not running: scheduling succeeded; inspect kubelet/runtime events next."],
 "check": "Do tolerations guarantee placement on a tainted node? Why or why not?",
 "references": [("Scheduling and eviction", "https://kubernetes.io/docs/concepts/scheduling-eviction/"), ("Resource management", "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/"), ("Taints and tolerations", "https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/"), ("Assigning Pods to nodes", "https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/")]
},
"Health checks and container lifecycle": {
 "why": "A process can be running without being able to serve requests. Probes let Kubernetes distinguish startup, process health, and readiness for traffic.",
 "deep_dive": ["A startup probe gives a slow-starting application time to initialize. Until it succeeds, liveness and readiness probes are not run.", "A liveness probe detects a process that should be restarted, for example because it is deadlocked. It should not fail just because a temporary dependency is unavailable unless restart is truly the right recovery.", "A readiness probe decides whether a container should receive traffic. If it fails, the Pod is removed from the ready endpoints for matching Services.", "During termination, Kubernetes sends a termination signal and observes the grace period. Applications should stop accepting new work and finish or safely abandon in-flight work."],
 "flow": ["Container starts; startup probe checks initialization if configured.", "After startup succeeds, liveness and readiness checks run at their configured intervals.", "A failed liveness probe can restart the container; failed readiness removes it from ready traffic endpoints.", "On deletion, termination grace and lifecycle hooks allow orderly shutdown."],
 "example": "startupProbe:\n  httpGet:\n    path: /health\n    port: 8080\n  failureThreshold: 30\n  periodSeconds: 5\nreadinessProbe:\n  httpGet:\n    path: /ready\n    port: 8080\n  periodSeconds: 5\nlivenessProbe:\n  httpGet:\n    path: /health\n    port: 8080\n  periodSeconds: 10",
 "troubleshooting": ["Repeated restarts after probe failures: check probe path, port, thresholds, startup time, and application logs.", "Pod Running but Service has no ready endpoints: inspect readiness probe and EndpointSlices.", "Slow shutdown: check terminationGracePeriodSeconds, preStop behavior, and whether the app handles SIGTERM."],
 "check": "Which probe controls traffic eligibility, and which probe can cause a container restart?",
 "references": [("Liveness, readiness and startup probes", "https://kubernetes.io/docs/concepts/workloads/pods/probes/"), ("Pod termination", "https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination")]
},
"Configuration, ConfigMaps and Secrets": {
 "why": "A container image should not need to be rebuilt for every environment-specific setting. Kubernetes configuration objects let you separate application code from configuration and credentials.",
 "deep_dive": ["ConfigMaps store non-confidential configuration. They can be exposed as environment variables, command arguments, or mounted files.", "Secrets are intended for sensitive values, but base64 encoding is not encryption. Protect them with RBAC, encryption at rest, careful logs, and an external secret manager where appropriate.", "Environment variables are fixed when a container starts. Mounted ConfigMap/Secret files can update eventually, but applications may need to reload them; subPath mounts do not receive automatic updates.", "A Pod can reference keys from ConfigMaps and Secrets. Keep actual credentials out of Git, image layers, shell history, and diagnostic output."],
 "flow": ["Create a ConfigMap for non-secret settings and a Secret for confidential values.", "Reference the objects in the Pod spec as envFrom, individual env values, or volumes.", "Application reads the configuration at startup or from mounted files.", "Use a controlled rollout/reload when configuration changes require process restart."],
 "example": "apiVersion: v1\nkind: ConfigMap\nmetadata:\n  name: app-config\n  namespace: learning\ndata:\n  LOG_LEVEL: info\n---\napiVersion: v1\nkind: Secret\nmetadata:\n  name: app-credentials\n  namespace: learning\ntype: Opaque\nstringData:\n  username: demo-user\n  password: replace-this-value",
 "troubleshooting": ["CreateContainerConfigError: inspect referenced ConfigMap/Secret names and key names.", "Updated environment variable is not visible: restart/roll out the Pod; env values do not change inside an existing process.", "Secret exposure risk: review RBAC, encryption-at-rest configuration, audit access, and repository history."],
 "check": "Why is base64-encoded Secret data not the same as encrypted Secret data?",
 "references": [("ConfigMaps", "https://kubernetes.io/docs/concepts/configuration/configmap/"), ("Secrets", "https://kubernetes.io/docs/concepts/configuration/secret/"), ("Distribute credentials securely", "https://kubernetes.io/docs/tasks/inject-data-application/distribute-credentials-secure/")]
},
"Services, DNS and service discovery": {
 "why": "Pod IPs can change when Pods are replaced. A Service provides a stable virtual endpoint and DNS name for a changing set of matching backends.",
 "deep_dive": ["A Service selector matches Pod labels. EndpointSlices represent the backend addresses and conditions that the Service can send traffic to.", "ClusterIP is the usual internal access type. NodePort exposes a port on nodes; LoadBalancer asks a supported integration to provision an external load balancer.", "Cluster DNS (commonly CoreDNS) resolves names such as service.namespace.svc.cluster.local. Same-namespace clients can often use the short Service name.", "Service routing depends on correct selectors, target ports, ready endpoints, and the cluster's Service dataplane implementation."],
 "flow": ["Create a Service with a selector and port mapping.", "EndpointSlice controller finds matching Pods and records endpoints.", "Cluster DNS resolves the Service name to its virtual IP (for normal ClusterIP Services).", "The Service dataplane forwards connections to eligible backend Pod IPs."],
 "example": "apiVersion: v1\nkind: Service\nmetadata:\n  name: web\n  namespace: learning\nspec:\n  selector:\n    app: web\n  ports:\n    - name: http\n      port: 80\n      targetPort: 8080\n  type: ClusterIP",
 "troubleshooting": ["Service has no endpoints: compare selector labels with Pod labels and check Pod readiness.", "DNS lookup fails: inspect CoreDNS Pods, the kube-dns Service, Pod DNS configuration, and upstream resolver access.", "Connection refused: verify targetPort and whether the application listens on the expected interface and port."],
 "check": "What resource tells you which Pod IPs a Service currently targets?",
 "references": [("Services", "https://kubernetes.io/docs/concepts/services-networking/service/"), ("DNS for Services and Pods", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/"), ("EndpointSlices", "https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/")]
},
"Ingress, Gateway API and external traffic": {
 "why": "Applications often need stable HTTP/HTTPS entry points. Ingress and Gateway API describe routing intent, while a controller or implementation performs the actual traffic handling.",
 "deep_dive": ["Ingress supports host- and path-based HTTP routing and TLS configuration. Creating an Ingress object alone does not make it work; an Ingress controller must watch and implement it.", "Gateway API separates infrastructure ownership (GatewayClass/Gateway) from application route configuration (HTTPRoute and related resources). It offers more expressive routing and role separation.", "A typical request path is client → DNS → load balancer or tunnel → ingress/gateway controller → Service → ready Pod endpoint.", "In the Vatan18 K3s project, Traefik is the ingress controller. The Ingress host must match the requested Host header and the backend Service port must be correct."],
 "flow": ["DNS resolves the application hostname to the edge or tunnel provider.", "Traffic reaches Traefik or another Gateway/Ingress implementation.", "The controller matches hostname, path, and listener rules.", "The controller forwards to the Kubernetes Service and its ready endpoints."],
 "example": "apiVersion: networking.k8s.io/v1\nkind: Ingress\nmetadata:\n  name: web\n  namespace: learning\nspec:\n  ingressClassName: traefik\n  rules:\n    - host: web.example.test\n      http:\n        paths:\n          - path: /\n            pathType: Prefix\n            backend:\n              service:\n                name: web\n                port:\n                  number: 80",
 "troubleshooting": ["404 from controller: check hostname, path, ingressClassName, and whether the controller watches this Ingress.", "502/503: inspect Service port, EndpointSlices, Pod readiness, and controller logs.", "TLS warning: check certificate secret, DNS name coverage, listener configuration, and certificate issuer status."],
 "check": "Why does creating an Ingress object without an Ingress controller not automatically expose an application?",
 "references": [("Ingress", "https://kubernetes.io/docs/concepts/services-networking/ingress/"), ("Gateway API", "https://kubernetes.io/docs/concepts/services-networking/gateway/"), ("Gateway API project documentation", "https://gateway-api.sigs.k8s.io/")]
},
"Network model, CNI and NetworkPolicy": {
 "why": "Kubernetes networking gives Pods stable ways to communicate across nodes and lets teams restrict unwanted traffic. The exact dataplane depends on the CNI and distribution.",
 "deep_dive": ["The Kubernetes network model expects each Pod to have its own IP and allows Pod-to-Pod communication without requiring application-level NAT between Pods. Containers in one Pod share a network namespace.", "CNI is a plugin interface used by runtimes to configure network connectivity for Pod sandboxes. A CNI implementation may allocate addresses, create veth pairs, configure routes, overlays, or eBPF datapaths.", "Overlay networking such as VXLAN encapsulates packets across an underlay. Routed networking advertises or installs routes directly. eBPF can implement networking, policy, and service datapaths in the kernel; these are implementation choices, not Kubernetes APIs.", "NetworkPolicy is declarative policy. It only has effect when the installed network implementation enforces it. K3s defaults to Flannel for Pod networking and includes an embedded network-policy controller; custom networking can change that setup."],
 "flow": ["Kubelet asks the runtime to create a Pod sandbox through CRI.", "The runtime invokes the configured CNI plugin to add Pod network connectivity.", "The plugin configures the Pod interface, address, routes, and any required datapath state.", "NetworkPolicy enforcement, if supported and enabled, filters selected ingress and egress traffic."],
 "example": "apiVersion: networking.k8s.io/v1\nkind: NetworkPolicy\nmetadata:\n  name: allow-web-from-frontend\n  namespace: learning\nspec:\n  podSelector:\n    matchLabels:\n      app: backend\n  policyTypes: [Ingress]\n  ingress:\n    - from:\n        - podSelector:\n            matchLabels:\n              app: frontend\n      ports:\n        - protocol: TCP\n          port: 8080",
 "troubleshooting": ["Pod has no IP or sandbox fails: inspect runtime/CNI logs and node networking; on K3s, inspect /run/flannel and K3s logs when using default Flannel.", "NetworkPolicy appears ignored: verify that the CNI supports and enforces NetworkPolicy and that selectors/namespace labels match.", "Cross-node traffic fails: inspect routes, overlay MTU, firewall rules, and CNI health."],
 "check": "Does applying a NetworkPolicy guarantee traffic is blocked on every Kubernetes cluster? What must you verify first?",
 "references": [("Network plugins", "https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/"), ("NetworkPolicy", "https://kubernetes.io/docs/concepts/services-networking/network-policies/"), ("K3s networking", "https://docs.k3s.io/networking/basic-network-options")]
},
"Storage: Volumes, PV, PVC and StorageClass": {
 "why": "Containers are replaceable, so data that must survive a Pod restart needs storage with a lifecycle beyond the container. Kubernetes separates a storage request from the storage implementation.",
 "deep_dive": ["A Volume makes storage available to containers in a Pod. Some volumes are ephemeral; others reference persistent storage.", "A PersistentVolume (PV) represents a storage resource. A PersistentVolumeClaim (PVC) is a request for capacity and access mode. A StorageClass describes dynamic provisioning behavior.", "With dynamic provisioning, creating a PVC can trigger a storage provisioner to create a volume and PV. The claim then binds to the PV.", "Access modes describe how a volume may be mounted, but do not automatically guarantee application-level shared-write safety, replication, or backup. K3s local-path storage is convenient for a lab but tied to the node's local disk."],
 "flow": ["An application Pod references a PVC.", "The PVC requests capacity, access mode, and optionally a StorageClass.", "A provisioner creates or selects a PV and binds the claim.", "Kubelet and the storage integration make the volume available inside the Pod."],
 "example": "apiVersion: v1\nkind: PersistentVolumeClaim\nmetadata:\n  name: app-data\n  namespace: learning\nspec:\n  accessModes: [ReadWriteOnce]\n  resources:\n    requests:\n      storage: 2Gi",
 "troubleshooting": ["PVC Pending: inspect StorageClass, provisioner Pods, events, requested access mode, and capacity.", "Pod stuck ContainerCreating: inspect volume attach/mount events and node-side storage logs.", "Data missing after reschedule: confirm the volume is truly persistent and available from the new node; local-path is node-local."],
 "check": "What is the difference between a PVC and a PV?",
 "references": [("Volumes", "https://kubernetes.io/docs/concepts/storage/volumes/"), ("Persistent Volumes", "https://kubernetes.io/docs/concepts/storage/persistent-volumes/"), ("StorageClasses", "https://kubernetes.io/docs/concepts/storage/storage-classes/")]
},
"CSI, snapshots and data protection": {
 "why": "CSI lets storage providers integrate with Kubernetes without making every provider-specific storage implementation part of Kubernetes core. It is especially important for cloud disks, network filesystems, and advanced storage operations.",
 "deep_dive": ["Container Storage Interface (CSI) is a standard driver interface. Kubernetes storage components call CSI drivers to provision, attach, mount, resize, or snapshot storage when the driver supports those operations.", "A CSI deployment commonly has controller-side components for control-plane operations and node-side components for operations on each node. Exact deployment patterns differ by driver.", "Volume snapshots require compatible CSI driver support and snapshot controller/CRDs. A snapshot is a point-in-time storage copy, not automatically an application-consistent backup.", "A sound data-protection plan defines retention, off-node/off-site copies, encryption, access control, and a tested restore procedure."],
 "flow": ["PVC requests storage from a StorageClass whose provisioner names a CSI driver.", "CSI controller components provision or attach storage as needed.", "CSI node plugin stages and mounts the volume on the worker node.", "For supported drivers, snapshot and restore workflows can create recoverable volume copies."],
 "example": "kubectl get csidrivers\nkubectl get storageclass -o wide\nkubectl get pods -A | grep -i csi\n# Snapshot APIs and driver support vary; inspect installed CRDs before applying a VolumeSnapshot.",
 "troubleshooting": ["PVC provision fails: inspect CSI controller logs and PVC events; check credentials, permissions, quotas, and topology.", "Mount fails on one node: inspect CSI node plugin logs and node-level mount/device errors.", "Snapshot resource is rejected: verify snapshot CRDs/controller and that the CSI driver advertises snapshot support."],
 "check": "Why is a successful volume snapshot not enough to claim that a database backup has been tested?",
 "references": [("CSI volumes in Kubernetes", "https://kubernetes.io/docs/concepts/storage/volumes/#csi"), ("Volume snapshots", "https://kubernetes.io/docs/concepts/storage/volume-snapshots/"), ("CSI specification", "https://github.com/container-storage-interface/spec")]
},
"CRI and container runtime internals": {
 "why": "Kubernetes does not itself execute Linux containers. The kubelet asks a container runtime to manage Pod sandboxes and containers through a standard interface.",
 "deep_dive": ["CRI is the gRPC API between kubelet and a CRI-compatible runtime. Common runtimes include containerd and CRI-O.", "The runtime pulls images, creates a Pod sandbox, starts and stops containers, and reports their status. The runtime commonly uses lower-level OCI components to create isolated processes.", "Linux namespaces isolate views such as process IDs, networking, and mounts. cgroups account for and constrain resource usage. Security profiles and capabilities further limit process behavior.", "Docker Engine is not required on Kubernetes nodes. Images built with Docker-compatible tooling can be run by containerd when they follow supported image formats."],
 "flow": ["Kubelet decides a Pod should run on its node.", "Kubelet calls the CRI runtime service to create a Pod sandbox.", "The runtime coordinates network setup and prepares container execution.", "The runtime pulls images, creates containers, starts them, and reports state to kubelet."],
 "example": "# Run on a node with crictl configured for the active runtime\nsudo crictl info\nsudo crictl pods\nsudo crictl ps -a\nsudo crictl images",
 "troubleshooting": ["ContainerCreating or sandbox errors: inspect kubelet and runtime logs, then verify CRI socket and runtime health.", "ImagePullBackOff: verify image name/tag, registry credentials, DNS, TLS trust, and node egress.", "Container exits immediately: inspect exit code, command/args, logs, security context, and resource limits."],
 "check": "What does CRI connect, and how is it different from an OCI runtime such as runc?",
 "references": [("Container runtimes", "https://kubernetes.io/docs/setup/production-environment/container-runtimes/"), ("CRI", "https://kubernetes.io/docs/concepts/architecture/cri/"), ("OCI runtime specification", "https://github.com/opencontainers/runtime-spec")]
},
"Security: RBAC, ServiceAccounts and Pod Security": {
 "why": "Kubernetes security is layered. Protect who can call the API, what workloads can do on a node, and which network paths are reachable.",
 "deep_dive": ["Authentication identifies the user or workload. Authorization decides whether that identity may perform an action on a resource. Admission controls can then validate or mutate a request.", "RBAC uses Roles and RoleBindings for namespace-scoped permissions, and ClusterRoles/ClusterRoleBindings for cluster-wide or reusable permissions. Prefer least privilege and avoid broad wildcards.", "ServiceAccounts are workload identities. Disable automatic token mounting when a Pod does not need to call the API; grant narrowly scoped permissions when it does.", "Pod Security Standards define Privileged, Baseline, and Restricted profiles. SecurityContext settings such as runAsNonRoot, seccomp, capability drops, and read-only filesystems reduce risk."],
 "flow": ["A user or workload authenticates to the API server.", "Authorization checks RBAC permissions for the requested verb and resource.", "Admission policies validate or mutate the object before persistence.", "At runtime, Pod security context, Linux controls, and network policies reduce workload impact."],
 "example": "apiVersion: v1\nkind: Pod\nmetadata:\n  name: secure-web\n  namespace: learning\nspec:\n  securityContext:\n    runAsNonRoot: true\n    runAsUser: 1000\n    seccompProfile:\n      type: RuntimeDefault\n  containers:\n    - name: web\n      image: nginx:1.27\n      securityContext:\n        allowPrivilegeEscalation: false\n        readOnlyRootFilesystem: true\n        capabilities:\n          drop: [\"ALL\"]",
 "troubleshooting": ["Forbidden response: use kubectl auth can-i with the correct identity and namespace; inspect RoleBindings and ClusterRoleBindings.", "Pod rejected by admission: read the policy error and compare the Pod securityContext with the namespace's Pod Security level.", "Application fails on read-only filesystem: identify required writable paths and mount narrowly scoped emptyDir or persistent volumes."],
 "check": "What is the difference between authentication, authorization, and admission?",
 "references": [("Kubernetes security", "https://kubernetes.io/docs/concepts/security/"), ("RBAC", "https://kubernetes.io/docs/reference/access-authn-authz/rbac/"), ("ServiceAccounts", "https://kubernetes.io/docs/concepts/security/service-accounts/"), ("Pod Security Standards", "https://kubernetes.io/docs/concepts/security/pod-security-standards/")]
},
"Admission, policies and extensibility": {
 "why": "Admission and extension APIs let platform teams apply organization rules and add higher-level APIs without changing Kubernetes core source code.",
 "deep_dive": ["For write requests, admission happens after authentication and authorization but before the object is persisted. Mutating admission can apply defaults; validating admission can reject requests.", "Admission controllers are built-in or configured webhooks. Webhooks must be highly available and have safe timeout/failure policies because they sit in the API request path.", "CustomResourceDefinitions (CRDs) add new API resource types. A CRD defines the schema; a custom resource is an instance of that type.", "An operator combines a custom resource with a controller that understands the application domain and automates tasks such as backup, failover, or upgrades."],
 "flow": ["A client submits a create or update request.", "Authentication and authorization determine who is making the request and whether it is allowed.", "Mutating and validating admission stages apply defaults or enforce policy.", "The API object is persisted; controllers/operators observe it and reconcile dependent resources."],
 "example": "kubectl get crds\nkubectl api-resources\nkubectl get validatingwebhookconfigurations,mutatingwebhookconfigurations\nkubectl explain <resource> --recursive",
 "troubleshooting": ["API requests time out: inspect webhook service endpoints, TLS certificates, DNS, and webhook timeout settings.", "Custom resource rejected: check CRD schema, served/storage versions, and validation messages.", "Custom resource exists but nothing happens: check whether its operator/controller is installed and healthy."],
 "check": "What is the difference between a CRD and an operator?",
 "references": [("Admission controllers", "https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/"), ("Dynamic admission control", "https://kubernetes.io/docs/reference/access-authn-authz/extensible-admission-controllers/"), ("Custom resources", "https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/"), ("Operator pattern", "https://kubernetes.io/docs/concepts/extend-kubernetes/operator/")]
},
"Observability, troubleshooting and cluster operations": {
 "why": "When something fails, collect evidence from several layers rather than guessing. Events, logs, metrics, traces, and resource conditions answer different questions.",
 "deep_dive": ["Events provide a timeline of Kubernetes actions and warnings such as FailedScheduling, FailedMount, image-pull failures, and probe failures.", "Logs show what a process writes. Use --previous to inspect the last terminated container instance when a container restarts.", "Metrics show resource use and trends. Metrics Server provides resource metrics used by kubectl top and commonly by HPA; Prometheus/Grafana and other stacks provide broader monitoring and alerting.", "Traces show request paths across services when instrumentation and a trace backend are configured. Observability is most useful when signals share consistent labels, timestamps, and context.", "Troubleshoot layer by layer: API/control plane, node, runtime, CNI/DNS, storage, Service/Ingress, then application."],
 "flow": ["State the symptom and identify the affected namespace, workload, and time window.", "Inspect get/describe output and events to locate the failing lifecycle stage.", "Check logs, metrics, node status, endpoints, DNS, network, and storage as relevant.", "Make one controlled change, then verify recovery and document the root cause."],
 "example": "kubectl get pods -A -o wide\nkubectl get events -A --sort-by=.lastTimestamp\nkubectl describe pod <pod> -n <namespace>\nkubectl logs <pod> -n <namespace> --all-containers\nkubectl logs <pod> -n <namespace> --previous",
 "troubleshooting": ["Do not restart everything first; capture events and logs before they disappear.", "A Running Pod may still be unready; inspect conditions and Service EndpointSlices.", "If DNS works on the host but not in Pods, compare CoreDNS, Pod resolver configuration, and network policy.", "If one node is affected, compare node conditions, kubelet/runtime logs, disk pressure, and CNI state."],
 "check": "Which signal would you inspect first for a Pod stuck in Pending, and which for a container that repeatedly exits?",
 "references": [("Troubleshooting applications", "https://kubernetes.io/docs/tasks/debug/debug-application/"), ("Troubleshooting clusters", "https://kubernetes.io/docs/tasks/debug/debug-cluster/"), ("kubectl debug", "https://kubernetes.io/docs/reference/kubectl/generated/kubectl_debug/"), ("Resource metrics pipeline", "https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/")]
},
"Autoscaling, availability and upgrades": {
 "why": "Reliable platforms must handle changing traffic, maintenance, and failures. Scaling and availability features help, but they work only when application health, capacity, and disruption behavior are designed together.",
 "deep_dive": ["Horizontal Pod Autoscaler adjusts replica counts using observed metrics such as CPU or memory utilization. Resource requests and a working metrics pipeline are important for resource-based scaling.", "Vertical Pod Autoscaler can recommend or adjust resource requests where installed and supported. Cluster Autoscaler or provider-specific node autoscaling changes node capacity; it is separate from HPA.", "PodDisruptionBudget limits voluntary disruptions for selected Pods. It does not prevent every involuntary failure and cannot make a single-node cluster highly available.", "Availability comes from multiple replicas, suitable topology spread, readiness, graceful termination, capacity headroom, and resilient dependencies.", "Before upgrades, check supported version skew, API removals, add-on compatibility, backups, rollout strategy, and recovery procedures. Upgrade one layer at a time and verify."],
 "flow": ["Measure demand and define application resource requests.", "HPA adjusts Pod replicas based on metrics; node autoscaling may add capacity if configured.", "PDBs and rollout settings limit voluntary disruption while workloads are maintained.", "Upgrade control plane, nodes, and add-ons according to distribution guidance; verify workloads and recovery."],
 "example": "apiVersion: autoscaling/v2\nkind: HorizontalPodAutoscaler\nmetadata:\n  name: web\n  namespace: learning\nspec:\n  scaleTargetRef:\n    apiVersion: apps/v1\n    kind: Deployment\n    name: web\n  minReplicas: 2\n  maxReplicas: 6\n  metrics:\n    - type: Resource\n      resource:\n        name: cpu\n        target:\n          type: Utilization\n          averageUtilization: 70",
 "troubleshooting": ["HPA shows unknown metrics: inspect Metrics Server, resource requests, and metrics API availability.", "Replicas increase but Pods stay Pending: inspect node capacity and whether node autoscaling is configured.", "Drain blocked by PDB: check allowed disruptions, replicas, and readiness before changing the budget.", "Upgrade stalls: inspect version skew, deprecated APIs, node readiness, and add-on compatibility."],
 "check": "How are HPA, Cluster Autoscaler, and PodDisruptionBudget different?",
 "references": [("Horizontal Pod Autoscaling", "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/"), ("Pod disruptions and PDBs", "https://kubernetes.io/docs/concepts/workloads/pods/disruptions/"), ("Kubernetes version skew policy", "https://kubernetes.io/releases/version-skew-policy/"), ("Kubernetes upgrades", "https://kubernetes.io/docs/tasks/administer-cluster/cluster-upgrade/")]
}
}

for _module in LEARNING_PATHS["kubernetes-internals"]["modules"]:
    _module.update(_K8S_DEEP_DIVE.get(_module["title"], {}))
