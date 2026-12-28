---
title: Objectifs du chapitre « Logarithme » (Tle spé)
date: 2026-12-28
status: en cours, étape 1 (liste à valider)
---

# Objectifs du chapitre « Ramener l'immense à l'échelle humaine : la fonction logarithme » (Tle spé)

## Reprendre ici

- **État** : relevé en prod fait, liste de 27 objectifs proposée.
- **Prochaine action** : après la validation de la liste, étape 2, les paquets du groupe « Calculer avec ln ».
- **En attente de David** : la validation de la liste (étape 1).
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-logarithme`), ne pas les modifier
  sur place ; `ln` est le seul logarithme du programme de Tle spé (le logarithme décimal est en Tle technologique).
- **Worktree** : `../ubumaths-wt-objectifs-tspe-logarithme`, branche `feat/objectifs-tspe-logarithme`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `2012a7dd-eb5e-4dde-a42c-d2b23acc8e59`, en brouillon, aucune classe
  liée, 33 séries, aucun objectif, aucun document, 21 points du programme (18 attendus, 3 approfondissements).
  `4d366932` est celui de la Terminale complémentaire (lot `tcomp-logarithme`).
- Six sections, dont « Les exercices » (`fd874b98`). Seule la série de préparation est rangée dans une section.

## Étape 1 : la liste (PROPOSÉE le 2026-12-28, pas encore validée)

**Calculer avec ln**

1. Calculer la valeur exacte d'une expression qui mélange ln et exponentielle
2. Exprimer un logarithme en fonction de logarithmes donnés
3. Écrire une expression sous la forme d'un seul logarithme
4. Transformer une expression qui contient des exponentielles
5. Comparer deux logarithmes et trouver le signe d'un logarithme

**Résoudre une équation ou une inéquation**

6. Résoudre une équation qui contient une exponentielle
7. Résoudre une équation qui contient des logarithmes
8. Résoudre une équation du second degré en eˣ ou en ln x
9. Résoudre une inéquation qui contient une exponentielle
10. Résoudre une inéquation qui contient des logarithmes
11. Trouver le plus petit entier n à partir duquel qⁿ dépasse un seuil ou passe en dessous

**Courbe et limites**

12. Trouver l'ensemble de définition d'une fonction qui contient ln
13. Reconnaître la courbe d'une fonction qui contient ln
14. Passer de la courbe de l'exponentielle à celle de ln
15. Trouver la limite d'une fonction qui contient ln
16. Trouver la limite d'une fonction qui mélange ln et puissances de x

**Dériver et étudier une fonction**

17. Dériver une somme, un produit ou un quotient qui contient ln x
18. Dériver une fonction de la forme ln(u(x))
19. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient ln
20. Dresser le tableau de variations d'une fonction qui contient ln
21. Dresser le tableau de variations complet d'une fonction qui contient ln, limites comprises
22. Étudier la convexité d'une fonction qui contient ln
23. Trouver le nombre de solutions d'une équation f(x) = k quand f contient ln

**Résoudre un problème**

24. Trouver une durée dans une évolution exponentielle : doublement, demi-vie, seuil
25. Trouver au bout de combien d'années une évolution à taux fixe dépasse un seuil
26. Trouver le maximum ou le minimum d'une grandeur donnée par une fonction qui contient ln
27. Calculer avec une échelle logarithmique dont la formule est donnée

### Points du programme

| Objectifs  | Points (TSPE-)     |
| ---------- | ------------------ |
| 1, 12      | 438                |
| 2, 3       | 439, 444           |
| 4          | 626                |
| 5          | 593                |
| 6, 8       | 445                |
| 7, 8       | 446, 303           |
| 9, 11      | 595                |
| 10, 11     | 596                |
| 13         | 594                |
| 14         | 442                |
| 15         | 441                |
| 16         | 443                |
| 17, 18, 19 | 440                |
| 20 à 23    | 440, 441, 443, 593 |
| 24 à 27    | 447                |

- Attendus sans objectif : 448 (dérivée de ln) et 449 (limite de x ln x en 0), deux démonstrations du cours ; un résultat ne
  les montre pas, les séries « Démonstrations » restent.
- 303 (raisonner par équivalence) n'est touché que par le résultat : écarter une solution interdite (7, 8). La série
  « Méthodes » des équations reste.
- Approfondissements, donc jamais objectifs : 450 (Briggs), 451 (x ↦ xᵃ), 452 (limite de (1 + x/n)ⁿ). Les séries
  « Algorithmes » et « Pour aller plus loin » restent.
- 22 vient du chapitre « convexité », qui a laissé les fonctions avec ln à celui-ci. 23 prolonge l'objectif 7 de
  « continuité », qui les a écartées aussi.
- 27 est un ajout : il répond au titre du chapitre, mais aucun modèle de Tle spé ne le couvre, et le logarithme décimal
  n'est pas au programme.
