---
title: Lot d'écarts correction-simple
date: 2026-12-19
status: clos
---

# Lot `correction-simple` (E113, L201, L202)

## Reprendre ici

- **État** : lot clos. PR #4277 mergée le 2026-12-19 ; E113, L201, L202 barrés au registre.
- **Reste** : rien. Revue opus : findings 1 à 3 corrigés dans la PR ; 4 (verso revu plus tard :
  « Tu n'as rien répondu. » pour une grille commencée) = conséquence voulue du choix (ii) ; 5
  (L201 : ubumark rend ces lignes en un paragraphe) écrit dans `docs/systeme/questions.md`.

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
