---
title: Objectifs de « Raisonner sur les entiers : multiples et diviseurs » (2de)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Raisonner sur les entiers : multiples et diviseurs » (2de)

## Reprendre ici

_Mis à jour le 2026-12-29._

- **État** : étape 0 finie (relevé en prod) ; étape 1 : liste de 30 objectifs en 7 groupes **proposée, pas validée**.
- **Prochaine action** : après l'accord de David, étape 2, les paquets groupe par groupe.
- **En attente de David** : la validation de la liste.
- **Pièges** : `5426cead`, `bed58c24`, `e05203b0`, `61d0571e`, `24fd6a10`, `f98164b1` sont aussi de 1re spé : créer à
  côté, jamais découper sur place. Les algorithmes sur les multiples sont des approfondissements : pas d'objectif.
- **Worktree / branche** : `../ubumaths-wt-objectifs-2de-multiples-et-diviseurs`, `feat/objectifs-2de-multiples-et-diviseurs`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `f7cfea35-469c-49f7-b233-4d374430abf6`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, 21 séries : 1 Préparation, 6 Cours, 3 Méthodes, 6 Applications, 1 Démonstrations, 1 Algorithmes,
  1 Problèmes, 2 Bilans.
- 21 points du programme : 19 attendus, 2 approfondissements (2-241 et 2-242, algorithmes sur les multiples).

## Liste des objectifs (proposée le 2026-12-29, à valider)

**Multiples et diviseurs**

1. Dire si un entier est un multiple ou un diviseur d'un autre
2. Écrire la division euclidienne d'un entier par un autre
3. Utiliser les critères de divisibilité par 2, 3, 4, 5 et 9
4. Trouver tous les diviseurs d'un entier

**Prouver avec des lettres**

5. Montrer qu'une expression comme 6n + 15 est un multiple d'un entier donné
6. Dire si une expression comme 4n + 3 est paire ou impaire
7. Montrer qu'une expression est paire ou impaire en l'écrivant 2 × (…) ou 2 × (…) + 1
8. Choisir comment prouver qu'un entier est, ou n'est pas, un multiple d'un autre
9. Compléter une démonstration sur les multiples ou sur les nombres pairs et impairs

**Nombres premiers et fractions**

10. Dire si un entier est un nombre premier
11. Décomposer un entier en produit de facteurs premiers
12. Dire si une fraction est irréductible
13. Rendre une fraction irréductible
14. Calculer avec des fractions et donner le résultat sous forme irréductible

**Problèmes sur les entiers**

15. Résoudre un problème avec le quotient et le reste d'une division
16. Résoudre un problème de partage sans reste
17. Trouver quand deux évènements réguliers se reproduisent ensemble
18. Retrouver des entiers consécutifs dont on connaît la somme

**Propositions**

19. Reconnaître une proposition mathématique
20. Traduire une phrase par une proposition avec une variable, « pour tout » ou « il existe »
21. Écrire la négation d'une proposition simple
22. Dire si une proposition avec « pour tout » ou « il existe » est vraie ou fausse

**Implications et raisonnements**

23. Trouver la réciproque d'une implication
24. Trouver la contraposée d'une implication
25. Dire si une implication et sa réciproque sont vraies ou fausses
26. Donner un contre-exemple pour montrer qu'une proposition est fausse
27. Choisir le raisonnement qui prouve qu'une proposition est vraie ou fausse
28. Compléter un raisonnement par disjonction des cas

**Conditions en Python**

29. Trouver le résultat d'un programme Python qui contient if et else
30. Écrire la condition d'un if en Python

### Points du programme

| Point(s)                                     | Objectifs                                                 |
| -------------------------------------------- | --------------------------------------------------------- |
| 2-236, 2-418 multiple, diviseur              | 1 à 5, 8                                                  |
| 2-419 pair, impair                           | 6, 7                                                      |
| 2-239, 2-240 démonstrations                  | 9                                                         |
| 2-238 fractions irréductibles                | 10 à 14                                                   |
| 2-237 problèmes                              | 15 à 18                                                   |
| 2-208                                        | 19                                                        |
| 2-209, 2-215, 2-412                          | 20, 22                                                    |
| 2-211                                        | 21                                                        |
| 2-214 ; 2-411                                | 23, 25 ; 24                                               |
| 2-212 ; 2-216                                | 26, 27 ; 28, 27                                           |
| 2-221, 2-415 instruction conditionnelle      | 29, 30                                                    |
| 2-235 notations ℕ et ℤ                       | aucun : une notation ; la série de Cours la travaille     |
| 2-241, 2-242 algorithmes (approfondissement) | aucun : jamais un objectif ; la série d'algorithmes reste |

L'implication (2-213), l'équivalence (2-409, 2-410) et l'absurde (2-217) sont reliés à d'autres chapitres de 2de.
