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
