/* Local typeahead for the DoukiMD search index. */
(function () {
  'use strict';

  const INDEX_URL = new URL(document.currentScript.dataset.index, document.baseURI);
  const BASE = new URL('./', INDEX_URL);
  const MAX_RESULTS = 8;
  const MIN_QUERY_LEN = 2;
  let pending;
  const fold = value => value.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
  const tokenize = value => fold(value).match(/[\p{L}\p{N}_]+/gu) || [];

  function injectBaseStylesOnce() {
    if (document.getElementById('osl-search-styles')) return;
    const css = `
      .osl-search-panel {
        position: absolute;
        z-index: 1055; /* above navbar/offcanvas */
        min-width: 280px;
        max-width: 560px;
        max-height: 60vh;
        overflow-y: auto;
        background: var(--dd-bg, rgba(20,20,28,.98));
        border: 1px solid var(--dd-border, rgba(255,255,255,.12));
        border-radius: .5rem;
        box-shadow: 0 6px 28px rgba(0,0,0,.25);
        padding: .35rem;
      }
      .osl-search-item {
        display: block;
        text-decoration: none;
        padding: .5rem .6rem;
        border-radius: .375rem;
        color: var(--fg, #e8e8ea);
      }
      .osl-search-item:hover,
      .osl-search-item.is-active {
        background: var(--dd-hover-bg, rgba(255,255,255,.08));
        color: var(--dd-hover, #fff);
      }
      .osl-search-title {
        font-weight: 600;
        line-height: 1.25;
        margin: 0 0 .15rem 0;
      }
      .osl-search-snippet {
        font-size: .875rem;
        line-height: 1.25rem;
        opacity: .82;
        margin: 0;
      }
      .osl-search-empty {
        padding: .6rem .7rem;
        color: var(--fg, #e8e8ea);
        opacity: .8;
      }
      .osl-search-mark { background: rgba(255, 208, 0, .35); border-radius: .2rem; }

      /* Added outline and keyboard focus enhancements */
      #osl-search,
      #osl-search-mobile {
        outline: 1px solid #e0e0e0;
        outline-offset: 2px;
        transition: all 0.2s ease;
        border: 1px solid var(--border-color, rgba(255,255,255,.12));
        border-radius: 6px;
      }

      #osl-search:hover,
      #osl-search-mobile:hover {
        border-color: var(--md-primary-fg-color, #1976d2);
      }

      #osl-search:focus,
      #osl-search-mobile:focus {
        outline: 2px solid var(--md-primary-fg-color, #1976d2);
        border-color: var(--md-primary-fg-color, #1976d2);
        box-shadow: 0 0 0 4px var(--md-primary-fg-color-transparent, rgba(25, 118, 210, 0.1));
      }

      /* Search container styles */
      .search-container {
        position: relative;
        display: inline-block;
      }

      .search-container:focus-within .search-hint {
        opacity: 1;
      }

      /* Add keyboard shortcut hint */
      .search-hint {
        position: absolute;
        right: 10px;
        top: 50%;
        transform: translateY(-50%);
        font-size: 12px;
        opacity: 0.6;
        pointer-events: none;
        transition: opacity 0.2s ease;
      }

      /* Hide hint when input has content */
      .search-container input:not(:placeholder-shown) + .search-hint,
      .search-container input:focus + .search-hint {
        opacity: 0;
        visibility: hidden;
      }
    `;
    const style = document.createElement('style');
    style.id = 'osl-search-styles';
    style.textContent = css;
    document.head.appendChild(style);
  }

  async function buildIndex() {
    const response = await fetch(INDEX_URL, { credentials: 'same-origin' });
    if (!response.ok) throw new Error('Search index unavailable');
    const records = await response.json();
    const docs = records.map(({ schema_version, title, text, url }) => {
      if (schema_version !== 1 || ![title, text, url].every(v => typeof v === 'string') ||
          !url || /^(?:\/|[a-z][a-z\d+.-]*:)|[\\\s]|%2f|%5c/i.test(url)) {
        throw new Error('Invalid search record');
      }
      const target = new URL(url, BASE);
      if (target.origin !== BASE.origin || !target.pathname.startsWith(BASE.pathname)) {
        throw new Error('Invalid search destination');
      }
      return { title, text, href: target.href };
    });
    const index = lunr(function () {
      this.use(lunr.multiLanguage('en', 'es', 'pt'));
      this.ref('id');
      this.field('title', { boost: 10 });
      this.field('text');
      docs.forEach(({title, text}, id) => this.add({
        id: String(id), title: tokenize(title).join(' '), text: tokenize(text).join(' ')
      }));
    });
    return { docs, index };
  }

  async function search(query) {
    // Required terms must exclude the same stop words as the local index.
    const filters = [lunr.stopWordFilter, lunr.es.stopWordFilter, lunr.pt.stopWordFilter];
    const words = new Set(tokenize(query).filter(word => filters.every(filter => filter(word))));
    if (!words.size) return [];
    if (!pending) pending = buildIndex().catch(error => {
      pending = null;
      throw error;
    });
    const { index, docs } = await pending;
    const hits = index.query(q => {
      for (const term of words) q.term(term, { presence: lunr.Query.presence.REQUIRED });
    });
    const pages = new Set();
    const matches = [];
    for (const {ref} of hits) {
      const doc = docs[ref];
      const page = doc.href.split('#')[0];
      if (pages.has(page)) continue;
      pages.add(page);
      matches.push(doc);
      if (matches.length === MAX_RESULTS) break;
    }
    return matches;
  }

  function snippet(text, query) {
    const match = tokenize(query).map(word => text.toLowerCase().indexOf(word))
      .find(offset => offset >= 0);
    const start = Math.max(0, (match || 0) - 40);
    return (start ? '…' : '') + text.slice(start, start + 160) +
      (text.length > start + 160 ? '…' : '');
  }

  // --- UI (panel) ---------------------------------------------------------

  function mkPanel() {
    const div = document.createElement('div');
    div.className = 'osl-search-panel';
    div.setAttribute('role', 'listbox');
    div.style.display = 'none';
    document.body.appendChild(div);
    return div;
  }

  function positionPanel(panel, inputEl) {
    const r = inputEl.getBoundingClientRect();
    const scrollY = window.scrollY || document.documentElement.scrollTop;
    const scrollX = window.scrollX || document.documentElement.scrollLeft;
    const width = Math.min(Math.max(r.width, 320), 560, innerWidth - 24);
    panel.style.left = `${Math.min(r.left, innerWidth - width - 12) + scrollX}px`;
    panel.style.top = `${r.bottom + scrollY + 6}px`;
    panel.style.width = `${width}px`;
  }

  function renderResults(panel, items, rawQuery) {
    panel.replaceChildren();
    if (!items.length) {
      const empty = document.createElement('div');
      empty.className = 'osl-search-empty';
      empty.textContent =
        rawQuery && rawQuery.length >= MIN_QUERY_LEN
          ? 'No results'
          : 'Type to search…';
      panel.appendChild(empty);
      return;
    }
    items.forEach((doc, idx) => {
      const a = document.createElement('a');
      a.className = 'osl-search-item';
      a.href = doc.href;
      a.id = panel.id + '-' + idx;
      a.setAttribute('role', 'option');

      const title = document.createElement('div');
      title.className = 'osl-search-title';
      title.textContent = doc.title || '(untitled)';

      const snip = document.createElement('p');
      snip.className = 'osl-search-snippet';
      snip.textContent = snippet(doc.text, rawQuery);

      a.appendChild(title);
      a.appendChild(snip);
      a.dataset.index = String(idx);
      panel.appendChild(a);
    });
  }

  function activateItem(panel, nextIndex) {
    const items = Array.from(panel.querySelectorAll('.osl-search-item'));
    if (!items.length) return -1;
    items.forEach(el => { el.classList.remove('is-active'); el.setAttribute('aria-selected', 'false'); });
    const idx = Math.max(0, Math.min(nextIndex, items.length - 1));
    items[idx].classList.add('is-active');
    items[idx].setAttribute('aria-selected', 'true');
    document.getElementById(panel.id.slice(0, -8)).setAttribute('aria-activedescendant', items[idx].id);
    items[idx].scrollIntoView({ block: 'nearest' });
    return idx;
  }

  function currentActiveIndex(panel) {
    const active = panel.querySelector('.osl-search-item.is-active');
    return active ? parseInt(active.dataset.index, 10) : -1;
  }

  function navigateActive(panel) {
    const active =
      panel.querySelector('.osl-search-item.is-active') ||
      panel.querySelector('.osl-search-item');
    if (active) window.location.assign(active.href);
  }

  // --- Per-input wiring ----------------------------------------------------

  function wireInput(inputEl) {
    if (!inputEl || inputEl.__oslWired__) return;
    inputEl.__oslWired__ = true;

    // Add ARIA attributes
    inputEl.setAttribute('role', 'searchbox');
    inputEl.setAttribute('aria-label', 'Search');
    inputEl.setAttribute('aria-expanded', 'false');

    injectBaseStylesOnce();
    const panel = mkPanel();
    panel.id = inputEl.id + '-results';
    inputEl.setAttribute('aria-controls', panel.id);
    inputEl.form.addEventListener('submit', event => event.preventDefault());
    let generation = 0;

    function openPanel() {
      positionPanel(panel, inputEl);
      panel.style.display = 'block';
      inputEl.setAttribute('aria-expanded', 'true');
    }

    function updatePosition() {
      if (panel.style.display !== 'none') positionPanel(panel, inputEl);
    }

    function closePanel(panel) {
      inputEl.removeAttribute('aria-activedescendant');
      generation++;
      clearTimeout(t);
      panel.style.display = 'none';
      panel.replaceChildren();
      inputEl.setAttribute('aria-expanded', 'false');
    }
    // Debounce to keep it snappy
    let t = null;
    function onInput() {
      const current = ++generation;
      inputEl.removeAttribute("aria-activedescendant");
      panel.replaceChildren();
      clearTimeout(t);
      t = setTimeout(async () => {
        const q = inputEl.value || '';
        if (q.trim().length < MIN_QUERY_LEN) {
          closePanel(panel);
          return;
        }
        try {
          const items = await search(q);
          if (current !== generation) return;
          renderResults(panel, items, q);
          openPanel();
          activateItem(panel, 0);
        } catch (e) {
          if (current !== generation) return;
          panel.textContent = 'Search unavailable. Type to retry.';
          openPanel();
        }
      }, 120);
    }

    function onKey(e) {
      if (
        panel.style.display === 'none' &&
        (e.key === 'ArrowDown' || e.key === 'ArrowUp')
      ) {
        openPanel();
      }
      switch (e.key) {
        case 'ArrowDown':
          e.preventDefault();
          activateItem(panel, currentActiveIndex(panel) + 1);
          break;
        case 'ArrowUp':
          e.preventDefault();
          activateItem(panel, currentActiveIndex(panel) - 1);
          break;
        case 'Enter':
          // If the panel is open and we have results, navigate the active item
          if (panel.style.display !== 'none') {
            const anyItem = panel.querySelector('.osl-search-item');
            if (anyItem) {
              e.preventDefault();
              navigateActive(panel);
              closePanel(panel);
            }
          }
          break;
        case 'Escape':
          if (panel.style.display !== "none") e.stopPropagation();
          closePanel(panel);
          break;
      }
    }

    function onFocus() {
      if (inputEl.value.trim().length >= MIN_QUERY_LEN) onInput();
    }

    function onBlur(e) {
      // delay to allow clicks
      setTimeout(() => {
        if (!panel.contains(document.activeElement)) closePanel(panel);
      }, 120);
    }

    // Clicks inside panel: follow links, also set active on hover
    panel.addEventListener('mousemove', (e) => {
      const a = e.target.closest('.osl-search-item');
      if (a && panel.contains(a)) {
        const idx = parseInt(a.dataset.index, 10);
        if (!Number.isNaN(idx)) {
          activateItem(panel, idx);
        }
      }
    });
    panel.addEventListener('click', (e) => {
      const a = e.target.closest('a.osl-search-item');
      if (!a) return;
      e.preventDefault();
      window.location.assign(a.href);
      closePanel(panel);
    });

    // Outside click closes panel
    document.addEventListener('click', (e) => {
      if (e.target === inputEl) return;
      if (panel.contains(e.target)) return;
      if (!panel.contains(e.target)) closePanel(panel);
    });

    // Reposition on scroll/resize
    window.addEventListener('scroll', updatePosition, { passive: true });
    window.addEventListener('resize', updatePosition);

    inputEl.setAttribute('autocomplete', 'off');
    inputEl.addEventListener('input', onInput);
    inputEl.addEventListener('keydown', onKey);
    inputEl.addEventListener('focus', onFocus);
    inputEl.addEventListener('blur', onBlur);
  }

  function setupKeyboardShortcuts() {
    document.addEventListener('keydown', (e) => {
      // Check for Ctrl+K or Cmd+K
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        const searchInput =
          Array.from(document.querySelectorAll('#osl-search, #osl-search-mobile'))
            .find(input => input.getClientRects().length);
        if (searchInput) {
          searchInput.focus();
        }
      }
    });
  }

  // Optional: auto-wire known fields if present
  document.addEventListener('DOMContentLoaded', () => {
    const desktop = document.getElementById('osl-search');
    const mobile = document.getElementById('osl-search-mobile');

    if (desktop) {
      // Wrap search input in container
      const container = document.createElement('div');
      container.className = 'search-container';
      desktop.parentNode.insertBefore(container, desktop);
      container.appendChild(desktop);

      wireInput(desktop);

      // Add keyboard shortcut hint inside container
      const hint = document.createElement('span');
      hint.className = 'search-hint';
      hint.textContent = navigator.platform.includes('Mac') ? '⌘K' : 'Ctrl+K';
      container.appendChild(hint);
    }

    if (mobile) {
      // Wrap mobile search input in container
      const container = document.createElement('div');
      container.className = 'search-container';
      mobile.parentNode.insertBefore(container, mobile);
      container.appendChild(mobile);

      wireInput(mobile);
    }

    setupKeyboardShortcuts();
  });
})();
