// Pick the saved theme before the first paint. Explicit language URLs always win.
(() => {
  const el = document.documentElement;
  el.classList.add('js');
  try {
    const theme = localStorage.getItem('site_theme');
    if (['light','dark'].includes(theme)) el.classList.add(theme);
  } catch {}
})();
