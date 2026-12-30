---
title: Objectifs de « Comparer deux séries : moyenne, médiane, dispersion » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Comparer deux séries : moyenne, médiane, dispersion » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : étape 3 finie, 49 modèles publiés par David le 2026-12-30. Étape 4 : fichier des objectifs généré
  (`scripts/objectifs/chapitres/2-statistiques.json`, 25 objectifs, 65 modèles, section « Les exercices »), simulation verte.
- **En attente de David** : après le merge, écrire les objectifs depuis le dépôt principal :
  `pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/2-statistiques.json --publier`.
- **Prochaine action** : contrôler en base, puis étape 5, demander à David le retrait des 9 séries de `seriesRemplacees`
  (Applications, Problèmes, Algorithmes ; tous leurs modèles restent dans un objectif ou un Bilan, sauf `f77e86cf`, remplacé
  par les modèles neufs des objectifs 24 et 25). Les ôter alors de `scripts/series/chapitres/2-statistiques.json`.
- **Ne plus lancer g1.py à g6.py ni publies.py** : ils effaceraient les ids ; corriger le JSON.
- **Vu à l'écran** (format iPhone) : tous les énoncés, un tirage ; largeur des corrections, 8 tirages, 54 modèles, 0 trop
  large. Pas toutes les corrections lues à l'écran.
- **Pièges** : `4ce02817` sert aussi en 1re techno ; les modèles de 3e et de 4e (médiane, quartiles, boîtes) servent aux
  chapitres de ces niveaux : créer à côté, jamais découper sur place. Graphique de statistiques dans une proposition de choix :
  coupé à droite sur téléphone ; les mettre dans l'énoncé, « Graphique 1, 2, 3 » (O12a, O12b). `77305937` (histogramme à classes inégales) : le BO
  de 2de se limite aux classes de même amplitude.
- **Worktree / branche** : `../ubumaths-wt-objectifs-2de-statistiques`, `feat/objectifs-2de-statistiques-suite`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre en 2de : `ed666574-7068-4e80-bc6e-d5007aea392a`, en brouillon, aucune classe liée, aucun
  document, aucun objectif, 22 séries. Section « Les exercices » présente.
