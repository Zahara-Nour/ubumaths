---
title: Lot d'écarts series-correction-telephone (V431)
date: 2026-12-27
status: phase 0, disposition à choisir par David
---

# Lot `series-correction-telephone`

## Reprendre ici

_Mis à jour le 2026-12-27, avant toute PR._

- **État** : V431 reproduit à 393 px ; aucun code du site modifié.
- **Prochaine action** : coder la disposition choisie dans `ChoiceList.svelte`, test d'abord (étiquette et formule ne se croisent pas à 393 px).
- **En attente de David** : disposition A (étiquette dessous seulement si elle ne tient pas) ou B (toujours dessous).
- **Pièges en cours** : deux tests temporaires non suivis (`tmp-repro-v431`, `tmp-dispositions-v431`, dans `src/lib/components/markdown/nodes/__tests__/`) à ne pas commiter ; l'image comparée est dans `__screenshots__/` (ignoré par git).
- **Worktree / branche** : `../ubumaths-wt-ecarts-series-correction-telephone` · `fix/ecarts-series-correction-telephone`

## V431 : ce qui se passe

Carte de choix corrigée : lettre, case, contenu (`flex-1 min-w-0`), étiquette (`nowrap`). Une
formule ne se coupe pas : sa boîte rétrécit, la formule en déborde et passe sous l'étiquette.
Mesuré à 393 px, carte de 313 px : bord droit de `(x-5)(x+5)=x^2-25` à 278 px, étiquette « bonne
réponse oubliée » à partir de 205 px (73 px de recouvrement) ; « coché, juste » : 12 px. Les trois
étiquettes sont donc touchées, « bonne réponse oubliée » le plus. Un texte passe à la ligne, lui.

Les choix dessinés (`.choice-bloc`) ont déjà l'étiquette dessous.
