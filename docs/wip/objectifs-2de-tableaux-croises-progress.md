---
title: Objectifs de « Croiser deux caractères : les tableaux croisés » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Croiser deux caractères : les tableaux croisés » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 10 modèles neufs publiés (2026-12-30) ; fichier des 12 objectifs simulé sans refus.
- **Prochaine action** : PR du fichier mergée → David écrit les objectifs, vérifier en base, puis retrait des séries.
- **En attente de David** : lancer `creer-objectifs-chapitre.ts --publier` ; accord sur les 5 séries à retirer.
- **Pièges** : les modèles de 2de servent aussi en 1re générale (objectifs et séries de `1gen-ajustement`), et ceux de 1re
  générale dans les séries de 2de : ne rien découper sur place. Une autre session tient `2de-probabilites` (probabilités
  dans un tableau croisé) : ne pas toucher à ses modèles.
- **Worktree** : `../ubumaths-wt-objectifs-2de-tableaux-croises`, branche `feat/objectifs-2de-tableaux-croises-fichier`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[ajustement, 1re générale](../archive/wip/objectifs-1gen-ajustement-progress.md), groupes A et B.

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre de 2de sur ce sujet, d'après les titres : `2bd7ed41-9e2d-4a0f-af85-c648ecf52208`, en brouillon,
  aucune classe liée, aucun document, aucun objectif, 15 séries. Section « Les exercices » présente.
