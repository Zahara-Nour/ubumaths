# Barre de défilement au bord droit

## Reprendre ici

_Mis à jour le 2026-12-02, avant l'ouverture de la PR._

- **État** : correctif écrit, testé, vu dans Chrome par le lien du tailnet · **Prochaine action** : CI puis merge · **En attente de David** : essai sur le Mac de l'élève (Safari ou Chrome) · **Pièges en cours** : Firefox garde la barre du système (il ne lit pas `::-webkit-scrollbar`) · **Worktree / branche** : `../ubumaths-wt-barre-defilement`, `fix/barre-defilement-bord`

## Historique

- 2026-12-02 — Remarque de David en testant une série « Saisie » : police agrandie, la carte dépasse l'écran, aucune barre au bord droit ; une élève qui ne sait pas défiler à deux doigts sur le trackpad est bloquée. Diagnostic en prod : la zone défile, mais la barre superposée de macOS n'apparaît qu'en défilant. David ne veut pas de barre permanente : elle doit apparaître au bord droit. Attache `barreAuBord` sur les deux `<main>` qui défilent (racine, tableau de bord), CSS `[data-barre-au-bord]::-webkit-scrollbar…`. Revue : le tableau de bord perdait sa barre avec un sélecteur par id → marqueur posé par l'attache + attache sur le tableau de bord.
