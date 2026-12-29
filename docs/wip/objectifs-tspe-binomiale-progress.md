---
title: Objectifs du chapitre « Loi binomiale » (Tle spé)
date: 2026-12-28
status: en cours, étape 4 (52 modèles publiés, objectifs à écrire)
---

# Objectifs du chapitre « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle spé)

## Reprendre ici

- **État** : les 52 modèles neufs (#4793, #4797) sont relus et publiés par David (2026-12-29). Le fichier
  `scripts/objectifs/chapitres/T_SPE-binomiale.json` est généré : simulation à 0 refus, 25 objectifs.
- **Prochaine action** : PR du fichier, merge, puis David lance `creer-objectifs-chapitre.ts --fichier … --publier` ;
  vérifier en base ; ensuite étape 5 (`retirer-series-remplacees.ts`) et étape 6.
- **En attente de David** : lancer l'écriture des objectifs après le merge, puis l'accord sur le retrait des 9 séries
  (liste ci-dessous). Section « Les exercices » validée le 2026-12-29.
- **Pièges** : beaucoup de modèles du chapitre servent aussi en 1re ou en Terminale complémentaire : ne pas les modifier
  sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-binomiale`, branche `feat/objectifs-tspe-binomiale-fichier`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28, lecture seule)

- Un seul modèle de chapitre de Tle spé, d'après les titres : `9af1f828-c0f4-4127-b89d-5efc607403e6`, brouillon, aucune
  classe liée, aucun document, aucun objectif, 24 séries, 26 points du programme (21 attendus, 5 approfondissements).
  Le modèle de même titre `3d30a181` est celui de la Terminale complémentaire.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- Aucun modèle vu dans les séries ne fait chercher un maximum, alors que TSPE-509 cite l'optimisation.
- L'espérance et la variance de la loi binomiale (TSPE-522, 528, 621, 623) sont reliées au chapitre « loi des grands
  nombres ».

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Successions d'épreuves indépendantes**

1. Reconnaître une succession d'épreuves indépendantes
2. Écrire une issue d'une succession d'épreuves et compter toutes les issues
3. Compléter l'arbre d'une succession d'épreuves indépendantes
4. Calculer la probabilité d'une issue dans une succession d'épreuves indépendantes
5. Calculer la probabilité d'un évènement formé de plusieurs issues, comme « exactement un » ou « au moins un »

**Deux ou trois épreuves quelconques**

6. Représenter par un arbre deux ou trois épreuves dont les probabilités changent
7. Calculer la probabilité d'une issue quand les épreuves ne sont pas indépendantes (tirages sans remise)
8. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
9. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A

**Loi de Bernoulli et loi binomiale**

10. Donner la loi d'une variable aléatoire de Bernoulli
11. Dire si une expérience est un schéma de Bernoulli
12. Dire si une variable aléatoire suit une loi binomiale, et donner n et p
13. Compter les chemins qui donnent k succès dans un arbre
14. Calculer la probabilité d'obtenir exactement k succès
15. Calculer la probabilité d'obtenir au moins un succès

**Probabilités cumulées**

16. Traduire une phrase comme « plus de 3 succès » par une notation comme P(X > 3)
17. Calculer P(X ≤ k) avec une loi binomiale
18. Calculer P(X > k) ou P(X ≥ k) avec une loi binomiale
19. Calculer P(a ≤ X ≤ b) avec une loi binomiale

**Seuils, comparaisons et problèmes**

20. Trouver le plus petit k pour lequel P(X ≤ k) atteint une valeur donnée
21. Trouver un intervalle qui contient X avec une probabilité donnée
22. Trouver combien d'épreuves il faut pour avoir au moins un succès avec une probabilité donnée
23. Comparer les chances de réussite dans deux situations
24. Trouver la valeur qui rend une probabilité la plus grande possible
25. Résoudre un problème concret avec une loi binomiale (stock, places d'avion, test d'une pièce)

### Points du programme et objectifs

| Points        | Objectifs  |
| ------------- | ---------- |
| TSPE-505      | 1          |
| TSPE-612      | 2          |
| TSPE-506, 613 | 3, 6       |
| TSPE-501, 507 | 4, 5       |
| TSPE-615      | 6, 7       |
| TSPE-616      | 7, 9       |
| TSPE-617      | 8          |
| TSPE-502      | 10         |
| TSPE-503, 508 | 11         |
| TSPE-504, 618 | 12         |
| TSPE-614      | 13, 14     |
| TSPE-510      | 14, 15     |
| TSPE-619      | 16, 17, 18 |
| TSPE-620      | 19         |
| TSPE-511      | 20, 21     |
| TSPE-509      | 22 à 25    |

Sans objectif :

- Démonstration exigible TSPE-512 : un raisonnement rédigé ne se corrige pas par une réponse ; sa série reste.
- Approfondissements TSPE-513 à 517 (planche de Galton, surréservation par un algorithme, simulation d'un échantillon,
  loi géométrique, loi de Poisson) : leurs séries restent. Le n° 25 parle de places d'avion, sans algorithme.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1. « Tiré de » = modèle neuf à côté ; l'original reste, les Bilans
s'en servent.

**Successions d'épreuves indépendantes : validé par David le 2026-12-28** (modèles d'un autre niveau compris). 10 modèles neufs.

1. Reconnaître une succession d'épreuves indépendantes
   - M'entraîner : `303aeac2`, `eb12ac14`, `d5491ef9`.
   - Me tester : cocher, parmi quatre expériences, toutes celles qui conviennent, avec le piège des épreuves différentes mais
     indépendantes (**à créer**) ; arbre pondéré de trois épreuves, indépendantes ou non (tiré de v2 de `eb12ac14`).
2. Écrire une issue et compter les issues
   - M'entraîner : `bd9b293f`, `21822e75`.
   - Me tester : cocher les écritures qui sont une issue (tiré de v3 de `bd9b293f`) ; compter les issues de trois épreuves
     différentes, piège de la somme (tiré de v1) ; compter les issues d'une épreuve répétée n fois, pièges n × k et nᵏ (tiré de v2).
3. Compléter l'arbre
   - M'entraîner : `4c79583b` (1re spé), `42bb2d66` (1re, `T_COMP`), et le modèle neuf ci-dessous.
   - Me tester : trois épreuves différentes, probabilités à trouver dans l'énoncé (tiré de v1 de `883c9922`). L'original n'est pas
     pris ici : sa v2 porte sur des épreuves qui ne sont pas indépendantes (n° 6).
4. Probabilité d'une issue
   - M'entraîner : `7e357962` (aussi `T_COMP`).
   - Me tester : trois épreuves différentes (tiré de v1) ; une épreuve répétée 5 à 7 fois, succès et échecs mêlés (tiré de v2).
5. Évènement formé de plusieurs issues
   - M'entraîner : `e82450c7`, `b535b8fd` (1re spé), `d5780995` (1re).
   - Me tester : « exactement un » avec trois probabilités différentes, piège d'un seul chemin (tiré de v3 de `e82450c7`) ;
     « au moins un » (tiré de v2).

**Deux ou trois épreuves quelconques : validé par David le 2026-12-28.** 9 modèles neufs. Presque tous les modèles
existants sont ceux de 1re ou de 2de, déjà dans les séries du chapitre : pris tels quels, pour l'entraînement seulement.

6. Représenter par un arbre des épreuves dont les probabilités changent
   - M'entraîner : `1317fe6f`, `6dd2f133`, `883c9922`.
   - Me tester, compléter l'arbre : trois parties, la probabilité dépend de la partie précédente (tiré de v2 de `883c9922`) ;
     tirages sans remise, piège du dénominateur qui ne change pas (**à créer**).
7. Probabilité d'une issue, épreuves non indépendantes
   - M'entraîner : `8513366b`, `ea48f760`, `5925e666`.
   - Me tester, sans arbre donné : trois tirages sans remise (tiré de v1 de `5925e666`) ; trois parties, la probabilité dépend
     de la partie précédente (**à créer**).
8. Évènement au bout de plusieurs branches
   - M'entraîner : `3dd0575e`, `ca014a7e`, `57847ca4`, `5ba712bc`, `ecf4d46b`.
   - Me tester, sans arbre donné : trois machines (tiré de v1 de `ecf4d46b`) ; gagner la troisième partie, quatre chemins (tiré
     de v2) ; deux tirages sans remise, même couleur ou couleurs différentes (tiré de v2 de `5925e666`).
9. A sachant B quand l'arbre donne B sachant A
   - M'entraîner : `69a05f98`, `2c116f4d`, `a9c71276`.
   - Me tester, sans demander d'abord P(B) : trois machines (**à créer**) ; test de dépistage, une donnée porte sur le contraire
     (tiré de `a9c71276`).

Dans aucun paquet : `12b902e5` et `9d7c4d98` (retrouver une probabilité manquante, objectif de 1re) ; ils restent dans le Bilan.

**Loi de Bernoulli et loi binomiale : validé par David le 2026-12-28.** 12 modèles neufs.

10. Loi d'une variable de Bernoulli
    - M'entraîner : `ef34cc66` (`T_COMP`, 1re techno), `77498f1b`.
    - Me tester : donner P(X = 1) et P(X = 0) dans une situation où le pourcentage porte parfois sur le contraire
      (**à créer**).
11. Schéma de Bernoulli ou non
    - M'entraîner : `c9413261` (`T_COMP`).
    - Me tester, **3 à créer**, même énoncé et mêmes choix (oui ; non, pas indépendantes ; non, la probabilité change ; non, plus
      de deux issues) : c'est un schéma ; tirages sans remise ; probabilité qui change.
12. Loi binomiale ou non, n et p
    - M'entraîner : `9fa1b0e9` (`T_COMP`, Tle techno), `50fec39e` (`T_COMP`), `30b597c3`, `4ff9d049`.
    - Me tester : donner n et p, données directes (tiré de v1 à v3 de `4ff9d049`) ; donner n et p quand le pourcentage porte sur le
      contraire (tiré de v4) ; dire si X suit une loi binomiale, piège d'un X qui ne compte pas des succès, comme le rang du
      premier (**à créer**).
13. Chemins à k succès
    - M'entraîner : `4d0ee639` (`T_COMP`), `07ebdcbe`.
    - Me tester, un seul modèle, dans une situation concrète, arbre trop grand pour être dessiné (tiré de `07ebdcbe`).
14. Exactement k succès
    - M'entraîner : `e56be9b5`, `d8c9cb60` (1re, `T_COMP`), `a95a9c0d`, `a3aa8f4a`, `bacd052e` (`T_COMP`, Tle techno).
    - Me tester : valeur exacte, n ≤ 5, piège du coefficient oublié (tiré de v1 et v2 de `a95a9c0d`) ; situation concrète à la
      calculatrice, n et p à trouver (tiré de v4 de `a3aa8f4a`).
15. Au moins un succès
    - M'entraîner : `d8c9cb60`, `a95a9c0d`, `a3aa8f4a`.
    - Me tester : situation concrète (tiré de v2 de `a3aa8f4a`) ; « au moins un échec », « pas tous » (tiré de v3).

Ajout au n° 4, validé le même jour : `f2ed0ea0` (1re, `T_COMP`), une même épreuve répétée, ordre donné, dans « M'entraîner ».

**Probabilités cumulées : validé par David le 2026-12-28.** 6 modèles neufs. « Me tester » des n° 17 à 19 : à la calculatrice,
sans table, dans une situation concrète, réponse arrondie. À vérifier à l'étape 3 : comment un modèle calcule P(X ≤ k).

16. Phrase et notation
    - M'entraîner : `3bd19f82`, `9c04693a` (1re).
    - Me tester, rien à créer : `45981bfb` (« au moins », « au plus ») et `bb974bc5` (« plus de », « moins de »), modèles de l'objectif
      de 1re, niveau `1_SPE` seul.
17. P(X ≤ k)
    - M'entraîner : `1220760b`.
    - Me tester, **2 à créer** : « au plus k » ; « moins de k », piège de k au lieu de k − 1.
18. P(X > k) ou P(X ≥ k)
    - M'entraîner : `796e5353`, `f7aa89d4` (`T_COMP`), `f0c8c1fc`, `1220760b`.
    - Me tester, **2 à créer** : « plus de k » ; « au moins k », piège de 1 − P(X ≤ k).
19. P(a ≤ X ≤ b)
    - M'entraîner : `4943ca05`, `7a58b19e`, `1220760b`.
    - Me tester, **2 à créer** : « entre a et b, compris », piège de P(X ≤ b) − P(X ≤ a) ; une borne exclue, comme « plus de a et au
      plus b ».

**Seuils, comparaisons et problèmes : validé par David le 2026-12-28.** 15 modèles neufs (52 en tout). « Me tester » : à la
calculatrice, sans table.

20. Plus petit k pour lequel P(X ≤ k) atteint une valeur
    - M'entraîner : `9c6e9e04` (`T_COMP`), `72bd0a54`, `6c80b4ec`.
    - Me tester : P(X ≤ k) ≥ 0,95 (tiré de v1 de `6c80b4ec`) ; P(X > k) ≤ 0,05, à ramener à P(X ≤ k) (**à créer**).
21. Intervalle qui contient X
    - M'entraîner : `9c6e9e04`, `72bd0a54`, `6c80b4ec`.
    - Me tester : [a ; b] avec au plus 0,025 de chaque côté (tiré de v2 de `6c80b4ec`) ; plus grand k tel que
      P(X ≥ k) ≥ 0,95 (**à créer**).
22. Nombre d'épreuves
    - M'entraîner : `72bd0a54`, `4ee9a359`.
    - Me tester : plus petit n pour « au moins un succès » (tiré de v2 de `4ee9a359`) ; plus grand n pour que « aucun échec » garde
      une probabilité donnée (**à créer**).
23. Comparer deux situations
    - M'entraîner : `4ee9a359`, `6167c3f3`.
    - Me tester, calculer les deux probabilités puis conclure : « au moins un » (tiré de v3 de `4ee9a359`) ; « exactement k » (tiré
      de v2 de `6167c3f3`).
24. Valeur qui rend une probabilité la plus grande possible. Aucun modèle existant.
    - M'entraîner, **1 à créer** : les trois cas ci-dessous, avec coup de pouce.
    - Me tester, **3 à créer** : la valeur de k la plus probable ; la valeur de n qui rend P(X = 1) la plus grande ; la valeur de p
      qui rend P(X = k) la plus grande (étude d'une fonction).
25. Problème concret
    - M'entraîner : `ac0b2c8f` (`T_COMP`).
    - Me tester, un par situation, tirés de `ac0b2c8f` : places d'avion (v1) ; stock (v3) ; test d'une pièce, trouver l'intervalle
      puis conclure à partir d'un résultat observé (v2).

Tous les modèles des séries « Applications » et « Problèmes » sont dans au moins un paquet, sauf `9d7c4d98`.

## Étape 3 : les 52 modèles neufs (2026-12-28)

| Dossier `scripts/questions/tspe-objectifs-binomiale-…` | Objectifs | Modèles |
| ------------------------------------------------------ | --------- | ------- |
| `independantes`                                        | 1 à 5     | 10      |
| `quelconques`                                          | 6 à 9     | 9       |
| `loi`                                                  | 10 à 15   | 12      |
| `cumulees`                                             | 17 à 19   | 6       |
| `problemes`                                            | 20 à 25   | 15      |

- P(X ≤ k) : aucun calcul dans le modèle. Les valeurs sont calculées exactement à l'écriture, puis rangées en listes de cas ;
  les cas trop proches d'un seuil (écart sous 0,0005) sont écartés.
- Contrôles : simulation sans refus pour les cinq dossiers ; 47 004 formules tirées, 0 erreur ; les 52 énoncés vus au format
  iPhone (Chrome, base locale), un tirage chacun ; réponse attendue saisie dans les 42 modèles sans choix ; pour les 10 qui ont un
  choix, une proposition prise au hasard (bonne réponse et messages couverts par les essais écrits).
- Corrigé grâce au jeu : une réponse à arrondir donnée par une fraction dans `eval` s'affiche en fraction à l'élève (972/3125 au
  lieu de 0,311). Écrire `;a3`. Le modèle publié `a3aa8f4a` a ce défaut : inscrit au registre des écarts.
- Arbres à trois niveaux : ils défilent vers la droite sur téléphone, comme dans `883c9922`.

## Relecture des 52 brouillons

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~<notion>` (aucun autre brouillon mêlé, relevé du 2026-12-28) :

- Probabilités conditionnelles (objectifs 1 à 9), 19 : `87b911ae-e40a-4459-b9cc-a6fd1115c8b2`
- Loi binomiale (objectifs 10 à 25), 33 : `7f0932c3-16c8-4311-9864-f98d073bef9c`

## Étape 4 : préparée

Un essai du fichier des objectifs a été généré hors du dépôt : 25 objectifs, les 52 modèles neufs tous utilisés, seul
refus « pas publié ». Le script est gardé dans `questions/objectifs-tspe-binomiale/gen-objectifs.mts`.

## Étape 5 : séries candidates au retrait (à valider par David)

Rattachées à ce seul chapitre ; aucun cours, évaluation, devoir ni jeu ne les utilise. Tous leurs modèles sont dans au
moins un objectif, sauf `9d7c4d98` (« Compléter une branche d'un arbre pondéré »), qui reste dans le Bilan.

- Épreuves indépendantes : Applications `51a5b1d2`, Problèmes `a11fe194`
- Épreuves quelconques : Applications `e87cebbf`, Problèmes `efb0b273`
- Schéma de Bernoulli : Applications `89c6a72c`
- Loi binomiale : Applications `515c2e8c`, Problèmes `d61b93c7`
- Seuil, comparaison, intervalle : Applications `aac64602`, Problèmes `ec3fb64a`
