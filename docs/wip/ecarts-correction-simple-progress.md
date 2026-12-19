---
title: Lot d'écarts correction-simple
date: 2026-12-19
status: phase 0, attend David
---

# Lot `correction-simple` (E113, L201, L202)

## Reprendre ici

- **État** : phase 0 posée à David le 2026-12-19 (trois questions, ci-dessous). Rien codé.
- **Prochaine action** : sa réponse reçue → tests rouges dans
  `src/lib/questions/__tests__/simple-correction-lignes.test.ts` (L201, L202) et
  `simple-correction.test.ts` (E113), puis correction, revue `code-reviewer` (opus : correction
  des réponses), PR.
- **En attente de David** : les questions 1 à 3 de la phase 0.
- **Pièges** : une opération posée incomplète rend la valeur `''` (`readOperationAnswer`),
  exactement comme une grille vide ; les chiffres tapés ne sont plus nulle part après Valider.
- **Worktree** : `../ubumaths-wt-ecarts-correction-simple`, branche `fix/ecarts-correction-simple`.

## Constats (2026-12-19)

- **E113** : la case d'une opération posée n'est pas dans le texte de l'énoncé (elle est dans le
  bloc ```operation), donc la correction simple la montre en ligne `expected-only`
  (« Réponse attendue : … / Ta réponse : … »). Cette ligne rend `……` pour toute réponse vide :
  jamais « Tu n'as rien répondu. ». Et une grille commencée mais incomplète
  (`_ _ , _ 1 5`) donne la même valeur `''` qu'une grille vide : le verso ne peut pas les
  distinguer aujourd'hui.
- **L201** : `markdownUnits` ne groupe en tableau que les lignes qui commencent par `|`.
- **L202** : `markdownUnits` ne groupe jamais une liste : chaque ligne est un morceau à part.

## Phase 0 (posée le 2026-12-19)

1. E113 : que montrer pour une grille commencée mais incomplète ?
2. E113 : et pour une grille laissée vide (ligne « Ta réponse : …… » aujourd'hui) ?
3. L202 : sous-élément à case d'une liste, que garder de son parent ?
