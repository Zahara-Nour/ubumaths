---
title: Écarts, lot marketplace-code-mort
date: 2026-12-27
status: en cours
---

# Chantier `ecarts-marketplace-code-mort`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : M83 vérifié et corrigé sur la branche, PR à merger
- **Prochaine action** : merger la PR, puis clore le lot (registre, `ecarts-lots.md`, archivage)
- **En attente de David** : rien
- **Pièges** : aucun
- **Worktree / branche** : `../ubumaths-wt-ecarts-marketplace-code-mort` · `fix/ecarts-marketplace-code-mort`

## M83

- `checkCardsUnused` n'est appelée par aucune route (grep sur `src`, `tests`, `scripts`) : seuls un
  mock et un test « n'est pas appelée » de `listings.test.ts`, et deux commentaires de
  `proposals.test.ts`, la citaient.
- Retirés : la fonction, le mock, ce test (la création réussie d'une annonce reste couverte par
  « creates valid sell listing with cards »), son nom dans les commentaires.
- Rien ne change pour les élèves : la garde des cartes reste `validateCardOwnership`.
