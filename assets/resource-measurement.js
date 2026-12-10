(() => {
  const control = document.querySelector('[data-resource-measurement]');
  if (!control) return;
  const key = 'sap-resource-measurement';
  try { control.checked = localStorage.getItem(key) === 'yes'; } catch { control.checked = false; }
  control.addEventListener('change', () => {
    try { localStorage.setItem(key, control.checked ? 'yes' : 'no'); } catch { control.checked = false; }
  });
  const send = action => {
    if (control.checked && typeof window.gtag === 'function') {
      window.gtag('event', 'resource_action', {resource_action: action, resource_path: location.pathname});
    }
  };
  document.addEventListener('click', event => {
    const target = event.target.closest('a,button');
    if (!target) return;
    if (target.matches('[data-load-queue-example]')) send('load_queue_example');
    else if (target.matches('[data-download-estimate]')) send('download_estimate');
    else if (target.closest('[data-incident-lab]') && target.matches('button[type="submit"]')) send('show_case_notes');
    else if (target.matches('a[href*="/agent-tools/incident-lab/"]')) send('open_practice');
    else if (target.matches('a[href*="/atlas/diagnostics/"]')) send('open_diagnostic');
  });
  const form = document.getElementById('ams-cost-inputs');
  if (form) form.addEventListener('submit', () => { if (form.checkValidity()) send('calculate_cost'); });
})();
