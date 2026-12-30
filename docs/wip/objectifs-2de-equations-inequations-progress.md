---
title: Objectifs de « Trouver toutes les solutions : équations et inéquations » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Trouver toutes les solutions : équations et inéquations » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : liste de 24 objectifs validée ; étape 2, paquets du groupe 1 (équations du premier degré) proposés.
- **Prochaine action** : les paquets du groupe 2 (produit nul et carrés), après la validation du groupe 1.
- **En attente de David** : la validation des paquets du groupe 1 (10 modèles à créer).
- **Pièges** : l'équation quotient (2-269) est au chapitre des tableaux de signes ; réciproque et contraposée (2-214, 2-411)
  sont à « multiples et diviseurs » ; la résolution graphique est à « notion de fonction ».
- **Worktree** : `../ubumaths-wt-objectifs-2de-equations-inequations`, branche `feat/objectifs-2de-equations-inequations`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre de 2de sur le sujet : `4b91988c-8224-46e6-9072-4cc6b6d30bb3`, en brouillon, aucune classe
  liée, 20 séries, aucun objectif, aucun document. Celui du même titre, `d5d46267`, est de 3e.
- 17 points du programme reliés, dont 1 approfondissement (2-286).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Équations du premier degré**

1. Dire si un nombre est solution d'une équation ou d'une inéquation
2. Résoudre une équation comme x + 7 = 3 ou −4x = 12
3. Résoudre une équation comme 5x − 2 = 3x + 8
4. Résoudre une équation avec des parenthèses ou des fractions
5. Trouver l'erreur dans la résolution d'une équation

**Produit nul et carrés**

6. Résoudre une équation produit nul comme (2x − 1)(x + 3) = 0
7. Résoudre une équation du type x² = a
8. Résoudre une équation comme 3x² − 12 = 0 ou (x − 1)² = 5
9. Résoudre une équation comme x² = 3x
10. Choisir la méthode pour résoudre une équation

**Implication et équivalence**

11. Écrire une propriété sous la forme « si …, alors … »
12. Dire si une implication est vraie
13. Dire si deux propositions sont équivalentes
14. Dire ce qu'on peut conclure d'une implication ou d'une équivalence

**Inégalités et inéquations**

15. Trouver le sens d'une inégalité après une multiplication par un nombre positif ou négatif
16. Encadrer une expression comme −2x + 3
17. Encadrer une somme ou une différence
18. Résoudre une inéquation comme x + 5 < 2 ou −3x ⩾ 6
19. Résoudre une inéquation comme 2x − 1 ⩽ 5x + 8
20. Résoudre une inéquation avec des parenthèses ou des fractions

**Problèmes**

21. Traduire un problème par une équation
22. Résoudre un problème avec une équation
23. Traduire un problème par une inéquation
24. Résoudre un problème avec une inéquation

### Couverture du programme

- 2-429, 2-430 : 2 ; 2-265, 2-279 : 3, 4 ; 2-267 : 6, 9 ; 2-281 : 7, 8.
- 2-213 : 11 ; 2-409 : 13 ; 2-410 : 12, 14.
- 2-424 : 15, 16 ; 2-263 : 17 ; 2-431, 2-432 : 18 ; 2-266, 2-280 : 19, 20 ; 2-278 : 23, 24.
- Sans objectif : 2-286 (approfondissement, la série « Pour aller plus loin » reste).
- Pas nommés par une capacité du programme : 1, 5, 10 ; 21 et 22 viennent de ses objectifs généraux (« résoudre des
  problèmes modélisés par des équations »).
- Équations sans solution ou vraies pour tout réel : un type de question du n° 3, pas un objectif.
- Position relative de deux droites (`2a98fb0b`) : entraînement du n° 19, pas un objectif.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets : « Me tester » cache le coup de pouce. Aucun modèle publié n'est découpé ni
modifié : tous servent aussi aux séries Bilan. (vN = variation N)

**Équations du premier degré : proposé le 2026-12-30, PAS encore validé.** 10 modèles à créer.

1. Dire si un nombre est solution
   - M'entraîner : `7560468d`, `fd20acd6` (3e), O1a, O1b.
   - Me tester, à créer, « coche les solutions » : O1a, une équation avec x², nombres négatifs compris ; O1b, une
     inéquation, large ou stricte, dont la borne est parmi les nombres proposés.
2. x + 7 = 3 ou −4x = 12
   - M'entraîner : `58984eff`, `4563f7c5`, O2a, O2b.
   - Me tester : `58984eff` (x + a = b) ; à créer : O2a, ax = b, a souvent négatif, −x = 5 compris, solution entière ou
     fractionnaire ; O2b, x/5 = 2 et (2/3)x = 4.
3. 5x − 2 = 3x + 8
   - M'entraîner : `e8ce1278`, O3a, O3b.
   - Me tester : `e8ce1278` (ax + b = 0) ; à créer, même énoncé : O3a, ax + b = cx + d, solution entière ou
     fractionnaire ; O3b, les x ou les nombres s'éliminent : aucune solution, tous les réels, ou 0.
4. Parenthèses ou fractions
   - M'entraîner : `834c734f`, O4a à O4d.
   - Me tester, à créer, même énoncé : O4a, 3(x − 2) = 5x + 1 ; O4b, un signe moins devant une parenthèse ; O4c, un seul
     quotient, (2x − 1)/3 = 5/4 ; O4d, deux dénominateurs, x/2 + 1 = x/3.
5. Trouver l'erreur
   - M'entraîner et me tester : `206a24c4`. Rien à créer.

- Pas pris : `911fab6d` (mêle une astuce de calcul et une inéquation) ; `70e48e00` reste dans la série « Méthodes » ; les
  équations de 4e (`c81c5852`, `779ee55a`, `dcf060e6`…), déjà dans « Préparation ».
- `834c734f` seulement pour s'entraîner : ses 7 variations mêlent les n° 3 et 4, et x² + a = (x + b)².
