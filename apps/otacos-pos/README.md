# O’Tacos — Caisse (version complète)

Application de caisse (point de vente) pour O’Tacos. Application monofichier (HTML/CSS/JS), données sauvegardées dans le localStorage du navigateur.

## Lancer
- Ouvrir `index.html` dans un navigateur, **ou**
- Serveur local : `python3 -m http.server 8000` puis http://localhost:8000

## Fonctionnalités
- Catégories : Tacos à composer, Tacos du Chef, Crousty, Bowls, Desserts, Boissons, Finger Food, Sauces
- Composer un tacos (taille M/L/XL, viandes, sauce, garnitures, suppléments)
- Modes : sur place / à emporter
- Panier avec quantités, mise en attente de commande
- Encaissement (Carte, Espèces, Ticket resto, Chèque) avec rendu monnaie
- Fonctions (administration) :
  - Tickets : voir / imprimer un ticket
  - Corriger le paiement d'une commande (avec historique)
  - Valider le gaspillage
  - Disponibilités : marquer un article en rupture / remettre en stock

Les données sont stockées localement dans le navigateur (localStorage).
