---
title: Objectifs de « Évoluer en continu au même taux : les fonctions exponentielles » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Évoluer en continu au même taux : les fonctions exponentielles » (1re générale)

## Reprendre ici

- **État** : étape 1 ; liste de 19 objectifs proposée, **pas encore validée**. Rien d'écrit en prod.
- **Prochaine action** : après validation de la liste, proposer les paquets du premier groupe.
- **En attente de David** : valider la liste ci-dessous.
- **Pièges** : x ⩾ 0 seulement (BO) : ni exposant négatif, ni logarithme (les modèles `T_TECHNO` seuls sont sur ℝ ou avec
  log). Suites géométriques, seuil par le calcul : lot voisin `1gen-geometriques`. Notation u(n) avant u_n.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-exponentielles`, branche `feat/objectifs-1gen-exponentielles`.

Démarche : skill `/objectifs-chapitre`. Gabarits les plus proches : les lots `1gen-geometriques` et `1gen-variation-lineaire`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `3962d3c0-575d-4db0-af9f-369f490f87f5`, en brouillon, aucune classe liée, aucun objectif,
  ni document, ni exercice, ni fiche. Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 11 points du programme, tous attendus, aucun approfondissement, aucun partagé avec un autre chapitre.
- Séries : 21 dans [`1_GEN-exponentielles.json`](../../scripts/series/chapitres/1_GEN-exponentielles.json).
- Modèles des séries Applications et Problèmes, tous publiés avec `1_GEN` : `e4e65a69`, `60971c9a`, `2a9c316a`,
  `065eea60`, `9ead685c`, `fc27769e`, `3a8ef5f7`, `f84e23a3`, `a439df84`, `6c83bcee`, `4de7638a`, `33098914`, `1a82af47`.

## Étape 1 : la liste (proposée le 2026-12-29, à valider)

**Calculer avec des exposants non entiers**

1. Calculer une puissance dont l'exposant n'est pas entier
2. Écrire une expression sous la forme d'une seule puissance
3. Calculer une puissance d'exposant 1/n
4. Retrouver un nombre positif quand on connaît une de ses puissances

**Sens de variation et courbe**

5. Donner le sens de variation d'une fonction x ↦ aˣ
6. Comparer deux puissances d'un même nombre
7. Placer des points de la courbe d'une fonction exponentielle
8. Lire une image ou un antécédent sur la courbe d'une fonction exponentielle
9. Reconnaître la courbe d'une fonction x ↦ aˣ
10. Trouver l'expression d'une fonction exponentielle à partir de sa courbe

**Taux d'évolution**

11. Trouver de quel pourcentage évolue une grandeur modélisée par une fonction exponentielle
12. Calculer le taux d'évolution moyen entre une valeur de départ et une valeur d'arrivée
13. Calculer le taux d'évolution moyen de plusieurs évolutions successives
14. Passer d'un taux annuel au taux mensuel équivalent, et inversement

**Modéliser une évolution continue**

15. Choisir entre une suite géométrique et une fonction exponentielle pour modéliser une situation
16. Écrire la fonction exponentielle qui modélise une situation
17. Calculer une valeur à n'importe quel instant d'une évolution exponentielle
18. Estimer l'ordre de grandeur d'une quantité qui double, ou diminue de moitié, un grand nombre de fois
19. Lire sur un graphique à partir de quand une évolution exponentielle franchit un seuil

### Points du programme

| Objectifs | Points (1GEN-) |
| --------- | -------------- |
| 1, 17     | 032            |
| 2         | 033            |
| 3, 4      | 036            |
| 5, 6      | 034            |
| 7         | 042            |
| 8 à 10    | 035, 059       |
| 12 à 14   | 037, 040       |
| 18        | 043            |
| 19        | 060            |

Les 11 points sont couverts. Les objectifs 11, 15 et 16 viennent de la capacité « reconnaître un phénomène discret ou
continu et savoir le modéliser » du BO : ses points sont rattachés au chapitre des suites géométriques, dont le journal
laisse ici la partie « continu ». « Linéaire ou exponentielle » reste là-bas (son objectif 8).
