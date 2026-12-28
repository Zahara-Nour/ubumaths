# Objectifs du chapitre « Quantifier le hasard : les probabilités » (1re spé)

## Reprendre ici

- **État** : étape 1, liste de 33 objectifs proposée le 2026-12-28, **pas encore validée**. Rien d'écrit en prod.
- **Prochaine action** : une fois la liste validée, étape 2 (les deux paquets), groupe par groupe.
- **En attente de David** : valider ou corriger la liste ci-dessous.
- **Pièges** : le modèle de chapitre est publié et suivi par 2 classes, les objectifs y arriveront **non publiés**
  (David les publie). Neuf modèles du chapitre n'ont pas le niveau 1re spé dans leurs `grades` (voir plus bas).
- **Worktree** : `../ubumaths-wt-objectifs-1spe-quantifier-le-hasard`, branche
  `feat/objectifs-1spe-quantifier-le-hasard`. Démarche : skill `/objectifs-chapitre`, gabarit
  [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28, lecture seule)

- Un seul modèle de chapitre de 1re spé sur ce sujet, d'après les titres : `c7546180-0422-4526-a2ec-bf0470f3acfe`,
  publié, 2 classes liées, 4 documents, 22 séries, aucun objectif. Sections : Préparation, Le cours, Les exercices,
  Méthodes, Résumé, Bilan.
- « Répéter une expérience : l'indépendance » (`2410d7cc`, brouillon) est le chapitre de 1re générale : il partage
  sans doute des modèles de questions avec celui-ci (à relever à l'étape 2).
- 41 points du programme reliés : 33 attendus, 8 approfondissements.
- `grades` sans `1_SPE` (2de et 1re générale seulement) : `f3e68e4b`, `4016b05c`, `cf548ea1`, `77d6fedc`, `289a085b`,
  `94b22887`, `23b6bb77`, `406224a9`, `1317fe6f`.

## Les 33 objectifs (proposés le 2026-12-28, à valider)

**Probabilités conditionnelles**

1. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
2. Calculer une probabilité conditionnelle dans un tableau croisé
3. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
4. Calculer la probabilité de B sachant A quand je connais celle de « A et B »

**Arbres pondérés et probabilités totales**

5. Construire un arbre pondéré à partir d'un énoncé
6. Reconnaître une partition de l'univers
7. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
8. Retrouver une probabilité manquante dans un arbre
9. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
10. Résoudre un problème concret avec des probabilités conditionnelles

**Indépendance et répétitions**

11. Dire si deux évènements sont indépendants
12. Calculer une probabilité avec deux évènements indépendants
13. Représenter deux épreuves indépendantes par un arbre
14. Représenter deux épreuves indépendantes par un tableau
15. Calculer une probabilité dans une succession de deux épreuves indépendantes
16. Compléter l'arbre d'une épreuve de Bernoulli répétée trois ou quatre fois
17. Calculer une probabilité quand on répète une épreuve de Bernoulli, jusqu'à quatre fois

**Variables aléatoires et lois**

18. Donner les valeurs possibles d'une variable aléatoire
19. Passer d'une phrase à une notation comme P(X ≤ 3), et inversement
20. Déterminer la loi d'une variable aléatoire à partir d'un énoncé
21. Calculer la probabilité d'un évènement comme X ≥ 2 à partir de la loi de X
22. Compléter une loi où il manque des probabilités

**Espérance, variance et écart type**

23. Calculer l'espérance d'une variable aléatoire
24. Dire ce que signifie une espérance dans une situation concrète
25. Calculer l'espérance de aX + b quand je connais celle de X
26. Dire si un jeu est favorable, équitable ou défavorable au joueur
27. Trouver la mise ou le prix qui rend un jeu équitable
28. Calculer la variance d'une variable aléatoire
29. Calculer l'écart type d'une variable aléatoire

**Simulations avec Python**

30. Écrire une fonction Python qui simule une variable aléatoire
31. Écrire une fonction Python qui renvoie la moyenne d'un échantillon
32. Calculer l'écart entre la moyenne d'un échantillon et l'espérance
33. Calculer la proportion d'échantillons dont la moyenne est proche de l'espérance

### Couverture du programme

- Les 33 points attendus sont touchés. Deux connaissances ne le sont qu'en partie, car une réponse ne les montre pas :
  la formule de König-Huygens (1SPE-352 ; n° 28 accepte toute méthode) et la variable aléatoire comme fonction
  (1SPE-347 ; n° 18). Elles restent dans les séries de Cours.
- Pas d'objectif pour les 8 approfondissements : Monte-Carlo (1SPE-344, 427), plus de deux épreuves différentes
  (1SPE-345), marches aléatoires (1SPE-346), algorithmes de l'espérance, de la variance et de l'écart type (1SPE-359,
  431), fréquence des lettres (1SPE-360), fonction x ↦ E((X − x)²) (1SPE-361).
- N° 9 n'est pas nommé par le programme de l'année ; il prolonge « distinguer P_A(B) et P_B(A) » et a déjà ses modèles.
