# the-craft-house
Maquette v1 (accueil + boutique) de la refonte de thecrafthouse.fr — démonstration, non officielle.
Pages : index.html (accueil), boutique.html (boutique). Prochaines : fiche produit, artisans, à propos, actualités, contact, FAQ, panier, commande, mon compte.

Les visuels sont ceux du site actuel (liés en ligne). Les prix et les sélections (affaires du moment, anti-gaspi, traiteurs) sont des **valeurs d'illustration**.
Le bouton « Aperçu : Visiteur / Client pro » (barre du haut) montre l'affichage conditionnel des prix.

## Analyse du site actuel (lecture seule)
- Thème Astra + Elementor / PRO Elements, WooCommerce, B2BKing (groupe Caviste), CAWL (paiement), WP Fastest Cache, GBS ERP (synchro par SKU), Code Snippets.
- Charte : navy #0F172A, or #DCA54A, crème #FAF5E5 ; polices Barlow (texte) et Roboto (titres).
- Visiteurs : pas de prix (« Contactez-nous »), prix HT + TVA 20 % pour les pros, franco 400 € HT (zone 1) / 500 € HT (zone 2), livraison 5 jours ouvrés.
- Boutique : 89 produits variables, 20 par page, sidebar de catégories très longue (formats, couleurs, bio mélangés), pas de tri, pas de recherche avancée.
- Points faibles : « Nos produits » et « Boutique » en double dans le menu, accueil composé de bannières-images (texte non lisible/indexable), peu de preuves de service visibles, filtres peu pratiques sur mobile.

## Ce que change la maquette
- Message clair dès l'accueil (cible pro, franco, délai), réassurance, parcours « comment commander ».
- Menu simplifié (6 entrées) + méga-menu Boutique ; barre d'annonce franco / délai.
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
| Stock, SKU, synchro GBS ERP | Inchangés | — |

Les filtres de la maquette réagissent sans recharger la page : c'est une démonstration. Sur WordPress, la page se recharge à chaque choix (un plugin de filtres AJAX est possible plus tard, mais pas nécessaire).

Aucune modification n'a été faite sur le site.
