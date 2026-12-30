---
title: Objectifs de « Décrire la courbure d'une courbe : la convexité » (Tle complémentaires)
date: 2026-12-30
status: étape 2, paquets
---

# Objectifs du chapitre « Décrire la courbure d'une courbe : la convexité » (Tle complémentaires)

## Reprendre ici

- **État** : liste de 11 objectifs validée ; paquets du premier groupe proposés.
- **Prochaine action** : paquets du second groupe (lire les variations des modèles des objectifs 15 à 20 et 23 de Tle spé).
- **En attente de David** : validation 2, groupe « Étudier la convexité par le calcul ».
- **Pièges** : presque tous les modèles servent aussi à la Tle spé, dont le chapitre a une classe liée : ne pas les modifier
  sur place. Le logarithme est déjà vu (chapitre 4) : il est permis ici, contrairement à la Tle spé.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-convexite`, branche `feat/objectifs-tcomp-convexite`.

Démarche : skill `/objectifs-chapitre`. Chapitre voisin de Tle spé, à reprendre en grande partie :
[objectifs-tspe-convexite](../archive/wip/objectifs-tspe-convexite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre pour la Tle complémentaire : `303246f0-9959-499e-8d56-c49d3db6dab4`, en brouillon, aucune classe
  liée, aucun document, aucune fiche, aucun objectif, section « Les exercices » présente. (`05e90f1f`, même titre, est celui de
  la Tle spé.)
- 10 séries, dont une de Préparation. 9 points du programme, tous attendus, aucun approfondissement.
- BO : reconnaître sur un graphique une fonction convexe, concave, un point d'inflexion ; étudier la convexité d'une fonction
  deux fois dérivable. Pas d'inégalité de convexité, pas de démonstration.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Étudier la convexité par le calcul**

1. Calculer une dérivée seconde
2. Trouver où une fonction est convexe ou concave à partir des variations de f′ ou du signe de f″
3. Étudier la convexité d'une fonction à partir de son expression
4. Trouver les points d'inflexion d'une courbe par le calcul

**Lire et interpréter la convexité**

5. Lire sur la courbe de f où f est convexe ou concave, et ses points d'inflexion
6. Lire sur la courbe de f′ où f est convexe ou concave, et ses points d'inflexion
7. Lire sur la courbe de f″ où f est convexe ou concave, et ses points d'inflexion
8. Lire sur la courbe de f le signe de f′(a) et celui de f″(a)
9. Reconnaître l'allure d'une courbe à partir du tableau de f, de f′ ou de f″
10. Dire où une courbe est au-dessus ou en dessous d'une tangente ou d'une sécante
11. Interpréter la convexité ou un point d'inflexion dans une situation concrète

### Points du programme

| Objectifs | Points (TCOMP-) |
| --------- | --------------- |
| 1         | 259             |
| 2         | 262, 352        |
| 3         | 265             |
| 4         | 263, 265        |
| 5         | 264, 353        |
| 6, 7      | 262, 352, 263   |
| 8, 9      | 264, 352        |
| 10        | 260, 261        |
| 11        | 263, 265        |

- Les neuf points sont couverts.
- Pas pris de la Tle spé : établir une inégalité à l'aide d'une tangente ou d'une sécante (absent du BO de complémentaires) ;
  composer, dériver et étudier une fonction composée (déjà dans le chapitre « continuité et variations »).
- Courbe de Lorenz : seulement un exemple de problème dans le BO, aucun point. Pas d'objectif.

## Étape 2 : les deux paquets

**Étudier la convexité par le calcul : proposé le 2026-12-30, à valider.** Aucun modèle à créer. Les modèles « cas N » et ceux avec ln
viennent des objectifs de Tle spé (chapitres « convexité » et « logarithme »), niveau Tle spé seulement : repris tels quels.

1. Calculer une dérivée seconde
   - M'entraîner : `a3fa892a`, `9c1f9dfb`, et les quatre du test.
   - Me tester : `60a450e8` (polynôme), `c2660625` (produit avec une exponentielle), `9aed0954` (exponentielle d'une fonction),
     `79653773` (avec ln).
2. Convexité à partir des variations de f′ ou du signe de f″
   - M'entraîner : `cfd13223`, `bf866011`, `a80a780f`.
   - Me tester : `d523f6da` (tableau de variations de f′), `0ad69c95` (tableau de signes de f″).
3. Convexité à partir de l'expression
   - M'entraîner : `c4775a3a`, `11c4907f`.
   - Me tester : `d9f597dc` (degré 3), `cad038fd` (degré 4), `eb6084f6` (produit avec une exponentielle), `6598ba73` (avec ln).
4. Points d'inflexion par le calcul
   - M'entraîner : `08f9ad7b`, `ec3e3311`.
   - Me tester : `1eeac545` (degré 3), `411dfa4c` (f″ s'annule deux fois, un seul changement de signe), `78a5543a` (avec une
     exponentielle), `b1708009` (avec ln).
