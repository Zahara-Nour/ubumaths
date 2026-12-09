# Chantier `series-tuiles` — tuiles de la page « Mes séries »

## Reprendre ici

_Mis à jour le 2026-12-09, avant la PR._

- **État** : une seule PR en cours (`feat/series-tuiles`) · **Prochaine action** : tests, code, vérification à l'écran, PR · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-series-tuiles` / `feat/series-tuiles`

## Demande (2026-12-09)

David, sur `/dashboard/teacher/series` :

- pourquoi le nombre de contrôles sur chaque tuile ?
- les 5 boutons (supprimer, dupliquer, modifier, lien, QR code) : icône seule, regroupés ;
- aucun bouton pour lancer et tester la série ;
- à quoi sert le menu de forme (En classe, Saisie…) ? → il ne règle que le lien copié et le QR code ;
- aucun filtre des tuiles.

## Décisions (validées par David le 2026-12-09)

1. Bouton principal **« Lancer »** : la fenêtre de choix de forme du panier (`TestModeDialog`), lancement
   dans le même onglet ; le retour de la série ramène à « Mes séries » (`?depuis=series`).
2. Icônes seules, côte à côte, avec info-bulle : Modifier, Dupliquer, Supprimer, **Partager**. Partager
   ouvre une fenêtre : forme du lien, ses options, « Copier le lien », QR code (`SeriesLinkShare`). Le menu
   de forme quitte la tuile. « Créer un contrôle » garde son texte.
3. Nombre de contrôles affiché seulement s'il y en a, cliquable vers ces contrôles (`?serie=<id>` sur
   « Mes contrôles »).
4. Filtres : recherche dans le titre + niveau. Pas de filtre « verrouillées » ni « utilisées ».