- 16 points du programme, tous attendus, aucun approfondissement.
- Séries : [`2-statistiques.json`](../../scripts/series/chapitres/2-statistiques.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

Les révisions de 4e et de 3e (calculer une moyenne pondérée, une médiane, des quartiles) restent hors des objectifs, dans la
série « Préparation ».

**Moyenne et médiane d'une série qui change**

1. Calculer la nouvelle moyenne quand toutes les valeurs subissent la même transformation
2. Calculer la moyenne après l'ajout ou le retrait d'une valeur
3. Trouver la valeur à ajouter pour obtenir une moyenne donnée
4. Trouver la médiane après l'ajout ou le retrait d'une valeur
5. Dire si la moyenne ou la médiane augmente, diminue ou ne change pas quand on modifie la série

**Quartiles et écart type**

6. Dire ce que signifie un quartile
7. Calculer un écart interquartile
8. Calculer l'écart type d'une série
9. Trouver laquelle de deux séries a le plus grand écart type

**Représenter une série regroupée en classes**

10. Lire un histogramme
11. Calculer des fréquences cumulées croissantes
12. Reconnaître l'histogramme ou le polygone des fréquences cumulées d'une série
13. Lire un pourcentage sur un polygone des fréquences cumulées
14. Lire la médiane et les quartiles sur un polygone des fréquences cumulées

**Moyenne et médiane d'une série regroupée en classes**

15. Calculer la moyenne quand je connais la moyenne et l'effectif de chaque classe
16. Calculer la moyenne quand les valeurs sont réparties uniformément dans chaque classe
17. Trouver la classe médiane
18. Estimer la médiane dans la classe médiane

**Comparer deux séries**

19. Choisir les indicateurs qui répondent à une question sur deux séries
20. Comparer deux séries avec la moyenne et l'écart type
21. Comparer deux séries avec la médiane et l'écart interquartile
22. Comparer deux séries avec leurs boîtes à moustaches
23. Comparer deux séries avec leurs histogrammes ou leurs polygones

**Moyenne et écart type avec Python**

24. Dire ce que calcule une fonction Python : moyenne, écart type ou autre
25. Trouver la valeur renvoyée par une fonction qui calcule une moyenne ou un écart type

### Points du programme

| Objectifs  | Points (2-)      |
| ---------- | ---------------- |
| 1          | 369              |
| 2, 3       | 371              |
| 4          | 479              |
| 5          | 371, 479         |
| 6          | 402              |
| 7, 21      | 483              |
| 8, 9       | 370              |
| 10         | 372              |
| 11, 13, 14 | 480              |
| 12         | 372, 480         |
| 15         | 380              |
| 16         | 481              |
| 17         | 381              |
| 18         | 482              |
| 19         | 382, 483 (choix) |
| 20         | 382              |
| 22, 23     | 484              |
| 24, 25     | 233, 417         |

Les 16 points sont couverts.

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Moyenne et médiane d'une série qui change : validé par David le 2026-12-30.** 12 modèles à créer.

1. Même transformation pour toutes les valeurs
   - M'entraîner : `ba0925ce`, et les trois modèles neufs.
   - Me tester, à créer : un même nombre ajouté ou retiré ; toutes les valeurs multipliées, ou changées d'un même
     pourcentage ; les deux à la suite (1,8x + 32).
2. Moyenne après un ajout ou un retrait
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : après un ajout ; après un retrait (erreurs : ancien effectif, moyenne des deux nombres).
3. Valeur à ajouter pour une moyenne donnée
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : la série est écrite ; seuls la moyenne et l'effectif sont donnés.
4. Médiane après un ajout ou un retrait
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : la nouvelle série a un nombre pair de valeurs ; un nombre impair (erreurs : série non rangée,
     ancienne médiane).
5. Augmente, diminue ou ne change pas
   - M'entraîner : les trois modèles neufs.
   - Me tester, à créer : la moyenne ; la médiane ; les deux à la fois, quand seule une valeur extrême change.

Écartés, car un paquet prend un modèle avec toutes ses variations : `a4de4154` (mêle 2, 3 et 5), `3c411c3b` (mêle 4, 5 et une
question ouverte), `410c104b` (mêle 2, 4 et 5, niveau 4e), `7bb351d0` (mêle 3 et 15, niveau 4e), `8a679d73` (méthodes mêlées).
Ils restent dans les séries qui les tirent. `ba0925ce` sert aussi en Terminale complémentaire : ne pas y toucher.

**Quartiles et écart type : validé par David le 2026-12-30.** 9 modèles à créer.

6. Ce que signifie un quartile
   - M'entraîner : `82ba1365`, `8d89ae4e`, et les deux modèles neufs.
   - Me tester, à créer : choisir la phrase juste, en situation (Q1 ou Q3, « inférieures » ou « supérieures ») ; donner le
     nombre minimal de valeurs concernées.
7. Écart interquartile
   - M'entraîner : `fd34227a`, et les deux modèles neufs.
   - Me tester, à créer : minimum, quartiles, médiane et maximum donnés (erreurs : étendue, Q3 − médiane) ; série donnée par
     un tableau d'effectifs, quartiles à trouver.
8. Écart type
   - M'entraîner : un modèle neuf pas à pas (moyenne, carrés des écarts, leur moyenne, racine), et les deux modèles neufs.
   - Me tester, à créer : une petite série écrite, moyenne non donnée ; un tableau d'effectifs, résultat à arrondir.
9. Le plus grand écart type
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : deux séries écrites (dont : plus grandes valeurs mais moins dispersées, et séries décalées de même
     écart type) ; deux diagrammes en barres.

Sans `2` dans leurs niveaux : `8d89ae4e`, `fd34227a` (3e).

Écartés : `ef92701a` (mêle 8 et 9), `6b2b7055` (mêle 7 et 21 ; à revoir au groupe « Comparer deux séries »).

**Représenter une série regroupée en classes : validé par David le 2026-12-30.** 10 modèles à créer, et un coup de pouce à
ajouter à `7ca1d2da`, qui ne sert que dans ce chapitre.

10. Lire un histogramme
    - M'entraîner : `7ca1d2da`, et le modèle neuf.
    - Me tester : `7ca1d2da` ; à créer : l'effectif de plusieurs classes (« moins de », « au moins »).
11. Fréquences cumulées croissantes
    - M'entraîner : `6acde723`, et les deux modèles neufs.
    - Me tester, à créer : à partir des fréquences ; à partir des effectifs (cumuler, puis diviser par le total).
12. Reconnaître l'histogramme ou le polygone
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : le tableau est donné, choisir l'histogramme parmi trois ; choisir le polygone parmi trois.
13. Lire un pourcentage sur un polygone
    - M'entraîner : les trois modèles neufs.
    - Me tester, à créer : « moins de » (lecture directe) ; « au moins » (complément à 100) ; entre deux valeurs
      (différence).
14. Lire la médiane et les quartiles sur un polygone
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : la médiane ; un quartile (erreurs : fréquence donnée au lieu de la valeur, quartiles échangés).

Sans `2` dans ses niveaux : `6acde723` (3e).

Écartés : `7a56029d` (mêle 13, 14 et l'écart interquartile), `d1053c70` (mêle 10, 16, 17 et 18), `77305937` (classes
d'amplitudes différentes, hors du programme de 2de).

**Moyenne et médiane d'une série regroupée en classes : validé par David le 2026-12-30.** 4 modèles à créer. Quatre modèles
publiés à retoucher sans changer les questions, car ils ne servent que dans ce chapitre : un coup de pouce pour `03d8f171`,
`90e2e7d8`, `b7c71958` et `8d94fd69` ; tableau remis en colonne pour les trois derniers (cinq classes en largeur, coupées sur
téléphone).

15. Moyenne à partir des moyennes des classes
    - M'entraîner : `03d8f171`, et un modèle neuf (deux groupes d'effectifs différents, seulement ici).
    - Me tester : `03d8f171`.
16. Moyenne avec les centres des classes
    - M'entraîner : `90e2e7d8`, et le modèle neuf.
    - Me tester : `90e2e7d8` ; à créer : la série est donnée par un histogramme.
17. Classe médiane
    - M'entraîner : `b7c71958`, et le modèle neuf.
    - Me tester : `b7c71958` ; à créer : la classe médiane n'est ni celle du plus grand effectif, ni celle du milieu.
18. Estimer la médiane
    - M'entraîner : `8d94fd69`, `1e52357e`, et le modèle neuf.
    - Me tester : `8d94fd69` (classe médiane donnée) ; à créer : classe médiane à trouver d'abord.

Écartés : `87b78c87` (méthodes mêlées), `d1053c70` (mêle 10, 16, 17 et 18).

**Comparer deux séries : validé par David le 2026-12-30.** 10 modèles à créer.

19. Choisir les indicateurs
    - M'entraîner : `0fee9472`, et les deux modèles neufs.
    - Me tester, à créer, mêmes choix à chaque question : niveau ou régularité (moyenne ou écart type) ; quel couple quand
      quelques valeurs sont très grandes.
20. Avec la moyenne et l'écart type
    - M'entraîner : `893eb3cd`, et les deux modèles neufs.
    - Me tester, à créer : choisir la phrase juste sur le niveau et la régularité ; le meilleur est le plus petit (temps de
      course).
21. Avec la médiane et l'écart interquartile
    - M'entraîner : `6b2b7055`, et les deux modèles neufs.
    - Me tester, à créer : la série la plus dispersée, écarts à calculer (le plus grand Q3 trompe) ; choisir la phrase juste.
22. Avec les boîtes à moustaches
    - M'entraîner : `b73677c8`, et les deux modèles neufs.
    - Me tester, à créer : médiane et écart interquartile lus ; pourcentage d'une série situé par rapport à un repère de
      l'autre.
23. Avec les histogrammes ou les polygones
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : deux histogrammes (la plus dispersée, la plus élevée) ; deux polygones (médianes, pourcentage sous
      une valeur).

`893eb3cd` a une variation sur trois de l'objectif 9, `6b2b7055` une sur trois de l'objectif 7 : seulement pour s'entraîner.

Écartés : `72351dea` et `983abcaf` (problèmes à plusieurs questions, restent dans leurs séries), `3afa8d97` et `fc2b95ec` (4e,
sur l'étendue).

**Moyenne et écart type avec Python : validé par David le 2026-12-30.** 4 modèles à créer. Pas de liste dans les programmes
(le programme n'en exige aucune connaissance).

24. Dire ce que calcule une fonction
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : moyenne, somme ou moyenne avec coefficients ; écart type, son carré ou moyenne.
25. Trouver la valeur renvoyée
    - M'entraîner : `4ce02817`, et les deux modèles neufs.
    - Me tester, à créer : une fonction qui calcule une moyenne ; une fonction qui calcule un écart type.

`4ce02817` a une variation sur trois de l'objectif 24 : seulement pour s'entraîner. Écarté : `f77e86cf` (moitié 24, moitié 25).
Les deux restent dans la série « Algorithmes ».

**Total : 49 modèles à créer, 5 modèles publiés à retoucher.**
