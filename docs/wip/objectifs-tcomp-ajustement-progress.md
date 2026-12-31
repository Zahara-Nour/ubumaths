---
title: Objectifs de « Chercher une loi dans un nuage de points » (Tle complémentaire, ajustement)
date: 2026-12-30
status: en cours
---

# Chantier `objectifs-tcomp-ajustement`

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 24 objectifs écrits en prod par David le 2026-12-31 (#4928), « conformes » à la relecture.
- **Prochaine action** : PR du fichier des séries mergée → David lance `retirer-series-remplacees.ts --publier`, vérifier (20
  séries restent), puis étape 6 : `objectifs-lots.md`, journal archivé.
- **En attente de David** : le retrait des 9 séries en prod, après le merge (accord donné le 2026-12-31).
- **Pièges** : beaucoup de modèles servent aussi en `1_GEN`, `1_TECHNO` ou `T_TECHNO` : ne pas les modifier sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-ajustement`, branche `feat/objectifs-tcomp-ajustement-retrait`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[ajustement affine, 1re générale](../archive/wip/objectifs-1gen-ajustement-progress.md).

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre du sujet en Tle complémentaire, d'après les titres :
  `032b7a56-c274-4140-8dec-555f481c11e1`, brouillon, 0 classe liée, 0 document, 0 fiche, 0 exercice, 0 objectif, 29 séries.
- 13 points reliés : 10 attendus (TCOMP-319 à 328), 3 approfondissements (202 déciles, 331 rapport interdécile,
  329 démonstration de la droite des moindres carrés).
- Séries : [`T_COMP-ajustement.json`](../../scripts/series/chapitres/T_COMP-ajustement.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**A. Le nuage de points**

1. Représenter des données par un nuage de points
2. Lire une information sur un nuage de points
3. Décider si on peut ajuster un nuage par une droite
4. Calculer les coordonnées du point moyen d'un nuage

**B. La corrélation**

5. Déterminer un coefficient de corrélation à partir d'un tableau de données
6. Associer un nuage de points à son coefficient de corrélation
7. Interpréter un coefficient de corrélation
8. Distinguer une corrélation d'un lien de cause à effet

**C. La droite des moindres carrés**

9. Calculer la somme des carrés des écarts entre un nuage et une droite
10. Choisir, parmi plusieurs droites, la meilleure au sens des moindres carrés
11. Déterminer l'équation de la droite des moindres carrés
12. Déterminer l'équation d'une droite d'ajustement qui passe par le point moyen
13. Interpréter les coefficients d'une droite d'ajustement

**D. Prévoir avec une droite**

14. Estimer une valeur à l'aide d'une droite d'ajustement
15. Déterminer quand une valeur sera atteinte ou dépassée
16. Reconnaître une interpolation ou une extrapolation
17. Dire si une estimation est fiable
18. Déterminer un ajustement affine, puis l'utiliser pour prévoir

**E. Le changement de variable**

19. Choisir le changement de variable qui permet un ajustement par une droite
20. Calculer les valeurs de la nouvelle variable, comme z = ln(y)
21. Exprimer y en fonction de x à partir d'un ajustement de ln(y)
22. Estimer une valeur à l'aide d'un ajustement obtenu par changement de variable
23. Déterminer quand une valeur sera atteinte ou dépassée avec un ajustement exponentiel
24. Déterminer un ajustement exponentiel à partir de données, puis l'utiliser pour prévoir

### Points du programme et objectifs

| Point                                 | Objectifs        |
| ------------------------------------- | ---------------- |
| TCOMP-319, 325 nuage de points        | 1, 2, 3          |
| TCOMP-320, 326 point moyen            | 4, 12            |
| TCOMP-321 ajustement affine           | 3, 9 à 13        |
| TCOMP-322 coefficient de corrélation  | 5 à 8            |
| TCOMP-323 changement de variable      | 19 à 24          |
| TCOMP-324, 328 interpoler, extrapoler | 14 à 18, 22 à 24 |
| TCOMP-327 droite de régression        | 11, 18, 24       |

Les 10 points attendus ont chacun au moins un objectif. Sans objectif, car ce sont des approfondissements : déciles (202),
rapport interdécile (331), démonstration des moindres carrés (329). Leurs séries restent.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1 ; ids courts.

**A. Le nuage de points : validé par David le 2026-12-30**, les quatre modèles de 1re générale compris. Rien à créer, aucun coup de pouce à ajouter.

1. Représenter des données par un nuage de points
   - M'entraîner et me tester : `f3cb0c7a` (un seul type de question).
2. Lire une information sur un nuage de points
   - M'entraîner et me tester : lire une valeur, `efd73064` ; compter les points qui vérifient une condition, `a14338e2`.
3. Décider si on peut ajuster un nuage par une droite
   - M'entraîner et me tester : `749d623c` (trois cas : droite, courbe, points dispersés).
4. Calculer les coordonnées du point moyen d'un nuage
   - M'entraîner et me tester : données en tableau, `1c65d58e` ; données à lire sur le nuage, `811c984b`.

`grades` sans `T_COMP` : `efd73064`, `a14338e2`, `749d623c`, `811c984b` (tous `1_GEN`). Dans aucun paquet : `7461bb44` (mélange
les n° 2 et 3) et `4f328c8c` (sa v2, trouver b, relève du n° 12) ; ils restent dans leurs séries.

**B. La corrélation : validé par David le 2026-12-30**, coups de pouce compris. 5 à créer. Les modèles existants sont tous en `T_COMP`.

5. Déterminer un coefficient de corrélation à partir d'un tableau de données
   - M'entraîner et me tester, **1 à créer** : tableau en colonne, r à la calculatrice, arrondi au centième. Erreurs prévues : signe
     oublié, r² donné à la place de r.
6. Associer un nuage de points à son coefficient de corrélation
   - M'entraîner : `a6cc7712` et le modèle neuf ci-dessous, avec indice.
   - Me tester, **1 à créer** : un nuage, toujours les cinq mêmes valeurs au choix (proches de −1, −0,6, 0, 0,6 et 1).
7. Interpréter un coefficient de corrélation
   - M'entraîner : `860f59fc` et les deux modèles neufs ci-dessous, avec indice.
   - Me tester, **2 à créer** : ce que r dit du nuage (droite qui monte, droite qui descend, pas de droite) ; parmi plusieurs
     séries, laquelle s'ajuste le mieux par une droite (piège : −0,97 est meilleur que 0,8).
8. Distinguer une corrélation d'un lien de cause à effet
   - M'entraîner : `c8ab29ff` et le modèle neuf ci-dessous, avec indice.
   - Me tester, **1 à créer** : une situation et son r, cocher toutes les affirmations justifiées.

Un coup de pouce à ajouter : `a6cc7712`, `860f59fc`. Pas dans « Me tester » : `860f59fc` (deux cas seulement), `c8ab29ff` (la
bonne réponse se reconnait à sa forme). Dans aucun paquet : `a7bd6deb` (Cours).

**C. La droite des moindres carrés : validé par David le 2026-12-30.** 3 à créer, aucun coup de pouce à ajouter.

9. Calculer la somme des carrés des écarts entre un nuage et une droite
   - M'entraîner et me tester, **1 à créer** : trois ou quatre points en tableau et l'équation d'une droite. Erreurs prévues : écarts
     sans carré, écarts horizontaux, somme divisée par le nombre de points.
10. Choisir, parmi plusieurs droites, la meilleure au sens des moindres carrés
    - M'entraîner et me tester, **1 à créer** : une série et deux droites, l'élève écrit les deux sommes puis choisit (sinon une
      chance sur deux).
11. Déterminer l'équation de la droite des moindres carrés
    - M'entraîner : `e65efb64` (affichage de la calculatrice, tableur, calcul guidé) et le modèle neuf ci-dessous, avec indice.
    - Me tester, **1 à créer** : un tableau de données, a et b arrondis au centième, par n'importe quelle méthode.
12. Déterminer l'équation d'une droite d'ajustement qui passe par le point moyen
    - M'entraîner et me tester : point moyen donné, `b77b1738` ; point moyen à calculer, `4d16a1fa`.
13. Interpréter les coefficients d'une droite d'ajustement
    - M'entraîner : `49fac266`.
    - Me tester : que signifie a, `6c84d34c` ; que signifie b, `3f955032`.

`grades` sans `T_COMP` : `b77b1738`, `4d16a1fa`, `6c84d34c`, `3f955032` (`1_GEN`). Dans aucun paquet : `f88cc70d` et `43f1fd84`
(`T_TECHNO`, mélangent calcul, Python et tableur), `48e2e682` (Cours), `726c15b3` (Méthodes), `582f94b1` (démonstration).

**D. Prévoir avec une droite : validé par David le 2026-12-30.** 1 à créer, aucun coup de pouce à ajouter.

14. Estimer une valeur à l'aide d'une droite d'ajustement
    - M'entraîner et me tester : valeur de x donnée, `aacc47ec` ; année donnée, il faut trouver son rang, `5bf714b2`.
15. Déterminer quand une valeur sera atteinte ou dépassée
    - M'entraîner : `ffabe2ce`, `38e54400`, `f074d648`.
    - Me tester : quantité qui augmente, `38e54400` ; quantité qui diminue, `f074d648`.
16. Reconnaître une interpolation ou une extrapolation
    - M'entraîner : `ef8ade24`, `d75c5a72`.
    - Me tester : `d75c5a72` (cocher toutes les extrapolations).
17. Dire si une estimation est fiable
    - M'entraîner et me tester : `6eda9168` (trois cas : fiable, trop loin des valeurs observées, points loin de la droite).
18. Déterminer un ajustement affine, puis l'utiliser pour prévoir
    - M'entraîner : `a7b9e4c7` (droite de coefficient donné) et le modèle neuf ci-dessous, avec indice.
    - Me tester, **1 à créer** : un relevé sur plusieurs années, trouver la droite des moindres carrés, puis estimer une année.

`grades` sans `T_COMP` : `aacc47ec`, `5bf714b2`, `38e54400`, `f074d648`, `d75c5a72`, `6eda9168`, `a7b9e4c7` (`1_GEN`). Dans aucun
paquet : `814ef673` (droite de Mayer, hors programme de Tle complémentaire), `a573d517` (mélange les n° 14 et 15),
`387e71e4` (Méthodes).

**E. Le changement de variable : validé par David le 2026-12-30.** 9 à créer (18 en tout, groupes A à E), aucun coup de
pouce à ajouter.

19. Choisir le changement de variable qui permet un ajustement par une droite
    - M'entraîner et me tester, **2 à créer**, mêmes choix (z = ln(y), t = x², z = 1/y) : à partir des nuages ; à partir des
      coefficients de corrélation.
20. Calculer les valeurs de la nouvelle variable, comme z = ln(y)
    - M'entraîner et me tester, **1 à créer** : tableau à compléter, avec z = ln(y), t = x² ou z = 1/y. Erreur prévue :
      transformer x à la place de y, ou l'inverse.
21. Exprimer y en fonction de x à partir d'un ajustement de ln(y)
    - M'entraîner : `86acff60` et le modèle neuf ci-dessous, avec indice.
    - Me tester, **1 à créer** : de z = ax + b à y = k e^(ax). Erreurs prévues : k = b, k = ln(b).
22. Estimer une valeur à l'aide d'un ajustement obtenu par changement de variable
    - M'entraîner et me tester, **2 à créer**, même énoncé : z = ln(y) ; t = x² ou z = 1/y. Erreur prévue : donner z au lieu de y.
23. Déterminer quand une valeur sera atteinte ou dépassée avec un ajustement exponentiel
    - M'entraîner et me tester, **2 à créer**, même énoncé : quantité qui augmente ; quantité qui diminue (le sens de
      l'inégalité change).
24. Déterminer un ajustement exponentiel à partir de données, puis l'utiliser pour prévoir
    - M'entraîner et me tester, **1 à créer** : relevé en tableau, droite de ln(y) en x à la calculatrice, puis estimation.

Dans aucun paquet : `17f35a67` (mélange les n° 20 à 23), `50bf587d`, `68ee10e5`, `80850db7`, `007822c5` (`T_TECHNO`, logarithme décimal),
`3f34d4f1` (Cours), `5f6f1bb6` (Méthodes).

## Étape 3 : les modèles (écrits le 2026-12-30)

- Dossiers `scripts/questions/tcomp-objectifs-ajustement-{correlation,droite,variable}` : 5, 4 et 9 modèles, générés par
  `docs/wip/questions/objectifs-tcomp-ajustement/g1.py`, `g2.py`, `g3.py` (contrôle : `tour.sh <n> <dossier>`).
- Une fois les `id` de prod écrits dans les JSON, ne plus relancer ces scripts : ils les effaceraient.
- Contrôles : 18 verdicts « importable », simulation de création sans refus, essai en base locale, 60 variations sur 60
  photographiées (énoncé et correction) et relues, 144 mesures de largeur sans débordement.
- `tcomp-objectifs-ajustement-publies` : les deux modèles publiés, exportés de la prod, avec leur coup de pouce
  (`coups-de-pouce.py`). Pas encore appliqué en prod.
- Étape 5, à proposer : `gen-objectifs.mts` met dans `seriesRemplacees` les 9 séries Applications et Problèmes, sauf celles des
  déciles et du rapport interdécile (approfondissements sans objectif, elles restent).
- Migrations `20261231000414` et `20261231000417` : données de contenu seulement, schéma et accès inchangés.

## Étape 5 : séries retirées (validé par David le 2026-12-31)

Les 9 séries Applications et Problèmes, rattachées à ce seul chapitre, sans classe ni évaluation. Neuf de leurs modèles ne sont
dans aucun objectif, mais restent chacun dans un Bilan : `7461bb44`, `4f328c8c`, `43f1fd84`, `f88cc70d`, `a573d517`, `17f35a67`,
`80850db7`, `68ee10e5`, `007822c5`.
