---
title: Classement des énigmes, consentement parental requis
date: 2026-12-27
status: en cours
---

# Classement des énigmes : consentement parental requis

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : page et migration `20261227102045` écrites, tests rouges puis verts, page vue à l'écran
  avec et sans consentement, revues faites (rien de bloquant). Suite de #4713.
- **Prochaine action** : PR ouverte, merge sur CI verte, puis `db:migrate` depuis `main`.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente, lister avant.
- **Worktree / branche** : `../ubumaths-wt-classement-enigmes-consentement`,
  `fix/classement-enigmes-consentement`.

## Phase 0 (validée par David le 2026-12-27)

- Élève sans consentement parental valide : « Consentement parental requis pour voir le
  classement » à la place de la liste ; la base ne rend aucune ligne.
- Autres élèves, prof : rien ne change.
