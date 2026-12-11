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
| Maquette | WordPress |
|---|---|
| En-tête, méga-menu, pied de page | Astra Header/Footer Builder (ou Elementor Theme Builder) |
| Sections de l'accueil | Elementor / PRO Elements (conteneurs + widgets natifs), contenu en texte réel |
| Grille produits | Boucle WooCommerce (`woocommerce_before_shop_loop_item`…), ou widget Produits Elementor PRO |
| Filtres boutique | Catégories/attributs WooCommerce + widget de filtres (aucune extension nouvelle si possible) |
| Prix masqués aux visiteurs / prix pro | B2BKing (inchangé) ; suffixe « HT » : snippet 86 (inchangé) |
| Franco, barre de progression | Snippet 119 (franco comparé au HT) + fragment du mini-panier |
| CSS de la maquette | Un snippet PHP `wp_head` (le CSS Code Snippets n'est pas servi) ou Astra > CSS additionnel |
| Polices | Titres : Fraunces (serif chaleureux, esprit étiquette de brasserie) ; libellés : Barlow Condensed ; texte : Barlow (déjà chargée). À héberger en local (RGPD) |
| Stock / SKU | Inchangé (GBS ERP synchronise par SKU) |

Aucune modification n'a été faite sur le site.
