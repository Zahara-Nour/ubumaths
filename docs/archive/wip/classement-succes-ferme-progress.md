---
title: Classement des succès, fermé aux comptes connectés
date: 2026-12-27
status: clos
---

# Classement des succès : fermé aux comptes connectés

## Reprendre ici

_Mis à jour le 2026-12-27, chantier clos (#4717)._

- **État** : clos. Migration `20261227102509` appliquée en prod, droits relus. Le code mort (route,
  service, composant) est au registre des écarts.
- **Prochaine action** : aucune.

## Question d'accès (tranchée par David le 2026-12-27)

Plus aucun compte connecté n'appelle `get_achievement_leaderboard`. Aucune page ne la lit : personne
ne perd rien à l'écran. Rien n'est effacé.
