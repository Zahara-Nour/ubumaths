---
title: Objectifs de « Chercher une loi dans un nuage de points » (Tle complémentaire, ajustement)
date: 2026-12-30
status: en cours
---

# Chantier `objectifs-tcomp-ajustement`

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : relevé en prod fait, liste de 24 objectifs proposée (étape 1).
- **Prochaine action** : après la validation de la liste, les paquets « M'entraîner » et « Me tester », groupe par groupe.
- **En attente de David** : valider la liste des objectifs.
- **Pièges** : beaucoup de modèles servent aussi en `1_GEN`, `1_TECHNO` ou `T_TECHNO` : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-ajustement`, branche `feat/objectifs-tcomp-ajustement`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[ajustement affine, 1re générale](../archive/wip/objectifs-1gen-ajustement-progress.md).

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre du sujet en Tle complémentaire, d'après les titres :
  `032b7a56-c274-4140-8dec-555f481c11e1`, brouillon, 0 classe liée, 0 document, 0 fiche, 0 exercice, 0 objectif, 29 séries.
- 13 points reliés : 10 attendus (TCOMP-319 à 328), 3 approfondissements (202 déciles, 331 rapport interdécile,
  329 démonstration de la droite des moindres carrés).
- Séries : [`T_COMP-ajustement.json`](../../scripts/series/chapitres/T_COMP-ajustement.json).

## Étape 1 : la liste (proposée le 2026-12-30, PAS ENCORE VALIDÉE)

**A. Le nuage de points**

1. Représenter des données par un nuage de points
2. Lire une information sur un nuage de points
3. Décider si on peut ajuster un nuage par une droite
4. Calculer les coordonnées du point moyen d'un nuage

**B. La corrélation**

5. Déterminer un coefficient de corrélation à partir d'un tableau de données
6. Associer un nuage de points à son coefficient de corrélation
7. Interpréter un coefficient de corrélation
8. Distinguer une corrélation d'un lien de cause à effet

**C. La droite des moindres carrés**

9. Calculer la somme des carrés des écarts entre un nuage et une droite
10. Choisir, parmi plusieurs droites, la meilleure au sens des moindres carrés
11. Déterminer l'équation de la droite des moindres carrés
12. Déterminer l'équation d'une droite d'ajustement qui passe par le point moyen
13. Interpréter les coefficients d'une droite d'ajustement

**D. Prévoir avec une droite**

14. Estimer une valeur à l'aide d'une droite d'ajustement
15. Déterminer quand une valeur sera atteinte ou dépassée
16. Reconnaître une interpolation ou une extrapolation
17. Dire si une estimation est fiable
18. Déterminer un ajustement affine, puis l'utiliser pour prévoir

**E. Le changement de variable**

19. Choisir le changement de variable qui permet un ajustement par une droite
20. Calculer les valeurs de la nouvelle variable, comme z = ln(y)
21. Exprimer y en fonction de x à partir d'un ajustement de ln(y)
22. Estimer une valeur à l'aide d'un ajustement obtenu par changement de variable
23. Déterminer quand une valeur sera atteinte ou dépassée avec un ajustement exponentiel
24. Déterminer un ajustement exponentiel à partir de données, puis l'utiliser pour prévoir

### Points du programme et objectifs

| Point                                 | Objectifs        |
| ------------------------------------- | ---------------- |
| TCOMP-319, 325 nuage de points        | 1, 2, 3          |
| TCOMP-320, 326 point moyen            | 4, 12            |
| TCOMP-321 ajustement affine           | 3, 9 à 13        |
| TCOMP-322 coefficient de corrélation  | 5 à 8            |
| TCOMP-323 changement de variable      | 19 à 24          |
| TCOMP-324, 328 interpoler, extrapoler | 14 à 18, 22 à 24 |
| TCOMP-327 droite de régression        | 11, 18, 24       |

Les 10 points attendus ont chacun au moins un objectif. Sans objectif, car ce sont des approfondissements : déciles (202),
rapport interdécile (331), démonstration des moindres carrés (329). Leurs séries restent.
