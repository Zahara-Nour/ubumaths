---
title: Classements 2048, Mathémo et Démineur, consentement parental requis
date: 2026-12-27
status: en cours
---

# Classements 2048, Mathémo et Démineur : consentement parental requis

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : deux pages et migration `20261227105214` écrites, tests rouges puis verts, pages
  vues à l'écran avec et sans consentement, revues faites (rien de bloquant). Suite de #4716.
- **Prochaine action** : PR ouverte, merge sur CI verte, puis `db:migrate` depuis `main`.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente, lister avant.
- **Worktree / branche** : `../ubumaths-wt-classements-jeux-consentement`,
  `fix/classements-jeux-consentement`.

## Phase 0 (validée par David le 2026-12-27)

- Élève sans consentement parental valide : « Consentement parental requis pour voir le
  classement » à la place des classements (page « Classements » et statistiques du démineur, où il
  garde ses propres statistiques) ; la base ne rend aucune ligne.
- Autres élèves, prof : rien ne change.
