---
title: Objectifs de « Résoudre f(x) = k sans formule » (Tle complémentaires)
date: 2026-12-30
status: étape 2, paquets à proposer groupe par groupe
---

# Objectifs du chapitre « Résoudre f(x) = k sans formule : continuité et variations » (Tle complémentaires)

## Reprendre ici

- **État** : liste de 30 objectifs validée le 2026-12-30 ; étape 2 commencée.
- **Prochaine action** : après l'accord sur le groupe 1, proposer les paquets de « Calculer avec l'exponentielle ».
- **En attente de David** : les paquets du groupe « Trouver une limite et l'interpréter ».
- **Pièges** : les fonctions avec ln viennent après ce chapitre (`04f3fc54` et `2491dd75` en ont une variation chacun).
- **Worktree** : `ubumaths-wt-objectifs-tcomp-continuite`, branche `feat/objectifs-tcomp-continuite`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Chapitre voisin de Tle spé : [objectifs-tspe-continuite](../archive/wip/objectifs-tspe-continuite-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `d6391a1e-2620-49c9-8f44-c81f635d71cd`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » présente.
- 38 séries, en trois parties (limites ; continuité et valeurs intermédiaires ; dérivées et exponentielle).
- 30 points du programme : 26 attendus, 4 approfondissements.
- BO : approche intuitive de la continuité et des limites ; composition et comparaison des limites « en contexte » ;
  réciproque sans développement théorique, illustrée par carré, racine carrée, exponentielle, logarithme.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Trouver une limite et l'interpréter**

1. Lire les limites d'une fonction sur sa courbe
2. Trouver l'équation d'une asymptote à partir d'une limite
3. Trouver la limite d'une fonction de référence
4. Trouver la limite d'une somme, d'un produit ou d'un quotient de fonctions
5. Trouver la limite d'une fonction en un nombre où le dénominateur s'annule
6. Interpréter une limite dans une situation concrète

**Calculer avec l'exponentielle**

7. Écrire une expression sous la forme d'une seule exponentielle
8. Développer ou factoriser une expression qui contient des exponentielles
9. Résoudre une équation qui contient des exponentielles
10. Résoudre une inéquation qui contient des exponentielles

**Dériver une fonction composée**

11. Dériver une fonction de la forme f(ax + b)
12. Dériver l'exponentielle d'une fonction
13. Dériver le carré d'une fonction
14. Dériver un produit ou un quotient qui contient une fonction composée
15. Choisir la formule adaptée pour dériver une fonction

**Étudier une fonction**

16. Étudier le signe d'une dérivée
17. Dresser le tableau de variations d'une fonction
18. Dresser le tableau de variations complet d'une fonction, limites comprises
19. Trouver le maximum ou le minimum d'une grandeur dans une situation concrète

**Compter les solutions d'une équation f(x) = k**

20. Repérer sur une courbe les nombres où une fonction n'est pas continue
21. Résoudre un problème à l'aide de l'allure d'une courbe de référence
22. Dire si une équation a forcément une solution dans un intervalle
23. Trouver le nombre de solutions d'une équation dans un tableau de variations
24. Trouver le nombre de solutions d'une équation en étudiant une fonction

**Approcher une solution et s'en servir**

25. Encadrer la solution d'une équation à l'aide d'un tableau de valeurs
26. Trouver l'arrondi de la solution d'une équation
27. Résoudre une inéquation f(x) ⩽ k à l'aide d'un tableau de variations
28. Trouver à quel moment une grandeur atteint un seuil dans une situation concrète

**Utiliser une fonction réciproque**

29. Calculer l'image d'un nombre par une fonction réciproque
30. Reconnaître ou tracer la courbe d'une fonction réciproque

### Points du programme

| Objectifs  | Points (TCOMP-)                 |
| ---------- | ------------------------------- |
| 1, 2       | 333, 219                        |
| 3          | 221, 334, 335, 336, 337         |
| 4, 5       | 230                             |
| 6          | 378                             |
| 7, 8       | 379                             |
| 9, 10      | 237, 344                        |
| 11, 12, 13 | 341, 228, 343                   |
| 14, 15     | 229                             |
| 16 à 19    | 231                             |
| 20         | 220                             |
| 21         | 232 (sans ln, chapitre d'après) |
| 22 à 24    | 222, 339, 233                   |
| 25, 26, 28 | 235                             |
| 27         | 234                             |
| 29, 30     | 223, 340                        |

Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 347 (démonstration de la dérivée de exp u),
243 (balayage), 348 (dichotomie), 349 (Newton).

## Étape 2 : les deux paquets

(vN = variation N)

**Trouver une limite et l'interpréter : proposé le 2026-12-30.** 1 modèle à créer. Les modèles « cas N » viennent des
objectifs de Tle spé, niveau Tle spé seulement : repris tels quels. `072cd561` n'est pas pris (`\substack` affiché en rouge).

1. Lire les limites sur une courbe
   - M'entraîner : `1b97da49`, `5ab2aee2`, `f3bd4b2d`.
   - Me tester : `f3f82227` (en −∞ et en +∞), `f3bd4b2d` (à gauche et à droite d'un nombre).
2. Équation d'une asymptote à partir d'une limite
   - M'entraîner : `a4d8dc52`, `8abfd66e` (vrai ou faux).
   - Me tester : `8fef86f8` (limite finie en l'infini), `202787b4` (limite infinie en un nombre), `76f3beac` (y a-t-il une
     asymptote, et laquelle).
3. Fonction de référence
   - M'entraîner : `6d611634`, `ca158850`, `24b93988`, `07dc200e`, `039c778c`, `76e1ecb5`.
   - Me tester : `2b2a1562` (k xⁿ), `2ba902c5` (k / xⁿ), `051f9763` (k eˣ).
4. Somme, produit, quotient, sans forme indéterminée
   - M'entraîner : `806c10f4`, `07bce646`, `1b56ba63` (choisir la démarche).
   - Me tester : `60c5e35d` (somme), `e4ee0a9e` (produit), `bb086b59` (quotient).
5. Nombre où le dénominateur s'annule
   - M'entraîner : `04ec9518`.
   - Me tester : `a3f90815` (affine), `42f28e5c` (au carré), `8117206f` (numérateur qui dépend de x).
6. Interpréter une limite
   - M'entraîner : `c7aa6bcf`, `2264c9b4`, `d5dc0cd2`.
   - Me tester : `8c483ac4` (grandeur qui se stabilise, exponentielle) ; **à créer** : quotient (coût moyen a + b/x, dilution
     a/(x + b)), sans forme indéterminée. `36f62529` (Tle spé) n'est pas pris : ses v3 et v4 en demandent une.
