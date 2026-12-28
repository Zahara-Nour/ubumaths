---
title: Objectifs de « Prouver pas à pas, prédire à l'infini » (Tle spé)
date: 2026-12-28
status: étape 1 validée ; étape 2, les paquets, en cours
---

# Objectifs du chapitre « Prouver pas à pas, prédire à l'infini : récurrence et limites de suites » (Tle spé)

## Reprendre ici

- **État** : étape 1 validée par David le 2026-12-28 (30 objectifs). Étape 2 en cours : paquets du 1er groupe proposés.
- **Prochaine action** : après la validation du 1er groupe, proposer « Calculer une limite », puis les trois autres.
- **En attente de David** : la validation des paquets « Raisonner par récurrence ».
- **Pièges** : plusieurs modèles servent aussi en Tle complémentaires (`T_COMP-suites`) : ne pas les découper sur place.
  `ℓ = f(ℓ)` appartient au chapitre « continuité », plus tard dans l'année.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-suites`, branche `feat/objectifs-tspe-suites`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `fa176f0d-28a1-41d5-afbb-7d201e75b371`, en brouillon, aucune classe
  liée, aucun document, 26 séries, aucun objectif, 23 points du programme.
- Point « attendu » absent des séries : la négation à deux quantificateurs hors limites (302) ; un modèle publié existe,
  `d3cf8005`.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Raisonner par récurrence**

1. Initialiser une récurrence au bon rang
2. Écrire la propriété à démontrer au rang k + 1
3. Compléter l'hérédité pour démontrer la formule d'une suite
4. Compléter l'hérédité pour démontrer la formule d'une somme
5. Compléter l'hérédité pour démontrer un encadrement ou un sens de variation
6. Compléter l'hérédité pour démontrer une divisibilité
7. Remettre dans l'ordre une démonstration par récurrence

**Calculer une limite**

8. Trouver la limite d'une suite par opérations
9. Reconnaître une forme indéterminée
10. Trouver la limite d'une suite dans le cas d'une forme indéterminée
11. Trouver la limite de qⁿ selon la valeur de q
12. Trouver la limite d'une suite dont la formule contient des puissances qⁿ
13. Trouver la limite d'une somme de termes d'une suite géométrique

**Définition, comparaison et encadrement**

14. Trouver un rang à partir duquel tous les termes d'une suite sont dans un intervalle donné
15. Écrire la négation d'une proposition avec « pour tout » et « il existe »
16. Trouver une limite infinie en comparant deux suites
17. Trouver la limite d'une suite encadrée par deux autres
18. Choisir la méthode adaptée pour étudier la limite d'une suite

**Suites monotones et bornées**

19. Dire si une suite est majorée, minorée ou bornée
20. Étudier le sens de variation d'une suite définie par récurrence
21. Dire si une suite converge à partir de ses variations et de ses bornes
22. Encadrer la limite d'une suite monotone
23. Remettre dans l'ordre la démonstration de la convergence d'une suite définie par récurrence
24. Trouver un contre-exemple à une affirmation fausse sur les suites

**Étudier une évolution**

25. Traduire une évolution par une relation de récurrence
26. Trouver la suite géométrique cachée dans une suite uₙ₊₁ = a uₙ + b
27. Exprimer uₙ en fonction de n quand uₙ₊₁ = a uₙ + b
28. Trouver la limite d'une suite uₙ₊₁ = a uₙ + b
29. Calculer la limite d'un total dans une situation concrète
30. Interpréter une limite dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-)                    |
| --------- | --------------------------------- |
| 1 à 7     | 304, 386                          |
| 8 à 13    | 382, 383, 385                     |
| 14 à 18   | 302, 378, 379, 380, 381, 385, 570 |
| 19 à 24   | 384, 385, 386, 569                |
| 25 à 30   | 387                               |

Attendus sans objectif : 388 à 390, les trois démonstrations du cours ; un résultat ne les montre pas, la série
« Démonstrations » reste.

Approfondissements, donc jamais objectifs : 392 à 396 et 571 (seuils par algorithme, valeurs approchées, suites
adjacentes, récurrence d'ordre 2, Newton, Héron). Les séries « Algorithmes » et « Pour aller plus loin » restent.

Laissés à un autre chapitre : `ℓ = f(ℓ)` et l'image d'une suite convergente (427, 432, « continuité ») ; croissances
comparées (576, « limites de fonctions »).

## Étape 2 : les deux paquets

(vN = variation N)

**Raisonner par récurrence : proposé le 2026-12-28, à valider.** 22 modèles à créer. Les modèles repris ne servent
qu'en Tle spé, dans ce chapitre.

1. Initialiser au bon rang
   - M'entraîner : `9f7a0091`.
   - Me tester, à créer : rang annoncé par l'énoncé (n ≥ 1, n ≥ 2…), avec le calcul à ce rang ; premier rang à trouver,
     pour une inégalité fausse aux premiers rangs ; hérédité vraie mais initialisation fausse, que conclure.
2. Écrire la propriété au rang k + 1
   - M'entraîner : `618d795c`, `c9a2bbec`, et le modèle neuf « formule ».
   - Me tester, à créer : formule de uₙ ; somme (dernier terme et résultat) ; inégalité.
3. Hérédité, formule d'une suite
   - M'entraîner : `535f9f8e`.
   - Me tester, à créer : uₙ₊₁ = a uₙ + b ; uₙ₊₁ = uₙ + une expression de n ; relation avec un quotient.
4. Hérédité, formule d'une somme
   - M'entraîner : `c9a2bbec`, et un modèle neuf guidé, du terme ajouté à la forme factorisée.
   - Me tester, à créer : somme d'entiers ou de carrés ; somme de puissances ; somme de fractions.
5. Hérédité, encadrement ou sens de variation
   - M'entraîner : `d1aee0b9`, `ff120ec5`.
   - Me tester, à créer : encadrement avec une fonction croissante ; uₙ₊₁ = a uₙ + b avec a > 0 ; avec a < 0 (l'ordre
     change) ; sens de variation (de uₖ ≤ uₖ₊₁ à uₖ₊₁ ≤ uₖ₊₂).
6. Hérédité, divisibilité
   - M'entraîner : `2e08ee45`.
   - Me tester, à créer : aⁿ − 1 ; différence de deux puissances ; expression du type n³ − n.
7. Démonstration à remettre dans l'ordre
   - M'entraîner : `15be2464`.
   - Me tester, à créer, hérédité découpée en plusieurs étapes : inégalité ; divisibilité.

`495d24d5` (récurrence ou calcul direct ?) et `11afe257` (vrai ou faux) ne sont dans aucun paquet : ils restent dans les
séries Méthodes et Cours.
