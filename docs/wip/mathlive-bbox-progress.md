---
title: MathLive, corrections de lecture reprises de la 0.112 — journal
---

# MathLive : corrections de lecture reprises de la 0.112

## Reprendre ici

_Mis à jour le 2026-12-29, à l’ouverture de la PR._

- **État** : patch de `mathlive` 0.111.4 complété, tests verts, revue faite sans bloquant, PR ouverte.
- **Prochaine action** : merger dès la CI verte (`pnpm pr:merger`).
- **En attente de David** : la mise en prod (`pnpm deploy:prod`), à faire sans tarder après le merge ; la publication de l'issue qui demande à MathLive de réexporter `convertLatexToMarkup` (texte donné dans la conversation).
- **Pièges en cours** : ne pas monter en MathLive 0.112 par un simple changement de version (exports retirés, voir `docs/pratiques/environnement-de-dev.md`).
- **Worktree / branche** : `../ubumaths-wt-mathlive-bbox`, `fix/mathlive-bbox`.

## Mesures (2026-12-29)

- Rendu identique avant et après sur 1 945 formules de `data/` et du Shtam.
- Environ 670 000 formules tirées au hasard, aucun blocage, 84 ms au pire.
