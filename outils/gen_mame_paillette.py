#!/usr/bin/env python3
"""Génère la maquette mame-paillette (HTML + CSS). Usage : python3 outils/gen_mame_paillette.py (depuis la racine du dépôt). Images et js inchangés."""
import math, os, re
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'mame-paillette')
V = 'resp1'
TEL, TELH, MAIL = '06 64 52 22 13', '+33664522213', 'mamepaillette@gmail.com'

# ---------- dessins
def feuille(x, y, ang, l, w):
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})" d="M0 0C{l*.3:.1f} {-w:.1f} {l*.75:.1f} {-w*.8:.1f} {l} 0C{l*.75:.1f} {w*.8:.1f} {l*.3:.1f} {w:.1f} 0 0ZM0 0H{l*.7:.1f}"/>'
def brin(cls='brin'):
    p = '<path d="M40 20H146M274 20H380" opacity=".55"/><g transform="translate(-7 0)"><path d="M164 24C190 12 222 30 256 14"/>'
    for x, y, a in ((176, 19, -70), (186, 18, 55), (200, 19, -60), (212, 20, 62), (226, 20, -62), (238, 18, 50), (254, 14, -25)):
        p += feuille(x, y, a, 15, 5)
    p += '</g>'
    return f'<svg class="{cls}" viewBox="40 0 340 40" aria-hidden="true">{p}</svg>'
