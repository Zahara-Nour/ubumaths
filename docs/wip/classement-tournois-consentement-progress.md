---
title: Classement des tournois de démineur, consentement parental et prénom seul
date: 2026-12-28
status: en cours
---

# Classement des tournois de démineur : consentement parental et prénom seul

## Reprendre ici

_Mis à jour le 2026-12-28, avant la PR._

- **État** : route, page et migration `20261228060220` écrites, tests rouges puis verts, page
  vue à l'écran avec et sans consentement, revues faites (rien de bloquant). Suite de #4721.
- **Prochaine action** : PR ouverte, merge sur CI verte, puis `db:migrate` depuis `main`.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente, lister avant.
- **Worktree / branche** : `../ubumaths-wt-classement-tournois-consentement`,
  `fix/classement-tournois-consentement`.

## Phase 0 (validée par David le 2026-12-28)

- Élève sans consentement parental valide : il voit le tournoi ; « Consentement parental requis pour
  voir le classement » remplace le classement ; la base ne rend aucun autre participant.
- Autres élèves : prénom seul (« Marie », plus « Marie D. »).
- Prof : prénom et nom, inchangé.
