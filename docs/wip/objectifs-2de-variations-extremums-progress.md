---
title: Objectifs de « Repérer un maximum : variations et extrémums » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Repérer un maximum : variations et extrémums » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : les 42 modèles sont en brouillon en prod, rangés et tagués (PR #4880, migration appliquée, 42/42 vérifiés en base).
- **Prochaine action** : corriger d'après les verdicts de David (`question_template_reviews`), puis il publie ; ensuite étape 4,
  le fichier `scripts/objectifs/chapitres/2-variations-extremums.json`.
- **En attente de David** : relire les 42 brouillons, puis lancer la publication (`publier-lot.ts --publier`, simulation verte
  sur les 5 dossiers). Relecture : `https://www.chiph.re/dev/modeles?statut=draft&noeud=2~<notion>`, notions
  `acb6a17e-fce8-4647-86bc-972dfdad0c8f` (19), `01303d39-dbe9-4183-b3bf-ed703598aec1` (19), `81cb906e-734b-4d92-b444-e64b917ed75d` (4).
- **Pièges en cours** : une fois les ids écrits, ne plus relancer `g1.py` à `g5.py`. Une plage `a..b;pas` n'est pas comprise par le
  générateur (le pas est ignoré) : écrire la liste `50|100|150`.
- **Worktree / branche** : `../ubumaths-wt-objectifs-2de-variations-extremums`, `feat/objectifs-2de-variations-extremums-ecriture`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre sur ce sujet : `c7424f00-a538-4254-a08b-74c2fdd5f73d`, en brouillon, aucune classe liée,
  20 séries, aucun document, aucun objectif.
- 20 points du programme : 18 attendus, 2 approfondissements (361 balayage et dichotomie, 362 longueur d'une courbe).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Variations et tableau de variations**

1. Lire sur une courbe où une fonction est croissante et où elle est décroissante
2. Dresser le tableau de variations d'une fonction à partir de sa courbe
3. Lire un tableau de variations
4. Reconnaître la courbe qui correspond à un tableau de variations
5. Comparer deux images avec un tableau de variations
6. Trouver les variations d'une fonction avec la calculatrice

**Maximum et minimum**

7. Lire sur une courbe le maximum et le minimum d'une fonction, et dire où ils sont atteints
8. Trouver le maximum et le minimum d'une fonction sur un intervalle avec son tableau de variations
9. Encadrer f(x) avec un tableau de variations
10. Résoudre un problème où l'on cherche la plus grande ou la plus petite valeur possible

**Fonctions affines : expression et droite**

11. Trouver le coefficient directeur et l'ordonnée à l'origine dans l'expression d'une fonction affine
12. Trouver l'expression d'une fonction affine à partir de sa droite
13. Calculer le coefficient directeur d'une fonction affine à partir de deux images
14. Trouver l'expression d'une fonction affine à partir de deux images
15. Calculer de combien f(x) varie quand x augmente, pour une fonction affine

**Fonctions affines : variations, signe, équations**

16. Donner le sens de variation d'une fonction affine
17. Donner les signes de m et de p à partir de la droite d'une fonction affine
18. Dire où une fonction affine est positive et où elle est négative
19. Résoudre graphiquement f(x) = k ou f(x) < k pour une fonction affine
20. Résoudre par le calcul f(x) = k ou f(x) < k pour une fonction affine
21. Résoudre un problème concret avec une fonction affine

**Boucle while en Python**

22. Trouver le résultat d'une boucle while
23. Écrire une boucle while en Python

### Points du programme

| Objectifs | Points (2-)                    |
| --------- | ------------------------------ |
| 1, 5      | 345                            |
| 2, 3, 4   | 349, 473                       |
| 6         | 351                            |
| 7, 8, 9   | 346, 350                       |
| 10        | 353                            |
| 11, 12    | 474                            |
| 13 à 15   | 347                            |
| 16        | 348                            |
| 16 à 18   | 352                            |
| 19        | 339 (f(x) = k), 456 (f(x) < k) |
| 20        | 455 (f(x) = k), 457 (f(x) < k) |
| 22, 23    | 413, 227                       |

- **Sans objectif** : 357, la démonstration des variations des fonctions affines (elle garde sa série « Démonstrations »,
  comme dans les autres chapitres) ; 361 et 362, approfondissements.
- Le n° 21 ne vient d'aucun point du chapitre ; il reprend la série « Équations et inéquations f(x) = k · Problèmes ».
- Le n° 18 recoupe la série « Signe de mx + p » de « tableaux de signes », plus tard dans l'année ; le point 352 le demande ici.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Variations et tableau de variations : validé par David le 2026-12-30.** 11 modèles à créer.

1. Lire sur une courbe où une fonction est croissante, décroissante
   - M'entraîner : `93bc8b5e`, O1a, O1b.
   - Me tester, à créer, l'élève écrit les intervalles : O1a, un changement de sens ; O1b, deux changements de sens.
2. Dresser le tableau de variations à partir de la courbe
   - M'entraîner : `7f82d15a`, O2a, O2b.
   - Me tester, à créer, tout est à remplir : O2a, un changement de sens ; O2b, deux changements de sens.
3. Lire un tableau de variations
   - M'entraîner : `9e35f8ba`, O3a.
   - Me tester : `9e35f8ba` (un intervalle et une image) ; à créer, O3a : cocher les phrases vraies (ensemble de
     définition, sens de variation, images ; pièges : images prises pour des abscisses).
4. Reconnaître la courbe d'un tableau
   - M'entraîner : `3810a06c`, O4a.
   - Me tester, à créer : O4a, une courbe à choisir parmi quatre (sens inversé, mauvaise abscisse, mauvaise valeur).
5. Comparer deux images avec un tableau
   - M'entraîner : `852e04db`, O5a à O5c.
   - Me tester, à créer, même énoncé et mêmes choix : O5a, les deux nombres dans un même intervalle ; O5b, dans deux
     intervalles, le tableau permet de conclure ; O5c, on ne peut pas savoir.
6. Trouver les variations avec la calculatrice
   - M'entraîner : `69330e26` (tableau de valeurs déjà donné), O6a, O6b.
   - Me tester, à créer, seule la formule est donnée : O6a, un changement de sens ; O6b, deux changements de sens.

- Les 6 modèles publiés ne servent qu'aux séries de ce chapitre (et `3810a06c` à une ancienne série de relecture).
- Pas dans « Me tester » : `93bc8b5e` (choix, et une variation sans courbe) ; `7f82d15a` (une variation sur deux est un choix) ;
  `3810a06c` (une variation sur trois part de la courbe) ; `852e04db` (un seul des trois cas serait tiré).
- Pas pris : `4f887f53` et `275cb665`, sur les fonctions de référence.

**Maximum et minimum : validé par David le 2026-12-30.** 8 modèles à créer.

7. Lire le maximum et le minimum sur une courbe
   - M'entraîner : `39154ac5`, O7a.
   - Me tester : `39154ac5` (sur tout l'intervalle, un des deux au bout de la courbe) ; à créer, O7a : sur un intervalle
     plus petit que la courbe tracée.
8. Trouver le maximum et le minimum avec un tableau de variations
   - M'entraîner : `e372112e`, O8a, O8b.
   - Me tester, à créer, même énoncé : O8a, sur tout l'ensemble de définition, maximum ou minimum parfois à une borne ;
     O8b, sur une partie seulement.
9. Encadrer f(x) avec un tableau de variations
   - M'entraîner : `e372112e`, O9a, O9b.
   - Me tester, à créer, même énoncé : O9a, f garde le même sens (croissante ou décroissante) ; O9b, f change de sens,
     les images des bornes ne suffisent pas.
10. Résoudre un problème de plus grande ou de plus petite valeur
    - M'entraîner : `1f0e009d`, O10a à O10c.
    - Me tester, à créer : O10a, avec la courbe, répondre à la question posée (les deux dimensions, pas seulement x) ;
      O10b, avec un tableau de variations et une contrainte (« au plus 25 objets ») ; O10c, avec la formule et la
      calculatrice.

- Les 3 modèles publiés n'ont été cherchés que dans les séries de ce chapitre, où ils servent tous.
- Pas dans « Me tester » : `e372112e` (il mélange les objectifs 8 et 9) ; `1f0e009d` (il pose les étapes, et une variation
  demande un encadrement de x).

**Fonctions affines : expression et droite : validé par David le 2026-12-30, modèles de 3e compris.** 11 modèles à créer, avec les lettres m et p
du programme de 2de.

11. Trouver m et p dans l'expression
    - M'entraîner : `9414e0a3` (3e, lettres a et b), O11a, O11b.
    - Me tester, à créer, même énoncé : O11a, expression déjà réduite, termes dans le désordre ou absents (5 − x, 3x, 4) ;
      O11b, expression à transformer d'abord (parenthèses, quotient).
12. Trouver l'expression à partir de la droite
    - M'entraîner : `0d0e88f5`, `b9771108`, `51a8db37` (tous de 3e), O12a à O12c.
    - Me tester, à créer, même énoncé : O12a, coefficient directeur entier ; O12b, coefficient directeur en fraction ;
      O12c, axes gradués autrement que de 1 en 1.
13. Calculer m à partir de deux images
    - M'entraîner : `ddb2bf4e`, O13a, O13b.
    - Me tester, à créer, même énoncé : O13a, résultat entier ; O13b, résultat en fraction.
14. Trouver l'expression à partir de deux images
    - M'entraîner : `8725107f`, O14a, O14b.
    - Me tester, à créer, même énoncé, f(0) jamais donné : O14a, m entier ; O14b, m en fraction.
15. Calculer de combien f(x) varie quand x augmente
    - M'entraîner : `ddb2bf4e`, O15a, O15b.
    - Me tester, à créer : O15a, avec la formule, m positif ou négatif ; O15b, dans une situation concrète.

- Modèles partagés, donc jamais modifiés ici : `9414e0a3`, `0d0e88f5`, `b9771108`, `51a8db37` (3e), `8725107f` (3e et 2de),
  `ddb2bf4e` (aussi en 1re générale).
- `ddb2bf4e` pas dans « Me tester » : il mélange les objectifs 13 et 15.
- Pas pris : `7d6cf480` (pente d'une droite, une variation sur les droites verticales : chapitre des droites) ; `09f0c9ec` et
  `ae0ad163` (images fixes, dans aucune série).

**Fonctions affines : variations, signe, équations : validé par David le 2026-12-30.** 8 modèles à créer.

16. Donner le sens de variation
    - M'entraîner : `7c0ee046`, O16a.
    - Me tester, à créer : O16a, cocher les fonctions décroissantes parmi cinq (3 − 2x, x/4 − 5, −(2 − x)…).
17. Donner les signes de m et de p à partir de la droite
    - M'entraîner : `272665a9`, O17a.
    - Me tester, à créer : O17a, deux choix séparés (m puis p : positif, négatif ou nul).
18. Dire où une fonction affine est positive, négative
    - M'entraîner : `6670b161`, O18a, O18b.
    - Me tester, à créer, l'élève écrit l'intervalle : O18a, avec la formule ; O18b, avec la droite.
19. Résoudre graphiquement f(x) = k ou f(x) < k
    - M'entraîner : `a55ad3b4`, O19a.
    - Me tester : `a55ad3b4` (inéquation, les quatre signes, m positif ou négatif) ; à créer, O19a : l'équation.
20. Résoudre par le calcul f(x) = k ou f(x) < k
    - M'entraîner : `d49de3f3`, `aeaff491`, O20a.
    - Me tester : `d49de3f3` (équation) ; à créer, O20a : l'inéquation avec m négatif, où le sens de l'inégalité change.
21. Résoudre un problème concret
    - M'entraîner : `2d014bcb`, O21a, O21b.
    - Me tester, à créer, une seule question, sans étapes : O21a, une équation (à quel moment… ?) ; O21b, une
      inéquation, réponse entière (combien au plus… ?).

- Pas dans « Me tester » : `7c0ee046` et `272665a9` (choix faciles à deviner ou question inverse), `6670b161` (choix), `aeaff491`
  (m positif une fois sur deux), `2d014bcb` (étapes données).
- Pas pris : `bba95c2d` (tableaux de signes en images : chapitre « tableaux de signes »).

**Boucle while en Python : validé par David le 2026-12-30.** 4 modèles à créer.

22. Trouver le résultat d'une boucle while
    - M'entraîner : `3cacefc5`, `7c711c94`, O22a, O22b.
    - Me tester, à créer : O22a, la valeur d'une variable à la fin (la grandeur augmente ou diminue) ; O22b, le nombre de
      tours de boucle, y compris zéro.
23. Écrire une boucle while
    - M'entraîner : `5a0a2ea8`, `a7917d8c`, O23a, O23b.
    - Me tester, à créer, seule la ligne `def` est donnée : O23a, compter les étapes jusqu'à dépasser un seuil ; O23b, une
      grandeur qui diminue, renvoyer sa dernière valeur.

- `7c711c94`, `5a0a2ea8` et `a7917d8c` servent déjà dans « notion de fonction » (n° 25 et 26) : seulement pour s'entraîner ici.
- Pas pris : `6a656dff` et `e4784c78` (une variation avec `while` parmi d'autres) ; `bcc687bb`, `2806f748`, `66cd841d`,
  `76ada660`, `92efdd46` (autres notions) ; `d01cf16b` (approfondissement).

## Étape 3 : les modèles (écrits le 2026-12-30)

- Scripts : `docs/wip/questions/objectifs-2de-variations/` (`socle.py`, `g1.py` à `g5.py`, `essai.sh`, `essai-python.ts`).
- Contrôles : specs vertes, 0 problème à la sonde des courbes, simulation de création verte.
- Les 112 variations regardées au format iPhone, énoncé et début du corrigé (la photo coupe les corrigés longs).
- O23a et O23b n'ont pas de specs : 30 programmes joués dans le navigateur (6 solutions, 6 variantes justes, 18 programmes
  faux), 30 verdicts attendus.
- Un tableau de variations à quatre valeurs se fait défiler sur téléphone (dernière colonne cachée au départ).
