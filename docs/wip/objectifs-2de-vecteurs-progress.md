---
title: Objectifs de « Décrire un déplacement : les vecteurs » (2de)
date: 2026-12-30
status: en cours (étape 3, modèles)
---

# Objectifs du chapitre « Décrire un déplacement : les vecteurs » (2de)

## Reprendre ici

- **État** : étape 1 finie, liste de 30 objectifs validée par David le 2026-12-30. Étape 2 finie le même jour : les paquets des six groupes sont validés.
- **Prochaine action** : les 67 modèles sont en brouillon en prod, rangés (migration `20261230123722`, PR #4885, appliquée et contrôlée le
  2026-12-30 : 67 nœuds, 67 points). Lire les verdicts de David (`question_template_reviews`, ids dans les JSON), corriger les JSON
  (jamais relancer les `gN.py`, ils effacent les ids), puis simuler `publier-lot.ts` par dossier et David publie. Ensuite :
  `python3 docs/wip/questions/objectifs-2de-vecteurs/objectifs.py` écrit `scripts/objectifs/chapitres/2-vecteurs.json` (essayé).
- **En attente de David** : relecture des 67 brouillons dans `/dev/modeles?statut=draft&noeud=2~…` : Vecteurs (60)
  `c3205350-1c8b-404c-bf3c-a0b59bf69318`, milieu et distance (4) `afb47328-0a7c-44c8-9428-80111f5caee4`, Périmètres (3)
  `390f3077-a13b-4556-9e85-e304a77c71c5`.
- **Séries à retirer (étape 5, à faire valider)** : les 7 « Applications » et les 2 « Problèmes » hors « Pour aller plus loin » ; tous
  leurs modèles sont dans un objectif.
- **Pièges** : le modèle `d157dfb2` (relation de Chasles) est de 3e et sert aussi ailleurs. L'alignement par une équation de
  droite et le test d'alignement en Python (`7a3b209d`, `6564c2bf`) relèvent du chapitre `2de-droites`.
- **Worktree** : `../ubumaths-wt-objectifs-2de-vecteurs`, branche `feat/objectifs-2de-vecteurs-fichier`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre de 2de sur ce sujet : `9eb23326-de05-4de3-9adf-12c17027565a`, en brouillon, aucune classe
  liée, 24 séries, aucun document, aucun objectif.
- 33 points du programme : 27 attendus, 6 approfondissements (2-305 à 2-310).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Vecteurs sur une figure**

1. Reconnaître des vecteurs égaux sur une figure
2. Placer un point défini par une égalité de vecteurs
3. Construire la somme de deux vecteurs
4. Construire le produit d'un vecteur par un nombre
5. Dire si deux vecteurs d'une figure sont colinéaires, et trouver le nombre qui fait passer de l'un à l'autre
6. Écrire un vecteur en fonction de deux autres, sur un quadrillage

**Calculer avec des vecteurs**

7. Simplifier une somme de vecteurs avec la relation de Chasles
8. Exprimer un vecteur en fonction de deux autres, par le calcul
9. Traduire « I est le milieu de [AB] » par une égalité de vecteurs
10. Reconnaître un alignement ou des droites parallèles à partir d'une égalité de vecteurs

**Coordonnées d'un vecteur**

11. Lire les coordonnées d'un vecteur
12. Représenter un vecteur dont on connaît les coordonnées
13. Calculer les coordonnées du vecteur AB avec celles de A et de B
14. Calculer les coordonnées d'une somme de vecteurs ou d'un produit par un nombre
15. Calculer les coordonnées d'un point défini par une égalité de vecteurs

**Longueurs et milieux**

16. Calculer la norme d'un vecteur
17. Calculer la distance entre deux points
18. Calculer les coordonnées du milieu d'un segment
19. Retrouver une extrémité d'un segment quand on connaît l'autre et le milieu
20. Calculer le périmètre d'un polygone

**Colinéarité, alignement, parallélisme**

21. Calculer le déterminant de deux vecteurs
22. Dire si deux vecteurs sont colinéaires avec leurs coordonnées
23. Dire si trois points sont alignés
24. Dire si deux droites sont parallèles
25. Trouver une coordonnée pour que des vecteurs soient colinéaires, des points alignés ou des droites parallèles

**Résoudre un problème de géométrie**

