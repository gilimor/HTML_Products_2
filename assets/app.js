(function(){
  const lang = document.documentElement.lang || 'en';
  const isHE = lang.startsWith('he');
  const base = '..';
  const dataUrl = `${base}/data/products_${isHE ? 'he' : 'en'}.json`;
  const catUrl = `${base}/data/categories.json`;

  const qs = (sel, el=document) => el.querySelector(sel);
  const qsa = (sel, el=document) => Array.from(el.querySelectorAll(sel));

  const grid = qs('#product-grid');
  const productEl = qs('#product');
  const searchEl = qs('#search');
  const filterBar = qs('.filters');
  const planEl = qs('#plan');

  // SEO helpers
  const head = document.head;
  const abs = (url)=> new URL(url, window.location.href).toString();
  const ensureLink = (attrs) => {
    let el = head.querySelector(`link[rel='${attrs.rel}']${attrs.hreflang?`[hreflang='${attrs.hreflang}']`:''}`);
    if (!el) { el = document.createElement('link'); head.appendChild(el); }
    Object.entries(attrs).forEach(([k,v])=> el.setAttribute(k, v));
  };
  const setMeta = (attr, name, content) => {
    let sel = attr === 'property' ? `meta[property='${name}']` : `meta[name='${name}']`;
    let m = head.querySelector(sel); if (!m) { m = document.createElement('meta'); m.setAttribute(attr, name); head.appendChild(m); }
    m.setAttribute('content', content);
  };

  // Keep language switch carrying id param when present.
  const langSwitch = document.getElementById('lang-switch');
  if (langSwitch && typeof URL !== 'undefined') {
    const u = new URL(window.location.href);
    const id = u.searchParams.get('id');
    if (id) {
      const target = new URL(langSwitch.getAttribute('href'), window.location.href);
      target.searchParams.set('id', id);
      langSwitch.setAttribute('href', target.toString());
    }
  }

  // Helpers to detect usable content and apply fallbacks to EN when HE missing
  function isUsableText(v){
    if (!v) return false;
    const s = String(v).trim();
    if (!s || /^TODO\b/i.test(s)) return false;
    // Treat strings that are mostly question marks as unusable
    const qm = s.replace(/[^\?]/g,'').length;
    return qm < Math.max(3, Math.ceil(s.length*0.5));
  }
  function pickText(primary, fallback){
    return isUsableText(primary) ? primary : (isUsableText(fallback) ? fallback : (primary||fallback||''));
  }
  function pickArray(primaryArr, fallbackArr){
    const a = Array.isArray(primaryArr) ? primaryArr.filter(isUsableText) : [];
    if (a.length) return a;
    const b = Array.isArray(fallbackArr) ? fallbackArr.filter(isUsableText) : [];
    return b.length ? b : (Array.isArray(primaryArr) ? primaryArr : []);
  }

  function renderCard(item, p, catsById, searchText) {
    const catList = catsById[item.id] || [];
    const el = document.createElement('article');
    el.className = 'card';
    el.setAttribute('data-id', item.id);
    el.setAttribute('data-categories', catList.join(','));
    if (searchText) el.setAttribute('data-search', String(searchText).toLowerCase());
    el.innerHTML = `
      <a class="card-link" href="./product.html?id=${encodeURIComponent(item.id)}" aria-label="${p.name}">
        <img loading="lazy" width="360" height="480" src="${p.images.front}" alt="${p.images.alt || p.name}" />
        <h3>${p.name}</h3>
        <p class="subtitle">${p.subtitle || ''}</p>
      </a>
    `;
    return el;
  }

  function applyFilters() {
    if (!grid) return;
    const term = (searchEl && searchEl.value || '').toLowerCase();
    const activeBtn = filterBar && filterBar.querySelector('button.active');
    const activeCat = activeBtn && activeBtn.getAttribute('data-filter') || 'all';
    qsa('.card', grid).forEach(card => {
      const blob = (card.getAttribute('data-search') || ((card.querySelector('h3') && card.querySelector('h3').textContent || '') + ' ' + (card.querySelector('.subtitle') && card.querySelector('.subtitle').textContent || ''))).toLowerCase();
      const cats = (card.getAttribute('data-categories') || '').split(',').filter(Boolean);
      const matchText = !term || blob.includes(term);
      const matchCat = activeCat === 'all' || cats.includes(activeCat);
      card.style.display = (matchText && matchCat) ? '' : 'none';
    });
  }

  async function loadJSON(path){
    const res = await fetch(path, {cache:'no-cache'});
    if (!res.ok) throw new Error(`Failed to load ${path}`);
    return res.json();
  }

  async function initIndex(){
    if (!grid) return;
    const marketingUrl = `${base}/data/marketing_${isHE ? 'he' : 'en'}.json`;
    const [products, categoriesMap, marketingMap] = await Promise.all([
      loadJSON(dataUrl),
      loadJSON(catUrl).catch(()=>({})),
      loadJSON(marketingUrl).catch(()=>({}))
    ]);
    // Reverse categories into id -> [cats]
    const catsById = {};
    Object.entries(categoriesMap || {}).forEach(([cat, ids])=>{
      (ids||[]).forEach(id=>{
        if (!catsById[id]) catsById[id] = [];
        catsById[id].push((cat||'').toLowerCase());
      });
    });
    grid.innerHTML = '';
    products.forEach(item => {
      const p0 = item[isHE ? 'he' : 'en'] || {};
      const en = item.en || {};
      const p = {
        name: pickText(p0.name, en.name),
        subtitle: pickText(p0.subtitle, en.subtitle),
        tagline: pickText(p0.tagline, en.tagline),
        marketing_long: pickText(p0.marketing_long, en.marketing_long),
        benefits: pickArray(p0.benefits, en.benefits),
        images: p0.images || en.images || {front:'',alt:''}
      };
      const m = marketingMap[item.id];
      if (m) {
        if (m.marketing_long) p.marketing_long = pickText(p0.marketing_long, m.marketing_long);
        if (m.benefits) p.benefits = pickArray(p0.benefits, m.benefits);
      }
      const searchText = [p.name, p.subtitle, p.tagline, p.marketing_long, (p.benefits||[]).join(' ')].filter(Boolean).join(' ');
      grid.appendChild(renderCard(item, p, catsById, searchText));
    });

    // Wire filters and search
    if (filterBar) {
      filterBar.addEventListener('click', (e)=>{
        if (e.target.tagName !== 'BUTTON') return;
        qsa('button', filterBar).forEach(b=>b.classList.remove('active'));
        e.target.classList.add('active');
        applyFilters();
      });
    }
    if (searchEl) {
      // Initialize search from ?q=
      try {
        const u = new URL(window.location.href);
        const q = u.searchParams.get('q');
        if (q) { searchEl.value = q; }
      } catch {}
      let t;
      searchEl.addEventListener('input', ()=>{
        clearTimeout(t);
        t = setTimeout(applyFilters, 120);
      });
    }

    // Apply search and set SEO for index page
    applyFilters();
    const pageTitle = isHE ? 'קטלוג מוצרים — Limor Shaked' : 'Product Catalog — Limor Shaked';
    const pageDesc = isHE ? 'קטלוג מוצרים דו-לשוני — טיפוח עור חדשני.' : 'Bilingual product catalog — Innovative skincare.';
    document.title = pageTitle;
    const metaDesc = document.querySelector('meta[name="description"]') || (()=>{ const m=document.createElement('meta'); m.setAttribute('name','description'); head.appendChild(m); return m; })();
    metaDesc.setAttribute('content', pageDesc);
    // Canonical + alternates
    ensureLink({rel:'canonical', href: abs(window.location.pathname + window.location.search)});
    const heUrl = abs('../he/index.html');
    const enUrl = abs('../en/index.html');
    ensureLink({rel:'alternate', hreflang:'he', href: heUrl});
    ensureLink({rel:'alternate', hreflang:'en', href: enUrl});
    ensureLink({rel:'alternate', hreflang:'x-default', href: enUrl});
    // Open Graph & Twitter
    setMeta('property','og:type','website');
    setMeta('property','og:title', pageTitle);
    setMeta('property','og:description', pageDesc);
    setMeta('property','og:locale', isHE ? 'he_IL' : 'en_US');
    setMeta('name','twitter:card','summary');
    setMeta('name','twitter:title', pageTitle);
    setMeta('name','twitter:description', pageDesc);
    // JSON-LD WebSite + Organization
    const ldSite = {
      '@context':'https://schema.org', '@type':'WebSite',
      name: 'Limor Shaked',
      url: abs(window.location.pathname),
      potentialAction: [{
        '@type':'SearchAction', target: abs(window.location.pathname + '?q={search_term_string}'),
        'query-input':'required name=search_term_string'
      }]
    };
    let ldEl = head.querySelector('script[type="application/ld+json"][data-kind="website"]');
    if (!ldEl) { ldEl = document.createElement('script'); ldEl.type='application/ld+json'; ldEl.setAttribute('data-kind','website'); head.appendChild(ldEl); }
    ldEl.textContent = JSON.stringify(ldSite);
    const ldOrg = { '@context':'https://schema.org', '@type':'Organization', name:'Limor Shaked' };
    let orgEl = head.querySelector('script[type="application/ld+json"][data-kind="org"]');
    if (!orgEl) { orgEl = document.createElement('script'); orgEl.type='application/ld+json'; orgEl.setAttribute('data-kind','org'); head.appendChild(orgEl); }
    orgEl.textContent = JSON.stringify(ldOrg);
  }

  function textOrTodo(v){
    return (v && String(v).trim()) ? v : 'TODO';
  }

  async function initProduct(){
    if (!productEl) return;
    const u = new URL(window.location.href);
    const id = u.searchParams.get('id');
    if (!id) {
      productEl.innerHTML = `<p class="note">${isHE ? 'שגיאה: חסר מזהה מוצר.' : 'Error: Missing product id.'}</p>`;
      return;
    }
    const marketingUrl = `${base}/data/marketing_${isHE ? 'he' : 'en'}.json`;
    const [products, marketingMap] = await Promise.all([
      loadJSON(dataUrl),
      loadJSON(marketingUrl).catch(()=>({}))
    ]);
    const item = products.find(x => x.id === id);
    if (!item) {
      productEl.innerHTML = `<p class="note">${isHE ? 'המוצר לא נמצא עבור מזהה זה.' : 'Product not found for this id.'}</p>`;
      return;
    }
    const p0 = item[isHE ? 'he' : 'en'] || {};
    const en = item.en || {};
    const m = marketingMap[id] || {};
    const p = {
      name: pickText(p0.name, en.name),
      subtitle: pickText(p0.subtitle, en.subtitle),
      tagline: pickText(p0.tagline, en.tagline),
      marketing_long: pickText(p0.marketing_long, m.marketing_long || en.marketing_long),
      benefits: pickArray(p0.benefits, m.benefits || en.benefits),
      directions: pickText(p0.directions, en.directions),
      key_actives: pickArray(p0.key_actives, en.key_actives),
      inci: pickText(p0.inci, en.inci),
      warnings: pickText(p0.warnings, en.warnings),
      volume: pickText(p0.volume, en.volume),
      seo: p0.seo || en.seo || {},
      images: p0.images || en.images || {front:'',alt:''}
    };
    const nameEl = qs('#product-name');
    if (nameEl) nameEl.textContent = p.name;
    const subEl = qs('#product-subtitle');
    if (subEl) subEl.textContent = p.subtitle || '';
    const tagEl = qs('#product-tagline');
    if (tagEl) tagEl.textContent = p.tagline || '';
    const img = qs('#img-front');
    if (img) {
      img.setAttribute('src', p.images.front);
      img.setAttribute('alt', p.images.alt || p.name);
      img.setAttribute('loading','lazy');
    }
    const imgAlt = qs('#img-alt');
    if (imgAlt) imgAlt.textContent = p.images.alt || p.name;
    const ben = qs('#benefits');
    if (ben) {
      ben.innerHTML = (p.benefits||[]).map(b=>`<li>${b}</li>`).join('');
    }
    const dir = qs('#directions');
    if (dir) dir.textContent = textOrTodo(p.directions);
    const ka = qs('#key-actives');
    if (ka) {
      ka.innerHTML = (p.key_actives||[]).map(a=>`<li>${a}</li>`).join('');
      if (!p.key_actives || !p.key_actives.length) ka.innerHTML = `<li>TODO</li>`;
    }
    const inci = qs('#inci');
    if (inci) inci.textContent = textOrTodo(p.inci);
    const warn = qs('#warnings');
    if (warn) warn.textContent = textOrTodo(p.warnings);
    const vol = qs('#volume');
    if (vol) vol.textContent = textOrTodo(p.volume);
    // Update SEO title/description if present
    if (p.seo && p.seo.title) document.title = p.seo.title;
    const metaDesc = document.querySelector('meta[name="description"]') || (()=>{ const m=document.createElement('meta'); m.setAttribute('name','description'); head.appendChild(m); return m; })();
    if (p.seo && p.seo.description) metaDesc.setAttribute('content', p.seo.description);
    // SEO: canonical + alternates
    ensureLink({rel:'canonical', href: abs(window.location.pathname + window.location.search)});
    const heUrl = abs('../he/product.html?id=' + encodeURIComponent(id));
    const enUrl = abs('../en/product.html?id=' + encodeURIComponent(id));
    ensureLink({rel:'alternate', hreflang:'he', href: heUrl});
    ensureLink({rel:'alternate', hreflang:'en', href: enUrl});
    ensureLink({rel:'alternate', hreflang:'x-default', href: enUrl});
    // Open Graph & Twitter
    const setMeta = (attr, name, content) => {
      let sel = attr === 'property' ? `meta[property='${name}']` : `meta[name='${name}']`;
      let m = head.querySelector(sel); if (!m) { m = document.createElement('meta'); m.setAttribute(attr, name); head.appendChild(m); }
      m.setAttribute('content', content);
    };
    setMeta('property','og:type','product');
    setMeta('property','og:title', p.seo?.title || p.name);
    setMeta('property','og:description', p.seo?.description || '');
    setMeta('property','og:image', abs(p.images.front));
    setMeta('property','og:locale', isHE ? 'he_IL' : 'en_US');
    setMeta('name','twitter:card','summary_large_image');
    setMeta('name','twitter:title', p.seo?.title || p.name);
    setMeta('name','twitter:description', p.seo?.description || '');
    setMeta('name','twitter:image', abs(p.images.front));
    // JSON-LD Product
    const ld = {
      '@context': 'https://schema.org',
      '@type': 'Product',
      name: p.name,
      description: p.seo?.description || p.tagline || '',
      image: [abs(p.images.front)],
      brand: { '@type': 'Brand', name: 'Limor Shaked' }
    };
    let ldEl = head.querySelector('script[type="application/ld+json"][data-kind="product"]');
    if (!ldEl) { ldEl = document.createElement('script'); ldEl.type = 'application/ld+json'; ldEl.setAttribute('data-kind','product'); head.appendChild(ldEl); }
    ldEl.textContent = JSON.stringify(ld);
    // JSON-LD Breadcrumbs
    const bc = {
      '@context': 'https://schema.org',
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: isHE ? 'קטלוג' : 'Catalog', item: abs(`../${isHE?'he':'en'}/index.html`) },
        { '@type': 'ListItem', position: 2, name: p.name, item: abs(window.location.pathname + window.location.search) }
      ]
    };
    let bcEl = head.querySelector('script[type="application/ld+json"][data-kind="breadcrumbs"]');
    if (!bcEl) { bcEl = document.createElement('script'); bcEl.type = 'application/ld+json'; bcEl.setAttribute('data-kind','breadcrumbs'); head.appendChild(bcEl); }
    bcEl.textContent = JSON.stringify(bc);
  }

  async function initMarketing(){
    if (!planEl) return;
    const marketingUrl = `${base}/data/marketing_${isHE ? 'he' : 'en'}.json`;
    const [products, marketingMap] = await Promise.all([
      loadJSON(dataUrl),
      loadJSON(marketingUrl).catch(()=>({}))
    ]);
    const byId = {};
    products.forEach(it=> byId[it.id]=it[isHE?'he':'en']);
    planEl.innerHTML = '';
    Object.keys(marketingMap).forEach(id => {
      const p = byId[id];
      const m = marketingMap[id] || {};
      if (!p) return;
      const card = document.createElement('article');
      card.className = 'card';
      const link = `./product.html?id=${encodeURIComponent(id)}`;
      const heading = isHE ? 'תכנית ומסרים' : 'Plan & Messages';
      card.innerHTML = `
        <a class="card-link" href="${link}" aria-label="${p.name}">
          <img loading="lazy" width="360" height="480" src="${p.images.front}" alt="${p.images.alt || p.name}" />
          <h3>${p.name}</h3>
          <p class="subtitle">${p.subtitle || ''}</p>
        </a>
        <div class="copy">
          <h4>${heading}</h4>
          <p>${m.marketing_long || p.marketing_long || ''}</p>
          ${Array.isArray(m.benefits) && m.benefits.length ? `<ul>${m.benefits.map(b=>`<li>${b}</li>`).join('')}</ul>` : ''}
        </div>
      `;
      planEl.appendChild(card);
    });

    // SEO for marketing page
    const pageTitle = isHE ? 'שיווק — Limor Shaked' : 'Marketing — Limor Shaked';
    const pageDesc = isHE ? 'תכנית ותכני שיווק — סקירה ותכנון.' : 'Marketing plan and messages overview.';
    document.title = pageTitle;
    const metaDesc = document.querySelector('meta[name="description"]') || (()=>{ const m=document.createElement('meta'); m.setAttribute('name','description'); head.appendChild(m); return m; })();
    metaDesc.setAttribute('content', pageDesc);
    ensureLink({rel:'canonical', href: abs(window.location.pathname)});
    const heUrl = abs('../he/marketing.html');
    const enUrl = abs('../en/marketing.html');
    ensureLink({rel:'alternate', hreflang:'he', href: heUrl});
    ensureLink({rel:'alternate', hreflang:'en', href: enUrl});
    ensureLink({rel:'alternate', hreflang:'x-default', href: enUrl});
    setMeta('property','og:type','website');
    setMeta('property','og:title', pageTitle);
    setMeta('property','og:description', pageDesc);
    setMeta('property','og:locale', isHE ? 'he_IL' : 'en_US');
    setMeta('name','twitter:card','summary');
    setMeta('name','twitter:title', pageTitle);
    setMeta('name','twitter:description', pageDesc);
  }

  // Initialize pages
  initIndex().catch(()=>{});
  initProduct().catch(()=>{});
  initMarketing().catch(()=>{});
})();
