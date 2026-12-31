---
title: Objectifs de « Modéliser une durée aléatoire : les lois à densité » (Tle complémentaire)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Modéliser une durée aléatoire : les lois à densité » (Tle complémentaire)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : 27 objectifs et paquets validés ; les 55 modèles neufs sont publiés (2026-12-31) ; fichier des objectifs écrit,
  simulation verte (27 objectifs, 78 modèles, 0 refus).
- **Prochaine action** : merger la PR du fichier ; David lance `creer-objectifs-chapitre.ts --publier` ; vérifier en base ; étape 5 : ôter
  les séries retirées de `scripts/series/chapitres/T_COMP-densite.json`, puis David lance `retirer-series-remplacees.ts --publier`.
- **En attente de David** : écrire les objectifs en prod, après le merge ; accord sur le retrait des 7 séries (étape 5).
- **Pièges** : `2bf630e5`, `b107cbf1`, `c1e35c06` servent aussi à d'autres niveaux : ne pas les modifier sur place. Une fois les `id` écrits,
  corriger le JSON à la main : `g*.py` et `tour.sh` les effaceraient.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-densite`, branche `feat/objectifs-tcomp-densite-objectifs` (étape 4).

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[loi géométrique, Tle complémentaire](../archive/wip/objectifs-tcomp-geometrique-progress.md).

## Relevé en prod (2026-12-31, lecture seule)

- Un seul modèle de chapitre sur ce sujet, d'après les titres : `f8f6c2af-766d-4805-ac63-9feb46d737a5`, en brouillon, aucune
  classe liée, aucun document, aucune fiche, aucun objectif.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 18 points du programme : 16 attendus, 2 approfondissements (algorithmes TCOMP-317 et 318).
- 20 séries : [`T_COMP-densite.json`](../../scripts/series/chapitres/T_COMP-densite.json).
- 28 modèles publiés rangés sous les notions du chapitre, tous de Tle complémentaire.

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Densité et probabilités**

1. Dire si une grandeur aléatoire se modélise par une loi à densité ou par une loi discrète
2. Dire si une fonction est une densité de probabilité
3. Trouver le nombre k pour lequel une fonction est une densité de probabilité
4. Calculer une probabilité comme une aire sur un graphique
5. Calculer une probabilité à partir de la formule de la densité

**Fonction de répartition, espérance et variance**

6. Calculer une probabilité à partir de la fonction de répartition
7. Trouver l'expression de la fonction de répartition à partir de la densité
8. Écrire l'espérance ou la variance d'une loi à densité sous forme d'intégrale
9. Calculer l'espérance d'une loi à densité

**Loi uniforme**

10. Donner la densité d'une loi uniforme sur [a ; b]
11. Donner la fonction de répartition d'une loi uniforme sur [a ; b]
12. Calculer une probabilité avec une loi uniforme sur [a ; b]
13. Calculer l'espérance d'une loi uniforme sur [a ; b]
14. Calculer la variance et l'écart type d'une loi uniforme sur [a ; b]
15. Résoudre un problème concret avec une loi uniforme (temps d'attente, retard)

**Loi exponentielle**

16. Trouver le paramètre d'une loi exponentielle à partir de sa densité ou de sa courbe
17. Donner la densité et la fonction de répartition d'une loi exponentielle
18. Calculer P(X ≤ t) avec une loi exponentielle
19. Calculer P(X > t) avec une loi exponentielle
20. Calculer P(a ≤ X ≤ b) avec une loi exponentielle
21. Calculer une durée moyenne avec une loi exponentielle
22. Retrouver le paramètre d'une loi exponentielle quand on connait la durée moyenne

**Durées de vie et absence de mémoire**

23. Retrouver le paramètre d'une loi exponentielle quand on connait une probabilité
24. Trouver la durée au bout de laquelle une probabilité atteint une valeur donnée (demi-vie, durée médiane)
25. Calculer la probabilité de durer encore, quand on sait que l'appareil fonctionne déjà depuis un certain temps
26. Choisir entre une loi uniforme, une loi exponentielle ou aucune des deux
27. Résoudre un problème concret de durée de vie avec une loi exponentielle

### Points du programme et objectifs

| Points         | Objectifs       |
| -------------- | --------------- |
| TCOMP-308      | 1               |
| TCOMP-314      | 2, 3            |
| TCOMP-370      | 4               |
| TCOMP-315      | 5               |
| TCOMP-309      | 6, 7            |
| TCOMP-310, 371 | 8               |
| TCOMP-316      | 9               |
| TCOMP-311      | 10, 26          |
| TCOMP-372      | 11, 12, 15      |
| TCOMP-373      | 13              |
| TCOMP-374      | 14              |
| TCOMP-312      | 16, 17, 23, 26  |
| TCOMP-375      | 17 à 20, 24, 27 |
| TCOMP-376      | 21, 22          |
| TCOMP-313      | 25              |

Les 16 points attendus ont chacun au moins un objectif. Sans objectif :

- les simulations avec `random()` (TCOMP-317, 318) : approfondissements ; leurs séries restent ;
- le calcul de la variance d'une loi à densité quelconque : le BO demande son écriture en intégrale (objectif 8) et ne demande de
  calculer que l'espérance (déjà tranché ainsi pour les séries, 2026-12-15).

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1.

**Densité et probabilités : validé par David le 2026-12-31.** 13 modèles neufs.

1. Dire si une grandeur aléatoire se modélise par une loi à densité ou par une loi discrète
   - M'entraîner : `d0082259` ; une grandeur à la fois, avec coup de pouce (**à créer**).
   - Me tester, **1 à créer** : cocher, parmi cinq grandeurs, toutes celles qui se modélisent par une loi à densité ; pièges : un
     comptage aux valeurs très grandes, un nombre de jours entiers.
2. Dire si une fonction est une densité de probabilité
   - M'entraîner : `d0082259`, `2e344d57` ; une fonction donnée par sa formule, avec coup de pouce (**à créer**).
   - Me tester, **3 à créer**, même question et mêmes choix (oui ; non, l'aire ne vaut pas 1 ; non, elle prend des valeurs
     négatives), par la formule ou par la courbe : densité, y compris une qui dépasse 1 ; aire différente de 1 ; valeurs négatives
     alors que l'intégrale vaut 1.
3. Trouver le nombre k pour lequel une fonction est une densité de probabilité
   - M'entraîner : `2e344d57` ; calcul de k, avec coup de pouce (**à créer**).
   - Me tester : `3cfcc718` (constante, puis kx ; sans indice) ; intervalle qui ne part pas de 0, avec kx² ou k/x² (**à créer**).
4. Calculer une probabilité comme une aire sur un graphique
   - M'entraîner : aire d'un rectangle ou d'un triangle, avec coup de pouce (**à créer**).
   - Me tester : `6b26aba3` (aire coloriée, sans indice) ; P(X ≥ t) ou P(a ≤ X ≤ b), aire non coloriée (**à créer**).
5. Calculer une probabilité à partir de la formule de la densité
   - M'entraîner : `720d9824`, `2e344d57`.
   - Me tester, **3 à créer**, sans indice : P(X ≤ c) ou P(X ≥ c) ; P(a ≤ X ≤ b), piège de la borne a ; P(X = c), piège de f(c).

**Fonction de répartition, espérance et variance : validé par David le 2026-12-31.** 9 modèles neufs.

6. Calculer une probabilité à partir de la fonction de répartition
   - M'entraîner : `402235c3`.
   - Me tester, **2 à créer**, sans indice, F donnée par sa formule ou par sa courbe : P(X > t), piège de F(t) ; P(a ≤ X ≤ b),
     piège de F(b) seul.
7. Trouver l'expression de la fonction de répartition à partir de la densité
   - M'entraîner, **1 à créer**, avec coup de pouce : aucun modèle publié ne le travaille.
   - Me tester, **2 à créer** : densité sur [0 ; b] ; densité sur [a ; b] avec a non nul, piège de la constante oubliée (F(a) = 0).
8. Écrire l'espérance ou la variance d'une loi à densité sous forme d'intégrale
   - M'entraîner : `00363538`, `85cdeead`.
   - Me tester, **2 à créer**, sans calcul demandé : l'espérance, piège du facteur x oublié ; la variance, l'espérance étant
     donnée, pièges du carré et de la densité oubliés.
9. Calculer l'espérance d'une loi à densité
   - M'entraîner : `df88eea9` (sans indice) ; un calcul avec coup de pouce (**à créer**).
   - Me tester, **1 à créer** : formule non rappelée, densité à deux termes ou intervalle qui ne part pas de 0 ; pièges du milieu
     de l'intervalle et de l'intégrale de f seule.

**Loi uniforme : validé par David le 2026-12-31.** 10 modèles neufs.

10. Donner la densité d'une loi uniforme sur [a ; b]
    - M'entraîner : `dcb2ce9c`.
    - Me tester, **1 à créer**, sans indice, a parfois négatif ; pièges de 1/b et de b − a.
11. Donner la fonction de répartition d'une loi uniforme sur [a ; b]
    - M'entraîner : `46865530`, `d9ac0141` ; écrire F(x) sur un intervalle donné, avec coup de pouce (**à créer**).
    - Me tester, **1 à créer** : écrire F(x) avec a non nul, piège de x/(b − a).
12. Calculer une probabilité avec une loi uniforme sur [a ; b]
    - M'entraîner : `46865530`, `89e16891` (trois types de question mêlés, donc pas dans « Me tester »).
    - Me tester, **2 à créer** : P(c ≤ X ≤ d) ; P(X ≤ c) ou P(X ≥ c), piège de l'évènement contraire.
13. Calculer l'espérance d'une loi uniforme sur [a ; b]
    - M'entraîner : `46865530` ; un calcul avec coup de pouce (**à créer**).
    - Me tester, rien à créer : `441d7ed2` (temps d'attente moyen, nombres tirés au hasard, aucun indice).
14. Calculer la variance et l'écart type d'une loi uniforme sur [a ; b]
    - M'entraîner : `7e7533e9`.
    - Me tester, **2 à créer** : la variance, piège du carré oublié ; l'écart type, piège de la variance donnée à sa place.
15. Résoudre un problème concret avec une loi uniforme
    - M'entraîner : `3d3327df`.
    - Me tester, **2 à créer**, loi non donnée, sans indice : arrivée au hasard et plusieurs passages de bus (réunion de deux
      intervalles) ; l'attente moyenne est donnée, l'élève retrouve l'intervalle puis calcule une probabilité.

**Loi exponentielle : validé par David le 2026-12-31.** 10 modèles neufs.

16. Trouver le paramètre d'une loi exponentielle à partir de sa densité ou de sa courbe
    - M'entraîner : `ee932813`.
    - Me tester, **2 à créer**, sans indice : par la formule, y compris écrite avec x/5 dans l'exposant ; par la courbe (valeur en 0).
17. Donner la densité et la fonction de répartition d'une loi exponentielle
    - M'entraîner : `ee932813`, `970c2469`.
    - Me tester, **2 à créer** : écrire la densité, piège du facteur λ oublié ; écrire F(x), pièges de P(X > x) et de la densité.
18. Calculer P(X ≤ t) avec une loi exponentielle
    - M'entraîner : `970c2469`, `c6b5894c`.
    - Me tester, **1 à créer** : situation concrète, sans indice, piège de l'évènement contraire.
19. Calculer P(X > t) avec une loi exponentielle
    - M'entraîner : `970c2469`, `c6b5894c`.
    - Me tester, **1 à créer** : « fonctionne encore au bout de t ans », sans indice, même piège.
20. Calculer P(a ≤ X ≤ b) avec une loi exponentielle
    - M'entraîner : `c6b5894c` (sans indice) ; un calcul avec coup de pouce (**à créer**).
    - Me tester, **1 à créer** : situation concrète, pièges des bornes échangées et de F(b) seul.
21. Calculer une durée moyenne avec une loi exponentielle
    - M'entraîner : `b49baba0` ; passer du paramètre à la durée moyenne et inversement, avec coup de pouce (**à créer**, commun
      avec l'objectif 22).
    - Me tester, rien à créer : `63ee5d66` (situation concrète, nombres tirés au hasard, aucun indice).
22. Retrouver le paramètre d'une loi exponentielle quand on connait la durée moyenne
    - M'entraîner : `01a856f8` ; le modèle neuf commun avec l'objectif 21.
    - Me tester, **1 à créer**, sans indice, piège de λ = E(X).

**Durées de vie et absence de mémoire : validé par David le 2026-12-31.** 13 modèles neufs.

23. Retrouver le paramètre d'une loi exponentielle quand on connait une probabilité
    - M'entraîner : `01a856f8`.
    - Me tester, **2 à créer**, sans indice : la probabilité de fonctionner encore est donnée, piège du signe ; celle de tomber en
      panne avant t est donnée, piège du « 1 − » oublié.
24. Trouver la durée au bout de laquelle une probabilité atteint une valeur donnée
    - M'entraîner : `01a856f8` ; une valeur autre que 1/2, avec coup de pouce (**à créer**).
    - Me tester, **2 à créer** : demi-vie ou durée médiane, piège de la moyenne ; autre valeur, comme « 10 % des appareils en panne ».
25. Calculer la probabilité de durer encore, quand on sait que l'appareil fonctionne déjà depuis un certain temps
    - M'entraîner : `b49baba0`, `88202a40` (sans indice) ; un calcul avec coup de pouce (**à créer**).
    - Me tester, **1 à créer** : situation concrète, notation non donnée, piège de P(X > s + t).
26. Choisir entre une loi uniforme, une loi exponentielle ou aucune des deux
    - M'entraîner, **1 à créer**, avec coup de pouce : aucun modèle publié ne le travaille.
    - Me tester, **3 à créer**, même question et mêmes choix : uniforme ; exponentielle ; aucune des deux.
27. Résoudre un problème concret de durée de vie avec une loi exponentielle
    - M'entraîner : `01a856f8`.
    - Me tester, **2 à créer**, en deux étapes, sans indice : la durée moyenne est donnée, calculer la part d'appareils en panne
      pendant la garantie ; une probabilité est donnée, en calculer une autre.

Écartés des paquets : les cartes de cours et les simulations en Python (`2bf630e5`, `48bbed24`, `b107cbf1`, `c1e35c06`, `727bbce8`).

Total : 55 modèles neufs (13, 9, 10, 10 et 13).

## Étape 3 : les modèles neufs (2026-12-31)

Dossiers `scripts/questions/tcomp-objectifs-densite-…` : `probabilites` (13 : n° 1 à 5), `repartition` (9 : n° 6 à 9),
`uniforme` (10 : n° 10 à 15), `exponentielle` (10 : n° 16 à 22) et `durees` (13 : n° 23 à 27), écrits par `g1.py` à `g5.py`
([dossier](questions/objectifs-tcomp-densite/)).

- Specs vertes ; simulation de création en prod : 55 à créer, 0 refus.
- Essai en base locale : les 133 variations vues au format iPhone, énoncé et correction, sur un tirage chacune ; aucune correction
  trop large (440 mesures, puis 72 après retouche). La sonde de largeur n'a pas été éprouvée sur un défaut connu.
- Les réponses n'ont pas été tapées à l'écran : elles sont jugées par les specs. Coups de pouce non vus à l'écran.
- Corrigé après avoir vu l'écran : consigne placée après la case (O03), graduations 0,111111 et point isolé (O04), égalités
  « 7/11 = 7/11 » (O12, O15), heures coupées en bout de ligne (O15, O26b).

Création des brouillons, par David, depuis ce worktree :

```bash
cd /Users/david/Coding/js/ubumaths-wt-objectifs-tcomp-densite && for d in probabilites repartition uniforme exponentielle durees; do pnpm tsx scripts/create-questions.ts --dir scripts/questions/tcomp-objectifs-densite-$d --publier || break; done
```

Brouillons créés par David le 2026-12-31 (13 + 9 + 10 + 10 + 13).

Rangement : TCOMP-315 est sur « densité et aire », la migration le refuse pour un modèle de loi uniforme ou exponentielle. Les
O12 et O15 portent donc TCOMP-372 et les O27 TCOMP-375, comme les problèmes déjà publiés (`3d3327df`, `01a856f8`).

Migration `20261231011308` : test d'intégration vert avec elle, rouge (2 échecs) quand on lui ôte ses écritures. Audit de sécurité :
aucun point bloquant, aucun accès ouvert ni retiré.

Relecture des 55 brouillons validée par David le 2026-12-31. Simulation de publication verte (13 + 9 + 10 + 10 + 13). Publication, par David :

```bash
cd /Users/david/Coding/js/ubumaths-wt-objectifs-tcomp-densite && for d in probabilites repartition uniforme exponentielle durees; do pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/tcomp-objectifs-densite-$d --publier || break; done
```

## Étape 4 : le fichier des objectifs

[`gen-objectifs.mts`](questions/objectifs-tcomp-densite/gen-objectifs.mts) `<racine> <sortie>` écrit
`scripts/objectifs/chapitres/T_COMP-densite.json` : 27 objectifs, les 55 modèles neufs tous utilisés.

Simulation du 2026-12-31, après publication : 27 objectifs, 78 modèles, 0 refus.

## Étape 5 : séries à retirer (proposition, à valider par David)

Les 5 séries Applications et les 2 séries Problèmes : tous leurs modèles sont dans un objectif. Resteraient 13 séries : Préparation,
5 Cours, Méthodes, 3 Algorithmes et 3 Bilans.
