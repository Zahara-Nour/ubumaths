---
title: Lot d'écarts correction-simple
date: 2026-12-19
status: phase 0, attend David
---

# Lot `correction-simple` (E113, L201, L202)

## Reprendre ici

- **État** : L201 et L202 corrigés et commités (`fbc811371b`, tests verts). E113 : rien codé.
- **Prochaine action** : réponse de David sur E113 (questions 1 bis et 2 ci-dessous), puis tests
  rouges, code, revue `code-reviewer` (opus), PR.
- **En attente de David** : 1 bis (où ranger la marque « commencée ») et 2 (« Tu n'as rien
  répondu. » sur une case hors du texte), reposée faute de recommandation explicite.
- **Pièges** : une opération posée incomplète rend la valeur `''` (`readOperationAnswer`),
  exactement comme une grille vide ; les chiffres tapés ne sont plus nulle part après Valider. La
  valeur d'une case est enregistrée et relue partout (juge, résultats du prof, évaluations).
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

## Réponses de David (2026-12-19)

- « je suis tes recos » : question 1 → (a) « Ta réponse : incomplète » ; question 3 → (a) la
  ligne à case et ses parents de liste. La question 2 n'avait pas de recommandation écrite :
  reposée.
- En codant (a) : la marque « commencée » doit vivre dans la valeur de la case, qui est
  enregistrée et relue partout (juge, statistiques, résultats du prof, évaluations, cartes). Plus
  gros qu'annoncé : question 1 bis posée.