- 9 points du programme : 7 attendus, 2 approfondissements (2-387 et 2-388, les deux exemples d'algorithme).
- Séries : [`2-tableaux-croises.json`](../../scripts/series/chapitres/2-tableaux-croises.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Le tableau croisé**

1. Lire un effectif ou un total dans un tableau croisé
2. Compter les individus qui vérifient une condition avec « et », « ou », « non »
3. Construire un tableau croisé à partir d'une liste d'individus
4. Compléter un tableau croisé à l'aide des totaux
5. Compléter un tableau croisé à l'aide d'une fréquence
6. Construire un tableau croisé à partir d'un texte

**Fréquences marginales et conditionnelles**

7. Dire par quel effectif diviser pour calculer la fréquence décrite par une phrase
8. Calculer une fréquence marginale (une part de toute la population)
9. Calculer une fréquence conditionnelle (une part d'un seul groupe)
10. Choisir la phrase qui décrit correctement une fréquence
11. Choisir les fréquences qui permettent de comparer deux groupes
12. Comparer deux groupes à partir d'un tableau croisé

### Points du programme

| Point (2-)                                          | Objectifs     |
| --------------------------------------------------- | ------------- |
| 383 tableau croisé d'effectifs                      | 1, 2, 3       |
| 386 compléter par les effectifs                     | 4, 6          |
| 487 compléter avec des fréquences conditionnelles   | 5, 6          |
| 384 fréquence conditionnelle                        | 7, 10, 11     |
| 485 fréquence marginale                             | 7, 10         |
| 385 calculer des fréquences conditionnelles         | 9, 12         |
| 486 calculer des fréquences marginales              | 8             |
| 387, 388 algorithmes en Python (approfondissements) | aucun, exprès |

## Étape 2 : les deux paquets

Ids courts. * = le modèle n'a pas le niveau `2` (1re générale ou 1re techno), pris tel quel. Les modèles neufs vont dans les deux
paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Le tableau croisé : validé par David le 2026-12-30.** 6 modèles à créer.

1. Lire un effectif ou un total
   - M'entraîner : `eb0dcd85`, `9790fed2`_, `7119b414`_.
   - Me tester : une case, `9790fed2`* ; le total d'une catégorie, tableau sans totaux, `7119b414`*.
2. Compter avec « et », « ou », « non »
   - M'entraîner : `6fc7ef68`, et les trois modèles neufs.
   - Me tester, à créer : « ou » (erreur : case commune comptée deux fois) ; « et … ne … pas » ; « ni … ni ».
3. Construire à partir d'une liste d'individus
   - M'entraîner et me tester : `2405ca31`* (un seul type de question).
4. Compléter à l'aide des totaux
   - M'entraîner : `6543f7c7`, `89e928a4`, `db0a9e2b`_, `18b53636`_.
   - Me tester : une seule case manque par ligne, `db0a9e2b`* ; il faut commencer par une colonne, `18b53636`*.
5. Compléter à l'aide d'une fréquence
   - M'entraîner : `b6ab5599`, `bb4cde4e`_, `4b6917bf`_, et le modèle neuf.
   - Me tester : pourcentage d'un groupe, `bb4cde4e`* ; pourcentage de l'ensemble, `4b6917bf`* ; à créer : le pourcentage et
     l'effectif de la case sont donnés, trouver l'effectif du groupe.
6. Construire à partir d'un texte
   - M'entraîner : `d4e19afb` (sa dernière question relève du n° 9), et les deux modèles neufs.
   - Me tester, à créer : le texte donne des effectifs ; le texte donne un pourcentage pour chaque groupe.

Écarté : `23ceafb0` (finit par une probabilité, sert au chapitre de probabilités).

**Fréquences marginales et conditionnelles : validé par David le 2026-12-30.** 4 modèles à créer.

7. Par quel effectif diviser
   - M'entraîner : `493cd55b`, `0757d69d`*, et les deux modèles neufs.
   - Me tester, à créer, mêmes choix : la phrase porte sur un seul groupe (« les filles représentent 45 % des internes ») ;
     elle porte sur toute la population (« 8 % des élèves sont des filles internes »).
8. Fréquence marginale
   - M'entraîner : `d64946e4`, `62105594`.
   - Me tester : `62105594` (un seul type de question).
9. Fréquence conditionnelle
   - M'entraîner : `ba16b4f4`, `ed96107e`, `da6cc44d`_, `51fb2b84`_.
   - Me tester : le groupe est une ligne, `da6cc44d`* ; une colonne, `51fb2b84`*.
10. Choisir la phrase qui décrit une fréquence
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer, tableau et calcul donnés, mêmes choix : le calcul divise par l'effectif d'un groupe ; il divise par
      l'effectif total.
11. Choisir les fréquences pour comparer deux groupes
    - M'entraîner et me tester : `f60a9ce4`* (un seul type de question).
12. Comparer deux groupes
    - M'entraîner : `b08b60c8`_, `3aa81edd`_, `89c00d7b`.
    - Me tester : groupes en lignes, `b08b60c8`* ; en colonnes, `3aa81edd`*.

`89c00d7b` : la conclusion est toujours « protège », donc seulement pour s'entraîner. Écartés : `9aef163b` et `bb9b2cc5`* (vrai ou
faux de cours), `9bedbaf4`* (diagrammes), `2745226e` et `77d6fedc` (probabilités, chapitre voisin).

**Total : 10 modèles à créer.**

## Étape 3 : les modèles neufs (2026-12-30)

Dossiers `scripts/questions/2de-objectifs-tableaux-croises-effectifs/` (6) et `…-frequences/` (4), écrits par `g1.py` et
`g2.py` ([dossier](questions/objectifs-2de-tableaux-croises/)). Ne plus relancer ces scripts une fois les `id` écrits.

- Specs vertes, simulation de création : 10 à créer, 0 refus.
- Essai en base locale : les 34 variations vues au format iPhone, énoncé et correction ; aucune formule ni tableau trop large.
- Guillemets liés à leur mot par une espace insécable (`commun.py`) : le « » » passait seul à la ligne sur téléphone.
- Défaut trouvé dans deux modèles publiés de 1re générale (`da6cc44d`, `51fb2b84`) : inscrit au registre des écarts.

## Étape 4 : les objectifs, et les séries en double

Fichier [`2-tableaux-croises.json`](../../scripts/objectifs/chapitres/2-tableaux-croises.json) : 12 objectifs, 35 modèles, 0 refus.

Séries que les objectifs remplacent, retrait à valider par David : les 3 Applications et les 2 Problèmes. Un seul de leurs
modèles n'est dans aucun objectif : `9bedbaf4` (diagrammes), dans « Comparer deux groupes · Problèmes ». Restent 10 séries.
