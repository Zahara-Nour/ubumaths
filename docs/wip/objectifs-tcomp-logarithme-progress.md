---
title: Objectifs de « Résoudre quand l'inconnue est en exposant » (Tle complémentaires)
date: 2026-12-30
status: en cours, étape 1
---

# Objectifs du chapitre « Résoudre quand l'inconnue est en exposant : le logarithme » (Tle complémentaires)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : relevé fait, liste de 23 objectifs proposée.
- **Prochaine action** : après la validation, étape 2 (les deux paquets, groupe par groupe).
- **En attente de David** : validation de la liste.
- **Pièges** : pas de croissance comparée ni de forme indéterminée en complémentaires. Beaucoup de modèles servent aussi à la
  Tle spé : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-logarithme`, branche `feat/objectifs-tcomp-logarithme`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Voisins : [Tle spé, logarithme](../archive/wip/objectifs-tspe-logarithme-progress.md),
[Tle complémentaires, continuité](../archive/wip/objectifs-tcomp-continuite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `4d366932-a465-4c44-b969-b1fa00e60012`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » (`28c981b8`) présente.
- 30 séries, en trois parties (la fonction logarithme ; calculer avec ln ; dériver et étudier).
- 15 points du programme : 10 attendus, 5 approfondissements.

## Étape 1 : la liste (proposée le 2026-12-30, à valider)

**Calculer avec ln**

1. Calculer la valeur exacte d'une expression qui mélange ln et exponentielle
2. Exprimer un logarithme en fonction de logarithmes donnés
3. Écrire une expression sous la forme d'un seul logarithme
4. Comparer deux logarithmes et trouver le signe d'un logarithme

**Résoudre une équation ou une inéquation**

5. Résoudre une équation qui contient une exponentielle à l'aide de ln
6. Résoudre une équation qui contient des logarithmes
7. Résoudre une inéquation qui contient une exponentielle à l'aide de ln
8. Résoudre une inéquation qui contient des logarithmes

**Trouver un seuil ou une durée**

9. Trouver le plus petit entier n à partir duquel qⁿ dépasse un seuil ou passe en dessous
10. Trouver au bout de combien d'années une évolution à taux fixe dépasse un seuil ou passe en dessous
11. Trouver combien d'essais il faut pour avoir au moins un succès avec une probabilité donnée
12. Trouver une durée dans une évolution exponentielle : doublement, demi-vie, seuil

**Courbe et limites**

13. Trouver l'ensemble de définition d'une fonction qui contient ln
14. Reconnaître la courbe d'une fonction qui contient ln
15. Passer de la courbe de l'exponentielle à celle de ln
16. Trouver la limite d'une fonction qui contient ln

**Dériver et étudier une fonction**

17. Dériver une somme, un produit ou un quotient qui contient ln x
18. Dériver une fonction de la forme ln(u(x))
19. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient ln
20. Dresser le tableau de variations d'une fonction qui contient ln
21. Dresser le tableau de variations complet d'une fonction qui contient ln, limites comprises
22. Trouver le nombre de solutions d'une équation f(x) = k quand f contient ln
23. Trouver le maximum ou le minimum d'une grandeur donnée par une fonction qui contient ln

### Points du programme

| Objectifs | Points (TCOMP-)                                 |
| --------- | ----------------------------------------------- |
| 1, 15     | 224                                             |
| 2, 3      | 226, 236                                        |
| 4, 14, 15 | 225                                             |
| 5, 7      | 237, 344 (reliés au chapitre « continuité »)    |
| 6         | 238                                             |
| 8         | 345                                             |
| 9, 10, 11 | 239                                             |
| 12        | 224, 237, 344                                   |
| 13        | 224, 342                                        |
| 16        | 338                                             |
| 17, 19    | 227                                             |
| 18        | 342                                             |
| 20 à 23   | 227, 342, et 231, 233 (chapitre « continuité ») |

Les 10 attendus sont couverts. Approfondissements, donc jamais objectifs : 240, 346, 241, 242 (démonstrations), 244 (Briggs).

### Écarts avec la liste de Tle spé (27 objectifs)

- Retirés : transformer des exponentielles (déjà objectifs 7 et 8 de « continuité ») ; second degré en eˣ ou ln x (pas au
  programme de complémentaires) ; limite qui mélange ln et puissances de x (croissances comparées, hors programme) ; convexité
  (chapitre d'après) ; échelle logarithmique (ajout lié au titre du chapitre de Tle spé).
- Ajouté : 11, nombre d'essais. Le chapitre « loi binomiale » vient avant ln et ne l'a pas ; `4ee9a359` est déjà dans la
  série « Seuils · Problèmes ».
- 21 et 22 : seulement des fonctions dont les limites se trouvent sans forme indéterminée.
