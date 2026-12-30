---
title: Objectifs de « Décrire une droite par un calcul : les équations de droites » (2de)
date: 2026-12-30
status: en cours (étape 3, relecture)
---

# Objectifs du chapitre « Décrire une droite par un calcul : les équations de droites » (2de)

## Reprendre ici

- **État** : étapes 1 et 2 validées par David le 2026-12-30. Étape 3 : les 65 modèles sont écrits (`scripts/questions/2de-objectifs-droites-*/`,
  générateurs `docs/wip/questions/objectifs-2de-droites/g1.py` à `g6.py`), contrôles verts, chaque variation vue en largeur de téléphone.
- **Brouillons** : les 65 créés en prod le 2026-12-30, rangés et tagués (PR #4887, migration appliquée et contrôlée en prod).
  Simulation de `publier-lot.ts` verte pour les six dossiers.
- **Fichier d'objectifs** : `scripts/objectifs/chapitres/2-droites.json` écrit (28 objectifs, 7 séries remplacées, déjà ôtées de
  `scripts/series/chapitres/2-droites.json`) ; seuls refus de la simulation, les 65 modèles non publiés.
- **En attente de David** : la relecture dans `/dev/modeles?statut=draft&noeud=` suivi de `2~41a2f42a-5052-4826-bc3b-b67fab9c83a3`
  (60 modèles), `2~e3f91bf9-e5d6-4edd-821c-ab6f973b7476` (3, parmi 14), `2~5fed3dde-0161-484e-9f71-97a74d00bf8d` (2).
