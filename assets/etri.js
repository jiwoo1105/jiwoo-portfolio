(() => {
  const root = document.querySelector('.etri-project');
  if (!root) return;
  const list = root.querySelector('.etri-flow');
  const tabs = [...list.querySelectorAll('a')];
  const panels = [...root.querySelectorAll('.etri-stage')];
  list.setAttribute('role', 'tablist');
  list.setAttribute('aria-label', document.documentElement.lang === 'ko' ? '파이프라인 단계' : 'Pipeline stages');
  function select(index, focus = false) {
    tabs.forEach((tab, i) => {
      tab.setAttribute('aria-selected', String(i === index));
      tab.tabIndex = i === index ? 0 : -1;
      panels[i].hidden = i !== index;
      if (i !== index) panels[i].querySelectorAll('video').forEach(video => video.pause());
    });
    if (focus) tabs[index].focus();
  }
  tabs.forEach((tab, index) => {
    tab.parentElement.setAttribute('role', 'presentation');
    tab.id = 'etri-tab-' + index;
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', panels[index].id);
    panels[index].setAttribute('role', 'tabpanel');
    panels[index].setAttribute('aria-labelledby', tab.id);
    tab.addEventListener('click', event => { event.preventDefault(); select(index); });
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next !== undefined) { event.preventDefault(); select(next, true); }
    });
  });
  root.classList.add('etri-tabs-ready');
  const initial = panels.findIndex(panel => '#' + panel.id === location.hash);
  select(initial < 0 ? 0 : initial);
})();
