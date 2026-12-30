---
title: Objectifs de « Ne pas se laisser piéger par un test : les probabilités conditionnelles » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Ne pas se laisser piéger par un test : les probabilités conditionnelles » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : relevé en prod fait, liste de 29 objectifs proposée, rien de validé.
- **Prochaine action** : après la validation de la liste, les paquets du premier groupe (étape 2 du skill).
- **En attente de David** : valider la liste des objectifs.
- **Pièges** : la formule des probabilités totales n'est pas un attendu de 2de (dit par le BO) : la probabilité d'être malade
  quand le test est positif passe par un tableau d'effectifs. Beaucoup de modèles servent aussi en 1re spé
  (`1_SPE-quantifier-le-hasard`) et en 1re générale : créer à côté. Chapitre voisin pris par une autre session :
  `2de-tableaux-croises`.
- **Worktree** : `../ubumaths-wt-objectifs-2de-probabilites`, branche `feat/objectifs-2de-probabilites`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre en 2de sur ce sujet : `bdd185ce-4efd-42dd-8d02-ee05c68b4548`, en brouillon, aucune classe liée,
  aucun document, aucun objectif, 31 séries. Section « Les exercices » présente.
- 23 points du programme, tous attendus, aucun approfondissement.
- Séries : [`2-probabilites.json`](../../scripts/series/chapitres/2-probabilites.json).

## Étape 1 : la liste (proposée le 2026-12-30, pas encore validée)

**Calculer une probabilité**

1. Dire si un nombre peut être une probabilité
2. Calculer une probabilité quand toutes les issues ont la même chance
3. Calculer une probabilité en additionnant celles des issues
4. Calculer la probabilité de l'évènement contraire
5. Donner le complémentaire d'un ensemble et son nombre d'éléments

**Fréquences et simulations**

6. Estimer une probabilité à partir de résultats observés
7. Prévoir environ combien de fois un évènement se produira
8. Dire ce qu'on peut prévoir, ou non, quand on répète une expérience un grand nombre de fois
9. Dire quelle expérience aléatoire simule une fonction Python
10. Écrire une fonction Python qui simule une expérience aléatoire
11. Écrire une fonction Python qui répète une expérience et renvoie une fréquence
12. Trouver de quel nombre s'approche la fréquence renvoyée par une simulation

**Probabilités conditionnelles**

13. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
14. Dire par une phrase ce que signifie une notation de probabilité
15. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
16. Calculer la probabilité de B sachant A quand je connais celle de « A et B »
17. Construire un tableau croisé d'effectifs à partir d'un énoncé
18. Calculer la probabilité de A ou de « A et B » dans un tableau croisé
19. Calculer une probabilité conditionnelle dans un tableau croisé

**Arbres pondérés**

20. Construire un arbre pondéré à partir d'un énoncé
21. Dire quelle probabilité est écrite sur une branche
22. Trouver la probabilité qui manque sur une branche
23. Calculer la probabilité d'un chemin
24. Retrouver la probabilité d'une branche quand je connais celle du chemin
25. Calculer une probabilité quand on fait deux tirages à la suite

**Tests de dépistage**

26. Reconnaître la sensibilité, la spécificité, les faux positifs et les faux négatifs d'un test
27. Construire le tableau d'effectifs d'un test de dépistage
28. Calculer la probabilité d'être malade quand le test est positif
29. Dire si une affirmation confond « B sachant A » et « A sachant B »

### Points du programme

| Objectifs  | Points (2-)   |
| ---------- | ------------- |
| 1          | 497           |
| 2          | 500, 207      |
| 3          | 499           |
| 4          | 498           |
| 5          | 406, 206, 207 |
| 6, 7, 8    | 389           |
| 9          | 228, 230      |
| 10         | 234           |
| 11         | 230, 234, 228 |
| 12         | 392           |
| 13         | 395           |
| 14         | 488           |
| 15, 16     | 390           |
| 17, 27     | 394           |
| 18, 19     | 396           |
| 20         | 393           |
| 21, 22     | 398           |
| 23         | 399, 391      |
| 24         | 397, 399      |
| 25         | 391           |
| 26, 28, 29 | 400           |

Les 23 points sont couverts.
