# Barre de défilement au bord droit

## Reprendre ici

_Mis à jour le 2026-12-02, après #3612._

- **État** : #3612 mergée (barre au bord droit, layout racine + tableau de bord) · **Prochaine action** : après la mise en prod, essai sur le Mac de l'élève, puis versement (archiver ce journal ; le durable est déjà dans `docs/systeme/coquille-et-caches.md`) · **En attente de David** : `pnpm deploy:prod`, sur sa demande · **Pièges en cours** : Firefox garde la barre du système ; Safari pour Mac non essayé · **Worktree / branche** : retirés

## Historique

- 2026-12-02 — Remarque de David en testant une série « Saisie » : police agrandie, la carte dépasse l'écran, aucune barre au bord droit ; une élève qui ne sait pas défiler à deux doigts sur le trackpad est bloquée. Diagnostic en prod : la zone défile, mais la barre superposée de macOS n'apparaît qu'en défilant. David ne veut pas de barre permanente : elle doit apparaître au bord droit. Attache `barreAuBord` sur les deux `<main>` qui défilent (racine, tableau de bord), CSS `[data-barre-au-bord]::-webkit-scrollbar…`. Revue : le tableau de bord perdait sa barre avec un sélecteur par id → marqueur posé par l'attache + attache sur le tableau de bord.
- 2026-12-02 — PR #3612 : CI bloquée par une panne de GitHub Actions (aucun run enregistré) ; relancée en fermant puis rouvrant la PR après la panne, verte, mergée.
