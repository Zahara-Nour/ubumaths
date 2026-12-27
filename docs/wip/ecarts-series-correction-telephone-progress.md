---
title: Lot d'écarts series-correction-telephone (V431)
date: 2026-12-27
status: codé, revue puis PR
---

# Lot `series-correction-telephone`

## Reprendre ici

_Mis à jour le 2026-12-27, code et tests faits, avant la PR._

- **État** : disposition validée par David et codée dans `ChoiceList.svelte` ; doc à jour.
- **Prochaine action** : revue, PR, merge, puis clore le lot (V431 barré, `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : trois tests temporaires non suivis (`tmp-*-v431`, dans `src/lib/components/markdown/nodes/__tests__/`) à ne pas commiter.
- **Worktree / branche** : `../ubumaths-wt-ecarts-series-correction-telephone` · `fix/ecarts-series-correction-telephone`

## V431 : ce qui se passe

Carte de choix corrigée : lettre, case, contenu (`flex-1 min-w-0`), étiquette (`nowrap`). Une
formule ne se coupe pas : sa boîte rétrécit, la formule en déborde et passe sous l'étiquette.
Mesuré à 393 px, carte de 313 px : bord droit de `(x-5)(x+5)=x^2-25` à 278 px, étiquette « bonne
réponse oubliée » à partir de 205 px (73 px de recouvrement) ; « coché, juste » : 12 px. Les trois
étiquettes sont donc touchées, « bonne réponse oubliée » le plus. Un texte passe à la ligne, lui.

Les choix dessinés (`.choice-bloc`) ont déjà l'étiquette dessous.

## Décision (David, 2026-12-27)

Dispositions A (étiquette dessous si elle ne tient pas) et B (toujours dessous) refusées : confus.
À la place, façon TinyMath (`new-tinymath`, `correctionItem.ts`, `CorrectionLine.svelte`) :

- montrés : les bons choix et ceux cochés à tort, avec leur lettre ; pas les mauvais non cochés ;
- cadre vert = bonne réponse ; pastille ✓ / ✕ au coin = coché par l'élève ;
- plus de rond, de case ni d'étiquette ; le statut reste lu par les lecteurs d'écran ;
- vaut partout, listes de résultats comprises. Sur l'ancienne carte (`CorrectionCard`), l'énoncé
  n'a pas ses choix : les mauvais non cochés n'y sont plus visibles jusqu'à l'étape 3d de
  `corrections-modeles` (la `FlashCard` les montre au recto). Accepté.

## Vérifié

Test « téléphone (V431) » rouge sur l'ancien rendu, vert sur le nouveau ; `/dev/carte-question` en
format iPhone, `/dev/correction-simple` sous Chrome ; `test:verifs` #2626 (bilan du prof), ordinateur
et android.
