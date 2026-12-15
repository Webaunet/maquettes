# the-craft-house
Maquette v3 (toutes les pages, un gabarit propre à chacune) de la refonte de thecrafthouse.fr — démonstration, non officielle.
Pages : index (accueil), boutique, pros, produit (`?id=`), artisans, artisan (`?a=`), a-propos, actualites, actualite, contact, faq, panier, commande, commande-confirmee, mon-compte, legal (`?p=cgv-particuliers|cgv-cavistes|mentions-legales|confidentialite`), verification-age, 404.

Les visuels sont ceux du site actuel (liés en ligne). Les prix et les sélections (affaires du moment, anti-gaspi, traiteurs) sont des **valeurs d'illustration**.
Le bouton « Aperçu : Visiteur / Connecté » (barre du haut) montre l'affichage conditionnel des prix. Panier et commande s'affichent toujours en mode connecté (prix visibles). Numéros des agents masqués, coupon « DEMO10 » fictif, textes juridiques à reprendre du site actuel.

## Analyse du site actuel (lecture seule)
- Thème Astra + Elementor / PRO Elements, WooCommerce, B2BKing (groupe Caviste), CAWL (paiement), WP Fastest Cache, GBS ERP (synchro par SKU), Code Snippets.
- Charte : navy #0F172A, or #DCA54A, crème #FAF5E5 ; polices Barlow (texte) et Roboto (titres).
- Visiteurs : pas de prix (« Contactez-nous »), prix HT + TVA 20 % pour les pros, franco 400 € HT (zone 1) / 500 € HT (zone 2), livraison 5 à 10 jours ouvrés selon la zone ; vente aussi aux particuliers (prix producteurs).
- Boutique : 89 produits variables, 20 par page, sidebar de catégories très longue (formats, couleurs, bio mélangés), pas de tri, pas de recherche avancée.
- Points faibles : « Nos produits » et « Boutique » en double dans le menu, accueil composé de bannières-images (texte non lisible/indexable), peu de preuves de service visibles, filtres peu pratiques sur mobile.

## Ce que change la maquette
- Message clair dès l'accueil (cible pro, franco, délai), réassurance, parcours « comment commander ».
- Menu simplifié (6 entrées) + sous-menu déroulant Boutique ; « Nos produits » fusionné dans « Boutique » (redirection 301) ; barre d'annonce franco / délai.
- Boutique : en-tête « étagère » (les 5 univers illustrés, cliquables), filtres latéraux (sélections, artisan, format, style, bio), recherche, tri, filtres actifs, tiroir de filtres sur mobile, mini-panier avec progression vers le franco.
- Cartes produit : badges (Bio, Nouveauté, Anti-gaspi), format, prix HT ou « Tarifs pro après connexion », quantité + ajout rapide.
- Mention légale « l'abus d'alcool… » en pied de page.

## Mise en œuvre WordPress (mêmes contraintes qu'aujourd'hui)
Principe : tout repose sur ce qui existe déjà (Astra, Elementor / PRO Elements, WooCommerce, B2BKing, snippets). Aucune extension nouvelle n'est nécessaire.

