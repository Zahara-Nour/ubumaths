---
title: Écarts, lot tags-doublon
date: 2026-12-24
status: clos
---

# Écarts, lot `tags-doublon` (L252)

## Reprendre ici

- **État** : lot clos (#4557), L252 barré au registre ; en ligne au prochain `deploy:prod`.
- **Prochaine action** : aucune. Défaut hors lot inscrit : L255.
- **Worktree / branche** : retirés.

## Journal

- **2026-12-24** : conduite reprise de l'existant (`createExercise`, corvées Python, `abortCopy` de la
  copie de fiche) : si les tags échouent à la création, la ligne créée par la requête est supprimée et
  la réponse reste une erreur ; un nouvel essai ne fait plus de doublon.
