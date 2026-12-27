---
title: Classement des succès, fermé aux comptes connectés
date: 2026-12-27
status: en cours
---

# Classement des succès : fermé aux comptes connectés

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : migration `20261227102509` et test d'intégration écrits (rouge sans elle, vert avec).
- **Prochaine action** : revues faites (rien de bloquant) ; PR ouverte, merge sur CI verte, `db:migrate` depuis `main`, puis inscrire
  le code mort (route, service, composant) au registre.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente, lister avant.
- **Worktree / branche** : `../ubumaths-wt-classement-succes-ferme`, `fix/classement-succes-ferme`.

## Question d'accès (tranchée par David le 2026-12-27)

Plus aucun compte connecté n'appelle `get_achievement_leaderboard`. Aucune page ne la lit : personne
ne perd rien à l'écran. Rien n'est effacé.
