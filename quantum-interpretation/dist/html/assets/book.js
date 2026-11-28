/* 『量子力学の解釈問題』HTML 版のスクリプト。
   file:// で開いても動くよう、fetch / ES module / 外部リソースは使わない。 */
(function () {
  'use strict';
  var root = document.documentElement;
  var CFG = window.QI_CONFIG || {};
  var store = {
    get: function (k) { try { return window.localStorage.getItem('qi-' + k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem('qi-' + k, v); } catch (e) { /* file:// で不可の場合 */ } }
  };
  function $(sel, el) { return (el || document).querySelector(sel); }
  function $all(sel, el) { return Array.prototype.slice.call((el || document).querySelectorAll(sel)); }
  function isMobile() { return window.matchMedia('(max-width: 900px)').matches; }

  /* ---------------------------------------------------------------- テーマ・書体 */
  var themeListeners = [];
  function currentTheme() { return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light'; }
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    store.set('theme', t);
    themeListeners.forEach(function (fn) { try { fn(t); } catch (e) { console.error(e); } });
  }
  function initControls() {
    var b = $('#btn-theme');
    if (b) b.addEventListener('click', function () { setTheme(currentTheme() === 'dark' ? 'light' : 'dark'); });
    var f = $('#btn-font');
    if (f) f.addEventListener('click', function () {
      var next = root.getAttribute('data-font') === 'gothic' ? 'mincho' : 'gothic';
      root.setAttribute('data-font', next);
      store.set('font', next);
    });
    var m = $('#btn-menu');
    if (m) m.addEventListener('click', function () {
      if (isMobile()) {
        root.setAttribute('data-drawer', root.getAttribute('data-drawer') === 'open' ? 'closed' : 'open');
      } else {
        var closed = root.getAttribute('data-sidebar') === 'closed';
        root.setAttribute('data-sidebar', closed ? 'open' : 'closed');
        store.set('sidebar', closed ? 'open' : 'closed');
      }
    });
    var bd = $('.sidebar-backdrop');
    if (bd) bd.addEventListener('click', closeDrawer);
    var s = $('#btn-search');
    if (s) s.addEventListener('click', function () { openSearch(); });
  }
  function closeDrawer() { root.setAttribute('data-drawer', 'closed'); }

  /* ---------------------------------------------------------------- 目次 */
  function initToc() {
    $all('.toc-toggle').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var li = btn.closest('.toc-chapter');
        var open = li.classList.toggle('open');
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
    $all('.sidebar .toc a').forEach(function (a) {
      a.addEventListener('click', function () { if (isMobile()) closeDrawer(); });
    });
    var cur = $('.toc-chapter.current, .toc-top.current, .toc-extra.current');
    if (cur) scrollSidebarTo(cur);
  }
  function scrollSidebarTo(el) {
    var sb = $('.sidebar');
    if (!sb || !el) return;
    var r = el.getBoundingClientRect(), s = sb.getBoundingClientRect();
    if (r.top < s.top + 40 || r.bottom > s.bottom - 40) {
      sb.scrollTop += r.top - s.top - s.height / 3;
    }
  }

  /* 現在位置のハイライト（スクロールスパイ） */
  function initScrollSpy() {
    var heads = $all('article h2[id], article h3[id]');
    var chapters = CFG.single ? $all('article.chapter[id]') : [];
    if (!heads.length && !chapters.length) return;
    var linkMap = {};
    $all('.toc a[href*="#"], .pagetoc a[href*="#"]').forEach(function (a) {
      var id = decodeURIComponent(a.getAttribute('href').split('#')[1] || '');
      (linkMap[id] = linkMap[id] || []).push(a);
    });
    var active = [], activeChapter = null, ticking = false;
    function lastAbove(list, y) {
      var lo = 0, hi = list.length - 1, ans = -1;
      while (lo <= hi) {
        var mid = (lo + hi) >> 1;
        if (list[mid].getBoundingClientRect().top <= y) { ans = mid; lo = mid + 1; } else { hi = mid - 1; }
      }
      return ans < 0 ? null : list[ans];
    }
    function update() {
      ticking = false;
      var y = 110;
      var h = lastAbove(heads, y);
      var ch = chapters.length ? lastAbove(chapters, y) : null;
      if (ch && h && !ch.contains(h)) h = null;
      active.forEach(function (a) { a.classList.remove('active'); });
      active = [];
      if (h) {
        var ids = [h.id];
        if (h.tagName === 'H3') {  // 小節なら、親の節も強調する
          var i = heads.indexOf(h);
          while (i >= 0 && heads[i].tagName !== 'H2') i--;
          if (i >= 0) ids.push(heads[i].id);
        }
        ids.forEach(function (id) {
          (linkMap[id] || []).forEach(function (a) { a.classList.add('active'); active.push(a); });
        });
      }
      if (chapters.length && ch !== activeChapter) {
        activeChapter = ch;
        $all('.toc-chapter.current').forEach(function (li) { li.classList.remove('current', 'open'); });
        if (ch) {
          var a = (linkMap[ch.id] || [])[0];
          var li = a && a.closest('.toc-chapter');
          if (li) { li.classList.add('current', 'open'); scrollSidebarTo(li); }
        }
      }
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  /* ---------------------------------------------------------------- 検索 */
  var searchIndex = null, searchLoading = false, searchWaiters = [];
  function norm(s) {
    try { s = s.normalize('NFKC'); } catch (e) { /* 古い環境 */ }
    return s.toLowerCase();
  }
  function loadIndex(cb) {
    if (searchIndex) { cb(searchIndex); return; }
    searchWaiters.push(cb);
    if (searchLoading) return;
    searchLoading = true;
    function ready() {
      searchIndex = (window.QI_SEARCH_INDEX || []).map(function (e) {
        return { p: e.p, a: e.a, t: e.t, c: e.c, x: e.x, nt: norm(e.t), nx: norm(e.x) };
      });
      searchWaiters.forEach(function (f) { f(searchIndex); });
      searchWaiters = [];
    }
    if (window.QI_SEARCH_INDEX) { ready(); return; }
    var s = document.createElement('script');
    s.src = CFG.searchIndex || 'assets/search-index.js';
    s.onload = ready;
    s.onerror = function () { setStatus('検索用の索引を読み込めませんでした。'); };
    document.head.appendChild(s);
  }
  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  function setStatus(msg) { var st = $('.search-status'); if (st) st.textContent = msg; }
  function highlightText(text, terms) {
    // text を HTML にし、terms（正規化済み）に一致する部分を <mark> で囲む
    var n = norm(text);
    if (n.length !== text.length) return esc(text);  // 正規化で長さが変わる場合は強調しない
    var marks = [];
    terms.forEach(function (t) {
      var i = 0;
      while ((i = n.indexOf(t, i)) >= 0) { marks.push([i, i + t.length]); i += t.length; }
    });
    if (!marks.length) return esc(text);
    marks.sort(function (a, b) { return a[0] - b[0]; });
    var out = '', pos = 0;
    marks.forEach(function (m) {
      if (m[0] < pos) return;
      out += esc(text.slice(pos, m[0])) + '<mark>' + esc(text.slice(m[0], m[1])) + '</mark>';
      pos = m[1];
    });
    return out + esc(text.slice(pos));
  }
  function doSearch(q) {
    var sb = $('.sidebar'), box = $('.search'), list = $('.search-results');
    var terms = norm(q).split(/\s+/).filter(Boolean);
    box.classList.toggle('has-query', q.length > 0);
    if (!terms.length) { sb.classList.remove('searching'); list.innerHTML = ''; setStatus(''); return; }
    sb.classList.add('searching');
    loadIndex(function (index) {
      var hits = [];
      index.forEach(function (e) {
        var score = 0;
        for (var i = 0; i < terms.length; i++) {
          var t = terms[i], inTitle = e.nt.indexOf(t) >= 0, pos = e.nx.indexOf(t);
          if (!inTitle && pos < 0) return;
          score += inTitle ? 20 : 0;
          var c = 0, p = pos;
          while (p >= 0 && c < 20) { c++; p = e.nx.indexOf(t, p + t.length); }
          score += c;
        }
        hits.push({ e: e, score: score });
      });
      hits.sort(function (a, b) { return b.score - a.score; });
      var total = hits.length;
      hits = hits.slice(0, 60);
      setStatus(total ? total + ' 件' + (total > 60 ? '（上位 60 件を表示）' : '') : '見つかりませんでした');
      list.innerHTML = hits.map(function (h) {
        var e = h.e, pos = e.nx.indexOf(terms[0]);
        for (var i = 1; pos < 0 && i < terms.length; i++) pos = e.nx.indexOf(terms[i]);
        var start = Math.max(0, pos - 28), snip = e.x.slice(start, start + 96);
        var href = (CFG.single ? '' : e.p) + '#' + encodeURIComponent(e.a).replace(/%3A/g, ':');
        return '<li><a href="' + href + '" data-q="' + esc(q) + '"><span class="r-title">' + highlightText(e.t, terms) +
          '</span><span class="r-chapter">' + esc(e.c) + '</span><span class="r-snippet">' +
          (start > 0 ? '…' : '') + highlightText(snip, terms) + (start + 96 < e.x.length ? '…' : '') + '</span></a></li>';
      }).join('');
    });
  }
  function openSearch() {
    if (isMobile()) root.setAttribute('data-drawer', 'open');
    else root.setAttribute('data-sidebar', 'open');
    var input = $('#search-input');
    if (input) { input.focus(); input.select(); }
  }
  function initSearch() {
    var input = $('#search-input');
    if (!input) return;
    var timer = null;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { doSearch(input.value.trim()); }, 120);
    });
    input.addEventListener('focus', function () { loadIndex(function () {}); });
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { input.value = ''; doSearch(''); input.blur(); }
      if (ev.key === 'Enter') { var first = $('.search-results a'); if (first) first.click(); }
    });
    var clear = $('.search-clear');
    if (clear) clear.addEventListener('click', function () { input.value = ''; doSearch(''); input.focus(); });
    document.addEventListener('keydown', function (ev) {
      var tag = (ev.target && ev.target.tagName) || '';
      if (ev.key === '/' && !ev.ctrlKey && !ev.metaKey && tag !== 'INPUT' && tag !== 'TEXTAREA' && tag !== 'SELECT') {
        ev.preventDefault();
        openSearch();
      }
    });
    // 検索結果から移動するとき、検索語を次のページに渡す（本文中の一致箇所を強調するため）
    $('.search-results').addEventListener('click', function (ev) {
      var a = ev.target.closest('a');
      if (!a) return;
      try { window.sessionStorage.setItem('qi-hl', a.getAttribute('data-q') || ''); } catch (e) { /* 無視 */ }
      if (isMobile()) closeDrawer();
      var hash = a.getAttribute('href').split('#')[1];
      var samePage = CFG.single || a.pathname === window.location.pathname;
      if (samePage) setTimeout(function () { applyHighlight(decodeURIComponent(hash || '')); }, 30);
    });
    applyHighlight(decodeURIComponent((window.location.hash || '').slice(1)));
  }
  function clearHighlight() {
    $all('mark.hl').forEach(function (m) {
      var p = m.parentNode;
      p.replaceChild(document.createTextNode(m.textContent), m);
      p.normalize();
    });
  }
  function applyHighlight(anchorId) {
    var q = null;
    try { q = window.sessionStorage.getItem('qi-hl'); window.sessionStorage.removeItem('qi-hl'); } catch (e) { /* 無視 */ }
    clearHighlight();
    if (!q) return;
    var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    var scope = $('article') && (CFG.single ? (document.getElementById(anchorId) || {}).closest
      ? document.getElementById(anchorId).closest('article') : null : $('main')) || $('main');
    if (!scope || !terms.length) return;
    var walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode;
        if (!p || p.closest('.katex, script, style, .secnum')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [], n;
    while ((n = walker.nextNode())) nodes.push(n);
    var first = null, anchor = anchorId ? document.getElementById(anchorId) : null, count = 0;
    nodes.forEach(function (node) {
      var text = node.nodeValue, low = text.toLowerCase(), ranges = [];
      terms.forEach(function (t) {
        var i = 0;
        while ((i = low.indexOf(t, i)) >= 0) { ranges.push([i, i + t.length]); i += t.length; }
      });
      if (!ranges.length || count > 2000) return;
      ranges.sort(function (a, b) { return a[0] - b[0]; });
      var frag = document.createDocumentFragment(), pos = 0;
      ranges.forEach(function (r) {
        if (r[0] < pos) return;
        frag.appendChild(document.createTextNode(text.slice(pos, r[0])));
        var m = document.createElement('mark');
        m.className = 'hl';
        m.textContent = text.slice(r[0], r[1]);
        frag.appendChild(m);
        count++;
        if (!first && (!anchor || (anchor.compareDocumentPosition(m) & Node.DOCUMENT_POSITION_FOLLOWING))) first = m;
        pos = r[1];
      });
      frag.appendChild(document.createTextNode(text.slice(pos)));
      node.parentNode.replaceChild(frag, node);
    });
    if (first) setTimeout(function () { first.scrollIntoView({ block: 'center' }); }, 60);
    document.addEventListener('keydown', function onEsc(ev) {
      if (ev.key === 'Escape') { clearHighlight(); document.removeEventListener('keydown', onEsc); }
    });
  }

  /* ---------------------------------------------------------------- 索引ページの絞り込み */
  function initTermFilter() {
    var input = $('.termfilter');
    if (!input) return;
    input.addEventListener('input', function () {
      var q = norm(input.value.trim());
      $all('.termlist li').forEach(function (li) {
        li.style.display = !q || norm(li.textContent).indexOf(q) >= 0 ? '' : 'none';
      });
    });
  }

  /* ---------------------------------------------------------------- インタラクティブ図
     interactive/README.md の規約を参照。ビルド時に各モジュールは
     QIInteractive.register(name, module) を呼ぶ通常のスクリプトに変換されている。 */
  var QI = window.QIInteractive = window.QIInteractive || { modules: {} };
  QI.register = function (name, mod) { QI.modules[name] = mod; tryMountAll(); };
  QI.onThemeChange = function (fn) { themeListeners.push(fn); };
  function mountFigure(fig) {
    if (fig.__qiState) return;
    var name = fig.getAttribute('data-interactive');
    var mod = QI.modules[name];
    if (!mod || typeof mod.mount !== 'function') return;
    var container = $('.figure-body', fig);
    if (!container) return;
    var staticImg = $('img', container);
    var original = $all(':scope > *', container);
    fig.__qiState = 'mounting';
    function restore(err) {
      console.error('[interactive:' + name + '] 静止図に戻します', err);
      while (container.firstChild) container.removeChild(container.firstChild);
      original.forEach(function (el) { container.appendChild(el); });
      if (staticImg) staticImg.hidden = false;
      fig.classList.remove('is-mounted');
      fig.__qiState = 'failed';
    }
    try {
      var ret = mod.mount(container, {
        staticImg: staticImg,
        name: name,
        figure: fig,
        theme: currentTheme(),
        onThemeChange: QI.onThemeChange
      });
      if (ret && typeof ret.then === 'function') {
        ret.then(function () { fig.classList.add('is-mounted'); fig.__qiState = 'mounted'; }, restore);
      } else {
        fig.classList.add('is-mounted');
        fig.__qiState = 'mounted';
      }
    } catch (e) { restore(e); }
  }
  var figObserver = null;
  function tryMountAll() {
    $all('figure.interactive[data-interactive]').forEach(function (fig) {
      if (fig.__qiState || fig.__qiObserved) return;
      if (!QI.modules[fig.getAttribute('data-interactive')]) return;
      if ('IntersectionObserver' in window) {
        if (!figObserver) {
          figObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (en) {
              if (en.isIntersecting) { figObserver.unobserve(en.target); mountFigure(en.target); }
            });
          }, { rootMargin: '300px 0px' });
        }
        fig.__qiObserved = true;
        figObserver.observe(fig);
      } else {
        mountFigure(fig);
      }
    });
  }

  /* ---------------------------------------------------------------- その他 */
  function initLinks() {
    $all('main a[href^="http"]').forEach(function (a) {
      a.setAttribute('target', '_blank');
      a.setAttribute('rel', 'noopener noreferrer');
    });
  }

  function init() {
    initControls();
    initToc();
    initScrollSpy();
    initSearch();
    initTermFilter();
    initLinks();
    tryMountAll();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
