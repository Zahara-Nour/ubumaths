---
title: Lot d'écarts geometrie-2
date: 2026-12-18
status: phase 0 posée, en attente de David
---

# Lot d'écarts `geometrie-2`

## Reprendre ici

_Mis à jour le 2026-12-18, à l'ouverture._

- **État** : 9 écarts vérifiés dans le code, tous encore vrais (V259, V260, L164, L165, L184, L185, L186, M70, C49). Rien codé.
- **Prochaine action** : coder ce qui ne demande pas de décision (L164, L165, L185, M70, C49) ; puis V259, V260, L184, L186 selon les réponses de phase 0.
- **En attente de David** : phase 0 de V259, V260, L184, L186 (questions ci-dessous).
- **Pièges en cours** : MCP Supabase prod non connecté (jeton absent) : usages de `triangle_rectangle` en base non vérifiés.
- **Worktree / branche** : `../ubumaths-wt-ecarts-geometrie-2` · `fix/ecarts-geometrie-2`.

## Phase 0 (2026-12-18)

- **V259** : nom d'une courbe implicite posé au centre de la toile. Proposé : sur la courbe, au milieu du plus long morceau tracé (comme une courbe paramétrique, nommée au milieu de son intervalle).
- **V260** : `triangle_rectangle(A, B, angle=45)` pose C par une rotation de 45° de B autour de A, mais marque un angle droit en A. Proposé : angle droit en A pour de vrai ; `angle` devient l'angle en B (C sur la perpendiculaire à (AB) en A, AC = AB·tan(angle)). Défaut 45 : triangle rectangle isocèle.
- **L184** : `perpendiculaire(P, d) @euclide` avec P sur d trace une droite sans direction. Proposé : tracer la perpendiculaire en P (compas centré en P, deux points de d, puis médiatrice).
- **L186** : `@vitesse(5)` raccourcit à peine les arcs : planchers fixes (déplacement 600 ms, tracé 1 s, pause 0,5 à 4 s). Proposé : diviser aussi ces planchers par la vitesse.

## Journal

- 2026-12-18 : lot ouvert par `pnpm ecarts lancer`, écarts vérifiés.
