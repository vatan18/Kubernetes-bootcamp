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
        ['The API server receives the request', 'You submit a Pod manifest. The API server validates the request and stores the object as desired state.'],
        ['The scheduler chooses a node', 'The scheduler checks available resources and placement rules, then binds the Pod to a suitable node.'],
        ['The kubelet takes over', 'The kubelet on that node notices the assigned Pod and starts making the Pod specification real.'],
        ['The runtime prepares the sandbox', 'Through CRI, kubelet asks the container runtime to create the Pod sandbox and prepare the containers.'],
        ['The CNI connects the Pod', 'The network plugin configures the Pod network, routes and IP address. The exact implementation depends on the cluster.'],
        ['Storage is made available', 'If the Pod requests a volume, Kubernetes and the storage driver prepare and mount it for the containers.'],
        ['The Pod becomes ready', 'Containers start and readiness checks pass. A Service can now send traffic to the ready Pod.']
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
