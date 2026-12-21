(() => {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Reveal sections as they enter the viewport.
  const revealItems = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add('is-visible'));
  }

  // Interactive diagrams: a guided stepper highlights one stage at a time.
  const diagram = document.querySelector('[data-diagram]');
  if (diagram) {
    const type = diagram.dataset.diagram;
    const nodes = Array.from(diagram.querySelectorAll('[data-node]'));
    const prev = diagram.querySelector('[data-diagram-prev]');
    const next = diagram.querySelector('[data-diagram-next]');
    const label = diagram.querySelector('#diagram-step-label');
    const title = diagram.querySelector('#diagram-step-title');
    const copy = diagram.querySelector('#diagram-step-copy');
    const steps = {
      pod: [
        ['The API server receives the request', 'kubectl sends the Pod manifest to kube-apiserver. Authentication, authorization, admission and schema validation are applied. If accepted, the Pod object is persisted in the cluster datastore (commonly etcd).'],
        ['The scheduler selects a node', 'The scheduler watches for Pods without an assigned node. It filters and scores feasible nodes using resource requests, selectors, affinity, taints/tolerations and topology rules, then binds the Pod to a node.'],
        ['The kubelet takes responsibility', 'The kubelet on the selected node notices the assigned Pod and reconciles the Pod specification. It checks node-level prerequisites and coordinates storage and runtime operations.'],
        ['CRI creates the Pod sandbox', 'Kubelet talks to a CRI-compatible runtime such as containerd or CRI-O. The runtime creates the Pod sandbox, which provides the shared isolation context for the Pod.'],
        ['CNI configures Pod networking', 'As part of sandbox networking, the runtime invokes the configured CNI plugin. The plugin configures the Pod interface, IP address and routes. The exact datapath depends on the CNI implementation.'],
        ['CSI prepares requested storage', 'If the Pod references volumes, Kubernetes storage components and the relevant driver make them available. CSI drivers may provision, attach, stage and mount storage; Pods without persistent volumes may not need CSI at all.'],
        ['Images and containers start', 'After the sandbox, network and required volumes are ready, the runtime pulls required images and starts init containers followed by application containers. Container state and startup behavior are reported to kubelet.'],
        ['Readiness makes the Pod available', 'Startup and readiness checks determine when the application is ready. Once the Pod Ready condition is true, matching Services can include it as a ready endpoint. Running alone does not mean Ready.']
      ],
      gitops: [
        ['Create a release tag', 'A version tag starts the workflow. The tag is converted into the container image version.'],
        ['Build and publish the image', 'GitHub Actions builds the app image and pushes the versioned artifact to Docker Hub.'],
        ['Record the desired version', 'The workflow updates the Kubernetes Deployment manifest and commits the new image tag to Git.'],
        ['Argo CD detects the change', 'Argo CD compares the repository path with the live cluster and calculates the required changes.'],
        ['K3s runs the new version', 'Kubernetes rolls out the Deployment. Traefik routes the matching hostname to the Service and healthy Pods.'],
        ['Cloudflare publishes the route', 'The Cloudflare Tunnel connector carries traffic from Cloudflare to the private Traefik origin without an inbound port-forward.']
      ],
      security: [
        ['Start with trusted identity', 'Know who is making a request. Use RBAC and ServiceAccounts to grant only the permissions required.'],
        ['Set guardrails at admission', 'Pod Security Admission and policy controls can reject unsafe workload specifications before they are stored.'],
        ['Harden the workload', 'Run as non-root, drop unnecessary capabilities, use seccomp and keep the filesystem read-only where practical.'],
        ['Reduce network reachability', 'Use NetworkPolicy when the installed CNI supports enforcement. Allow only the traffic the application needs.'],
        ['Observe and respond', 'Use audit events, logs and runtime signals to investigate suspicious activity and follow a controlled response plan.']
      ]
    };
    let current = 0;
    const render = () => {
      const currentSteps = steps[type] || [];
      nodes.forEach((node, index) => node.classList.toggle('active', index === current));
      if (label) label.textContent = `${type === 'security' ? 'LAYER' : 'STEP'} ${String(current + 1).padStart(2, '0')} / ${String(currentSteps.length).padStart(2, '0')}`;
      if (title) title.textContent = currentSteps[current][0];
      if (copy) copy.textContent = currentSteps[current][1];
      if (prev) prev.disabled = current === 0;
      if (next) {
        next.disabled = current === currentSteps.length - 1;
        next.textContent = current === currentSteps.length - 1 ? 'Complete ✓' : (type === 'security' ? 'Next layer →' : 'Next step →');
      }
    };
    prev?.addEventListener('click', () => { current = Math.max(0, current - 1); render(); });
    next?.addEventListener('click', () => { current = Math.min(steps[type].length - 1, current + 1); render(); });
    render();
  }

  // Search the learning modules without making a network request.
  const search = document.querySelector('#module-search');
  const moduleCards = Array.from(document.querySelectorAll('[data-module]'));
  const moduleCount = document.querySelector('#module-count');
  const indexLinks = Array.from(document.querySelectorAll('[data-index-link]'));
  if (search && moduleCards.length) {
    const filter = () => {
      const term = search.value.trim().toLowerCase();
      let visible = 0;
      moduleCards.forEach((card) => {
        const matches = !term || card.textContent.toLowerCase().includes(term);
        card.hidden = !matches;
        if (matches) visible += 1;
      });
      if (moduleCount) moduleCount.textContent = `${visible} of ${moduleCards.length} modules`;
      indexLinks.forEach((link) => {
        const target = moduleCards[Number(link.dataset.indexLink)];
        link.hidden = target ? target.hidden : false;
      });
    };
    search.addEventListener('input', filter);
  }

  // Copy command examples.
  document.querySelectorAll('.copy-command').forEach((button) => {
    button.addEventListener('click', async () => {
      const code = button.closest('.command-card')?.querySelector('code')?.textContent || '';
      if (!code) return;
      const original = button.textContent;
      try {
        await navigator.clipboard.writeText(code);
        button.textContent = 'Copied ✓';
      } catch (_) {
        const area = document.createElement('textarea');
        area.value = code;
        area.style.position = 'fixed';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        try { document.execCommand('copy'); button.textContent = 'Copied ✓'; }
        catch (_) { button.textContent = 'Select to copy'; }
        area.remove();
      }
      window.setTimeout(() => { button.textContent = original; }, 1600);
    });
  });

  // Keep the selected module index item visually clear.
  if (moduleCards.length && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const index = moduleCards.indexOf(entry.target);
          indexLinks.forEach((link) => link.classList.toggle('active', Number(link.dataset.indexLink) === index));
        }
      });
    }, { rootMargin: '-18% 0px -68% 0px' });
    moduleCards.forEach((card) => observer.observe(card));
  }
})();
