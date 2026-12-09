# Chantier `series-tuiles` — tuiles de la page « Mes séries »

## Reprendre ici

_Mis à jour le 2026-12-09, PR ouverte._

- **État** : tout codé, testé, vu à l'écran, relu (`code-reviewer` : 0 bloquant ; onglet initial de « Mes contrôles » corrigé) · **Prochaine action** : CI verte → merge · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-series-tuiles` / `feat/series-tuiles`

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

## Fait (branche `feat/series-tuiles`)

- `src/lib/series/series-filters.ts` : `filterSeries` (titre sans casse ni accents + niveau),
  `seriesGradeOptions` (niveaux présents, ordre scolaire), `gradeShortLabel` (badge « 1ère Spé »),
  `evaluationsOfSeries` (`?serie=<id>` validé par Zod ; inconnu → tout).
- Page « Mes séries » : filtres en haut ; tuile = niveau + icônes (Modifier, Dupliquer, Supprimer,
  Partager) en en-tête, « Lancer » et « Créer un contrôle » en pied, pleine largeur (la tuile est trop
  étroite pour tout sur une ligne : 3 lignes au premier essai, vu à l'écran).
- `?depuis=series` : `practiceReturn` → « Retour à mes séries » ; « En classe » et Course aux nombres
  avaient le panier EN DUR (`QUIT_HREF`, `automathsQuitLink` sans `practiceHref`) : branchés sur `practice`.
- « Mes contrôles » : bandeau « Contrôles de la série « … » · Voir tous les contrôles ».
- Vu à l'écran (Chrome, port 5176, compte prof local) : fenêtres Lancer et Partager, lancement « En
  classe » puis « Quitter » → « Mes séries », recherche « seuil ». Non vu : le lien « N contrôles »
  (aucune série locale n'a de contrôle) — couvert par le test de la page.
