/* The Craft House — maquette : scripts des pages secondaires (démonstration) */
(function () {
  var T = window.TCH; if (!T) return;
  var U = 'https://thecrafthouse.fr/wp-content/uploads/';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var qs = new URLSearchParams(location.search);
  var eur = T.eur, P = T.P;
  var pick = function (id) { return P.filter(function (x) { return x.id == id; })[0]; };

  var BR = {
    'mira': ['Mira', 'Mira', '2024/10/6-e1729860020449.png', "Brasserie du Bassin d'Arcachon", 22],
    'celestin': ['Célestin', 'Célestin', '2024/10/3-e1729860069803.png', 'La micro-brasserie du Vieux-Lille', 23],
    'la-gosse': ['La Gosse', 'La Gosse', '2024/10/5-e1729860159823.png', 'Limonades artisanales et sirops gourmands', 6],
    'lezergue': ['Château Lézergué', 'Lézergué', '2024/10/logo-2-e1729860499139.png', 'Cidrerie familiale', 6],
    'barcelona': ['Barcelona Beer Company', 'Barcelona', '2025/09/Barcelona-beer-company-logo.jpg', 'Quality & honest craft beers', 7],
    'castelain': ['Brasserie Castelain', 'Castelain', '2025/12/logo-bc-test-sm.png', 'Brasseurs depuis 1926', 11],
    '1989': ['1989 Brewing', '1989', '2025/09/imgi_1_Logos_1989_rose-removebg-preview.png', 'Brasserie craft', 3],
    '744': ['Brasserie 744', '744', '2026/06/Brasserie-744-logo.jpg', 'Bières bio de Haute-Savoie', 11]
  };
  var slugOf = function (key) { for (var s in BR) if (BR[s][1] === key) return s; return 'mira'; };

  function bizDate(n) { var d = new Date(), k = 0; while (k < n) { d.setDate(d.getDate() + 1); if (d.getDay() % 6) k++; } return d; }
  var frd = function (d) { return d.toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }); };
  var shipText = function () { return 'Livraison estimée : entre le ' + frd(bizDate(5)) + ' et le ' + frd(bizDate(10)); };

  /* ---------- Fiche produit ---------- */
  if ($('#ptitle')) {
    var p = pick(qs.get('id')) || P[0];
    var slug = slugOf(p.brand);
    $('#pimg').src = U + p.img.replace('-300x300', ''); $('#pimg').alt = p.name;
    $('#ptitle').textContent = p.name; document.title = p.name + ' | The Craft House';
    $('#pcrumb').textContent = p.name; $('#pbl').textContent = BR[slug][0]; $('#pbl').href = 'artisan.html?a=' + slug;
    $('#pbrand').textContent = BR[slug][0]; $('#pbrand').href = 'artisan.html?a=' + slug;
    $('#pshort').textContent = p.id === 1 ? 'Aux notes de fruits exotiques' : p.style + ' · ' + p.fmt;
    var TAGL = { bio: 'Bio', new: 'Nouveauté', deal: 'Anti-gaspi' };
    $('#ptags').innerHTML = p.tags.map(function (t) { return '<span class="tag ' + t + '">' + TAGL[t] + '</span>'; }).join('');
    $('#pmeta').innerHTML = '<span>' + p.fmt + '</span><span>' + p.style + '</span>' + (p.bio ? '<span>Bio</span>' : '') + '<span>Carton</span>';
    $('#pprice').textContent = eur(p.price).replace(' €', '');
    $('#pttc').textContent = 'TVA 20 % · soit ' + eur(p.price * 1.2) + ' TTC (prix d\'illustration)';
    $('#pship').textContent = shipText();
    $('#pdesc').textContent = p.id === 1 ? 'La Brasserie Mira vous présente la Bloom IPA, aux notes de fruits exotiques : fruit de la passion et goyave.' : 'Description à reprendre de la fiche produit actuelle.';
    $('#pspec').innerHTML = [['Artisan', BR[slug][0]], ['Format', p.fmt], ['Style', p.style], ['Conditionnement', 'Carton'], ['TVA', '20 %']].map(function (r) { return '<tr><th>' + r[0] + '</th><td>' + r[1] + '</td></tr>'; }).join('');
    $('#sbn').textContent = p.name; $('#sbp').textContent = eur(p.price) + ' HT';
    var add = function () { T.add(p.id, parseInt($('#pqty').value, 10) || 1); };
    $('#padd').addEventListener('click', add); $('#padd2').addEventListener('click', add);
    $$('#ptabs .tab').forEach(function (b) { b.addEventListener('click', function () { $$('#ptabs .tab').forEach(function (x) { x.classList.toggle('on', x === b); }); $$('.tabpane').forEach(function (x) { x.hidden = x.id !== 't-' + b.dataset.t; }); }); });
    var sim = P.filter(function (x) { return x.id !== p.id; }).sort(function (a, b) { return (b.brand === p.brand) - (a.brand === p.brand); }).slice(0, 4);
    $('#similar').innerHTML = sim.map(T.card).join('');
  }

  /* ---------- Page artisan ---------- */
  if ($('#aname')) {
    var s = qs.get('a'); if (!BR[s]) s = 'mira'; var b = BR[s];
    document.title = b[0] + ' : bières artisanales | The Craft House';
    $('#aname').textContent = b[0]; $('#acrumb').textContent = b[0]; $('#atag').textContent = b[3]; $('#acount').textContent = b[4] + ' références';
    $('#alogo').src = U + b[2]; $('#alogo').alt = b[0]; $('#atitle').textContent = 'Les produits ' + b[0];
    $('#aprods').innerHTML = P.filter(function (x) { return x.brand === b[1]; }).map(T.card).join('') || '<p class="empty">Aperçu non disponible pour cet artisan.</p>';
    $('#aothers').innerHTML = Object.keys(BR).filter(function (k) { return k !== s; }).map(function (k) { return '<a class="ar" href="artisan.html?a=' + k + '" title="' + BR[k][0] + '"><img src="' + U + BR[k][2] + '" alt="' + BR[k][0] + '"></a>'; }).join('');
  }

  /* ---------- Panier / commande ---------- */
  var zone = '1', coupon = '';
  try { zone = sessionStorage.getItem('tch-zone') || '1'; coupon = sessionStorage.getItem('tch-coupon') || ''; } catch (e) {}
  var saveZ = function () { try { sessionStorage.setItem('tch-zone', zone); sessionStorage.setItem('tch-coupon', coupon); } catch (e) {} };
  function totals() {
    var c = T.getCart(), ht = 0; Object.keys(c).forEach(function (id) { ht += pick(id).price * c[id]; });
    var tva = ht * .2, ttc = ht + tva, cp = coupon ? ttc * .1 : 0;
    var th = zone === '2' ? 500 : 400, fee = zone === '2' ? 50 : 35, free = ht >= th || ht === 0;
    var ship = free ? 0 : fee;
    var set = function (id, v) { var e = $('#' + id); if (e) e.textContent = v; };
    set('t-ht', eur(ht)); set('t-tva', eur(tva)); set('t-ttc', eur(ttc)); set('t-ship', ht === 0 ? '—' : (free ? 'Offerte' : eur(ship)));
    var cpr = $('#t-cp'); if (cpr) { cpr.hidden = !coupon; set('t-cpn', '(' + coupon + ')'); set('t-cpv', '−' + eur(cp)); }
    set('t-tot', eur(ttc - cp + ship));
    var fr = $('#fr-t'); if (fr) { fr.innerHTML = ht >= th ? '<b>Livraison offerte</b> (franco ' + th + ' € HT atteint)' : 'Plus que <b>' + eur(th - ht) + ' HT</b> pour la livraison offerte'; $('#fr-b').style.width = Math.min(100, ht / th * 100) + '%'; }
    var sn = $('#co-ship-n'); if (sn) { sn.textContent = 'Livraison zone ' + zone; $('#co-ship-d').textContent = (free ? 'Offerte' : eur(fee)) + ' · franco dès ' + th + ' € HT'; }
  }
  var zs = $('#zone'); if (zs) { zs.value = zone; zs.addEventListener('change', function () { zone = zs.value; saveZ(); totals(); }); }
  if ($('#clines')) {
    var drawLines = function () {
      var c = T.getCart(), ids = Object.keys(c);
      $('#cart-empty').hidden = ids.length > 0; $('#cart-body').hidden = ids.length === 0;
      $('#clines').innerHTML = ids.map(function (id) { var x = pick(id); return '<div class="cline"><img src="' + U + x.img + '" alt="' + x.name + '"><div class="cn"><span class="brand">' + x.brand + '</span><b>' + x.name + '</b><small>' + eur(x.price) + ' HT l\'unité</small></div><div class="qty"><button type="button" data-cq="' + id + '" data-d="-1" aria-label="Moins">–</button><input value="' + c[id] + '" readonly aria-label="Quantité"><button type="button" data-cq="' + id + '" data-d="1" aria-label="Plus">+</button></div><b class="lt">' + eur(x.price * c[id]) + '</b><button class="rm" type="button" data-rm2="' + id + '" aria-label="Retirer">×</button></div>'; }).join('');
      totals();
    };
    document.addEventListener('click', function (e) {
      var t = e.target.closest('button'); if (!t) return; var c = T.getCart();
      if (t.dataset.cq) { var id = t.dataset.cq; c[id] = Math.max(1, c[id] + parseInt(t.dataset.d, 10)); T.setCart(c); drawLines(); }
      if (t.dataset.rm2) { delete c[t.dataset.rm2]; T.setCart(c); drawLines(); }
    });
    $('#cpbtn').addEventListener('click', function () {
      var v = $('#cpin').value.trim().toUpperCase(), m = $('#cpmsg');
      if (v === 'DEMO10') { coupon = v; m.textContent = 'Code appliqué (−10 %).'; m.className = 'ok'; } else { coupon = ''; m.textContent = 'Code non valide.'; m.className = 'ko'; }
      saveZ(); totals();
    });
    drawLines();
  }
  if ($('#co-lines')) {
    var c0 = T.getCart();
    $('#co-lines').innerHTML = Object.keys(c0).map(function (id) { var x = pick(id); return '<div class="mline"><img src="' + U + x.img + '" alt="' + x.name + '"><span>' + x.name + ' <em>× ' + c0[id] + '</em></span><b>' + eur(x.price * c0[id]) + '</b></div>'; }).join('');
    totals();
  }
  if ($('#ono')) { $('#ono').textContent = 'TCH-' + (1000 + Math.floor(Math.random() * 9000)); $('#oship').textContent = 'entre le ' + frd(bizDate(5)) + ' et le ' + frd(bizDate(10)); }

  /* ---------- Pages légales ---------- */
  if ($('#lnav')) {
    var L = { 'cgv-particuliers': 'CGV Particuliers', 'cgv-cavistes': 'CGV Cavistes', 'mentions-legales': 'Mentions légales', 'confidentialite': 'Politique de confidentialité' };
    var lp = L[qs.get('p')] ? qs.get('p') : 'cgv-particuliers';
    $('#ltitle').textContent = L[lp]; $('#lcrumb').textContent = L[lp]; document.title = L[lp] + ' | The Craft House';
    $$('#lnav a').forEach(function (a) { a.classList.toggle('on', a.dataset.p === lp); });
  }

  /* ---------- FAQ : recherche ---------- */
  var fq = $('#fq');
  if (fq) {
    fq.addEventListener('input', function () {
      var v = fq.value.trim().toLowerCase(), n = 0;
      $$('.fgroup').forEach(function (g) {
        var any = false;
        $$('details', g).forEach(function (d) {
          var m = !v || d.textContent.toLowerCase().indexOf(v) > -1;
          d.hidden = !m; if (m) { any = true; n++; if (v) d.open = true; }
        });
        g.hidden = !any;
      });
      $('#fnone').hidden = n > 0;
    });
  }

  /* ---------- Pros : simulateur de livraison ---------- */
  var sr = $('#sr');
  if (sr) {
    var eur2 = function (n) { return n.toFixed(2).replace('.', ',') + ' €'; };
    var upd = function () {
      var z = +$('#sz').value, fr = z === 1 ? 400 : 500, fee = z === 1 ? 35 : 50, v = +sr.value, ok = v >= fr;
      $('#sv').textContent = v + ' € HT';
      $('#sfee').textContent = ok ? 'Offerte' : eur2(fee);
      $('#sfr-l').textContent = ok ? 'Franco atteint' : 'Reste pour le franco';
      $('#sfr').textContent = ok ? '✓' : (fr - v) + ' € HT';
      $('#sbar').style.width = Math.min(100, v / fr * 100) + '%';
      $('#sfn').textContent = fr + ' € HT';
    };
    sr.addEventListener('input', upd); $('#sz').addEventListener('change', upd); upd();
  }

  /* ---------- Artisan : nouveautés de la maison ---------- */
  var anv = $('#anv');
  if (anv) {
    var NVA = {
      mira: [[1, "2026/06/Bloom-IPA-Woocommerce.jpg", 'Mira Bloom IPA', "Notes de passion et de goyave, brassée à l'eau de source du Bassin d'Arcachon."]],
      '744': [[4, '2026/06/Triple-BIO-75cl-744.jpg', '744 Triple Bio', 'Une triple bio des Alpes, ronde et généreuse, pour les tables de fête.'],
              [6, '2026/06/IPA-BIO-75cl-744.jpg', '744 IPA Bio', 'Une IPA bio de Haute-Savoie, fraîche et résineuse.']]
    };
    var slug = new URLSearchParams(location.search).get('a') || 'mira', L = NVA[slug];
    if (L) {
      anv.innerHTML = L.map(function (x) {
        return '<div class="nv-rib" style="margin-bottom:10px"><img src="https://thecrafthouse.fr/wp-content/uploads/' + x[1] + '" alt="' + x[2] + '"><div class="t"><small>Nouveauté</small><b>' + x[2] + '</b><span>' + x[3] + '</span></div><a class="btn btn-gold btn-sm" href="produit.html?id=' + x[0] + '">Voir</a></div>';
      }).join('');
      anv.hidden = false;
    }
  }
})();