26. Trouver le quatrième sommet d'un parallélogramme
27. Trouver la nature d'un triangle avec les coordonnées de ses sommets
28. Trouver la nature d'un quadrilatère avec les coordonnées de ses sommets
29. Dire si un point est sur un cercle ou sur une médiatrice
30. Choisir la méthode adaptée pour résoudre un problème de géométrie

### Points du programme

| Objectifs  | Points (2-)       |
| ---------- | ----------------- |
| 1, 2       | 287, 288          |
| 3          | 297               |
| 4, 5       | 289, 290          |
| 6, 8       | 291               |
| 7          | 433 (vecteur nul) |
| 9          | 296               |
| 10         | 290, 303, 437     |
| 11, 12     | 434, 298, 299     |
| 13, 15     | 294               |
| 14         | 300, 436          |
| 16, 17     | 293, 301          |
| 18, 19     | 302               |
| 20         | 401 (automatisme) |
| 21, 22, 25 | 295, 435          |
| 23, 24     | 435, 303, 437     |
| 26 à 30    | 493, 494          |

Points attendus sans objectif :

- 292, base orthonormée : une définition, elle reste dans la série de cours.
- 304 et 438, les deux démonstrations : elles restent dans la série « Démonstrations ».

Les 6 approfondissements restent dans « Pour aller plus loin ». Les n° 7, 8 et 10 vont au-delà des mots du programme :
Chasles vient de 3e, mais les n° 8 et 10 s'en servent.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Vecteurs sur une figure : validé par David le 2026-12-30.** 15 modèles à créer.

1. Reconnaître des vecteurs égaux
   - M'entraîner : `ac50c946`, `ff3bd841` (3e), O1a, O1b.
   - Me tester, à créer, « coche tous les vecteurs égaux à… » : O1a, des flèches sur un quadrillage ; O1b, une figure faite
     de parallélogrammes, vecteurs nommés par leurs points.
2. Placer un point défini par une égalité de vecteurs
   - M'entraîner : `7d07b0c2`, `fd7b5085` (3e, donne des coordonnées), O2a, O2b.
   - Me tester, à créer, l'élève place le point : O2a, D tel que CD = AB ; O2b, D tel que DC = AB.
3. Construire la somme de deux vecteurs
   - M'entraîner : `787cc937` (3e), `51192dc4`, O3a à O3c.
   - Me tester, à créer, même énoncé, l'élève trace : O3a, vecteurs de même origine ; O3b, vecteurs dessinés à deux endroits.
     O3c, une différence u − v : à créer, « M'entraîner » seulement.
4. Construire le produit d'un vecteur par un nombre
   - M'entraîner : `8d099a87`, O4a à O4c.
   - Me tester, à créer, l'élève trace ou place : O4a, nombre entier positif ; O4b, nombre entier négatif ; O4c, fraction
     (« place M tel que AM = 1/2 AB », par `placer:`, le geste `tracer:` ne prend que des coefficients entiers).