def branche(cls='branche'):
    P = [(20, 290), (95, 235), (70, 120), (120, 14)]
    def b(t, k): return sum(c*q[k] for c, q in zip(((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3), P))
    p = '<path d="M20 290C95 235 70 120 120 14"/>'
    for i in range(1, 10):
        t = .12+i*.088; x, y = b(t, 0), b(t, 1)
        a = math.degrees(math.atan2(b(t+.01, 1)-y, b(t+.01, 0)-x)); l = 46-i*2.2
        p += feuille(x, y, a-48, l, l*.3)+feuille(x, y, a+48, l, l*.3)
    p += feuille(120, 14, -68, 26, 6)
    return f'<svg class="{cls}" viewBox="0 -14 170 310" aria-hidden="true">{p}</svg>'
I = {
 'cloche': '<path d="M10 45H54M14 41a18 18 0 0 1 36 0ZM8 49H56"/><circle cx="32" cy="19" r="3"/><path d="M21 35a12 12 0 0 1 8-7"/>',
 'gateau': '<path d="M18 36 23 56H41L46 36M27 37 29 55M37 37 35 55"/><path d="M15 36c-3-5 1-9 4-9 0-6 5-8 8-7 2-5 9-5 10 0 4-1 8 2 8 7 4 0 7 5 4 9Z"/><circle cx="32" cy="13" r="3"/>',
 'tasse': '<path d="M14 22H46V32a14 14 0 0 1-14 14H28A14 14 0 0 1 14 32ZM46 25h4a6 6 0 0 1 0 12h-5M8 50c10 5 34 5 44 0"/><path d="M26 16c-3-3 3-5 0-9M34 16c-3-3 3-5 0-9"/>',
 'fauteuil': '<path d="M18 32V18a8 8 0 0 1 8-8H38a8 8 0 0 1 8 8V32M12 30a5 5 0 0 1 8 4v6H44V34a5 5 0 0 1 8-4c3 2 1 6 0 8V48H12V38c-1-2-3-6 0-8ZM17 48v6M47 48v6"/>',
 'livre': '<path d="M32 18C26 12 16 12 9 14V48c7-2 17-2 23 4 6-6 16-6 23-4V14c-7-2-17-2-23 4ZM32 18V52"/>',
 'lieu': '<path d="M12 21s7-6.5 7-12a7 7 0 1 0-14 0c0 5.500 7 12 7 12Z"/><circle cx="12" cy="9" r="2.500"/>',
 'heure': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5h4"/>',
 'tel': '<path d="M21 16.500v3a1.800 1.800 0 0 1-2 1.800A17.500 17.500 0 0 1 3 5.200 1.800 1.800 0 0 1 4.800 3h3l1.500 4.500-2 1.500a14 14 0 0 0 6 6l1.700-2Z"/>',
 'mail': '<path d="M3 6H21V18H3ZM3 7l9 7 9-7"/>',
}
def ic(n, c='ic'): return f'<svg class="{c}" viewBox="0 0 {"24 24" if n in ("lieu","heure","tel","mail") else "64 64"}" aria-hidden="true">{I[n]}</svg>'

# ---------- images : nom -> (largeur, hauteur, alt)
A = {
 'entete-salon': "Salon au papier peint fleuri, fauteuils anciens et parquet",
 'entete-tasse': "Café servi dans une tasse en porcelaine fleurie",
 'entete-cafe': "Pot à lait, gâteau maison et serviette fleurie sur une table en bois",
 'entete-boisson': "Boisson violette et mousseuse servie dans un verre ballon",
 'entete-vaisselier': "Vaisselier ancien, table en bois et cadres anciens au mur",
 'entete-enseigne': "Enseigne verte Mamé Paillette parmi les plantes",
 'entete-jardin': "Jardin arboré avec fauteuils bleus et tables",
 'entete-fauteuils': "Fauteuils anciens devant un papier peint fleuri",
 'tasse-de-fruits': "Salade de fruits frais servie dans une tasse en porcelaine",
 'terrasse-jardin': "Terrasse en bois avec fauteuils et coussins, ouverte sur le jardin",
 'buffet-gourmand-jardin': "Madeleines, cakes, cookies et roulés à la cannelle servis sur une nappe brodée, face au jardin",
 'roules-cannelle': "Roulés à la cannelle et cannelés sur un présentoir en verre",
 'cookies-chocolat': "Cookies aux pépites de chocolat sur un présentoir en porcelaine",
 'boisson-violette': "Boisson violette et mousseuse servie au jardin avec un cookie",
 'enseigne-jardin': "Enseigne verte Mamé Paillette parmi les plantes du jardin",
 'jardin-fauteuils': "Fauteuils bleus et verts installés dans le jardin arboré",
 'salon-fauteuils': "Salon au papier peint fleuri, fauteuils anciens et parquet",
 'salon-papier-peint': "Grande salle parquetée, tables anciennes et papier peint fleuri",
 'salle-vaisselier': "Salle à manger avec vaisselier ancien, chaises dépareillées et cadres anciens au mur",
 'madeleines-roules': "Madeleines dorées et roulé à la cannelle",
 'cafe-vaisselle-fleurie': "Café en tasse fleurie, pot à lait et gâteau posés sur une table en bois",
 'jardin-mame-paillette': "Allée pavée menant au jardin arboré et à ses tables",
}
def img(n, lazy=True):
    from PIL import Image
    w, h = Image.open(os.path.join(D, 'images', n+'.jpg')).size
    return f'<img src="images/{n}.jpg" alt="{A[n]}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}>'

# ---------- blocs
def titre(t, id, sous=''):
    return f'<div class="titre"><h2 id="{id}">{t}</h2></div>'+(f'<p class="sous">{sous}</p>' if sous else '')
def hero(sur, h1, p, btns, im, petit, forme='arche'):
    return f'''<section class="entete" aria-labelledby="t1"><div class="wrap entete-g"><div class="hero-txt"><p class="sur">{sur}</p><h1 id="t1">{h1}</h1>{f'<p class="lead">{p}</p>' if p else ''}<div class="actions">{btns}</div></div><div class="compo {forme}">{branche('rameau')}<figure class="cadre">{img(im, False)}</figure><figure class="medaillon">{img(petit, False)}</figure></div></div></section>'''
def trio(items):
    return '<div class="trio">'+''.join(f'<div class="col">{ic(i)}<h3>{t}</h3><p>{p}</p>{brin("brin mini")}</div>' for i, t, p in items)+'</div>'
def duo(id, sur, h2, corps, im, rev=False, fond=''):
    return f'''<section class="bloc {fond}" id="{id}" aria-labelledby="{id}-t"><div class="wrap duo{' rev' if rev else ''}"><figure class="photo">{img(im)}</figure><div class="txt"><p class="sur">{sur}</p><h2 id="{id}-t">{h2}</h2>{corps}</div></div></section>'''
def ul(*l): return '<ul class="liste">'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
SMS = f'<a class="btn" href="sms:{TELH}">Réserver par SMS</a>'
def lien(h, t): return f'<a class="lien" href="{h}">{t}<span aria-hidden="true">→</span></a>'
def final(h2, p): return f'''<section class="bloc final" aria-labelledby="tf"><div class="wrap">{brin()}<h2 id="tf">{h2}</h2><p>{p}</p><div class="actions centre">{SMS}{lien('contact.html#kform','Préparer ma demande')}</div></div></section>'''

PAGES = {}
PAGES['index'] = hero('Salon de thé &amp; cantine · Veigné', 'Prendre le temps, <br><em>une douceur à la main</em>', '', SMS+lien('prestations.html', 'Découvrir la carte'), 'entete-salon', 'entete-tasse') + f'''
<section class="bloc" aria-labelledby="t2"><div class="wrap duo"><figure class="photo">{img('terrasse-jardin')}</figure><div class="txt filet"><h2 id="t2">L'esprit du lieu</h2><p>Sylvie Paillet a imaginé un lieu tendre et nostalgique, entre salon de thé, cantine et café‑atelier.</p><p>Une cuisine maison, en circuits courts. Un salon aux meubles chinés et, derrière la maison, un jardin ombragé où rien ne presse.</p>{lien('a-propos.html','Découvrir la maison')}{brin()}</div></div></section>
<section class="bloc" aria-labelledby="t3"><div class="wrap">{titre('À la carte','t3')}{trio([('cloche','Le midi','Plat du jour fait maison, <br>du mardi au vendredi'),('gateau','Les douceurs','Pâtisseries maison <br>et chocolats Nuttini'),('tasse','Thés &amp; fraîcheurs','Thés parfumés, tisanes <br>et kombuchas bio')])}<div class="galerie">{img('buffet-gourmand-jardin')}{img('roules-cannelle')}{img('cookies-chocolat')}{img('boisson-violette')}</div></div></section>
<section class="bloc" aria-labelledby="t4"><div class="wrap">{titre('Ateliers &amp; rencontres','t4')}<div class="cartes">
<a class="carte" href="prestations.html#ateliers">{img('jardin-fauteuils')}<span><strong>Yoga &amp; bien-être</strong>Séances et cafés vitalité</span></a>
<a class="carte" href="prestations.html#ateliers">{img('enseigne-jardin')}<span><strong>Céramique &amp; création</strong>Aquarelle, macramé, distillation</span></a>
<a class="carte" href="prestations.html#ateliers">{img('salle-vaisselier')}<span><strong>Privatisation</strong>Pour vos fêtes et vos réunions</span></a>
</div></div></section>'''
PAGES['prestations'] = hero('La carte &amp; les ateliers', "Du plat du jour au goûter, <br><em>et l'atelier en plus</em>", 'La carte suit les saisons. Le menu du jour et le calendrier des ateliers sont annoncés sur Instagram et Facebook.', SMS+lien('#midi', 'Voir la carte'), 'entete-cafe', 'entete-boisson') \
 + duo('midi', 'Le midi', 'La cantine du midi', '<p>Du mardi au vendredi, de 12 h à 14 h 30, un plat du jour fait maison. Les plats peuvent être adaptés : signalez vos allergies et intolérances en réservant.</p>'+ul('À emporter, commande la veille', 'Brunchs ponctuels', "Soirées à thème, comme la cooki'clette")+lien('contact.html#kform', 'Réserver un déjeuner'), 'tasse-de-fruits') \
 + duo('gouter', 'Le goûter', 'Thés, boissons et douceurs', '<p>Thés noirs et verts parfumés, rooibos et tisanes accompagnent les pâtisseries maison. Côté frais : eaux de fruits infusées, kombuchas bio et jus de fruits bio.</p>'+ul('Madeleines, cookies et roulés à la cannelle', 'Glaces artisanales', 'Chocolats et oursons guimauve Nuttini', 'Café et bières sans alcool'), 'madeleines-roules', True, 'creme') \
 + duo('ateliers', 'Se retrouver', 'Ateliers et privatisation', "<p>Au salon ou au jardin, des ateliers créatifs et de bien-être rythment l'année. Le lieu se privatise aussi pour un séminaire en petit comité ou une fête de famille.</p>"+ul('Céramique, aquarelle, macramé, distillation', 'Yoga, cafés vitalité, soirées jeux et concerts', 'Anniversaires, après-cérémonies, ateliers privés')+lien('contact.html#kform', 'Parler de mon projet'), 'terrasse-jardin') \
 + final('Déjeuner, goûter ou atelier ?', 'Dites-nous ce qui vous tente : un SMS suffit pour réserver.')
PAGES['a-propos'] = hero("L'esprit du lieu", 'Un nom tendre <br><em>pour un lieu chaleureux</em>', "Derrière « Paillette », il y a Sylvie Paillet, la fondatrice. Derrière « Mamé », l'envie d'un endroit familial où l'on se sent attendu.", SMS+lien('prestations.html', 'Voir la carte'), 'entete-vaisselier', 'entete-enseigne', 'ovale') + f'''
<section class="bloc" aria-labelledby="t2"><div class="wrap">{titre('Bien manger, se retrouver','t2')}{trio([('fauteuil','Un décor chiné','Vaisselier ancien, fauteuils dépareillés, cadres et papier peint fleuri composent un cocon bohème.'),('cloche','Une cuisine maison','Des recettes de saison, en circuits courts, avec des producteurs locaux et français.'),('livre','Un lieu de vie',"Expositions, contes, concerts acoustiques et marchés de saison rythment l'année.")])}</div></section>
''' + duo('histoire', "L'histoire", 'Une maison de bourg qui revit depuis juin 2025', '<p>La commune de Veigné a acquis cette maison en 2024 pour redynamiser son centre-bourg. Après sept mois de travaux menés avec des artisans locaux, le salon a ouvert ses portes le 13 juin 2025.</p>'+ul('Salon climatisé et jardin ombragé', 'Accessible aux personnes à mobilité réduite', 'Parking gratuit sur la place'), 'jardin-mame-paillette', True, 'creme') \
 + final('Passez nous voir', 'Pour un déjeuner, un goûter ou un atelier, un SMS ou un appel suffit.')

def champ(id, lab, c): return f'<div class="sk-f"><label for="k-{id}">{lab}</label>{c}<p class="sk-err" id="k-{id}-e" role="alert"></p></div>'
opts = ''.join(f'<option>{o}</option>' for o in ('Réserver une table', 'Commande à emporter', 'Atelier ou animation', 'Privatisation', 'Autre demande'))
PAGES['contact'] = f'''<section class="entete" aria-labelledby="t1"><div class="wrap entete-c"><div class="compo arche cote">{branche('rameau')}<figure class="cadre">{img('entete-jardin', False)}</figure></div><div class="hero-txt"><p class="sur">Infos &amp; réservation</p><h1 id="t1">Réservez votre <br><em>pause gourmande</em></h1><p class="lead">Une table, une commande à emporter, un atelier ou une privatisation : dites‑nous ce qui vous ferait plaisir.</p>{brin()}</div><div class="compo arche cote droite">{branche('rameau')}<figure class="cadre">{img('entete-fauteuils', False)}</figure></div></div></section>
<section class="bloc form" aria-labelledby="sv-k"><div class="wrap form-g"><div class="sk-card"><h2 id="sv-k">Votre demande</h2><p class="sk-intro">Précisez la date, le nombre de personnes et vos éventuelles allergies.</p>
<form class="sk-form" id="kform" novalidate data-email="{MAIL}" data-name="Mamé Paillette" data-sms="{TELH}" data-tel="{TELH}">
{champ('nom','Nom','<input aria-describedby="k-nom-e" autocomplete="name" id="k-nom" name="nom" required type="text">')}
{champ('tel','Téléphone','<input aria-describedby="k-tel-e" autocomplete="tel" id="k-tel" inputmode="tel" name="tel" required type="tel">')}
{champ('commune','Commune','<input aria-describedby="k-commune-e" autocomplete="address-level2" id="k-commune" name="commune" required type="text">')}
{champ('besoin','Votre demande','<select aria-describedby="k-besoin-e" id="k-besoin" name="besoin" required><option value="">Choisir…</option>'+opts+'</select>')}
{champ('msg','Message (facultatif)','<textarea id="k-msg" name="msg" rows="3"></textarea>')}
<button class="btn" type="submit">Préparer ma demande</button></form>
<div class="sk-done" hidden tabindex="-1"><h3>Votre demande est prête</h3><p>Choisissez comment l'envoyer. Rien n'est transmis tant que vous n'avez pas validé l'envoi.</p><pre class="sk-sum"></pre><div class="envoi"><a class="btn" data-sms="" href="sms:{TELH}">Envoyer par SMS</a><button class="btn clair" data-copy="" type="button">Copier</button><a class="btn clair" data-call="" href="tel:{TELH}">Appeler</a><a class="btn clair" data-mail="" hidden href="mailto:{MAIL}">Envoyer par e-mail</a></div><button class="sk-back" data-back="" type="button">Modifier ma demande</button></div></div>
</div></section>
<section class="bloc" aria-labelledby="t3"><div class="wrap">{titre('Nous trouver','t3')}<div class="trio infos">
<div class="col">{ic('lieu')}<h3>L'adresse</h3><p>4 place du Maréchal Leclerc <br>37250 Veigné</p><p>Parking gratuit sur la place</p></div>
<div class="col">{ic('heure')}<h3>Les horaires</h3><p>Mardi au vendredi : <br><span class="nw">10 h – 14 h 30</span> et <span class="nw">15 h 30 – 18 h 30</span></p><p>Samedi : <span class="nw">15 h – 18 h 30</span></p><p>Dimanche et lundi : fermé</p></div>
<div class="col">{ic('tel')}<h3>Le contact</h3><p><a href="tel:{TELH}">{TEL}</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></div>
<p class="sous">Le salon ouvre aussi le samedi matin ou en soirée pour certains ateliers, et parfois le dimanche pour un brunch ou un marché.</p></div></section>'''

META = {
 'index': ('Mamé Paillette – Salon de thé et cantine du midi à Veigné (37)', "Salon de thé, cantine du midi et ateliers créatifs au cœur de Veigné (37) : cuisine maison, pâtisseries, thés et jardin ombragé."),
 'prestations': ('Carte, goûters et ateliers – Mamé Paillette à Veigné (37)', "Plat du jour maison, thés, pâtisseries, ateliers créatifs et privatisation : ce qui vous attend chez Mamé Paillette à Veigné."),
 'a-propos': ('La maison – Mamé Paillette, salon de thé à Veigné (37)', "L'histoire de Mamé Paillette : un salon de thé créé par Sylvie Paillet dans une maison rénovée du centre-bourg de Veigné."),
 'contact': ('Contact et réservation – Mamé Paillette à Veigné (37)', "Réservez une table chez Mamé Paillette, 4 place du Maréchal Leclerc à Veigné : SMS ou appel au 06 64 52 22 13, horaires et accès."),
}
NAV = [('index', 'index.html', 'Accueil'), ('a-propos', 'a-propos.html', "L'esprit"), ('prestations', 'prestations.html', 'La carte'), ('', 'prestations.html#ateliers', 'Ateliers'), ('contact', 'contact.html', 'Infos')]
def insec(h):
    def t(m): return re.sub('« ', '«\u00a0', re.sub(r' ([:?!;»])', '\u00a0\\1', m.group()))
    return re.sub(r'>[^<]+<', t, h)
def page(k):
    t, d = META[k]
    nav = ''.join(f'<a class="link" href="{h}"{" aria-current=\"page\"" if n == k else ""}>{l}</a>' for n, h, l in NAV)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&amp;family=Source+Serif+4:ital,opsz,wght@0,8..60,400;1,8..60,400&amp;display=swap">
<link rel="stylesheet" href="css/style.css?v={V}">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="logo" href="index.html" aria-label="Mamé Paillette, accueil"><img src="images/logo-vert.png" alt="" width="374" height="420"></a>
<nav class="nav" id="nav" aria-label="Navigation principale">{nav}</nav>
<div class="header-actions"><a class="btn reserver" href="contact.html#kform">Réserver</a><button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Ouvrir le menu"><span></span></button></div>
</div></header>
<main>
{insec(PAGES[k])}
</main>
<footer class="pied"><div class="wrap">
<a class="pied-logo" href="index.html" aria-label="Mamé Paillette, accueil"><img src="images/logo-blanc.png" alt="" width="374" height="420"></a>
<ul><li>{ic('lieu')}<span>4 place du Maréchal Leclerc, 37250 Veigné</span></li><li>{ic('heure')}<span>Mar–ven 10 h–14 h 30 / 15 h 30–18 h 30<br>Sam 15 h–18 h 30</span></li><li>{ic('tel')}<a href="tel:{TELH}">{TEL}<i> — réservation par SMS</i></a></li></ul>
{branche()}
<p class="cop">© Mamé Paillette · Maquette de démonstration</p>
</div></footer>
<script src="js/main.js?v=3"></script>{'<script src="js/k.js?v=4"></script>' if k == 'contact' else ''}
</body>
</html>
'''

CSS = '''/* Mamé Paillette – produit par outils/gen_mame_paillette.py */
:root{--vert:#4f6150;--encre:#2f372f;--doux:#566156;--filet:#b4beb1;--fond:#fbfaf6;--creme:#f3f1e7;--serif:'Source Serif 4',Georgia,serif;--sans:Lato,system-ui,sans-serif;--r:20px;--h:108px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;font:400 1.0625rem/1.65 var(--sans);color:var(--encre);background:var(--fond)}
img{display:block;max-width:100%;height:auto}figure{margin:0}a{color:inherit}
svg{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
h1,h2,h3{font-family:var(--serif);font-weight:400;font-optical-sizing:auto;line-height:1.12;margin:0;letter-spacing:-.012em;text-wrap:balance}
h1,h2{color:var(--vert)}
h1{font-size:clamp(1.9rem,min(4.2vw,7.4vh),3.5rem)}
h2{font-size:clamp(1.8rem,min(3.3vw,6vh),2.7rem)}
h3{font-size:1.6rem}
p{margin:0;text-wrap:pretty}.nw{white-space:nowrap}
.col p,.sous,.centre .lead,.final p{text-wrap:balance}
:focus-visible{outline:2px solid var(--vert);outline-offset:4px;border-radius:4px}
.wrap{width:min(1180px,100% - 48px);margin-inline:auto}
.centre{text-align:center;justify-content:center}
.sur{font-size:1rem;letter-spacing:.07em;text-transform:uppercase;color:var(--vert);line-height:1.4}
.lead{font-size:1.15rem;color:var(--doux);max-width:33em}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:.5rem 2rem;border-radius:999px;border:1px solid var(--vert);background:var(--vert);color:#fff;font:400 1.2rem/1.2 var(--serif);text-decoration:none;cursor:pointer;transition:background .2s}
.btn:hover{background:#3e4e40}
.btn.clair{background:transparent;color:var(--vert)}.btn.clair:hover{background:var(--creme)}
.lien{display:inline-block;line-height:44px;color:var(--vert);font-size:1.1rem;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:8px}
.lien span{display:inline-block;margin-left:.45rem;transition:transform .2s}.lien:hover span{transform:translateX(5px)}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:.8rem 2rem}
.brin{display:block;width:300px;max-width:100%;color:var(--vert);stroke-width:1}
.brin.mini{width:170px;margin:1rem auto 0}

/* en-tête */
.site-header{position:relative;z-index:20;background:var(--creme);border-bottom:1px solid var(--filet);height:var(--h)}
.site-header .wrap{height:100%;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1.5rem}
.logo{display:flex;align-items:center;justify-self:start}
.logo img{height:92px;width:auto}
.nav{display:flex;align-items:center}
.nav .link{display:inline-flex;align-items:center;min-height:44px;font-size:1.1rem;text-decoration:none;text-underline-offset:8px;text-decoration-thickness:1px}
.nav .link:hover,.nav .link[aria-current]{color:var(--vert);text-decoration-line:underline}
.nav .link+.link::before{content:"";width:4px;height:4px;border-radius:50%;background:var(--vert);margin:0 1.3rem}
.header-actions{justify-self:end;display:flex;align-items:center;gap:.7rem}
.burger{display:none;width:48px;height:48px;border:1px solid var(--filet);border-radius:50%;background:none;color:var(--vert);cursor:pointer;align-items:center;justify-content:center;padding:0}
.burger span,.burger span::before,.burger span::after{display:block;width:20px;height:1.5px;background:currentColor;position:relative}
.burger span::before,.burger span::after{content:"";position:absolute;left:0}.burger span::before{top:-6px}.burger span::after{top:6px}
.burger[aria-expanded=true] span{background:none}.burger[aria-expanded=true] span::before{top:0;transform:rotate(45deg)}.burger[aria-expanded=true] span::after{top:0;transform:rotate(-45deg)}

/* haut de page : fond crème, photo en arche ou en ovale, double filet, médaillon, rameau */
.entete{background:var(--creme);border-radius:0 0 50% 50%/0 0 clamp(26px,4.500vw,64px) clamp(26px,4.500vw,64px);padding:clamp(40px,7.500vh,76px) 0 clamp(64px,11vh,112px);overflow:hidden}
.entete-g{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:clamp(40px,7vw,100px);align-items:center}
.hero-txt{display:grid;gap:clamp(18px,3.500vh,32px);justify-items:start}
.entete .sur{display:flex;align-items:center;gap:1rem;white-space:nowrap}
.entete .sur::before{content:"";width:44px;height:1px;background:var(--vert)}
.entete h1{font-size:clamp(2rem,min(4vw,7.6vh),3.4rem);line-height:1.14}
.entete em{font-style:italic;color:#647663}
.compo{--l:clamp(230px,min(41vh,25vw),336px);position:relative;width:var(--l);justify-self:center;margin:12px 0}
.compo figure{position:relative}
.compo img{width:100%;height:100%;object-fit:cover}
.cadre{aspect-ratio:4/5;z-index:1}.cadre img{box-shadow:0 0 0 17px var(--creme)}
.cadre::before,.cadre::after{content:"";position:absolute;border:1px solid var(--vert);pointer-events:none}
.cadre::before{inset:-9px;opacity:.75}.cadre::after{inset:-16px;opacity:.3}
.arche .cadre img{border-radius:999px 999px 14px 14px}
.arche .cadre::before{border-radius:999px 999px 22px 22px}.arche .cadre::after{border-radius:999px 999px 28px 28px}
.ovale .cadre img,.ovale .cadre::before,.ovale .cadre::after{border-radius:50%}
.compo .medaillon{position:absolute;z-index:2;width:44%;aspect-ratio:1/1.12;left:-27%;bottom:-5%}
.medaillon img{border-radius:50%;border:7px solid var(--creme);background:var(--creme)}
.medaillon::after{content:"";position:absolute;inset:2px;border:1px solid var(--vert);border-radius:50%;opacity:.75}
.rameau{position:absolute;height:84%;width:auto;right:-41%;bottom:-3%;color:var(--vert);stroke-width:1.1;opacity:.6;transform:rotate(6deg)}
.entete-c{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:clamp(40px,6vw,90px);align-items:center;text-align:center}
.entete-c .hero-txt{justify-items:center}
.entete-c .sur::after{content:"";width:44px;height:1px;background:var(--vert)}
.cote{--l:clamp(150px,min(27vh,16vw),214px);margin:16px}
.cote .rameau{height:74%;right:auto;left:-44%;transform:scaleX(-1) rotate(6deg)}
.cote.droite .rameau{left:auto;right:-44%;transform:rotate(6deg)}
@keyframes monte{from{opacity:0;transform:translateY(14px)}}
.hero-txt>*,.cadre,.medaillon{animation:monte .8s cubic-bezier(.2,.7,.3,1) backwards}
.hero-txt>:nth-child(2){animation-delay:.08s}.hero-txt>:nth-child(3){animation-delay:.16s}.hero-txt>:nth-child(4){animation-delay:.24s}.cadre{animation-delay:.12s}.medaillon{animation-delay:.4s}

/* sections */
.bloc{padding:clamp(54px,10vh,108px) 0}
.creme{background:var(--creme)}
.titre{display:flex;align-items:center;gap:clamp(16px,3.500vw,44px);margin-bottom:clamp(28px,5.500vh,54px)}
.titre::before,.titre::after{content:"";flex:1;height:1px;background:var(--filet)}
.titre h2{text-align:center}
.duo{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1fr);gap:clamp(32px,6.500vw,92px);align-items:center}
.duo.rev{grid-template-columns:minmax(0,1fr) minmax(0,.85fr)}.duo.rev .photo{order:2}
.photo img{width:100%;height:clamp(230px,42vh,350px);object-fit:cover;border-radius:var(--r)}
.txt{display:grid;gap:clamp(14px,2.600vh,24px);justify-items:start}
.filet{border-top:1px solid var(--filet);padding-top:clamp(16px,3.500vh,32px)}
.txt .brin{justify-self:center}
.liste{list-style:none;margin:0;padding:0;width:100%}
.liste li{padding:.5rem 0;border-top:1px solid var(--filet)}.liste li:last-child{border-bottom:1px solid var(--filet)}
.trio{display:grid;grid-template-columns:repeat(3,1fr)}
.col{text-align:center;padding:0 clamp(14px,2.500vw,36px)}
.col+.col{border-left:1px solid var(--filet)}
.col .ic{width:72px;height:72px;color:var(--vert);stroke-width:1.4}
.col h3{margin:.4rem 0 .5rem}
.galerie{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:clamp(32px,6vh,60px)}
.galerie img{width:100%;height:clamp(120px,22vh,190px);object-fit:cover;border-radius:var(--r)}
.cartes{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,2.600vw,34px)}
.carte{background:var(--creme);border-radius:var(--r);overflow:hidden;text-align:center;text-decoration:none;display:block}
.carte img{width:100%;height:clamp(130px,24vh,200px);object-fit:cover;transition:transform .6s}
.carte:hover img{transform:scale(1.03)}
.carte span{display:block;padding:1.2rem 1rem 1.4rem;position:relative;background:var(--creme)}
.carte strong{display:block;font:400 1.6rem/1.2 var(--serif);margin-bottom:.3rem}
.final{text-align:center}.final .wrap{display:grid;justify-items:center;gap:1.5rem}

/* formulaire */
.form-g{max-width:860px}
.sk-card{background:var(--creme);border-radius:var(--r);padding:clamp(18px,3vw,38px)}
.form h2{font-size:2rem;margin-bottom:.35rem}
.sk-intro{color:var(--doux);margin-bottom:1rem}
.sk-form{display:grid;grid-template-columns:1fr 1fr;gap:.6rem 1.2rem}
.sk-form[hidden],.sk-done[hidden],.btn[hidden]{display:none}
.sk-f{min-width:0}.sk-f:nth-child(5),.sk-form .btn{grid-column:1/-1}
.sk-f label{display:block;margin-bottom:.2rem}
.sk-f input,.sk-f select,.sk-f textarea{width:100%;min-height:50px;padding:.6rem 1rem;border:1px solid #8c988b;border-radius:12px;background:#fff;color:var(--encre);font:400 1.0625rem var(--sans)}
.sk-f select{appearance:none;-webkit-appearance:none;padding-right:2.6rem;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234f6150' stroke-width='1.5' stroke-linecap='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 1rem center/20px}
.sk-f textarea{display:block;height:84px;resize:vertical}
.sk-f [aria-invalid=true]{border-color:#a3262a}
.sk-err{color:#a3262a;font-size:1rem}
.sk-done{display:grid;gap:1rem;outline:0}
.sk-sum{white-space:pre-wrap;word-break:break-word;background:#fff;border-radius:12px;padding:1rem;margin:0;font:400 1rem/1.5 var(--sans)}
.envoi{display:grid;grid-template-columns:1fr 1fr;gap:.6rem}
.sk-back{justify-self:start;min-height:44px;background:none;border:0;padding:0;font:400 1rem var(--sans);color:var(--vert);text-decoration:underline;cursor:pointer}
.infos .ic{width:52px;height:52px;stroke-width:.9}
.infos a{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:6px;text-decoration-thickness:1px;word-break:break-word}
.sous{text-align:center;color:var(--doux);max-width:40em;margin:clamp(16px,4vh,32px) auto 0}

/* pied de page */
.pied{background:var(--vert);color:#fff;overflow:hidden}
.pied .wrap{position:relative;display:grid;grid-template-columns:auto 1fr auto;gap:8px 48px;align-items:center;padding:34px 0 14px}
.pied-logo img{height:176px;width:auto}
.pied ul{list-style:none;margin:0;padding:8px 0 8px 48px;border-left:1px solid rgba(255,255,255,.6);display:grid;gap:.7rem}
.pied li{display:flex;gap:1rem;align-items:center;line-height:1.45}
.pied li .ic{width:26px;height:26px;flex:none}
.pied a{text-decoration:none;display:inline-flex;align-items:center;min-height:44px}.pied i{font-style:normal;white-space:pre}
.branche{height:190px;width:auto;stroke-width:1.1}
.cop{grid-column:1/-1;font-size:1rem;text-align:center;opacity:.9}

@media(min-width:981px) and (max-height:760px){
.bloc{padding:50px 0}.titre{margin-bottom:26px}.col .ic{width:56px;height:56px}.brin.mini{display:none}
.sk-intro{margin-bottom:.4rem}.sk-card{padding:16px 30px}.sk-f textarea{height:56px;min-height:56px}.sk-form{gap:.2rem 1.2rem}
.txt{gap:12px}.liste li{padding:.35rem 0}
}
@media(max-width:1350px){.cote .rameau{display:none}.compo:not(.cote){left:-12px}.compo:not(.cote) .rameau{height:72%;right:-32%}}
@media(max-width:980px){
:root{--h:84px}
html{scroll-padding-top:100px}
.site-header{position:sticky;top:0}
.logo img{height:70px}.site-header .wrap{grid-template-columns:1fr auto}
.burger{display:inline-flex}.reserver{min-height:48px;padding:.4rem 1.4rem;font-size:1.1rem}
.nav{display:none;position:absolute;left:0;right:0;top:100%;background:var(--creme);border-bottom:1px solid var(--filet);flex-direction:column;align-items:stretch;padding:8px 24px 18px}
.nav.open{display:flex}
.nav .link{min-height:50px;font:400 1.3rem var(--serif)}.nav .link+.link{border-top:1px solid var(--filet)}.nav .link+.link::before{display:none}
.duo,.duo.rev{gap:32px}.entete-g{gap:72px 88px}.entete-c{gap:56px}.compo:not(.cote){--l:clamp(200px,27vw,262px)}.entete .sur::before,.entete .sur::after{width:22px}.entete .sur{letter-spacing:.04em;gap:.7rem}.compo:not(.cote) .rameau{height:64%;right:-24%}.entete-c{gap:44px}.cote{--l:clamp(120px,17vw,160px);margin:16px 16px}.cote .rameau{display:none}.photo img{height:clamp(260px,34vh,330px)}
.filet{border:0;padding:0}
.galerie img{height:clamp(100px,17vh,170px)}
.branche{height:150px}.pied .wrap{gap:6px 28px;padding:20px 0 8px}.pied-logo img{height:130px}.pied ul{padding:0 0 0 28px;gap:.2rem}
}
@media(max-width:680px){
.wrap{width:calc(100% - 40px)}
h1{font-size:clamp(1.95rem,8.600vw,2.5rem)}h2{font-size:1.85rem}
body{line-height:1.55}.lead{font-size:1.0625rem}
.sur{letter-spacing:.04em}
.bloc{padding:46px 0}
.duo,.duo.rev{grid-template-columns:minmax(0,1fr);gap:26px}.duo.rev .photo{order:0}
.entete{padding:30px 0 52px}.entete-g{grid-template-columns:minmax(0,1fr);gap:38px}.hero-txt{gap:15px}.entete h1{font-size:clamp(1.9rem,8.400vw,2.5rem)}
.compo:not(.cote){--l:clamp(168px,26vh,226px);margin:14px 0 4px;left:2px}.compo:not(.cote) .rameau{height:72%;right:-28%}.entete .medaillon{width:46%}
.entete-c{grid-template-columns:minmax(0,1fr)}.cote{display:none}
.photo img{height:clamp(140px,25vh,230px)}
.titre{gap:14px;margin-bottom:24px}
.trio{grid-template-columns:1fr}
.col{display:grid;grid-template-columns:54px 1fr;column-gap:16px;text-align:left;padding:16px 0;align-items:center}
.col+.col{border-left:0;border-top:1px solid var(--filet)}
.col .ic{width:52px;height:52px;grid-row:span 2}.col h3{font-size:1.35rem;margin:0}.trio:not(.infos) br,.brin.mini{display:none}
.galerie{grid-template-columns:1fr 1fr;gap:12px;margin-top:24px}.galerie img{height:clamp(84px,13vh,116px);border-radius:14px}
.cartes{grid-template-columns:1fr;gap:18px}
.carte{display:grid;grid-template-columns:36% 1fr;align-items:center;text-align:left}.carte img{height:clamp(96px,14vh,124px)}.carte span{padding:.6rem 1rem}.carte strong{font-size:1.3rem}
.photo img{border-radius:16px}.liste li{padding:.35rem 0}
.sk-card{padding:16px}.sk-f{margin:0}.sk-form{gap:.4rem .7rem}.sk-f:nth-child(1),.sk-f:nth-child(4){grid-column:1/-1}.sk-f input,.sk-f select{min-height:48px}.sk-f textarea{height:56px;min-height:56px}
.envoi{grid-template-columns:1fr}
.infos .ic{width:36px;height:36px;grid-row:1/span 5;justify-self:center}
.pied .wrap{grid-template-columns:1fr;padding:14px 0 6px;gap:2px}.pied .pied-logo,.branche,.pied i{display:none}.pied ul{border:0;padding:0;gap:0}.pied li{line-height:1.35;gap:.7rem}.pied li .ic{width:20px;height:20px}.cop{text-align:left}
}
@media(max-width:680px) and (max-height:760px){
.bloc{padding:36px 0}.txt{gap:11px}.photo img{height:130px}.txt .brin{display:none}.entete{padding:22px 0 42px}.hero-txt{gap:11px}.entete-g{gap:28px}
}
@media(max-width:389px){.pied li .ic{display:none}.pied .wrap{padding:8px 0 2px;gap:0}.cop{line-height:1.3}}
@media(min-width:981px) and (max-width:1220px){.compo:not(.cote){left:-26px}.compo:not(.cote) .rameau{height:66%;right:-27%}}
@media(min-width:681px) and (max-width:767px){.compo:not(.cote){left:-6px}.compo:not(.cote) .rameau{display:none}.entete-g{gap:72px}}
@media(max-width:380px){.entete .sur::before,.entete .sur::after{display:none}.entete .sur{letter-spacing:.02em}.compo:not(.cote) .rameau{display:none}.compo:not(.cote){left:14px}}
@media(max-width:340px){.wrap{width:calc(100% - 32px)}.entete .sur{white-space:normal}.reserver{padding:.4rem 1rem}h2{font-size:1.65rem}.liste li{padding:.2rem 0}.photo img{height:110px}.bloc{padding:30px 0}.sk-card{padding:14px}}
@media(orientation:landscape) and (max-height:480px){
:root{--h:64px}.logo img{height:54px}.reserver{min-height:44px}.burger{width:44px;height:44px}.nav{max-height:calc(100vh - 64px);overflow:auto;padding:4px 24px 8px}.nav .link{min-height:44px}
.bloc{padding:26px 0}.entete{padding:22px 0 36px}.txt,.hero-txt{gap:9px}.titre{margin-bottom:14px}body{line-height:1.45}
h2{font-size:1.6rem}.entete h1{font-size:1.85rem}.liste li{padding:.15rem 0}
.entete-g{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:60px}.compo:not(.cote){--l:170px;left:0}.compo:not(.cote) .rameau{display:none}
.duo,.duo.rev{grid-template-columns:minmax(0,.7fr) minmax(0,1fr);gap:26px}.duo.rev{grid-template-columns:minmax(0,1fr) minmax(0,.7fr)}.duo.rev .photo{order:2}.photo img{height:230px}
.trio{grid-template-columns:repeat(3,1fr)}.col{display:block;text-align:center;padding:0 12px}.col+.col{border-top:0;border-left:1px solid var(--filet)}.col .ic,.infos .ic{width:38px;height:38px}.col h3{font-size:1.25rem;margin:.1rem 0}.brin.mini,.txt .brin{display:none}
.galerie{grid-template-columns:repeat(4,1fr);margin-top:14px;gap:10px}.galerie img{height:84px}
.cartes{grid-template-columns:repeat(3,1fr);gap:14px}.carte{display:block;text-align:center}.carte img{height:120px}.carte span{padding:.6rem}.carte strong{font-size:1.2rem}
.sk-card{padding:12px 20px}.sk-intro{margin-bottom:.2rem}.sk-form{gap:.15rem .9rem}.sk-f:nth-child(1),.sk-f:nth-child(4){grid-column:auto}.sk-f input,.sk-f select{min-height:44px;padding-block:.3rem}.sk-f textarea{height:48px;min-height:48px}.sk-f label{margin:0}.sk-form .btn{min-height:46px}.form h2{font-size:1.5rem}
.sous{margin-top:12px}.final .wrap{gap:.7rem}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
'''
if __name__ == '__main__':
    def nb(h): return re.sub(r'(\d) h(?: (\d\d))?', lambda m: m[1]+'\u00a0h'+('\u00a0'+m[2] if m[2] else ''), h).replace('37250 Veigné', '37250\u00a0Veigné').replace('bien-être', 'bien\u2011être')
    for k in PAGES: open(os.path.join(D, k+'.html'), 'w', encoding='utf-8').write(nb(page(k)))
    open(os.path.join(D, 'css', 'style.css'), 'w', encoding='utf-8').write(CSS)
    print('OK', len(PAGES), 'pages')
