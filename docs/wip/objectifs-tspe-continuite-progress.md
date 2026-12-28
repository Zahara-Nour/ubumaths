---
title: Objectifs de « Parcourir sans rupture » (Tle spé)
date: 2026-12-28
status: étape 2, paquets groupe par groupe
---

# Objectifs du chapitre « Parcourir sans rupture : la continuité » (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-28._

- **État** : relevé en prod fait, liste de 18 objectifs validée par David le 2026-12-28.
- **Prochaine action** : proposer les paquets, groupe par groupe (étape 2).
- **En attente de David** : la validation des paquets du groupe « Reconnaître une fonction continue ».
- **Pièges** : le logarithme vient au chapitre suivant (`3603141b` v3 et `2491dd75` v4 s'en servent) ; la dérivée d'une
  composée vient au chapitre « convexité » ; plusieurs modèles servent aussi en Tle complémentaires.
- **Worktree / branche** : `../ubumaths-wt-objectifs-tspe-continuite`, `feat/objectifs-tspe-continuite`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `361aad6a-afa7-4ac7-bfa1-23daad057502`, publié, aucune classe
  liée, 13 séries, 14 points du programme (8 attendus, 6 approfondissements).
- Le BO précise : « La justification de la continuité ou de la dérivabilité d'une fonction sur un intervalle n'est pas un
  objectif du programme. »

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Reconnaître une fonction continue**

1. Repérer sur une courbe les nombres où une fonction n'est pas continue
2. Dire si une fonction définie par morceaux est continue en un nombre
3. Trouver la valeur d'un paramètre pour qu'une fonction soit continue
4. Repérer sur une courbe les nombres où une fonction est continue mais pas dérivable

**Compter les solutions d'une équation f(x) = k**

5. Dire si une équation a forcément une solution dans un intervalle
6. Trouver le nombre de solutions d'une équation dans un tableau de variations
7. Trouver le nombre de solutions d'une équation en étudiant une fonction
8. Trouver pour quelles valeurs de k l'équation f(x) = k a un nombre donné de solutions
9. Remettre dans l'ordre la démonstration qu'une équation a une unique solution

**Encadrer une solution et s'en servir**

10. Encadrer la solution d'une équation à l'aide d'un tableau de valeurs
11. Trouver l'arrondi de la solution d'une équation
12. Trouver le signe d'une fonction à partir de la solution de f(x) = 0
13. Trouver à quel moment une grandeur atteint un seuil dans une situation concrète

**Étudier une suite uₙ₊₁ = f(uₙ)**

14. Trouver la limite de f(uₙ) quand je connais celle de uₙ
15. Conjecturer sur un graphique le comportement d'une suite uₙ₊₁ = f(uₙ)
16. Trouver un intervalle qui contient tous les termes d'une suite uₙ₊₁ = f(uₙ)
17. Trouver la limite d'une suite convergente uₙ₊₁ = f(uₙ)
18. Mener l'étude complète d'une suite uₙ₊₁ = f(uₙ)

### Points du programme

| Objectifs      | Points (TSPE-) |
| -------------- | -------------- |
| 1, 2, 3        | 425            |
| 4              | 426            |
| 5              | 428            |
| 6, 7, 8, 9     | 429, 430       |
| 10, 11, 12, 13 | 431            |
| 14             | 427            |
| 15 à 18        | 432            |

Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 433 (dichotomie), 434 (Newton), 592
(sécante), 435 (démonstration du théorème), 436 (f(x + y) = f(x) + f(y)), 437 (prolongement par continuité).

Voisins, sans doublon : dans « suites », l'objectif 5 fait compléter l'hérédité d'un encadrement ; ici, 16 fait trouver
l'intervalle à partir des variations de f.

## Étape 2 : les deux paquets

(vN = variation N)

**Reconnaître une fonction continue : proposé le 2026-12-28, à valider.** 10 modèles à créer. `10393ff9` sert aussi en Tle
complémentaires : repris tel quel. `147970b5` n'a que le niveau 1re spé.

1. Repérer où une fonction n'est pas continue
   - M'entraîner : `10393ff9`, `382698b8`, et les deux modèles neufs.
   - Me tester, à créer : un saut et un point anguleux sur la même courbe ; un point isolé, les deux côtés se rejoignent
     mais f(a) est ailleurs.
2. Fonction définie par morceaux
   - M'entraîner : `3aa3d33d`, `5923b589`, et un modèle neuf guidé (les deux limites, f(a), la conclusion ; tiré de v1 de
     `a94acfec`).
   - Me tester, à créer, mêmes trois choix (continue ; pas continue, limites différentes ; pas continue, limites égales mais
     différentes de f(a)) : deux expressions ; f(a) donnée à part.
3. Paramètre
   - M'entraîner : `6e884659`, `c14ffe55`, `a94acfec` (v1 sans paramètre).
   - Me tester, à créer : constante à ajouter (tiré de v2 de `a94acfec`) ; coefficient devant x (tiré de v1, v2 de
     `c14ffe55`) ; avec une exponentielle (tiré de v3 des deux).
4. Continue mais pas dérivable
   - M'entraîner : `382698b8`, `147970b5`, et les deux modèles neufs.
   - Me tester, à créer : un saut, un point anguleux et une tangente horizontale sur la même courbe ; une tangente
     verticale.
