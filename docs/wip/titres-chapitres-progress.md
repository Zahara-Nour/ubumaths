# Titres de chapitre entiers — journal

## Reprendre ici

_Mis à jour le 2026-12-30, après l'ouverture de #4881._

- **État** : #4875 (tuiles des modèles) et #4876 (« Mes cours » élève et prof, filtres des modèles
  repris de l'adresse) mergées. #4881 (liste des chapitres d'une classe, côté prof) ouverte.
- **Prochaine action** : `pnpm pr:merger 4881` dès la CI verte, puis archiver ce journal.
- **En attente de David** : la mise en prod (`pnpm deploy:prod`).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-titres-liste-classe`, `fix/titres-liste-classe`.

## Fait

- Demande de David : les tuiles des modèles de chapitre, puis celles de l'élève, coupaient le titre.
- **#4875** : `line-clamp-2` retiré de la liste des modèles.
- **#4876** : même correction dans `ChapterCard`. La liste des modèles montre le niveau et la
  recherche de l'adresse ; une nouvelle recherche ne perd plus le niveau ; un niveau inconnu est
  ignoré.
- **#4881** : titre entier dans la liste d'une classe ; sur téléphone, boutons sous le titre ; sur
  écran tactile, boutons toujours visibles (ils n'apparaissaient qu'au survol de la souris).