| Élément de la maquette | Réalisation sur WordPress | Effort |
|---|---|---|
| En-tête : logo à gauche, menu au centre, recherche / compte / panier à droite | Astra Header Builder (sections gauche / centre / droite) ; barre du haut (franco, délai) = élément HTML ou template Elementor | facile |
| Menu « Boutique » déroulant | Menu WordPress natif avec sous-menu | facile |
| Bouton « Aperçu Visiteur / Client pro » | Démo de la maquette uniquement. Sur le site : B2BKing masque les prix aux visiteurs (texte de connexion personnalisable) | déjà en place |
| Sections de l'accueil (hero, univers, sélection du moment, artisans, étapes, actualités) | Elementor : widgets natifs (titre, image, boutons, onglets, produits `[products category="…"]`, articles) | facile |
| Tampon rond, ornement houblon, étagère illustrée | Images / SVG envoyés dans Médias + CSS | facile |
| Fond « papier », couleurs, polices | Un snippet CSS (`wp_head`) ; polices Fraunces / Barlow Condensed auto-hébergées (fichier envoyé dans Médias + `@font-face`, sans Google, RGPD) | facile |
| Cartes produit | Boucle WooCommerce standard. Produits variables : bouton « Voir le produit » (comme aujourd'hui). Badges Bio / Nouveauté / Anti-gaspi : catégories existantes + petit snippet | facile |
| Mention HT, TVA 20 % | Snippet 86 existant | en place |
| Étagère des univers, sélections, artisans | Liens vers les catégories existantes (Bières, Fûts, ARTISANS, Affaires du moment, Anti-gaspi, Sélection traiteurs) ; la page se recharge | facile |
| Filtres Format / Style / Bio cumulables | Widget WooCommerce « Filtrer par attribut » : créer 3 attributs (Format, Style, Bio) et les affecter une fois aux produits | moyen |
| Tri, recherche | Tri natif WooCommerce (masqué aujourd'hui, à réactiver) ; recherche existante | facile |
| Panier latéral + barre « franco » | Panier latéral Elementor (Menu Cart) ou panier Astra ; barre de progression via un snippet basé sur le 119 (franco HT) | moyen |
| Fiche produit | Template Elementor Pro sur la fiche WooCommerce : conditionnement présélectionné (une seule variation « CARTON »), prix HT/TTC, « Livraison estimée » = snippet existant, onglets et produits similaires = widgets natifs. Visiteur : B2BKing affiche le message de connexion | facile |
| Pages Artisans (liste + page marque) | Page Elementor + liste des 8 marques (taxonomie / catégorie ARTISANS) ; page marque = archive de la catégorie avec en-tête personnalisé | facile |
| À propos, Contact, FAQ | Pages Elementor : widgets Icon box, Accordéon (FAQ), formulaire de contact existant ; bloc zones de livraison = widget HTML | facile |
| Panier / Commande | Pages WooCommerce standard. Ordre des totaux conservé (Sous-total HT, TVA, Sous-total TTC, code promo, Total TTC) via snippets 41/90 ; zone / franco via snippet 119 ; paiement CAWL inchangé | facile (habillage CSS) |
| Mon compte | Page WooCommerce + B2BKing (inscription « Particulier / Caviste », onglet « Offres spéciales ») ; habillage CSS uniquement | facile |
| Pages légales | Pages WordPress existantes, texte repris tel quel ; navigation latérale = menu natif | facile |
| Vérification d'âge | Extension age-gate existante : seul l'habillage (couleurs, logo) change | facile |
| Page 404 | Template 404 Elementor Pro | facile |
| Stock, SKU, synchro GBS ERP | Inchangés | — |

Les filtres de la maquette réagissent sans recharger la page : c'est une démonstration. Sur WordPress, la page se recharge à chaque choix (un plugin de filtres AJAX est possible plus tard, mais pas nécessaire).

## Gabarits des pages (v3) — un modèle Elementor par type de page
| Page | Gabarit | Réalisation WordPress |
|---|---|---|
| Artisans | Index numéroté (lignes cliquables, grand « 08 » en contour) | Page Elementor : liste de 8 lignes (colonnes + lien), ou Loop Grid sur la catégorie ARTISANS |
| Page artisan | Hero sombre + logo en carte, sélection, autres artisans | Template d'archive de catégorie (Elementor Pro) : fond navy + widgets titre / image / boucle produits |
| À propos | Titre + bloc de chiffres, valeurs numérotées, équipe, logistique | Sections Elementor (colonnes, widget Compteur ou Texte) |
| Actualités / Article | Une de journal (grand titre, article à la une + liste) ; article en carte superposée au visuel | Loop Grid sur les articles (1 grand + 2 petits) ; template d'article avec marge négative sur la carte |
| Pour les pros | Page dédiée : hero + carte « aperçu catalogue » (cadenas visiteur / prix connecté), 4 métiers avec liens boutique, mode d'emploi en 4 étapes, simulateur de livraison, bandeau final | Page Elementor ; cadenas / prix via B2BKing (comme la fiche produit) ; simulateur = widget HTML + 15 lignes de JS (seuils du snippet 119 : 400 / 500 € HT, frais 35 / 50 €) ; menu « Pour les pros » pointe vers cette page |
| Contact | Écran partagé navy / formulaire, bandeau de 4 engagements | Section 2 colonnes (fond navy à gauche), formulaire existant à droite |
| FAQ | Recherche + rubriques latérales collantes + accordéons | Widget Accordéon + colonne collante (Elementor Pro) ; recherche = petit script ou masquée |
| Panier | Lignes en carte claire + récapitulatif navy | Page panier WooCommerce, habillage CSS (ordre des totaux inchangé) |
| Commande | Tunnel sans menu (logo + « Paiement sécurisé »), 3 blocs numérotés | Astra : en-tête / pied masqués sur la page commande (condition d'affichage) + CSS ; CAWL inchangé |
| Confirmation | Bandeau navy + suivi en 4 étapes | Template « merci » WooCommerce (Elementor Pro) |
| Mon compte | Écran partagé avantages / onglets Connexion – Inscription ; tableau de bord pour les comptes connectés | Page Mon compte WooCommerce + B2BKing, habillage CSS |
| Légal | Document : sommaire collant, articles numérotés, police à empattement | Pages existantes ; numérotation en CSS (compteurs) ; bouton Imprimer |
| 404 | Grand « 404 » en contour, recherche, raccourcis | Template 404 Elementor Pro |

Aucune modification n'a été faite sur le site.

## SEO, responsive et mise en production WordPress
### Constat sur le site actuel (vérifié le 15/12/2026)
Aucune extension SEO, aucune meta description, aucune donnée structurée. Seule la balise canonical existe.

### Ce que la maquette applique (à reproduire)
| Élément | Maquette | WordPress |
|---|---|---|
| Titre (30-62 car.) et description (110-160 car.) uniques par page | `<title>`, `meta description` | Extension SEO (Rank Math ou Yoast, version gratuite) : modèles par type (produit, catégorie, article) + saisie sur les pages clés |
| Canonical, Open Graph, Twitter | dans `<head>`, URL du vrai site | Générés par l'extension SEO |
| Données structurées | JSON-LD : Organization + WebSite (recherche), WebPage, BreadcrumbList, FAQPage (14 questions), Product, BlogPosting, ItemList (artisans) | Rank Math / Yoast + WooCommerce (Product) ; FAQ : bloc FAQ de l'extension ou widget Accordéon Elementor avec option « FAQ Schema » |
| Un seul H1 par page, hiérarchie H1 > H2 > H3 sans saut | corrigé (titres du pied de page en H2 stylés) | Dans Elementor : choisir la balise HTML de chaque titre ; pied de page Astra : widgets « Titre » en H2 ou paragraphe |
| Textes alternatifs des images | nom du produit / de l'artisan | Champ « Texte alternatif » de la médiathèque ; WooCommerce reprend le nom du produit |
| Largeur / hauteur des images, chargement différé | `width`/`height`, `loading="lazy"`, `decoding="async"` | Automatique depuis WordPress 5.5 pour les images de la médiathèque ; ne pas différer l'image du haut de page |
| Liens | plus aucun `href="#"` ; réseaux sociaux réels ; pagination en vrais liens | Menus et pagination natifs |
| Maquette non indexée | `noindex, nofollow` (évite le contenu dupliqué avec le vrai site) | Sur le site : `index, follow` ; garder `noindex` sur panier, commande, mon compte (fait par WooCommerce + extension SEO) |
| Accessibilité / confort | focus visible, carrousel en pause au survol et désactivé si « réduire les animations », zones tactiles ≥ 40 px | CSS dans le snippet de style global |

### Responsive
Testé sans débordement à 320, 375, 390, 768, 1024, 1280 et 1440 px sur toutes les pages. Points de rupture : 1100 px (tablette) et 760 px (mobile), identiques aux réglages Astra/Elementor.

### URL WordPress prévues
`/`, `/boutique/`, `/produit/…/`, `/nos-artisans/`, `/mira/` (etc.), `/pour-les-pros/` (nouvelle page), `/a-propos/`, `/actualites/`, `/contact/`, `/faq/`, `/cgv-particuliers/`. Les URL existantes sont conservées : aucune redirection nécessaire sauf `nos-produits` → `boutique` (301).
