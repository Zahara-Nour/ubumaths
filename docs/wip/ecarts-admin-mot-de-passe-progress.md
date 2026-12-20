---
title: Lot d'écarts admin-mot-de-passe
date: 2026-12-20
status: en cours
---

# Lot `admin-mot-de-passe` (L212)

## Reprendre ici

- **État** : L212 corrigé (garde de statut + 3 tests), revues `code-reviewer` + `security-auditor` sans finding bloquant ; PR ouverte.
- **Prochaine action** : CI verte → merge, puis barrer L212 et clore le lot.
- **En attente de David** : rien.
- **Pièges** : ne pas mettre la garde dans `verifyTeacherStudent` (partagée, les élèves en attente doivent rester lisibles ailleurs).
- **Worktree** : `../ubumaths-wt-ecarts-admin-mot-de-passe`, branche `fix/ecarts-admin-mot-de-passe`.

## L212

`POST /api/admin/users/[id]/password` vérifie le rôle (élève) mais pas le statut : par appel direct,
un mot de passe provisoire peut être posé sur un compte `pending` ou `rejected`. Le bouton de la page
n'apparaît que pour un élève approuvé.

Comportement retenu : statut lu avec le client de l'appelant ; `approved` seulement, sinon
**409** « Ce compte n'est pas validé : le mot de passe ne peut pas être réinitialisé » ; ligne
introuvable (RLS ou erreur) → refus, rien ne change.

## Revues (2026-12-20)

- `security-auditor` : aucun finding bloquant ; seul appelant de `setProvisionalPassword` = cette route ; liste blanche `approved`.
- `code-reviewer` : rien de bloquant ; remarque appliquée (le test vérifie table, colonne et identifiant lus).
- Non retenu : fusionner les deux lectures de `profiles` (rôle, statut) — optimisation, `verifyTeacherStudent` est partagée.
