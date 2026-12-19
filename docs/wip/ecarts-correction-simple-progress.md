---
title: Lot d'écarts correction-simple
date: 2026-12-19
status: revue en cours
---

# Lot `correction-simple` (E113, L201, L202)

## Reprendre ici

- **État** : L201, L202, E113 codés et commités ; tests verts (serveur, client relancés seuls,
  `check:incremental`, cliquet) ; `e2e/verifs/operations.spec.ts` #1748 vert sur ordi-chrome,
  capture vue (« Ta réponse : incomplète »). Revue `code-reviewer` (opus) lancée.
- **Prochaine action** : traiter la revue, push, PR, `pnpm pr:merger`, puis clore le lot (registre
  barré, « Pris par » = fait, journal archivé).
- **En attente de David** : rien.
- **Pièges** : la marque « incomplète » ne vit que dans `StudentAnswer.incomplete` (verso juste
  après Valider) ; division euclidienne et « placer » non branchés. Tests client : sous charge
  (load ~10), des délais dépassés ; relancer seuls.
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
- 2026-12-19, « je te suis » : 1 bis → (ii), la marque à côté de la valeur, verso juste après
  Valider seulement ; question 2 → oui, « Tu n'as rien répondu. » pour une case hors du texte
  laissée vide.