- **Prochaine action** : corriger ses retours, puis il publie les six lots, les objectifs, et donne son accord au retrait des séries.
- **Après les ids** : ne plus relancer les générateurs (ils effacent l'`id`), corriger le JSON.
- **Pièges** : le chapitre `2de-vecteurs` (autre session) a déjà « Dire si trois points sont alignés », « Dire si deux droites
  sont parallèles » (par les vecteurs) et « Trouver une coordonnée pour que… » : ne pas toucher ses modèles.
- **Worktree** : `../ubumaths-wt-objectifs-2de-droites`, branche `feat/objectifs-2de-droites-relecture`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre sur ce sujet : `468e3166-e709-4c7e-b4bb-65d96d25670f`, en brouillon, aucune classe liée,
  22 séries, aucun document, aucun objectif. « Lire une droite : les fonctions affines » (`112d8ebb`) est de 3e.
- 21 points du programme : 17 attendus, 4 approfondissements (2-321 à 2-324).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Vecteur directeur et pente**

1. Reconnaître les vecteurs directeurs d'une droite
2. Lire un vecteur directeur d'une droite sur un graphique
3. Calculer la pente d'une droite passant par deux points
4. Lire la pente d'une droite sur un graphique
5. Passer d'un vecteur directeur à la pente, et inversement

**Utiliser une équation de droite**

6. Dire si un point est sur une droite dont on connaît une équation
7. Trouver la coordonnée manquante d'un point d'une droite
8. Trouver la pente d'une droite avec son équation
9. Trouver un vecteur directeur d'une droite avec son équation
10. Passer d'une équation cartésienne à l'équation réduite, et inversement

**Droites et graphiques**

11. Tracer une droite avec son équation réduite
12. Tracer une droite avec une équation cartésienne
13. Tracer une droite avec un point et sa pente, ou un point et un vecteur directeur
14. Lire l'équation réduite d'une droite sur un graphique

**Trouver une équation de droite**

15. Trouver une équation d'une droite passant par deux points
16. Trouver une équation d'une droite avec un point et sa pente
17. Trouver une équation d'une droite avec un point et un vecteur directeur
18. Trouver une équation de la parallèle à une droite passant par un point
19. Trouver l'équation d'une droite parallèle à un axe

**Points alignés, droites parallèles ou sécantes**

20. Dire si trois points sont alignés
21. Dire si deux droites sont parallèles ou sécantes avec leurs équations
22. Calculer les coordonnées du point d'intersection de deux droites
23. Lire les coordonnées du point d'intersection de deux droites sur un graphique
24. Trouver un nombre pour que des points soient alignés ou des droites parallèles

**Résoudre un problème avec des droites**

25. Représenter une situation par une droite et s'en servir
26. Résoudre un problème où deux droites se croisent
27. Résoudre un problème de géométrie avec des équations de droites
28. Choisir la méthode adaptée pour un problème de droites

### Points du programme

| Objectifs    | Points (2-) |
| ------------ | ----------- |
| 1            | 311         |
| 2            | 444         |
| 3, 5         | 313         |
| 4            | 315         |
| 6, 7, 10, 19 | 312, 439    |
| 8            | 442         |
| 9            | 443         |
| 11           | 316         |
| 12           | 445         |
| 14, 15       | 314         |
| 16, 18       | 441         |
| 17           | 440         |
| 20, 24       | 317         |
| 21, 24       | 318         |
| 22, 23, 26   | 319         |

- Point attendu sans objectif : 320, une démonstration ; elle reste dans la série « Démonstrations ».
- Les 4 approfondissements n'ont pas d'objectif, dont les deux algorithmes en Python (321, 322) : leurs séries restent.
- Au-delà des mots du programme : 5, 13, 18, 25, 27, 28.
- Le n° 20 est aussi au chapitre des vecteurs (son n° 23) : 2-317 est relié aux deux idées, et l'élève choisit sa méthode.
  Ici, les modèles partent d'une équation de droite ou des pentes.
- Le n° 27 n'a aucun modèle existant : tout serait à créer.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Vecteur directeur et pente : validé par David le 2026-12-30.** 11 modèles à créer.

1. Reconnaître les vecteurs directeurs d'une droite
   - M'entraîner : `7d605742`, O1a, O1b.
   - Me tester, à créer, même énoncé, « coche les vecteurs directeurs de (AB) » : O1a, droite oblique (pièges :
     coordonnées de B, coordonnées échangées, un signe changé) ; O1b, droite parallèle à un axe.
2. Lire un vecteur directeur sur un graphique
   - M'entraîner : `2540ca82`, O2a, O2b.
   - Me tester, à créer, même énoncé : O2a, droite oblique, aucun point marqué ; O2b, droite horizontale ou verticale.
     Tout vecteur directeur juste est accepté.
3. Calculer la pente avec deux points
   - M'entraîner : `7d6cf480`, O3a, O3b.
   - Me tester, à créer : O3a, pente entière ou fraction, coordonnées négatives ; O3b, choix : pente nulle, pas de
     pente, ou pente non nulle (droite horizontale, verticale, ou presque).
4. Lire la pente sur un graphique
   - M'entraîner : `f381c646`, `0d0e88f5` et `b9771108` (3e, « coefficient directeur »), O4a, O4b, O4c.
   - Me tester, à créer, même énoncé : O4a, pente entière ; O4b, fraction ; O4c, axes gradués autrement que de 1 en 1
     (piège : compter les carreaux).
5. Passer d'un vecteur directeur à la pente, et inversement
   - M'entraîner et me tester, à créer (aucun modèle existant) : O5a, du vecteur à la pente ; O5b, de la pente à un
     vecteur directeur, fractions comprises.

Pas pris : `4542a3e5` (méthode, reste dans sa série) ; `09f0c9ec` (30 images fixes) ; `272665a9` (signes de m et p) ;
`ddb2bf4e` (taux d'accroissement, chapitre des fonctions).

**Utiliser une équation de droite : validé par David le 2026-12-30.** 14 modèles à créer.

6. Dire si un point est sur une droite
   - M'entraîner : `7f308eb4`, `7c0f1c1a`, O6a, O6b.
   - Me tester, à créer, même énoncé, « coche les points de la droite » (pièges : coordonnées échangées, signe) : O6a,
     équation réduite, fractions comprises ; O6b, équation cartésienne.
7. Trouver la coordonnée manquante d'un point d'une droite
   - M'entraîner : `7f308eb4`, `99c5e3bc` (où la courbe d'une fonction affine coupe les axes), O7a à O7d.
   - Me tester, à créer : O7a, l'ordonnée, équation réduite ; O7b, l'abscisse, équation réduite ; O7c, l'une ou l'autre,
     équation cartésienne ; O7d, les points où la droite coupe les axes, équation cartésienne.
8. Trouver la pente avec l'équation
   - M'entraîner : `49df6491`, O8a, O8b, O8c.
   - Me tester, à créer : O8a, équation réduite, termes dans le désordre, fractions ; O8b, équation cartésienne ; O8c,
     choix, comme O3b : x = k, y = k ou y = kx.
9. Trouver un vecteur directeur avec l'équation
   - M'entraîner : `36c21f21`, O9a, O9b, O9c.
   - Me tester, à créer, même énoncé : O9a, équation cartésienne ; O9b, équation réduite, fractions comprises ; O9c,
     x = k ou y = k. Tout vecteur directeur juste est accepté.
10. Passer d'une équation cartésienne à l'équation réduite, et inversement
    - M'entraîner : `7f308eb4`, `7c0f1c1a`, O10a, O10b.
    - Me tester, à créer : O10a, vers l'équation réduite, pente entière ou fraction ; O10b, vers une équation cartésienne
      à coefficients entiers, en partant d'une fraction. Toute équation cartésienne juste est acceptée.

Pas pris : `2b8bcfaf` (méthode, reste dans sa série) ; `ddc60d24` (second degré, chapitre des fonctions).

**Droites et graphiques : validé par David le 2026-12-30.** 10 modèles à créer.

11. Tracer une droite avec son équation réduite
    - M'entraîner : `8d4bd94d`, O11a, O11b, O11c.
    - Me tester, à créer, même énoncé : O11a, pente entière ; O11b, pente en fraction ; O11c, y = k ou x = k.
12. Tracer une droite avec une équation cartésienne
    - M'entraîner : `2cfae58d`, O12a, O12b.
    - Me tester, à créer, même énoncé : O12a, droite oblique ; O12b, x ou y absent de l'équation.
13. Tracer une droite avec un point et sa pente, ou un point et un vecteur directeur
    - M'entraîner : `1354f768`, `7d605742` (sa 3e variation), O13a, O13b.
    - Me tester, à créer : O13a, un point et la pente, entière ou fraction, positive ou négative ; O13b, un point et un
      vecteur directeur, droites parallèles à un axe comprises.
14. Lire l'équation réduite sur un graphique
    - M'entraîner : `f5585668`, `51a8db37` (3e, expression d'une fonction affine), O14a, O14b, O14c.
    - Me tester, à créer, même énoncé, aucun point marqué : O14a, pente entière ; O14b, pente en fraction ; O14c,
      droite horizontale ou verticale.

