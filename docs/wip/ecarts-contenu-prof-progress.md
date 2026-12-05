---
title: Lot d'écarts contenu-prof — journal
date: 2026-12-05
status: phase 0 envoyée à David, en attente
---

# Lot `contenu-prof` (D41, D43)

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture (aucune PR)._

- **État** : code lu, phases 0 de D41 et D43 envoyées à David ; rien de codé.
- **Prochaine action** : réponses de David → tests rouges (intégration : RLS) → code.
- **En attente de David** : phase 0 de D41 (rangement des exercices) et D43 (dictionnaire au prof),
  dont la question d'accès de chacune (migration).
- **Pièges en cours** : D43 contredit l'ADR 0022 (« l'admin le modifie ») → amender l'ADR dans la
  même PR. Le MCP Supabase de prod est refusé (jeton) : le compte de 100 exercices non rangés date
  du 2026-11-24.
- **Worktree / branche** : `../ubumaths-wt-ecarts-contenu-prof` · `fix/ecarts-contenu-prof`.

## Constats (2026-12-05)

### D41 — exercices non rangés

- `exercise_classifications` (plusieurs notions par exercice, une principale au plus) : seul un
  `GRANT SELECT` existe, **aucune policy d'écriture** ; aucun code n'y écrit hors migrations.
- Page d'édition d'un exercice (`teacher/contenu/exercices/[id]`) : non rangé → « n'est rangée dans
  aucune notion : aucun point du programme… » ; les points ne se taguent que sur ses notions.
- Modèle à suivre : les fiches (`WorksheetNotionsEditor`, `worksheet-classification.ts`, ADR 0041).
- Tags de points d'exercice : `is_teacher_or_admin()`.

### D43 — dictionnaire au prof

- Page `dashboard/admin/dictionnaire` + API `api/admin/dictionnaire` : `requireAdmin` ; policies
  `is_admin()` (insert, update, lecture des masqués, historique) ; ADR 0022.
- Précédent : `20261024120100_constructions_ecriture_prof_seul.sql` (`is_teacher()`, l'admin
  n'écrit plus).
- Cartes VIP : restent à l'admin (décision du 2026-11-24).
