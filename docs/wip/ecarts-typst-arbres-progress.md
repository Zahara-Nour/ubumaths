---
title: Lot d'écarts typst-arbres (V416)
date: 2026-12-26
status: phase 0 posée, réponse de David attendue
---

# Lot `typst-arbres` : l'arbre pondéré (V416)

## Reprendre ici

_Mis à jour le 2026-12-26, aucune PR._

- **État** : V416 reproduit au rendu (PDF et écran), rien de codé.
- **Prochaine action** : selon la réponse à la phase 0, tests rouges puis correction.
- **En attente de David** : la question de phase 0 ci-dessous (validation des comportements).
- **Pièges en cours** : `debord.py` ne voit pas ce défaut ; juger au rendu, polices du corrigé (`node scripts/fiches/compile-prod.mjs --polices-corrige`) et standard.
- **Worktree / branche** : `../ubumaths-wt-ecarts-typst-arbres`, `fix/ecarts-typst-arbres`.

## Constat (2026-12-26)

Arbres d'essai : « Gauche / Droite », « Malade / Non malade », probabilités 0.0001 à 0.999999.

- **PDF, deux polices** : les branches traversent « Gauche », « Droite », « Malade », « Non malade » ; les branches finales touchent aussi « Rouge », « Positif », « Négatif » (non dit au registre). Cause : `NODE_LABEL_WIDTH = 0.8` fixe (`probability-tree-typst.ts`).
- **PDF, probabilité longue** : le trait passe dans 0,0001 et 0,9999 (1re étape) et dans 0,000001 et 0,999999 ; ce dernier touche aussi « Non malade ». Branche de longueur fixe, décalage fixe.
- **Écran** : étiquettes correctes (`ProbabilityTree.svelte` calcule la largeur d'après le mot le plus long). Les probabilités longues mordent sur le trait, comme dans le PDF.
- Vu en passant, hors V416 : à l'écran, une issue longue (« P(M∩T)=0,00009999 ») est coupée à droite (`OUTCOMES_WIDTH` fixe).

## Phase 0 (posée à David le 2026-12-26)

1. Nominal : la place d'une étiquette suit le mot le plus long de l'arbre ; aucune branche ne le touche, au milieu comme au bout.
2. Probabilité longue : les branches s'allongent et le nombre s'écarte du trait, dans le PDF et à l'écran.
3. Limite : arbre à étiquettes et probabilités courtes inchangé ; arbre trop large pour la colonne réduit en entier (déjà le cas dans le PDF).