Pas pris : `dc5d7cb6` (tracer avec un point et la pente) : ses niveaux sont ceux de 1re, sans la 2de.

**Trouver une équation de droite : validé par David le 2026-12-30.** 10 modèles à créer. Toute équation juste est
acceptée, réduite ou cartésienne.

15. Par deux points
    - M'entraîner : `6e074f0e`, `8725107f` (3e et 2de, fonction affine par deux images), O15a, O15b.
    - Me tester, à créer, même énoncé : O15a, droite oblique, pente entière ou fraction ; O15b, même abscisse ou même
      ordonnée.
16. Avec un point et la pente
    - M'entraîner : `e6552232`, O16a.
    - Me tester, à créer : O16a, pente entière ou fraction, positive ou négative.
17. Avec un point et un vecteur directeur
    - M'entraîner : `d8a958ba`, O17a, O17b.
    - Me tester, à créer, même énoncé : O17a, droite oblique ; O17b, vecteur dont une coordonnée est nulle.
18. Parallèle à une droite passant par un point
    - M'entraîner : `e6552232` (ses variations 3 et 4), O18a, O18b, O18c.
    - Me tester, à créer : O18a, la droite est donnée par son équation réduite ; O18b, par une équation cartésienne ;
      O18c, par deux points.
19. Droite parallèle à un axe
    - M'entraîner : `7f308eb4` (sa 4e variation), O19a, O19b.
    - Me tester, à créer : O19a, écrire l'équation (un point et l'axe) ; O19b, dans l'autre sens, dire ce qu'est la droite
      d'équation x = k ou y = k.

