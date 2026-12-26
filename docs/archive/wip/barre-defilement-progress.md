# Barre de défilement au bord droit

## Reprendre ici

_Mis à jour le 2026-12-07 : chantier clos._

- **État** : clos. En prod depuis v0.129.0 ; David confirme que ça fonctionne (2026-12-07). Le durable est dans `docs/systeme/coquille-et-caches.md`.

## Historique

- 2026-12-02 — Remarque de David en testant une série « Saisie » : police agrandie, la carte dépasse l'écran, aucune barre au bord droit ; une élève qui ne sait pas défiler à deux doigts sur le trackpad est bloquée. Diagnostic en prod : la zone défile, mais la barre superposée de macOS n'apparaît qu'en défilant. David ne veut pas de barre permanente : elle doit apparaître au bord droit. Attache `barreAuBord` sur les deux `<main>` qui défilent (racine, tableau de bord), CSS `[data-barre-au-bord]::-webkit-scrollbar…`. Revue : le tableau de bord perdait sa barre avec un sélecteur par id → marqueur posé par l'attache + attache sur le tableau de bord.
- 2026-12-02 — PR #3612 : CI bloquée par une panne de GitHub Actions (aucun run enregistré) ; relancée en fermant puis rouvrant la PR après la panne, verte, mergée.
- 2026-12-03 — En prod : v0.129.0 (`pnpm deploy:prod` à la demande de David), 55 chemins publics vérifiés.
- 2026-12-07 — David : « ça fonctionne ». Chantier clos, journal archivé.
