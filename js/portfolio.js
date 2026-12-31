(() => {
  const $ = selector => document.querySelector(selector);
  const root = document.documentElement;
  const mobile = $('.mobile');
  function menu(open) {
    mobile.setAttribute('aria-expanded', String(open));
    $('#nav').classList.toggle('open',open);
  }
  mobile.onclick = () => menu(!$('#nav').classList.contains('open'));
  document.addEventListener('click',e => { if (!mobile.contains(e.target)) menu(false); });
  document.addEventListener('keydown',e => {
    if (e.key==='Escape' && $('#nav').classList.contains('open')) {menu(false);mobile.focus();}
  });
  $('.theme').onclick = () => {
    const theme = getComputedStyle(root).colorScheme==='dark' ? 'light' : 'dark';
    root.classList.remove('light','dark');
    root.classList.add(theme);
    try { localStorage.setItem('site_theme',theme); } catch {}
  };
  const filters = $('.filters');
  if (filters) {
    filters.hidden=false;
    filters.addEventListener('click',e => {
      const picked=e.target.closest('button');
      if (!picked) return;
      for (const button of filters.children) button.setAttribute('aria-pressed',String(button===picked));
      const tag = picked.dataset.filter;
      document.querySelectorAll('[data-group]').forEach(card => {
        card.hidden = tag!=='home' && !card.dataset.group.split(' ').includes(tag);
      });
      $('#dostructure').hidden = tag==='motion';
    });
  }
  const details=$('#dostructure');
  if (details) {
    function expand() {details.hidden=false;details.open=true;}
    document.querySelectorAll('a[href="#dostructure"]').forEach(a=>a.addEventListener('click',expand));
    if (location.hash==='#dostructure') expand();
  }
  const popup=$('dialog'), video=$('dialog video');
  if (popup.showModal) {
    document.querySelectorAll('[data-play]').forEach(a=>a.addEventListener('click',e=>{
      e.preventDefault();
      video.src=a.href;
      popup.showModal();
      video.play().catch(()=>{});
    }));
    popup.onclick=e=>{if (e.target===popup||e.target.closest('.stop')) popup.close();};
    popup.onclose=()=>{video.pause();video.removeAttribute('src');video.load();};
  }
  const lang=$('.lang');
  lang.addEventListener('click',()=>{
    const target=new URL(lang.href);
    target.search=location.search;
    target.hash=location.hash;
    lang.href=target;
  });
})();
