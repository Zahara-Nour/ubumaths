---
title: Classements d'école, consentement vérifié en base
date: 2026-12-27
status: en cours
---

# Classements d'école : consentement vérifié en base

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : migration `20261227095315` et test d'intégration écrits (rouge sans la migration, vert
  avec). Suite du lot d'écarts `comptes-mere-ubu` (T63).
- **Prochaine action** : PR, merge sur CI verte, puis `db:migrate` depuis `main`, puis archiver.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente, lister avant.
- **Worktree / branche** : `../ubumaths-wt-classements-consentement`, `fix/classements-consentement`.

## Question d'accès (tranchée par David le 2026-12-27)

Un élève sans consentement parental valide ne lit plus les classements des Comptes, des Épures et
des Péages. Personne d'autre ne perd ni ne gagne rien.
