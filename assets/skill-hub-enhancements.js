(() => {
  const article = document.querySelector('.page-context--skill-hub article.atlas-page');
  if (!article) return;

  // Reader tools may already have placed the authored sections inside .note-body.
  const templatesSection = [...article.querySelectorAll('section')].find((section) =>
    section.querySelector(':scope > h2')?.textContent.trim().toLowerCase() === 'templates');
  if (!templatesSection) return;

  const copyIcon = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="8" y="8" width="11" height="11" rx="2" stroke-width="1.7"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2" stroke-width="1.7" stroke-linecap="round"/></svg>';
  const checkIcon = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m5 12 4 4L19 6" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  const writeClipboard = async (text) => {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return;
    }
    const textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.setAttribute('readonly', '');
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    const ok = document.execCommand('copy');
    textarea.remove();
    if (!ok) throw new Error('Copy failed');
  };

  templatesSection.querySelectorAll('pre').forEach((pre, index) => {
    if (pre.closest('.template-snippet')) return;

    const wrapper = document.createElement('div');
    wrapper.className = 'template-snippet';
    pre.parentNode.insertBefore(wrapper, pre);
    wrapper.appendChild(pre);

    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'template-copy';
    button.setAttribute('aria-label', `Copy template ${index + 1}`);
    button.innerHTML = `${copyIcon}<span>Copy</span>`;

    button.addEventListener('click', async () => {
      const text = pre.querySelector('code')?.innerText || pre.innerText;
      try {
        await writeClipboard(text);
        button.dataset.state = 'copied';
        button.innerHTML = `${checkIcon}<span>Copied</span>`;
        window.setTimeout(() => {
          button.dataset.state = '';
          button.innerHTML = `${copyIcon}<span>Copy</span>`;
        }, 1600);
      } catch {
        button.querySelector('span').textContent = 'Copy failed';
        window.setTimeout(() => {
          button.querySelector('span').textContent = 'Copy';
        }, 1800);
      }
    });

    wrapper.appendChild(button);
  });
})();
