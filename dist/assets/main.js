(() => {
  const root = document.documentElement;
  const toggle = document.querySelector('.theme-toggle');
  let theme;
  try { theme = localStorage.getItem('sr-portfolio-theme'); } catch (_) {}
  if (!theme && window.matchMedia('(prefers-color-scheme: dark)').matches) theme = 'dark';
  function render(t) {
    root.dataset.theme = t === 'dark' ? 'dark' : 'light';
    if (toggle) { toggle.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'); }
  }
  render(theme);
  toggle?.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    render(next);
    try { localStorage.setItem('sr-portfolio-theme', next); } catch (_) {}
  });
  const menu = document.querySelector('#menu');
  const links = document.querySelector('#nav-links');
  menu?.addEventListener('click', () => {
    const open = links.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open));
  });
  links?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    links.classList.remove('open'); menu?.setAttribute('aria-expanded', 'false');
  }));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && links?.classList.contains('open')) { links.classList.remove('open'); menu?.setAttribute('aria-expanded','false');menu?.focus(); }
  });
  const filters = [...document.querySelectorAll('[data-filter]')];
  filters.forEach(button => button.addEventListener('click', () => {
    filters.forEach(b => { b.classList.toggle('active', b === button); b.setAttribute('aria-pressed', String(b === button)); });
    document.querySelectorAll('.publication').forEach(p => { p.hidden = button.dataset.filter !== 'all' && p.dataset.category !== button.dataset.filter; });
  }));
  const search = document.querySelector('#blog-search');
  const tag = document.querySelector('#blog-tag');
  function filterPosts() {
    const q = (search?.value || '').trim().toLowerCase(), t = tag?.value || '';
    let visible = 0;
    document.querySelectorAll('.blog-entry').forEach(e => {
      e.hidden = !e.textContent.toLowerCase().includes(q) || (!!t && !e.dataset.tags.split('|').includes(t));
      if (!e.hidden) visible++;
    });
    const status = document.querySelector('#blog-status'); if (status) status.textContent = 'Showing ' + visible + (visible === 1 ? ' post' : ' posts');
    const empty = document.querySelector('#no-results'); if (empty) empty.hidden = visible !== 0;
  }
  search?.addEventListener('input', filterPosts);tag?.addEventListener('change', filterPosts);
})();

// PORTFOLIO-ANALYTICS-LOADER
(() => { const script = document.currentScript; if (script) import(new URL("analytics.js?v=20261220-1", script.src).href).catch(() => {}); })();
