/* The Craft House — maquette v1 : interactions de démonstration (aucune donnée réelle de prix) */
(function () {
  var U = 'https://thecrafthouse.fr/wp-content/uploads/';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  /* Produits d'illustration (noms et visuels du catalogue actuel ; prix et appartenance aux sélections fictifs) */
  var P = [
    { id: 1, brand: 'Mira', name: 'Mira Bloom IPA (6x75cl) 5,5°', img: '2026/06/Bloom-IPA-Woocommerce-300x300.jpg', fmt: '75cl', style: 'IPA', cats: ['Bières', 'Affaires du moment'], tags: ['new'], price: 41.4 },
    { id: 2, brand: 'Mira', name: 'Mira NEIPA (12x33cl) 5,2°', img: '2026/02/NEIPA-Mira-300x300.jpg', fmt: '33cl', style: 'IPA', cats: ['Bières', 'Sélection traiteurs'], tags: [], price: 36.9 },
    { id: 3, brand: 'Mira', name: 'Mira Bloom IPA fût 30L 5,5°', img: '2026/06/Fut-Bloom-IPA-1-300x300.jpg', fmt: 'Fût', style: 'IPA', cats: ['Fûts'], tags: [], price: 118 },
    { id: 4, brand: '744', name: '744 Triple Bio (12x75cl)', img: '2026/06/Triple-BIO-75cl-744-300x300.jpg', fmt: '75cl', style: 'Triple', cats: ['Bières', 'Sélection traiteurs', 'Affaires du moment'], tags: ['new', 'bio'], bio: true, price: 52.8 },
    { id: 5, brand: '744', name: '744 Blonde Génépi Bio (12x75cl)', img: '2026/06/Blonde-Genepi-75cl-744-300x300.jpg', fmt: '75cl', style: 'Blonde', cats: ['Bières', 'Anti-gaspi'], tags: ['bio', 'deal'], bio: true, price: 49.5 },
    { id: 6, brand: '744', name: '744 IPA Bio (12x75cl)', img: '2026/06/IPA-BIO-75cl-744-300x300.jpg', fmt: '75cl', style: 'IPA', cats: ['Bières'], tags: ['new', 'bio'], bio: true, price: 50.2 },
    { id: 7, brand: '744', name: '744 Blanche Tahiti Bio (24x33cl)', img: '2026/06/Blanche-TAHITI-BIO-744-300x300.jpg', fmt: '33cl', style: 'Blanche', cats: ['Bières', 'Anti-gaspi'], tags: ['bio', 'deal'], bio: true, price: 58.4 },
    { id: 8, brand: 'Célestin', name: 'Célestin Héroïne (6x75cl) 5°', img: '2025/09/Celestin-Heroine-75cl-x6-300x300.png', fmt: '75cl', style: 'Blanche', cats: ['Bières', 'Sélection traiteurs', 'Affaires du moment'], tags: [], price: 38.7 },
    { id: 9, brand: 'Célestin', name: 'Célestin La Dix Champagne (12x33cl) 6,5°', img: '2025/09/Celestin-La-DIX-Champagne-33cl-x12-300x300.png', fmt: '33cl', style: 'Spéciales', cats: ['Bières', 'Sélection traiteurs'], tags: [], price: 56.9 },
    { id: 10, brand: 'Castelain', name: 'Castelain Summer Smash CAN (12x33cl) 5,5°', img: '2025/07/Castelain-Summer-x-12-300x300.png', fmt: 'CAN', style: 'IPA', cats: ['Bières', 'Anti-gaspi'], tags: ['deal'], price: 29.9 },
    { id: 11, brand: 'Castelain', name: 'Castelain NEIPA (6x75cl) 5,5°', img: '2025/07/Castelain-NEIPA-x6-300x300.png', fmt: '75cl', style: 'IPA', cats: ['Bières'], tags: [], price: 34.2 },
    { id: 12, brand: 'Barcelona', name: 'BBC Bella Lola Blond Ale CAN (12x33cl) 4°', img: '2025/09/BELLA-LOLA-Woocommerce-300x300.png', fmt: 'CAN', style: 'Blonde', cats: ['Bières', 'Anti-gaspi'], tags: ['deal'], price: 27.6 },
    { id: 13, brand: 'La Gosse', name: 'La Gosse Framboise (6x75cl)', img: '2025/03/La-Gosse-framboise-75cl-x6-300x300.png', fmt: '75cl', style: 'Soft', cats: ['Softs', 'Sélection traiteurs'], tags: [], price: 23.4 },
    { id: 14, brand: 'La Gosse', name: 'La Gosse Violette (6x75cl)', img: '2025/03/La-Gosse-violette-75cl-x6-300x300.png', fmt: '75cl', style: 'Soft', cats: ['Softs'], tags: [], price: 23.4 },
    { id: 15, brand: 'Lézergué', name: 'Cidre Doux Lézergué (6x75cl) 2°', img: '2025/03/Lezergue-Doux-x6-300x300.png', fmt: '75cl', style: 'Cidre', cats: ['Cidres', 'Sélection traiteurs'], tags: [], price: 21.8 },
    { id: 16, brand: '1989', name: '1989 Hazy Classic NEIPA fût 5,7°', img: '2025/12/Hazy-fut-300x300.jpg', fmt: 'Fût', style: 'IPA', cats: ['Fûts', 'Affaires du moment'], tags: [], price: 124 }
  ];
  var TAGL = { bio: 'Bio', new: 'Nouveauté', deal: 'Anti-gaspi' };
  var eur = function (n) { return n.toFixed(2).replace('.', ',') + ' €'; };
  var ICON_LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>';

  function card(p) {
    var tags = p.tags.map(function (t) { return '<span class="tag ' + t + '">' + TAGL[t] + '</span>'; }).join('');
    var meta = '<span>' + p.fmt + '</span><span>' + p.style + '</span>' + (p.bio ? '<span>Bio</span>' : '');
    return '<article class="p" data-id="' + p.id + '">' +
      '<a class="img" href="produit.html?id=' + p.id + '"><div class="tags">' + tags + '</div><img loading="lazy" decoding="async" width="300" height="300" src="' + U + p.img + '" alt="' + p.name + '"></a>' +
      '<div class="body"><span class="brand">' + p.brand + '</span>' +
      '<h3><a href="produit.html?id=' + p.id + '">' + p.name + '</a></h3><div class="meta">' + meta + '</div>' +
      '<div class="price"><div class="pro"><b>' + eur(p.price).replace(' €', '') + '<i>€ HT</i></b><small>TVA 20 % · prix d\'illustration</small></div>' +
      '<div class="vis">' + ICON_LOCK + '<span>Prix visibles après <a href="mon-compte.html">connexion</a></span></div></div>' +
      '<a class="btn btn-gold btn-sm btn-full" href="produit.html?id=' + p.id + '">Voir le produit</a></div></article>';
  }

  /* Mode visiteur / client pro (aperçu de l'affichage conditionnel B2BKing) */
  var force = document.body.classList.contains('force-pro');
  function setMode(pro) {
    if (force) pro = true;
    document.body.classList.toggle('is-pro', pro);
    $$('.mode button').forEach(function (b) { b.classList.toggle('on', (b.dataset.mode === 'pro') === pro); });
    try { sessionStorage.setItem('tch-mode', pro ? 'pro' : 'vis'); } catch (e) {}
    updateCart();
  }
  $$('.mode button').forEach(function (b) { b.addEventListener('click', function () { setMode(b.dataset.mode === 'pro'); }); });
  var saved = null; try { saved = sessionStorage.getItem('tch-mode'); } catch (e) {}
  document.body.classList.toggle('is-pro', force || saved === 'pro');

  /* Menu mobile */
  var burger = $('.burger'); if (burger) burger.addEventListener('click', function () { $('.header').classList.toggle('open'); });

  /* Panier */
  var cart = { 1: 2, 4: 3 }; var FRANCO = 400;
  try { var sc = sessionStorage.getItem('tch-cart'); if (sc) cart = JSON.parse(sc); } catch (e) {}
  var saveCart = function () { try { sessionStorage.setItem('tch-cart', JSON.stringify(cart)); } catch (e) {} };
  var drawer = $('.cart'), bg = $('.drawer-bg');
  function openCart() { drawer.classList.add('show'); bg.classList.add('show'); }
  function closeAll() { drawer.classList.remove('show'); bg.classList.remove('show'); var f = $('.filters'); if (f) f.classList.remove('show'); }
  $$('[data-open-cart]').forEach(function (b) { b.addEventListener('click', openCart); });
  if (bg) bg.addEventListener('click', closeAll);
  $$('.cart header button').forEach(function (b) { b.addEventListener('click', closeAll); });
  function updateCart() {
    saveCart();
    var ids = Object.keys(cart), n = 0, ht = 0, html = '';
    ids.forEach(function (id) {
      var p = P.filter(function (x) { return x.id == id; })[0], q = cart[id]; n += q; ht += p.price * q;
      html += '<div class="line"><img src="' + U + p.img + '" alt="' + p.name + '"><div><b>' + p.name + '</b><small>' + q + ' × ' + (document.body.classList.contains('is-pro') ? eur(p.price) + ' HT' : 'prix pro') + '</small></div><button class="rm" data-rm="' + id + '" aria-label="Retirer">×</button></div>';
    });
    $$('.badge').forEach(function (b) { b.textContent = n; b.style.display = n ? 'grid' : 'none'; });
    var L = $('.cart .lines'); if (!L) return;
    L.innerHTML = html || '<p class="none">Votre panier est vide.</p>';
    var pro = document.body.classList.contains('is-pro');
    var left = Math.max(0, FRANCO - ht);
    $('.franco span').innerHTML = !pro ? 'Franco de port dès <b>' + FRANCO + ' € HT</b> (500 € HT selon départements)' :
      left > 0 ? 'Plus que <b>' + eur(left) + ' HT</b> pour la livraison offerte' : '<b>Livraison offerte</b> pour cette commande';
    $('.franco .bar2 i').style.width = (pro ? Math.min(100, ht / FRANCO * 100) : 0) + '%';
    $('.sum .a').textContent = pro ? eur(ht) : '—';
    $('.sum .b').textContent = pro ? eur(ht * .2) : '—';
    $('.sum .c').textContent = pro ? eur(ht * 1.2) : '—';
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    if (t.dataset.q) { var i = t.parentNode.querySelector('input'); i.value = Math.max(1, (parseInt(i.value, 10) || 1) + parseInt(t.dataset.q, 10)); }
    if (t.dataset.add) { var qin = t.closest('.buy').querySelector('input'); cart[t.dataset.add] = (cart[t.dataset.add] || 0) + (parseInt(qin.value, 10) || 1); updateCart(); openCart(); }
    if (t.dataset.rm) { delete cart[t.dataset.rm]; updateCart(); }
  });
  updateCart();
  window.TCH = { P: P, eur: eur, card: card, updateCart: updateCart, openCart: openCart, getCart: function () { return cart; }, setCart: function (c) { cart = c; updateCart(); }, add: function (id, q) { cart[id] = (cart[id] || 0) + q; updateCart(); openCart(); } };

  /* Accueil : sélection du moment */
  var offers = $('#offers');
  if (offers) {
    var tabs = $$('.tab', $('#offer-tabs'));
    var draw = function (cat) { offers.innerHTML = P.filter(function (p) { return p.cats.indexOf(cat) > -1; }).slice(0, 4).map(card).join(''); };
    tabs.forEach(function (t) { t.addEventListener('click', function () { tabs.forEach(function (x) { x.classList.remove('on'); }); t.classList.add('on'); draw(t.dataset.cat); }); });
    draw('Affaires du moment');
  }

  /* Boutique : filtres, recherche, tri */
  var grid = $('#products');
  if (grid) {
    var S = { univ: '', sel: '', brand: [], fmt: [], style: [], bio: false, q: '', sort: 'pertinence' };
    var render = function () {
      var list = P.filter(function (p) {
        if (S.univ && p.cats.indexOf(S.univ) < 0) return false;
        if (S.sel && p.cats.indexOf(S.sel) < 0) return false;
        if (S.brand.length && S.brand.indexOf(p.brand) < 0) return false;
        if (S.fmt.length && S.fmt.indexOf(p.fmt) < 0) return false;
        if (S.style.length && S.style.indexOf(p.style) < 0) return false;
        if (S.bio && !p.bio) return false;
        if (S.q && (p.name + ' ' + p.brand).toLowerCase().indexOf(S.q.toLowerCase()) < 0) return false;
        return true;
      });
      if (S.sort === 'az') list.sort(function (a, b) { return a.name.localeCompare(b.name); });
      if (S.sort === 'nouv') list.sort(function (a, b) { return b.tags.indexOf('new') - a.tags.indexOf('new'); });
      if (S.sort === 'prix') list.sort(function (a, b) { return a.price - b.price; });
      grid.innerHTML = list.map(card).join('') || '<p class="empty">Aucun produit ne correspond à ces critères.<br><a class="link-arrow" href="#" id="reset2">Réinitialiser les filtres</a></p>';
      $('.count').innerHTML = '<b>' + list.length + '</b> produit' + (list.length > 1 ? 's' : '') + ' affiché' + (list.length > 1 ? 's' : '') + ' <span style="opacity:.7">(aperçu sur 89)</span>';
      var act = []; if (S.univ) act.push(['univ', S.univ]); if (S.sel) act.push(['sel', S.sel]); ['brand', 'fmt', 'style'].forEach(function (k) { S[k].forEach(function (v) { act.push([k, v]); }); }); if (S.bio) act.push(['bio', 'Bio']);
      $$('.ar').forEach(function (x) { x.classList.toggle('on', S.brand.indexOf(x.dataset.brand) > -1); });
      $$('.filters input[type=checkbox]').forEach(function (c) { var k = c.dataset.k; c.checked = k === 'bio' ? S.bio : S[k].indexOf(c.value) > -1; });
      $('.active').innerHTML = act.map(function (a) { return '<button data-k="' + a[0] + '" data-v="' + a[1] + '">' + a[1] + '</button>'; }).join('');
    };
    var syncU = function () { $$('.u').forEach(function (x) { x.classList.toggle('on', x.dataset.univ === S.univ); }); };
    $$('.u').forEach(function (c) { c.addEventListener('click', function () { S.univ = (S.univ === c.dataset.univ) ? '' : c.dataset.univ; syncU(); render(); }); });
    $$('.ar').forEach(function (a) { a.addEventListener('click', function () { var i = S.brand.indexOf(a.dataset.brand); if (i > -1) S.brand.splice(i, 1); else S.brand.push(a.dataset.brand); render(); }); });
    $$('input[name=sel]').forEach(function (r) { r.addEventListener('change', function () { S.sel = r.value; render(); }); });
    $$('.filters input[type=checkbox]').forEach(function (c) {
      c.addEventListener('change', function () {
        var k = c.dataset.k; if (k === 'bio') { S.bio = c.checked; } else { var a = S[k], i = a.indexOf(c.value); if (c.checked && i < 0) a.push(c.value); if (!c.checked && i > -1) a.splice(i, 1); }
        render();
      });
    });
    $('.search input').addEventListener('input', function (e) { S.q = e.target.value; render(); });
    $('#sort').addEventListener('change', function (e) { S.sort = e.target.value; render(); });
    var reset = function () { S.brand = []; S.fmt = []; S.style = []; S.bio = false; S.q = ''; S.univ = ''; S.sel = ''; $$('.filters input[type=checkbox]').forEach(function (c) { c.checked = false; }); var r0 = $('input[name=sel][value=""]'); if (r0) r0.checked = true; $('.search input').value = ''; syncU(); render(); };
    $('#reset').addEventListener('click', reset);
    document.addEventListener('click', function (e) {
      if (e.target.id === 'reset2') { e.preventDefault(); reset(); }
      var b = e.target.closest('.active button'); if (!b) return;
      var k = b.dataset.k, v = b.dataset.v;
      if (k === 'univ') { S.univ = ''; syncU(); } else if (k === 'sel') { S.sel = ''; var r0 = $('input[name=sel][value=""]'); if (r0) r0.checked = true; } else if (k === 'bio') S.bio = false; else S[k].splice(S[k].indexOf(v), 1);
      $$('.filters input[type=checkbox]').forEach(function (c) { if (c.dataset.k === k && (c.value === v || k === 'bio')) c.checked = false; }); render();
    });
    var fb = $('.filter-btn'); if (fb) fb.addEventListener('click', function () { $('.filters').classList.add('show'); bg.classList.add('show'); });
    render();
  }
})();
