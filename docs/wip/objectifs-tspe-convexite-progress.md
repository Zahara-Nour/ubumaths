---
title: Objectifs du chapitre « Convexité » (Tle spé)
date: 2026-12-28
status: étape 2, les deux paquets de chaque objectif, groupe par groupe
---

# Objectifs du chapitre « Décrire la courbure d'une courbe : la convexité » (Tle spé)

## Reprendre ici

- **État** : liste de 23 objectifs validée par David le 2026-12-28. Étape 2 : paquets des deux premiers groupes validés le
  même jour (22 modèles à créer) ; « Étudier la convexité par le calcul » en cours d'inventaire.
- **En attente de David** : rien tant que les paquets de ce groupe ne lui sont pas proposés.
- **Prochaine action** : proposer les paquets de « Étudier la convexité par le calcul » (objectifs 11 à 14).
- **Pièges** : le logarithme, sinus et cosinus arrivent plus tard dans l'année ; beaucoup de modèles servent aussi à la
  Terminale complémentaire, ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-convexite`, branche `feat/objectifs-tspe-convexite`.

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `05e90f1f-0310-4b18-b275-d3c76b8078ed`, en brouillon, aucune
  classe liée, 21 séries, 25 points du programme (22 attendus, 3 approfondissements). `303246f0`, de même titre, est
  celui de la Terminale complémentaire (lot `tcomp-convexite`).
- `74d73d4e` (fonction auxiliaire) : sa v1 demande ln a, alors que le logarithme vient deux chapitres plus loin.
  À régler à l'étape 2.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Composer et dériver**

1. Calculer l'expression d'une fonction composée
2. Écrire une fonction comme la composée de deux fonctions
3. Dériver une fonction composée : puissance, exponentielle ou racine carrée
4. Dériver un produit ou un quotient qui contient une fonction composée
5. Choisir la formule adaptée pour dériver une fonction
6. Trouver l'équation d'une tangente à la courbe d'une fonction composée

**Étudier une fonction**

7. Étudier le signe de la dérivée d'une fonction composée
8. Dresser le tableau de variations d'une fonction composée
9. Dresser le tableau de variations complet d'une fonction composée, limites comprises
10. Trouver le signe d'une dérivée à l'aide d'une fonction auxiliaire

**Étudier la convexité par le calcul**

11. Calculer une dérivée seconde
12. Trouver où une fonction est convexe ou concave à partir des variations de f′ ou du signe de f″
13. Étudier la convexité d'une fonction à partir de son expression
14. Trouver les points d'inflexion d'une courbe par le calcul

**Lire la convexité sur un graphique**

15. Lire sur la courbe de f où f est convexe ou concave, et ses points d'inflexion
16. Lire sur la courbe de f′ où f est convexe ou concave, et ses points d'inflexion
17. Lire sur la courbe de f″ où f est convexe ou concave, et ses points d'inflexion
18. Lire sur la courbe de f le signe de f′(a) et celui de f″(a)
19. Reconnaître l'allure d'une courbe à partir du tableau de f, de f′ ou de f″

**Inégalités et problèmes**

20. Dire où une courbe est au-dessus ou en dessous d'une tangente ou d'une sécante
21. Établir une inégalité à l'aide d'une tangente
22. Établir une inégalité à l'aide d'une sécante
23. Interpréter la convexité ou un point d'inflexion dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-) |
| --------- | -------------- |
| 1, 2      | 407            |
| 3 à 6     | 408, 413, 414  |
| 7, 8, 10  | 416            |
| 9         | 415, 416       |
| 11        | 409            |
| 12, 13    | 585, 586, 420  |
| 14        | 412, 420       |
| 15, 18    | 419, 587       |
| 16        | 588, 589       |
| 17        | 590, 591       |
| 19        | 418            |
| 20        | 410, 411       |
| 21, 22    | 417            |
| 23        | 420            |

- Attendu sans objectif : 421 (démonstration « si f″ est positive, la courbe est au-dessus de ses tangentes »). La série
  « Démonstrations » reste.
- 418 dit « esquisser l'allure » : l'objectif 19 dit « reconnaître », ce que la réponse peut montrer.
- Approfondissements, donc jamais objectifs : 422 (courbe de Lorenz), 423 (dérivée n-ième), 424 (inégalité
  arithmético-géométrique). La série « Pour aller plus loin » reste.
- Composées avec ln, sin ou cos : laissées aux chapitres « logarithme » et « trigonométrie ».

## Étape 2 : les deux paquets

(vN = variation N.) Un objectif prend un modèle **entier**, jamais une partie de ses variations : un modèle dont une
variation contient ln, sin ou cos ne peut donc servir ici. Écartés pour cela : `bc1807a1` (v3), `50feeefd` (v2, v3, v8,
v9), `f52b93c4` (v3, v4), `9eec2c3e` (v4).

**Composer et dériver : validé par David le 2026-12-28**, reprise des modèles d'un autre niveau comprise. 13 modèles à créer.

1. Calculer l'expression d'une fonction composée
   - M'entraîner, à créer : calculer (v∘u)(k) ou (u∘v)(k) (tiré de v1, v2 de `bc1807a1`) ; et le modèle neuf de « Me tester ».
   - Me tester, à créer : donner (v∘u)(x) **et** (u∘v)(x), avec une fonction affine et un carré, un cube ou une exponentielle.
2. Écrire une fonction comme la composée de deux fonctions
   - M'entraîner : `958cc990` (trois questions fixes).
   - Me tester, à créer : même question, nombres variables, quatre couples u et v proposés dont un seul convient.
3. Dériver une fonction composée
   - M'entraîner : `8b599a53`, `48a87e2f`, `fda3dc0b`.
   - Me tester, à créer : puissance (tiré de v2, v5 de `f52b93c4`) ; exponentielle (tiré de v1, v6 de `50feeefd`) ; racine
     carrée (tiré de v1, v6 de `f52b93c4`).
4. Dériver un produit ou un quotient qui contient une fonction composée
   - M'entraîner : `2f0add65`.
   - Me tester, à créer : produit avec une exponentielle ; produit avec une puissance ; quotient.
5. Choisir la formule adaptée pour dériver
   - M'entraîner : `e2d6f4c3`, `1da5e8f9`.
   - Me tester, **4 à créer**, mêmes quatre choix partout, plusieurs formes d'expression chacun : somme, produit, quotient,
     composée.
6. Tangente à la courbe d'une fonction composée
   - M'entraîner et me tester : `da157de6` tel quel (puissance, exponentielle, racine carrée), sans indice pour « Me tester ».

Niveaux : `48a87e2f`, `fda3dc0b` et `1da5e8f9` n'ont que le niveau Tle complémentaires (`48a87e2f` est déjà dans deux séries
du chapitre) ; `2f0add65` n'a que la 1re spé (déjà dans une « Préparation » de Tle spé). `8b599a53` sert aussi à des séries de
Tle complémentaires. Tous repris tels quels.

**Étudier une fonction : validé par David le 2026-12-28**, reprise des modèles d'un autre niveau comprise. 9 modèles à créer, 22 en tout. `74d73d4e` écarté : sa v1 demande ln a.

7. Signe de la dérivée d'une fonction composée
   - M'entraîner : `04493ccf`, `9a04eb9f`.
   - Me tester, à créer, f donnée, tableau de signes de f′(x) à compléter : le signe ne dépend que de u′(x) (exponentielle,
     racine carrée) ; il dépend aussi de u(x) (puissance paire d'une fonction qui s'annule).
8. Tableau de variations d'une fonction composée
   - M'entraîner : `1a82084b`, `f61ddbbb`.
   - Me tester : `1a82084b` tel quel, sans indice ; à créer : produit (ax + b)e^(kx).
9. Tableau complet, limites comprises
   - M'entraîner : `ba9f0b21`.
   - Me tester, à créer : exponentielle d'un trinôme ; produit avec e^(−kx), dont une limite par croissances comparées ;
     fonction monotone de limites finies, comme a / (1 + b e^(−x)).
10. Signe d'une dérivée à l'aide d'une fonction auxiliaire
    - M'entraîner, à créer : étudier g pas à pas, puis en déduire le signe de f′ ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer, tableau de variations de g donné : g garde le même signe ; g s'annule une fois, en un nombre donné
      (le théorème des valeurs intermédiaires vient au chapitre suivant).

Niveaux : `ba9f0b21` n'a que le niveau Tle complémentaires ; `9a04eb9f` et `f61ddbbb` n'ont que la 1re spé. Repris tels quels.
