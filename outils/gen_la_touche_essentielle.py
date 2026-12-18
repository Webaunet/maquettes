# Maquette La Touche Essentielle : source unique HTML + CSS + JS. Usage : python3 gen_la_touche_essentielle.py [dossier de sortie]
import os,sys,math
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','la-touche-essentielle')
V='4'
TEL='07 45 15 19 32';TELH='tel:+33745151932'
INSTA='https://www.instagram.com/la.touche.essentielle/'
PLAN='https://www.google.com/maps/search/?api=1&amp;query=19+rue+Anatole+France+34120+P%C3%A9zenas'

# --- ornements dessinés (contours de feuilles le long d'une tige) ---
def leaf(x,y,a,l,w,vein=True):
    t=math.radians(a);ca,sa=math.cos(t),math.sin(t)
    p=lambda u,v:'%.1f %.1f'%(x+u*ca-v*sa,y+u*sa+v*ca)
    s='M%sC%s %s %sC%s %s %s'%(p(0,0),p(l*.3,-w),p(l*.75,-w*.8),p(l,0),p(l*.75,w*.8),p(l*.3,w),p(0,0))
    if vein:s+='M%sL%s'%(p(0,0),p(l*.72,0))
    return s
def svg(cls,vb,d,sw):return f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true" focusable="false"><path d="{d}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
d='M4 26C50 14 110 34 196 18'
for x,y,a in((34,21,-42),(58,21,38),(82,22.5,-40),(106,24,36),(130,24.5,-42),(152,23,32),(174,21,-38)):d+=leaf(x,y,a,21,5.5)
d+=leaf(194,18,-8,22,5.5)
RAMEAU=svg('rameau','0 0 220 44',d,1.5)
D3='M18 232C40 170 70 110 132 34'
for x,y,s in((29,203,1),(42,172,1.1),(57,141,1.1),(74,111,1),(93,82,.85),(111,59,.7)):D3+=leaf(x,y,-100,58*s,12*s)+leaf(x,y,-14,58*s,12*s)
D3+=leaf(130,36,-52,40,9)
def BRANCHE(c):return svg('branche '+c,'0 0 170 240',D3,1.7)
PUCE=svg('puce','0 0 26 24','M3 21C8 16 12 11 20 4'+leaf(7,17,-85,12,3.6,False)+leaf(11,13,-2,12,3.6,False)+leaf(15,8.5,-88,8,2.6,False),1.4)
FL='<svg class="fl" viewBox="0 0 24 12" aria-hidden="true"><path d="M1 6h21M17 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_LIEU='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M12 1.500A7.500 7.500 0 0 0 4.500 9c0 5.500 7.500 13.500 7.500 13.500S19.500 14.500 19.500 9A7.500 7.500 0 0 0 12 1.500zm0 10.300a2.800 2.800 0 1 1 0-5.600 2.800 2.800 0 0 1 0 5.600z"/></svg>'
I_H='<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6.300l3.500 2"/></g></svg>'
I_T='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M21.500 16.800v2.900a2 2 0 0 1-2.200 2A18 18 0 0 1 2.300 4.700a2 2 0 0 1 2-2.200h2.900a2 2 0 0 1 2 1.700l.7 2.800-1.900 2a15 15 0 0 0 7 7l2-1.900 2.800.7a2 2 0 0 1 1.700 2z"/></svg>'

NAV=[('index.html','Accueil'),('boutique.html','Notre boutique'),('ateliers.html','Les ateliers'),('artisans.html','Nos artisans'),('infos.html','Infos')]
def btn(h,t):return f'<a class="btn" href="{h}">{t} {FL}</a>'
def img(n,alt,w,h,lazy=True):return f'<img src="images/{n}.jpg" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else " fetchpriority=high"}>'
def puces(*a,c=''):return f'<ul class="puces {c}">'+''.join(f'<li>{PUCE}<span>{x}</span></li>' for x in a)+'</ul>'
def titre(t):return f'<h2 class="filet"><span>{t}</span></h2>'
def blocs(cls,items,ic=''):return f'<ul class="{cls}">'+''.join(f'<li>{ic}<h3>{a}</h3><p>{b}</p></li>' for a,b in items)+'</ul>'
def fmt(w,h):return ' carre' if w==h else ' haut' if h>w else ''
def hero(h1,p,b,im,alt,w,h):
    return f'''<section class="hero{fmt(w,h)}"><div class="txt"><h1>{h1}</h1><p>{p}</p>{b}{RAMEAU}</div>
<div class="ph">{img(im,alt,w,h,False)}</div></section>
'''
def duo(n,alt,w,h,body,c='',i=''):
    return f'<section class="duo {c}{fmt(w,h)}"{f' id="{i}"' if i else ""}><div class="ph">{img(n,alt,w,h)}</div><div class="txt">{body}</div></section>\n'

