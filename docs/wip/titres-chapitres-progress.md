# Titres de chapitre entiers — journal

## Reprendre ici

_Mis à jour le 2026-12-30, après #4881._

- **État** : #4875, #4876 et #4881 mergées ; mise en prod demandée par David le 2026-12-30.
- **Prochaine action** : vérifier que la version est en ligne (`pnpm deploy:prod --verifier`), puis
  archiver ce journal.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun, retirés au merge.

## Fait

- Demande de David : les tuiles des modèles de chapitre, puis celles de l'élève, coupaient le titre.
- **#4875** : `line-clamp-2` retiré de la liste des modèles.
- **#4876** : même correction dans `ChapterCard`. La liste des modèles montre le niveau et la
  recherche de l'adresse ; une nouvelle recherche ne perd plus le niveau ; un niveau inconnu est
  ignoré.
- **#4881** : titre entier dans la liste d'une classe ; sur téléphone, boutons sous le titre ; sur
  écran tactile, boutons toujours visibles (ils n'apparaissaient qu'au survol de la souris).