5. Dire si deux vecteurs sont colinéaires, et trouver le nombre
   - M'entraîner : `da5554a9`, `8d099a87`, O5a à O5c.
   - Me tester, à créer, même énoncé (« Trouve k tel que v = k u, si c'est possible ») : O5a, k entier, positif ou négatif ;
     O5b, k fraction ; O5c, vecteurs non colinéaires.
6. Écrire un vecteur en fonction de deux autres
   - M'entraîner : `1422eeb1`, O6a, O6b.
   - Me tester, à créer : O6a, flèches i, j et w sur un quadrillage ; O6b, un réseau de parallélogrammes, vecteurs nommés par
     leurs points.

`8d099a87` et `da5554a9` servent aussi à la Préparation de Tle spé, `51192dc4` et `1422eeb1` aussi : rien à y modifier.

**Calculer avec des vecteurs : validé par David le 2026-12-30.** 12 modèles à créer.

7. Simplifier une somme avec la relation de Chasles
   - M'entraîner : `1191f8d2` (3e), `d157dfb2` (3e), O7a à O7c.
   - Me tester, à créer, même énoncé (« Simplifie ») : O7a, somme de deux ou trois vecteurs à remettre dans l'ordre ; O7b, avec
     une différence, comme AB − CB ; O7c, une somme égale au vecteur nul.
8. Exprimer un vecteur en fonction de deux autres, par le calcul
   - M'entraîner : O8a, O8b, O8e (aucun modèle publié du plan ne le fait).
   - Me tester, à créer, l'élève complète les deux coefficients : O8a, un point sur un côté d'un triangle ou au milieu d'un côté
     d'un parallélogramme (AM en fonction de AB et AC) ; O8b, un vecteur MN entre deux points ainsi définis. O8e, pas à pas :
     à créer, « M'entraîner » seulement.
9. Traduire « I est le milieu de [AB] »
   - M'entraîner : `37a1b7ab`, O9a, O9b.
   - Me tester, à créer : O9a, « coche toutes les égalités qui veulent dire que I est le milieu de [AB] » (pièges : sens,
     égalité de longueurs) ; O9b, compléter le nombre, lettres changées et coefficients négatifs compris.
10. Reconnaître un alignement ou des droites parallèles
    - M'entraîner : O10a à O10d (aucun modèle publié ne pose cette question).
    - Me tester, à créer, même question et mêmes choix (points alignés, droites parallèles, on ne peut rien dire) : O10a, un
      point commun (AB = 3 AC) ; O10b, quatre points (AB = −2 CD) ; O10c, une égalité de longueurs, qui ne prouve rien. O10d,
      une égalité à transformer d'abord : à créer, « M'entraîner » seulement.

Pas pris : `89f3b8dd` et `35f4b5cb` (3e, questions de méthode), `d4db2207` et `6bd8366f` (approfondissements).

**Coordonnées d'un vecteur : validé par David le 2026-12-30.** 11 modèles à créer.

11. Lire les coordonnées d'un vecteur
    - M'entraîner : `22e8272e`, `583398f7`, O11a, O11b.
    - Me tester : `22e8272e` (flèche oblique ; ses tirages excluent la coordonnée nulle) ; à créer : O11a, flèche horizontale
      ou verticale ; O11b, vecteur écrit avec i et j, comme u = −4j ou u = 2j − 3i.
12. Représenter un vecteur dont on connaît les coordonnées
    - M'entraîner : `dd286c93`, O12a, O12b.
    - Me tester, à créer, l'élève trace : O12a, origine imposée, une coordonnée nulle comprise ; O12b, extrémité imposée.
13. Calculer les coordonnées du vecteur AB
    - M'entraîner : `5a97d95a` (mélange six questions), O13a.
    - Me tester, à créer : O13a, coordonnées entières, négatives comprises.
14. Coordonnées d'une somme ou d'un produit par un nombre
    - M'entraîner : `b9f06686`, `f26e24b9`, O14a à O14c.
    - Me tester, à créer : O14a, u + v ou u − v ; O14b, k u, avec k négatif ou une fraction ; O14c, une combinaison comme
      2u − 3v.
15. Coordonnées d'un point défini par une égalité de vecteurs
    - M'entraîner : `5a97d95a`, `c30aba98` (3e), O15a à O15c.
    - Me tester, à créer, même énoncé (« Calcule les coordonnées du point M tel que… ») : O15a, AM = u ; O15b, MA = u ;
      O15c, CM = k AB ou AM = 2 AB − AC.

`5a97d95a` sert aussi aux Préparations de 1re et de Tle spé : rien à y modifier.

**Longueurs et milieux : validé par David le 2026-12-30.** 9 modèles à créer.

16. Calculer la norme d'un vecteur
    - M'entraîner : `cf08f061`, O16a, O16b.
    - Me tester, à créer, même énoncé (« valeur exacte, sous la forme la plus simple ») : O16a, résultat entier ou racine qui
      ne se simplifie pas ; O16b, racine à simplifier.
17. Calculer la distance entre deux points
    - M'entraîner : `576e8aed` (contient aussi isocèle, cercle et médiatrice), O17a, O17b.
    - Me tester, à créer, même énoncé et même découpage : O17a, résultat entier ou racine qui ne se simplifie pas ; O17b,
      racine à simplifier. Coordonnées négatives dans les deux.
18. Calculer les coordonnées du milieu
    - M'entraîner : `59f818c4`, O18a.
    - Me tester, à créer : O18a, coordonnées entières de tous signes, résultat entier ou demi-entier.
19. Retrouver une extrémité
    - M'entraîner : `59f818c4`, O19a.
    - Me tester, à créer : O19a, « I est le milieu de [AB] », ou « B est le symétrique de A par rapport à I ».
20. Calculer le périmètre d'un polygone
    - M'entraîner : `11bce2bf`, O20a à O20c.
    - Me tester, à créer : O20a, longueurs données dans des unités différentes ; O20b, figure à angles droits où des
      longueurs manquent ; O20c, triangle ou quadrilatère dans un repère.

`cf08f061`, `576e8aed` et `59f818c4` servent aussi aux Préparations de 1re spé, `11bce2bf` à des grands prix : rien à y modifier.

**Colinéarité, alignement, parallélisme : validé par David le 2026-12-30.** 8 modèles à créer.

Les questions « oui ou non » publiées se réussissent une fois sur deux au hasard : « Me tester » fait cocher **toutes** les bonnes
réponses d'une liste.

21. Calculer le déterminant de deux vecteurs
    - M'entraîner : `930711ec`, O21a, O21b.
    - Me tester, à créer, même énoncé : O21a, vecteurs donnés par leurs coordonnées, signes variés ; O21b, vecteurs donnés par
      des points.
22. Dire si deux vecteurs sont colinéaires avec leurs coordonnées
    - M'entraîner : `84227334`, O22a, O22b.
    - Me tester, à créer, « coche tous les vecteurs colinéaires à u » : O22a, coordonnées entières, zéro compris ; O22b,
      coordonnées en fractions ou en décimaux.
23. Dire si trois points sont alignés
    - M'entraîner : `6514d084`, O23a.
    - Me tester, à créer : O23a, « coche tous les points alignés avec A et B ».
24. Dire si deux droites sont parallèles
    - M'entraîner : `f53ad892`, O24a.
    - Me tester, à créer : O24a, quatre points donnés, « coche toutes les affirmations vraies » ((AB) et (CD) parallèles, (AC)
      et (BD)…, aucune).
25. Trouver une coordonnée
    - M'entraîner : `84227334`, `6514d084`, `f53ad892`, O25a, O25b.
    - Me tester, à créer : O25a, pour que deux vecteurs soient colinéaires ; O25b, pour que trois points soient alignés ou deux
      droites parallèles.

`6514d084` et `f53ad892` servent aussi au chapitre `2de-droites`, `84227334` et `6514d084` à la Préparation de Tle spé : rien à y
modifier. Pas pris : `2533b84a`, `7a3b209d`, `6564c2bf` (chapitre `2de-droites`).

**Résoudre un problème de géométrie : validé par David le 2026-12-30.** 12 modèles à créer.

26. Trouver le quatrième sommet d'un parallélogramme
    - M'entraîner : `9bc52d3e`, O26a, O26b.
    - Me tester, à créer : O26a, D tel que ABCD soit un parallélogramme ; O26b, un autre ordre de lettres, ou un autre sommet
      à trouver.
27. Nature d'un triangle
    - M'entraîner : `f60d5079`, `576e8aed`, O27a, O27b.
    - Me tester, à créer, même énoncé et mêmes choix (isocèle, rectangle, les deux, ni l'un ni l'autre), sans étapes : O27a,
      triangle rectangle, isocèle ou non ; O27b, triangle non rectangle, isocèle ou non.
28. Nature d'un quadrilatère
    - M'entraîner : `67c491ca`, `f60d5079`, O28a, O28b.
    - Me tester, à créer, même énoncé (« la réponse la plus précise ») et mêmes choix, sans étapes : O28a, parallélogramme,
      trapèze ou ni l'un ni l'autre ; O28b, rectangle, losange ou carré.
29. Point sur un cercle ou sur une médiatrice
    - M'entraîner : `576e8aed`, O29a, O29b.
    - Me tester, à créer, « coche tous les points qui sont sur… » : O29a, un cercle donné par son centre et un point ; O29b, la
      médiatrice d'un segment.
30. Choisir la méthode adaptée
    - M'entraîner : `bfc9252f`, O30a à O30d.
    - Me tester, à créer, mêmes choix partout (déterminant, longueurs, égalité de deux vecteurs, relation de Chasles) : O30a,
      alignement ou parallélisme ; O30b, parallélogramme ; O30c, triangle rectangle ou isocèle, cercle, médiatrice ; O30d,
      une figure sans coordonnées.

Total des six groupes : 67 modèles à créer.
