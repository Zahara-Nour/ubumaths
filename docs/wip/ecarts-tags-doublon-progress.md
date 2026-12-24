---
title: Écarts, lot tags-doublon
date: 2026-12-24
status: en cours
---

# Écarts, lot `tags-doublon` (L252)

## Reprendre ici

- **État** : correctif, tests et deux revues faits (rien de bloquant, deux mineurs corrigés) ; PR ouverte.
- **Prochaine action** : CI verte, merge, barrer L252, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : la RLS refuse une suppression sans erreur : compter les lignes rendues. Presque-évaluation :
  ne retirer le PDF que si la ligne est bien supprimée.
- **Worktree** : `../ubumaths-wt-ecarts-tags-doublon`, branche `fix/ecarts-tags-doublon`.

## Journal

- **2026-12-24** : conduite reprise de l'existant (`createExercise`, corvées Python, `abortCopy` de la
  copie de fiche) : si les tags échouent à la création, la ligne créée par la requête est supprimée et
  la réponse reste une erreur ; un nouvel essai ne fait plus de doublon.
