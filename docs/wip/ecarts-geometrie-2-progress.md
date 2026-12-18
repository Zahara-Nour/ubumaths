---
title: Lot d'écarts geometrie-2
date: 2026-12-18
status: corrigé, revue à faire
---

# Lot d'écarts `geometrie-2`

## Reprendre ici

_Mis à jour le 2026-12-18, après la revue._

- **État** : les 9 écarts sont corrigés sur la branche, avec leurs tests (verts). `check:incremental` = 0 erreur, cliquet tenu. Rendu de V259 vu à l'écran (test client `GeometryCanvas.implicit-label`).
- **Prochaine action** : PR, CI, merge, puis clôture du lot (registre, `ecarts-lots.md`, archivage). Revue faite : audit de sécurité sans finding ; points de la revue de code corrigés (planchers de `@vitesse` < 1, `pointillés`, conseil en radians, `angle=90` gardé compatible).
- **En attente de David** : L186, la pause de lecture doit-elle aussi raccourcir avec `@vitesse` ? Pour l'instant, défaut de Claude, non tranché : elle reste telle quelle.
- **Pièges en cours** : prod non lue (MCP Supabase refusé) : usages de `triangle_rectangle` inconnus, d'où `angle=90` gardé compatible. `parallele(P, d)` a sans doute le même défaut que L185 quand P porte d. Cas voisin non relevé chez un élève : ni corrigé, ni inscrit au registre.
- **Worktree / branche** : `../ubumaths-wt-ecarts-geometrie-2` · `fix/ecarts-geometrie-2`.

## Phase 0 (2026-12-18)

- **V259** : nom d'une courbe implicite posé au centre de la toile. Proposé : sur la courbe, au milieu du plus long morceau tracé (comme une courbe paramétrique, nommée au milieu de son intervalle).
- **V260** : `triangle_rectangle(A, B, angle=45)` pose C par une rotation de 45° de B autour de A, mais marque un angle droit en A. Proposé : angle droit en A pour de vrai ; `angle` devient l'angle en B (C sur la perpendiculaire à (AB) en A, AC = AB·tan(angle)). Défaut 45 : triangle rectangle isocèle.
- **L184** : `perpendiculaire(P, d) @euclide` avec P sur d trace une droite sans direction. Proposé : tracer la perpendiculaire en P (compas centré en P, deux points de d, puis médiatrice).
- **L186** : `@vitesse(5)` raccourcit à peine les arcs : planchers fixes (déplacement 600 ms, tracé 1 s, pause 0,5 à 4 s). Proposé : diviser aussi ces planchers par la vitesse.

## Journal

- 2026-12-18 : revue faite. Corrigé : planchers de durée qui ne s'allongent plus quand `@vitesse` < 1 ; `trait="pointillés"` accepté ; conseil de `triangle_rectangle` adapté aux radians ; `angle=90` (seul vrai triangle rectangle d'avant) donne le même triangle qu'avant.
- 2026-12-18 : David suit les recommandations de la phase 0 (« je suis tes recos »). La pause de lecture de L186 reste ouverte. L184 a été fait par `geometry-expert` (voie « P sur la droite », 8 sous-étapes), L185 dans `builtins.ts` (`createHiddenPerpendicularPoint`).

- 2026-12-18 : lot ouvert par `pnpm ecarts lancer`, écarts vérifiés.