Pas pris : `10b57514` et `2fb4c1b9` (méthodes, restent dans leur série).

**Points alignés, droites parallèles ou sécantes : validé par David le 2026-12-30.** 9 modèles à créer.

20. Dire si trois points sont alignés
    - M'entraîner : `6514d084`, `7a3b209d`, O20a.
    - Me tester, à créer : O20a, « coche les points alignés avec A et B », coordonnées seules, méthode au choix de l'élève.
21. Dire si deux droites sont parallèles ou sécantes avec leurs équations
    - M'entraîner : `c23f5a94`, `336451af`, O21a, O21b, O21c.
    - Me tester, à créer, même énoncé, trois choix (sécantes, parallèles et distinctes, confondues) : O21a, deux
      équations réduites ; O21b, deux cartésiennes ; O21c, une de chaque sorte, x = k comprise.
22. Calculer le point d'intersection
    - M'entraîner : `718b7183`, O22a, O22b.
    - Me tester, à créer, même énoncé : O22a, deux équations réduites, réponses entières ou fractions ; O22b, l'une des
      droites est parallèle à un axe. Pas de système d'équations cartésiennes : hors programme de 2de.
23. Lire le point d'intersection sur un graphique
    - M'entraîner : `b04072b2`, O23a.
    - Me tester, à créer : O23a, le point tombe sur le quadrillage.
24. Trouver un nombre pour que des points soient alignés ou des droites parallèles
    - M'entraîner : `6514d084`, `7a3b209d`, `c23f5a94`, `f53ad892` (leurs variations à paramètre), O24a, O24b.
    - Me tester, à créer : O24a, une coordonnée pour un alignement ; O24b, un coefficient pour deux droites parallèles.

Pas pris : `2533b84a` et `b1176362` (méthodes, restent dans leur série) ; `2a98fb0b` (au-dessus, en dessous : chapitre des
équations et inéquations).

**Résoudre un problème avec des droites : validé par David le 2026-12-30.** 11 modèles à créer.

25. Représenter une situation par une droite et s'en servir
    - M'entraîner : `6d2e92c1`, `2d014bcb` (modéliser par une fonction affine), O25a, O25b.
    - Me tester, à créer, une seule question, sans étapes : O25a, deux relevés donnés, prévoir une valeur ; O25b, une
      droite tracée, dire ce que représentent sa pente et son ordonnée à l'origine.
26. Résoudre un problème où deux droites se croisent
    - M'entraîner : `691d31b1`, O26a, O26b.
    - Me tester, à créer : O26a, par le calcul (deux tarifs, un rattrapage) ; O26b, sur un graphique, dire quand l'un est
      plus avantageux que l'autre.
27. Résoudre un problème de géométrie avec des équations de droites
    - M'entraîner et me tester, à créer (aucun modèle existant), une seule question, sans étapes : O27a, le point où se
      coupent deux médianes d'un triangle ; O27b, le point où la parallèle à un côté coupe une autre droite ; O27c, l'aire
      d'un triangle formé par une droite et les axes.
28. Choisir la méthode adaptée pour un problème de droites
    - M'entraîner : `4542a3e5`, `2b8bcfaf`, `10b57514`, `2533b84a`, `b1176362` (les cinq modèles « Méthode »), O28a à O28d.
    - Me tester, à créer, même question et mêmes quatre choix partout : O28a, remplacer x et y par les coordonnées d'un
      point ; O28b, comparer deux pentes ; O28c, résoudre une équation pour trouver un point commun ; O28d, calculer une
      pente, puis l'ordonnée à l'origine. Les données de l'énoncé ne laissent qu'un choix juste.
