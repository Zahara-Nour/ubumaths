---
title: Lot d'écarts admin-mot-de-passe
date: 2026-12-20
status: en cours
---

# Lot `admin-mot-de-passe` (L212)

## Reprendre ici

- **État** : L212 vérifié (la route ne lit pas `profiles.status`) ; correctif en cours.
- **Prochaine action** : test rouge, garde de statut dans la route, revue `code-reviewer` + `security-auditor`, PR.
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