def page(f,title,desc,main):
    nav=''.join(f'<li><a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a></li>' for h,t in NAV)
    html=f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex,nofollow">
<link rel="icon" href="images/favicon.png"><link rel="preload" href="fonts/newsreader-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css?v={V}"></head><body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header><div class="cadre tete"><a class="logo" href="index.html" aria-label="La Touche Essentielle, accueil"><img src="images/logo.png" alt="La Touche Essentielle" width="600" height="518"></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
<nav id="nav" aria-label="Navigation principale"><ul>{nav}</ul><a class="btn" href="infos.html">Nous rendre visite</a></nav></div></header>
<main id="contenu" class="cadre">
{main}
</main>
<footer><div class="cadre pied"><a class="plogo" href="index.html" aria-label="La Touche Essentielle, accueil"><img src="images/logo-clair.png" alt="La Touche Essentielle" width="600" height="518" loading="lazy"></a>
<ul class="coord"><li>{I_LIEU}<span>19 rue Anatole France<br>34120 Pézenas</span></li>
<li>{I_H}<span><span class="nb">Mar. au sam. 10h – 19h</span><br><span class="nb">Lun. 14h30 – 18h</span><span class="sep">, </span><span class="nb">dim. 11h – 17h</span></span></li>
<li>{I_T}<a href="{TELH}">{TEL}</a></li></ul>
<div class="sign">{BRANCHE("")}<p class="script">Fait main<br>&amp; ancrage local</p></div></div>
<p class="cadre bas"><a href="mentions-legales.html">Mentions légales</a><span>Maquette non contractuelle</span></p></footer>
<script src="js/main.js?v={V}" defer></script></body></html>'''
    open(os.path.join(OUT,f),'w',encoding='utf8').write(html)

def carte(h,im,t,s):return f'<li><a href="{h}">{img(*im)}<span class="leg"><strong>{t}</strong><span>{s}</span></span></a></li>'
VIT='Vitrine de La Touche Essentielle à Pézenas, décorée de marguerites'
INT=('interieur','Étagères en bois clair garnies de créations à l’intérieur de la boutique',1080,1440)
ATE=('atelier','Atelier créatif autour d’une table, feutres de couleur et dessins',1080,1440)
SAI=('saison','Vitrine de la boutique décorée pour les fêtes de fin d’année',1080,1080)
CAD=('cadeau','Carte cadeau La Touche Essentielle entourée de fleurs séchées',1080,1080)
LIEU=('lieu','Vues de la boutique et de la table d’atelier, autour de l’enseigne',810,1080)
COM=('comptoir','Comptoir en bois et étagères de la boutique',810,1080)

for x in('css','js'):os.makedirs(os.path.join(OUT,x),exist_ok=True)

page('index.html','La Touche Essentielle, boutique de créateurs et ateliers à Pézenas','Concept store artisanal au cœur de Pézenas : une boutique de créateurs locaux et un atelier participatif réunis dans un même lieu.',
hero('La Touche Essentielle, une boutique de créateurs au cœur de Pézenas','Un concept store chaleureux où se mêlent artisanat local, créations uniques et ateliers à partager.',btn('boutique.html','Découvrir notre boutique'),'vitrine',VIT,1080,1000)
+duo(*LIEU,f'''{RAMEAU}<h2>Notre concept</h2>
<p><strong>La Touche Essentielle</strong> réunit dans un même espace une <strong>boutique de créateurs locaux</strong> et un <strong>atelier participatif</strong>. On y vient pour flâner, offrir, apprendre un savoir-faire ou simplement échanger.</p>
<p class="script">Du fait-main, du local,<br>et beaucoup d’inspiration !</p>{BRANCHE("deco")}''','univers')
+'<section>'+titre('Un lieu à vivre')+'<ul class="cartes">'
+carte('boutique.html',INT,'Notre boutique','Un lieu dédié aux créateurs')
+carte('artisans.html',COM,'Nos artisans','Du fait-main et du local')
+carte('boutique.html#services',CAD,'Offrir','Cartes cadeaux et fidélité')+'</ul></section>\n'
+'<section>'+titre('Ateliers &amp; Créations')+'<div class="atel"><div><p class="chapo">Partagez, créez, apprenez… avec nos ateliers créatifs !</p>'
+puces('Pour petits et grands, dès 10 ans selon les sessions','Animés par Julie et des artisans partenaires','Privatisables pour vos événements')+btn('ateliers.html','Voir les ateliers')+'</div><div class="ph">'+img(*ATE)+'</div></div></section>')

page('boutique.html','Notre boutique | La Touche Essentielle, Pézenas','Un concept store artisanal à Pézenas : bois clair, créateurs locaux, sélection renouvelée et démarche durable.',
hero('Notre boutique, un lieu chaleureux dédié au fait-main','Au cœur du centre historique de Pézenas, une adresse où l’on prend le temps de regarder, de toucher et de choisir.',btn('infos.html','Nous rendre visite'),*INT)
+duo(*COM,f'''{RAMEAU}<h2>L’esprit du lieu</h2><p>Bois clair, étagères compartimentées, portants en matériaux naturels : l’aménagement laisse toute la place au travail de la main.</p><p class="script">Le rendez-vous des créations<br>réalisées avec passion</p>''')
+duo(*SAI,'<h2>Une sélection qui se renouvelle</h2><p>Décoration, accessoires, cosmétiques naturels, univers enfant : les créations changent régulièrement, au fil des rencontres avec les artisans. Chaque visite réserve ses découvertes.</p>'+btn('artisans.html','Découvrir nos artisans'),'inv')
+'<section>'+titre('Ce qui nous tient à cœur')+blocs('trois',[('Des pièces uniques','Fabriquées à la main et choisies pour leur esthétique soignée.'),('Des créateurs d’ici','Une sélection tournée vers l’artisanat local.'),('Une démarche durable','Une place faite au zéro déchet et à la seconde main choisie.')])+'</section>\n'
+duo(*CAD,'<h2>Offrir et profiter</h2><p>Une envie de cadeau sans savoir quoi choisir ? La boutique vous accompagne, et vous rend aussi service au quotidien.</p>'+puces('Carte cadeau, pour laisser le plaisir de choisir','Programme de fidélité, à demander en boutique','Point relais colis'),'','services'))

page('ateliers.html','Les ateliers créatifs | La Touche Essentielle, Pézenas','Punch needle, couture, macramé, crochet, bougies, art floral, poterie : ateliers créatifs en petit comité à Pézenas.',
hero('Les ateliers créatifs, pour apprendre en petit comité','Un espace dédié, animé par Julie et des artisans partenaires, où petits et grands s’initient aux savoir-faire manuels.',btn('infos.html#message','Réserver un atelier'),*ATE)
+'<section>'+titre('Les techniques proposées')+blocs('quatre',[('Fil et aiguille','Punch needle, couture, broderie sur tote-bag'),('Nœuds et mailles','Macramé, crochet et tissage mural'),('Fleurs et végétal','Art floral et composition de terrariums'),('Autres matières','Création de bougies, poterie, maquillage')],PUCE)+'</section>\n'
+duo(*LIEU,'<h2>Comment ça se passe</h2>'+puces('Un calendrier mensuel des séances, en ligne','Dès 10 ans selon les sessions','Jusqu’à 6 participants pour les ateliers textiles','Autour de 35 à 45 € par personne selon la thématique')+'<p class="script">Une technique, une création,<br>un moment à partager.</p>')
+'<section>'+titre('Privatiser un atelier')+blocs('trois',[('En famille','Anniversaire ou baby shower, autour d’une technique choisie ensemble.'),('Entre amis','Un EVJF créatif, pour garder un souvenir fait de ses mains.'),('Entre collègues','Team building ou afterwork, à la demande.')])+'</section>\n'
+f'<section class="bande">{BRANCHE("g")}<div><h2>Envie de participer ?</h2><p>Réservation sur la plateforme SimplyBook de la boutique, par téléphone ou sur Instagram.</p><p class="actions"><a class="btn" href="{TELH}">Appeler le {TEL}</a><a class="btn clair" href="{INSTA}" target="_blank" rel="noopener">Instagram</a></p></div>{BRANCHE("d")}</section>')

page('artisans.html','Nos artisans | La Touche Essentielle, Pézenas','Créateurs locaux, fait-main et démarche durable : la sélection de La Touche Essentielle, boutique de créateurs à Pézenas.',
hero('Nos artisans, le <span class="nb">rendez-vous</span> des créations réalisées avec passion','La boutique ouvre ses étagères aux créateurs locaux, au cœur de Pézenas, labellisée Ville et Métiers d’Art.',btn('boutique.html','Découvrir notre boutique'),*COM)
+'<section>'+titre('Ce qui guide notre choix')+blocs('trois',[('Fait main','Des pièces uniques, nées d’un savoir-faire et d’un geste.'),('Ancrage local','Des créateurs d’ici, et des artisans partenaires qui animent les ateliers.'),('Démarche durable','Du zéro déchet et une seconde main choisie.')])+'</section>\n'
+duo(*INT,f'{RAMEAU}<h2>Des rencontres avant tout</h2><p>La boutique fait le lien entre des artisans locaux et celles et ceux qui aiment les objets porteurs d’histoire. Les créateurs présents et leurs pièces évoluent au fil des saisons.</p>'+btn('boutique.html','Découvrir notre boutique'))
+duo(*ATE,'<h2>Julie et l’atelier</h2><p>Dans l’espace dédié de la boutique, Julie anime l’atelier participatif avec des artisans partenaires, pour transmettre le goût du fait-main.</p>'+btn('ateliers.html','Voir les ateliers'),'inv'))

page('infos.html','Infos pratiques et contact | La Touche Essentielle, Pézenas',f'Adresse, horaires et réservation : La Touche Essentielle, 19 rue Anatole France à Pézenas, {TEL}.',
f'''<section class="infos"><div><h1>Nous rendre visite au centre de Pézenas</h1><p>Dans une rue commerçante du centre ancien, tout près des autres boutiques d’artisans.</p>
<ul class="coord"><li>{I_LIEU}<span>19 rue Anatole France<br>34120 Pézenas</span></li><li>{I_T}<a href="{TELH}">{TEL}</a></li></ul>
<p class="actions"><a class="btn" href="{PLAN}" target="_blank" rel="noopener">Voir le plan {FL}</a><a class="btn clair" href="{INSTA}" target="_blank" rel="noopener">Instagram</a></p>{RAMEAU}</div>
<div class="carton"><h2>Horaires habituels</h2><dl><div><dt>Lundi</dt><dd>14h30 – 18h</dd></div><div><dt>Mardi au samedi</dt><dd>10h – 19h</dd></div><div><dt>Dimanche</dt><dd>11h – 17h</dd></div></dl>
<p>Ouvertures élargies pendant les fêtes, fermeture les 25 décembre et 1er janvier. Les horaires peuvent évoluer selon la saison.</p></div></section>
<section id="message">{titre('Nous écrire')}<div class="ecrire"><form novalidate data-sms="+33745151932">
<p><label for="nom">Nom *</label><input id="nom" name="nom" autocomplete="name" required><span class="err" id="e-nom"></span></p>
<p><label for="tel">Téléphone *</label><input id="tel" name="tel" type="tel" autocomplete="tel" required><span class="err" id="e-tel"></span></p>
<p class="large"><label for="sujet">Votre demande</label><select id="sujet" name="sujet"><option>Réserver un atelier</option><option>Privatiser un atelier</option><option>Carte cadeau ou création</option><option>Autre demande</option></select></p>
<p class="large"><label for="msg">Message *</label><textarea id="msg" name="msg" rows="3" required></textarea><span class="err" id="e-msg"></span></p>
<p class="large"><button class="btn" type="submit">Préparer mon message {FL}</button></p>
<div class="pret large" hidden tabindex="-1"><h3>Votre message est prêt</h3><p>Rien n’est envoyé tant que vous n’avez pas choisi.</p><p class="actions"><a class="btn sms" href="sms:+33745151932">Envoyer par SMS</a><button class="btn clair copier" type="button">Copier</button></p></div></form>
<div class="plus"><h3>Bon à savoir</h3>{puces('Paiement par carte bancaire accepté','Toilettes non genrées sur place','Point relais colis','Cartes cadeaux')}</div></div></section>''')

page('mentions-legales.html','Mentions légales | La Touche Essentielle','Mentions légales du site de La Touche Essentielle, à Pézenas.',
f'''<section class="legal"><h1>Mentions légales</h1><h2>Éditeur du site</h2><p>La Touche Essentielle, 19 rue Anatole France, 34120 Pézenas. Téléphone : {TEL}.</p><p>Forme juridique, SIREN, e-mail et responsable de la publication : à renseigner.</p>
<h2>Hébergement</h2><p>À renseigner à la mise en ligne.</p><h2>Données personnelles</h2><p>Le formulaire prépare un message sur votre appareil. Aucune donnée n’est enregistrée par le site.</p></section>''')

CSS='''
@font-face{font-family:News;src:url(../fonts/newsreader-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:News;src:url(../fonts/newsreader-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:Aleg;src:url(../fonts/alegreya-sans-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Aleg;src:url(../fonts/alegreya-sans-latin-700-normal.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:Main;src:url(../fonts/caveat-latin-600-normal.woff2) format("woff2");font-weight:600;font-display:swap}
:root{--fond:#fefbf7;--carte:#f8efe4;--brun:#84512a;--brun2:#6a3e1d;--vert:#4b5745;--titre:#2f3a2e;--texte:#3a332b;--filet:#d8c2a6;--or:#a5774a;--clair:#f7e8d6;--r:22px;--l:min(100vw - 2.5rem,1200px)}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--fond);color:var(--texte);font:400 1.19rem/1.55 Aleg,sans-serif;overflow-x:clip}
img,svg{display:block;max-width:100%}img{height:auto}ul{list-style:none;margin:0;padding:0}a{color:inherit}
h1,h2,h3{font-family:News,serif;font-weight:500;color:var(--titre);line-height:1.2;margin:0;text-wrap:balance;letter-spacing:-.01em}
h1{font-size:clamp(2rem,3.7vw,3rem)}h2{font-size:clamp(1.75rem,2.9vw,2.4rem)}h3{font-size:1.4rem}p{margin:0}
.cadre{width:var(--l);margin-inline:auto}
.nb{white-space:nowrap}
.saut{position:absolute;left:-999px;display:inline-flex;align-items:center;min-height:44px}.saut:focus{left:1rem;top:1rem;background:#fff;padding:.8rem 1rem;z-index:9}
:focus-visible{outline:3px solid var(--or);outline-offset:3px}
.script{font:600 1.95rem/1.15 Main,cursive;color:var(--titre);transform:rotate(-3deg);transform-origin:left}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.8rem;min-height:48px;padding:.5rem 1.7rem;border:1px solid var(--brun);border-radius:99px;background:var(--brun);color:#fff;font:400 1.15rem/1.2 Aleg,sans-serif;text-decoration:none;cursor:pointer;transition:background .2s,color .2s}
.btn:hover{background:var(--brun2)}.btn.clair{background:transparent;color:var(--brun)}.btn.clair:hover{background:var(--brun);color:#fff}
.fl{width:22px;transition:transform .2s}.btn:hover .fl{transform:translateX(4px)}
.actions{display:flex;flex-wrap:wrap;gap:.8rem}
.rameau{width:190px;color:var(--or)}.branche{width:120px;color:var(--or)}
.ph img{width:100%;height:100%;object-fit:cover;border-radius:var(--r)}
/* en-tête */
.tete{position:relative;display:flex;justify-content:flex-end;height:124px;align-items:center;z-index:3}
.logo{position:absolute;left:0;top:10px;width:228px}
.tete nav,.tete nav ul{display:flex;align-items:center}.tete nav{gap:2.4rem}
.tete nav li{display:flex;align-items:center}.tete nav li a{display:flex;align-items:center;min-height:44px;color:var(--brun);text-decoration:none;padding:0 .2rem;min-width:48px;justify-content:center}
.tete nav li+li:before{content:"";width:5px;height:5px;border-radius:50%;background:var(--brun);margin:0 1.1rem}
.tete nav li a:hover,.tete nav li a[aria-current]{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:7px}
.burger{display:none}.sep{margin-right:.25em}
/* sections */
main{padding-bottom:5rem}main>section+section,main>.filet{margin-top:5rem}main>.filet+section{margin-top:2.6rem}
.hero{position:relative;display:grid;grid-template-columns:45fr 55fr;gap:2rem;align-items:center}
.hero:before{content:"";position:absolute;top:0;left:260px;right:calc((100vw - var(--l))/-2);border-top:1px solid var(--filet)}
.hero .ph{margin:28px calc((100vw - var(--l))/-2) 0 0;height:min(560px,74vh)}
.hero .ph img{border-radius:var(--r) 0 0 var(--r)}
.hero .txt{display:grid;gap:1.5rem;justify-items:start;padding-top:96px}.hero .txt p{max-width:29em}.hero .rameau{margin-left:22%}
.duo{position:relative;display:grid;grid-template-columns:55fr 45fr;gap:3.2rem;align-items:center;scroll-margin-top:1rem}
.duo .ph{height:min(430px,66vh)}.duo .txt{display:grid;gap:1.3rem;justify-items:start}
.duo.inv .ph{order:2}.duo.inv{grid-template-columns:45fr 55fr}
.univers .rameau{margin-left:24%}.deco{position:absolute;right:-50px;bottom:-70px}.univers .script{margin-top:.4rem}
.filet{display:flex;align-items:center;gap:1.5rem;text-align:center}.filet:before,.filet:after{content:"";flex:1;border-top:1px solid var(--filet)}
.cartes{display:grid;grid-template-columns:repeat(3,1fr);gap:1.6rem;margin-top:2.2rem}
.cartes a{display:flex;flex-direction:column;height:100%;background:var(--carte);border-radius:18px;overflow:hidden;text-decoration:none;transition:transform .25s,box-shadow .25s}
.cartes a:hover{transform:translateY(-4px);box-shadow:0 14px 28px #6a3e1d22}.cartes img{width:100%;aspect-ratio:1/1;object-fit:cover}
.leg{display:grid;gap:.15rem;text-align:center;padding:1rem .8rem 1.2rem}.leg strong{font:500 1.45rem/1.2 News,serif;color:var(--titre)}.leg span{font-size:1.08rem;line-height:1.3}
.atel{display:grid;grid-template-columns:50fr 50fr;gap:2.4rem;align-items:center;margin-top:2.2rem}.atel>div:first-child{display:grid;gap:1.5rem;justify-items:start}.atel .ph{height:min(560px,80vh)}
.chapo{font:400 1.75rem/1.35 News,serif;color:var(--titre)}
.puces{display:grid;gap:.75rem}.puces li{display:flex;gap:.9rem;align-items:flex-start}.puce{width:26px;flex:none;color:var(--vert);margin-top:.15rem}.puces.deux{grid-template-columns:1fr 1fr;gap:.75rem 1.6rem}
.trois,.quatre{display:grid;grid-template-columns:repeat(3,1fr);gap:1.3rem;margin-top:2.2rem}.quatre{grid-template-columns:repeat(4,1fr)}
.trois li,.quatre li{background:var(--carte);border-radius:18px;padding:1.7rem 1.6rem;display:grid;gap:.5rem;align-content:start;text-align:center;justify-items:center}.quatre .puce{width:38px}
.bande{display:flex;align-items:center;justify-content:center;gap:4rem;background:var(--carte);border-radius:var(--r);padding:2.6rem 2rem;text-align:center}.bande>div{display:grid;gap:1.2rem;justify-items:center;max-width:34rem}.bande .actions{justify-content:center}.bande .g{transform:scaleX(-1)}
/* photos carrées et verticales */
.hero.haut{grid-template-columns:49fr 51fr}.hero.haut .ph{height:min(660px,84vh)}
.duo.haut,.duo.carre{grid-template-columns:45fr 55fr}.duo.haut.inv,.duo.carre.inv{grid-template-columns:55fr 45fr}
.duo.haut .ph{height:min(620px,86vh)}.duo.carre .ph{height:min(520px,80vh)}
/* infos */
.infos{display:grid;grid-template-columns:1fr 1fr;gap:3.5rem;align-items:center;padding-top:130px}.infos>div:first-child{display:grid;gap:1.4rem;justify-items:start}
.coord{display:grid;gap:1.1rem}.coord li{display:flex;gap:1.1rem;align-items:center;line-height:1.35}.coord svg{width:38px;flex:none}.coord a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none}.coord a:hover{text-decoration:underline}.infos .coord svg{color:var(--brun)}
.carton{background:var(--carte);border-radius:var(--r);padding:2.4rem;display:grid;gap:1.3rem}dl{margin:0}dl div{display:flex;justify-content:space-between;gap:1rem;padding:.8rem 0;border-bottom:1px solid var(--filet)}dd{margin:0;font-weight:700}
.ecrire{display:grid;grid-template-columns:64fr 36fr;gap:3rem;margin-top:2.2rem;align-items:start}.plus{display:grid;gap:1.2rem}
form{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem 1.3rem}form>p{display:grid;gap:.35rem;align-content:start}.large{grid-column:1/-1}form .btn{justify-self:start}
input,select,textarea{width:100%;min-height:48px;border:1px solid #a58a6b;border-radius:12px;background:#fff;color:var(--texte);font:400 1.15rem/1.4 Aleg,sans-serif;padding:.6rem .9rem}textarea{resize:vertical}
.err{color:#9c2b1c}.err:empty{display:none}.pret{background:var(--carte);border-radius:18px;padding:1.4rem;display:grid;gap:.8rem}.pret[hidden]{display:none}
.legal{padding-top:110px;display:grid;gap:1rem;max-width:46rem}.legal h2{font-size:1.6rem;margin-top:1rem}
/* pied de page */
footer{background:var(--vert);color:var(--clair)}
.pied{display:grid;grid-template-columns:auto 1fr auto;gap:3.4rem;align-items:center;padding-top:2rem}.plogo img{width:232px}
.pied .coord{border-left:1px solid #f7e8d688;padding:.6rem 0 .6rem 3.4rem}.sign{display:grid;justify-items:end;gap:.4rem}.sign .branche{width:92px;color:var(--clair)}.sign .script{color:var(--clair);text-align:center}
.bas{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.5rem 0;font-size:1rem}.bas a{white-space:nowrap;display:inline-flex;align-items:center;min-height:44px}
@media(max-width:1300px){.deco{display:none}}
@media(max-width:1160px){.hero .ph,.duo .ph,.duo.inv .ph,.atel .ph{height:auto}.ph img{height:auto}.hero.haut .ph,.duo.haut .ph,.duo.carre .ph{height:auto}.haut .ph img,.atel .ph img{aspect-ratio:4/5}.carre .ph img{aspect-ratio:1/1}}
@media(min-width:981px) and (max-width:1160px){.tete nav{gap:1.2rem}.tete nav li+li:before{margin:0 .6rem}.logo{width:200px}.pied{gap:2rem}.pied .coord{padding-left:2rem}}
@media(max-width:980px){
.tete{height:120px;justify-content:space-between}.logo{position:static;width:126px}
.burger{display:grid;gap:6px;place-content:center;width:48px;height:48px;border:1px solid var(--filet);border-radius:50%;background:var(--carte);cursor:pointer}.burger span{width:20px;height:2px;background:var(--brun);transition:transform .2s}.burger[aria-expanded=true] span:nth-child(1){transform:translateY(8px) rotate(45deg)}.burger[aria-expanded=true] span:nth-child(2){opacity:0}.burger[aria-expanded=true] span:nth-child(3){transform:translateY(-8px) rotate(-45deg)}
.tete nav{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;gap:1rem;background:#fff;border:1px solid var(--filet);border-radius:var(--r);padding:1.2rem;box-shadow:0 18px 40px #6a3e1d2e}.tete nav.ouvert{display:flex}.tete nav ul{flex-direction:column;width:100%}.tete nav li{width:100%;justify-content:center}.tete nav li+li{border-top:1px solid var(--carte)}.tete nav li+li:before{display:none}.tete nav li a{width:100%;justify-content:center;min-height:48px}
.hero:before{left:0}.hero .txt,.infos,.legal{padding-top:28px}
.quatre{grid-template-columns:1fr 1fr}.puces.deux{grid-template-columns:1fr}.duo,.duo.inv,.atel,.infos,.ecrire{gap:2rem}
.pied{grid-template-columns:auto 1fr;gap:1.6rem;padding-top:1.2rem}.plogo img{width:130px}.pied .coord{padding:0 0 0 1.6rem;gap:.35rem}.sign{display:none}.pied .coord svg{width:26px}.bande .branche{display:none}.script{font-size:1.75rem}.duo .txt,.hero .txt{min-width:0}}
@media(min-width:701px) and (max-width:980px){.tete nav,.tete nav ul{flex-direction:row}.tete nav{justify-content:space-between;gap:.6rem;padding:1.1rem}.tete nav ul{justify-content:space-between}.tete nav li{width:auto}.tete nav li a{white-space:nowrap}.tete nav .btn{padding-inline:1.1rem}.tete nav li+li{border-top:0}.tete nav .btn{flex:none}}
@media(max-width:700px){
body{font-size:1.12rem}main{padding-bottom:3.2rem}main>section+section,main>.filet{margin-top:3.2rem}
.hero,.hero.haut,.duo,.duo.inv,.duo.haut,.duo.carre,.duo.haut.inv,.duo.carre.inv,.atel,.infos,.ecrire{grid-template-columns:1fr}.hero{gap:1.4rem}.hero .ph{order:-1;margin-top:18px}.hero .ph img,.atel .ph img{aspect-ratio:1/1}.hero.haut .ph img{aspect-ratio:1/1}.hero .txt{padding-top:0;gap:1rem}.rameau{display:none}
.duo{gap:1.3rem}.duo .ph,.duo.inv .ph{order:0}.duo .txt{gap:.9rem}.puces,.puces.deux{gap:.45rem}
.cartes{grid-template-columns:1fr 1fr;gap:.8rem;margin-top:1.4rem}.cartes li:first-child{grid-column:1/-1}.cartes li:first-child img{aspect-ratio:4/3}.leg{padding:.7rem .4rem .9rem}.leg strong{font-size:1.25rem}.leg span{font-size:1rem}
.trois,.quatre,.atel,.ecrire{margin-top:1.4rem}.trois{grid-template-columns:1fr;gap:.8rem}.trois li,.quatre li{padding:1rem}.quatre{gap:.8rem}.quatre h3{font-size:1.2rem}.chapo{font-size:1.45rem}.script{font-size:1.75rem}
.filet{gap:.8rem;font-size:1.55rem}.filet:before,.filet:after{min-width:18px}.sep{display:block;height:0;overflow:hidden}.carton{padding:1.4rem}form{grid-template-columns:1fr}.bande{padding:1.8rem 1.2rem}
.pied{gap:.9rem;padding-top:.4rem}.plogo img{width:88px}.pied .coord{padding-left:.9rem;gap:.1rem;font-size:1rem}.bas{font-size:1rem}.pied .coord li{gap:.6rem;line-height:1.2}.pied .coord svg{width:20px}.bas{padding:0}}
@media(min-width:521px) and (max-width:700px){main .hero .ph img,main .duo .ph img,main .atel .ph img{aspect-ratio:4/3}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''
JS=r'''(function(){
var b=document.querySelector('.burger'),n=document.getElementById('nav');
function f(o){n.classList.toggle('ouvert',o);b.setAttribute('aria-expanded',o)}
b.addEventListener('click',function(){f(!n.classList.contains('ouvert'))});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('ouvert')){f(false);b.focus()}});
var q=document.querySelector('form');if(!q)return;
function err(i,t){document.getElementById('e-'+i).textContent=t;var c=document.getElementById(i);c.setAttribute('aria-invalid',!!t);c.setAttribute('aria-describedby','e-'+i);return !t}
var txt='';
q.addEventListener('submit',function(e){e.preventDefault();
var nom=q.nom.value.trim(),tel=q.tel.value.trim(),msg=q.msg.value.trim();
var a=err('nom',nom?'':'Indiquez votre nom.'),t=err('tel',/^(?:\+33|0)[1-9]\d{8}$/.test(tel.replace(/[\s.()-]/g,''))?'':'Indiquez un numéro à 10 chiffres.'),m=err('msg',msg?'':'Écrivez votre message.');
if(!(a&&t&&m)){q.querySelector('[aria-invalid=true]').focus();return}
txt='Bonjour,\n'+q.sujet.value+' : '+msg+'\n'+nom+', '+tel;
q.querySelector('.sms').href='sms:'+q.dataset.sms+'?&body='+encodeURIComponent(txt);
var p=q.querySelector('.pret');p.hidden=false;p.focus()});
q.querySelector('.copier').addEventListener('click',function(){var c=this;navigator.clipboard.writeText(txt).then(function(){c.textContent='Copié'},function(){c.textContent='Copie impossible'})});
})();'''
open(os.path.join(OUT,'css/style.css'),'w',encoding='utf8').write(CSS.strip()+'\n')
open(os.path.join(OUT,'js/main.js'),'w',encoding='utf8').write(JS+'\n')
print('pages :',len([x for x in os.listdir(OUT) if x.endswith('.html')]))
