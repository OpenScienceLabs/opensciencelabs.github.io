// Leave every article visible without JavaScript. Keep existing #blog-pN links.
(() => {
  const cards = Array.from(document.querySelectorAll('.post-card'));
  const pager = document.getElementById('blog-pagination');
  const clear = document.getElementById('clear-tag');
  const size = 10;

  function render() {
    const hash = location.hash.slice(1);
    const params = new URLSearchParams(hash);
    const tag = params.get('tag');
    const matches = cards.filter(card => !tag || JSON.parse(card.dataset.tags).includes(tag));
    const count = Math.ceil(matches.length / size);
    const requested = /^blog-p(\d+)$/.exec(hash)?.[1] || params.get('page');
    const current = Math.max(1, Math.min(parseInt(requested, 10) || 1, count));
    const visible = matches.slice((current - 1) * size, current * size);
    for (const card of cards) card.hidden = !visible.includes(card);
    clear.hidden = !tag;
    document.querySelector('.blog-total b').textContent = matches.length;
    pager.replaceChildren();
    for (let page = 1; page <= count; page++) {
      const link = document.createElement('a');
      link.className = 'page-number';
      link.href = tag ? '#' + new URLSearchParams({tag, page}) : '#blog-p' + page;
      link.textContent = page;
      if (page === current) link.setAttribute('aria-current', 'page');
      pager.append(link);
    }
  }

  window.addEventListener('hashchange', () => {
    render();
    document.querySelector('.blog-index').scrollIntoView();
  });
  render();
})();
