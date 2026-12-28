---
title: Objectifs de « Se repérer et se déplacer dans l'espace : les vecteurs » (Tle spé)
date: 2026-12-28
status: étape 3, 62 brouillons en prod, à ranger puis à relire
---

# Objectifs du chapitre « Se repérer et se déplacer dans l'espace : les vecteurs » (Tle spé)

## Reprendre ici

- **État** : les 62 modèles neufs sont en prod, en **brouillon** (ids dans `scripts/questions/tspe-objectifs-espace-*`), après photos
  iPhone et essai en base locale. Migration de rangement `20261228141343` générée, auditée (aucun finding bloquant).
- **Accès** : la migration range des brouillons ; aucun élève ne les voit, personne ne lit rien de nouveau.
- **Prochaine action** : test d'intégration de la migration vert, PR, merge, `db:migrate`, puis relecture par David dans `/dev/modeles`
  et publication ; ensuite étape 4, le fichier `scripts/objectifs/chapitres/T_SPE-vecteurs-de-l-espace.json`.
- **En attente de David** : la question d'accès de la migration (posée le 2026-12-28) ; ni merge ni `db:migrate` avant sa réponse.
- **Pièges** : le chapitre « équations » (`T_SPE-equations-espace`) a deux modèles aux mêmes titres que les nôtres
  (« trois vecteurs forment-ils une base ? », « coordonnées d'un vecteur dans une base »), mais d'ids différents.
- **Outils du lot** (`docs/wip/questions/`) : les générateurs `objectifs-tspe-espace-*.py` (un JSON ne se corrige jamais à la main),
  `controler-le-lot.sh <groupe> <photos> <port>`, `essai-du-lot.ts` (joue un lot créé en base locale, depuis des **copies** des JSON).
- **Worktree** : `../ubumaths-wt-objectifs-tspe-vecteurs-de-l-espace`, branche `feat/objectifs-tspe-vecteurs-de-l-espace`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre : `504c0704-b722-4b20-a5e0-fe361f9a8fc1`, en brouillon, aucune classe liée, aucun document,
  20 séries, aucun objectif, 22 points du programme.
- Hors Préparation, aucun modèle de ses séries ne figure dans les fichiers de séries des autres chapitres.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Calculer avec des vecteurs**

1. Représenter une combinaison linéaire de vecteurs sur un solide
2. Trouver l'image d'un point par une translation
3. Exprimer un vecteur en fonction des arêtes d'un cube ou d'un pavé
4. Exprimer un vecteur dans une figure avec des milieux ou des points placés sur les arêtes
5. Trouver le point défini par une égalité de vecteurs

**Droites et alignement**

6. Reconnaître un vecteur directeur d'une droite
7. Dire si deux vecteurs de l'espace sont colinéaires
8. Dire si trois points de l'espace sont alignés
9. Dire si un point appartient à une droite donnée par un point et un vecteur directeur

**Plans et coplanarité**

10. Reconnaître deux vecteurs qui dirigent un plan
11. Dire si trois vecteurs sont coplanaires
12. Dire si quatre points sont coplanaires
13. Dire si un point appartient à un plan donné par un point et deux vecteurs

**Bases et repères**

14. Dire si deux vecteurs forment une base d'un plan
15. Dire si trois vecteurs forment une base de l'espace
16. Lire sur une figure les coordonnées d'un vecteur dans une base
17. Lire sur une figure les coordonnées d'un point dans un repère
18. Calculer les coordonnées d'un vecteur ou d'une combinaison linéaire de vecteurs
19. Calculer les coordonnées d'un point défini par une égalité de vecteurs

**Positions relatives**

20. Décrire la position relative de deux droites
21. Décrire la position relative d'une droite et d'un plan
22. Décrire la position relative de deux plans
23. Choisir la méthode pour démontrer un alignement, un parallélisme ou une coplanarité
24. Remettre dans l'ordre une démonstration de géométrie dans l'espace

### Points du programme

| Objectifs | Points (TSPE-)          |
| --------- | ----------------------- |
| 1 à 5     | 326, 327, 334, 335, 549 |
| 6 à 9     | 328, 329, 339, 550      |
| 10 à 13   | 330, 331, 339           |
| 14 à 19   | 332, 333, 337, 338, 553 |
| 20 à 24   | 336, 339, 551, 552      |

Tous les points attendus sont couverts. Approfondissements, donc jamais objectifs : 340, 341, 554 (barycentres, fonction
de Leibniz) ; la série « Pour aller plus loin » reste.

Choix validé avec la liste : la coplanarité (11 à 13) se montre sur une figure **et** avec des coordonnées, comme
dans les séries actuelles. Le BO range la résolution par système dans « Représentations paramétriques et équations
cartésiennes », donc dans le chapitre « équations ».

## Étape 2 : les deux paquets

Le bloc `solide` suffit pour le premier groupe : points sur les arêtes (`points:`), vecteurs dessinés, flèche à tracer
(`tracer:`). Aucun outil neuf.

**Calculer avec des vecteurs : validé par David le 2026-12-28.** 16 modèles à créer. Les modèles repris ne servent
qu'en Tle spé, dans ce chapitre.

1. Représenter une combinaison linéaire
   - M'entraîner : `7ce9936b`.
   - Me tester, à créer, flèche à tracer : somme et différence d'arêtes ; vecteurs donnés par d'autres arêtes que celles
     du point de départ ; coefficients fractionnaires (milieux, centres).
2. Image d'un point par une translation
   - M'entraîner, à créer : un modèle guidé, sur le cube.
   - Me tester, à créer : image d'un sommet ; retrouver le point de départ quand on donne l'image ; deux translations à
     la suite.
3. Exprimer un vecteur en fonction des arêtes
   - M'entraîner : `d7a361ca` (choix).
   - Me tester, à créer, les trois coefficients à écrire : diagonale d'une face ; grande diagonale.
4. Exprimer un vecteur avec des milieux ou des points sur les arêtes
   - M'entraîner, à créer : un modèle guidé (relation de Chasles, puis les coefficients).
   - Me tester, à créer, coefficients à écrire : un milieu dans un cube ; deux points placés sur des arêtes ; un
     tétraèdre.
5. Point défini par une égalité de vecteurs
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : égalité qui part d'un point connu (`AM = …`) ; égalité où M est l'origine (`MB = …`), le sens
     est à inverser.

`158e5e1a` (translations avec des coordonnées) est gardé pour l'objectif 19. `c5f2f4b4` reste dans la série Cours.

**Droites et alignement : validé par David le 2026-12-28.** 11 modèles à créer. Un objectif prend un modèle entier,
jamais une seule de ses variations.

6. Reconnaître un vecteur directeur
   - M'entraîner : `614d481b`.
   - Me tester, à créer, « coche tous les vecteurs directeurs » : droite passant par deux sommets ; droite passant par
     deux milieux ; droite donnée par les coordonnées de deux points.
7. Deux vecteurs colinéaires ou non
   - M'entraîner : `affceacd`.
   - Me tester, à créer, même question et mêmes choix : avec des coordonnées, dont le cas où seule la troisième échoue ;
     avec deux combinaisons linéaires de vecteurs non coplanaires.
8. Trois points alignés ou non
   - M'entraîner : `40ddef82`, et un modèle neuf guidé, sur le cube.
   - Me tester, à créer, même question et mêmes choix : avec des coordonnées ; points définis sur une figure par des
     égalités de vecteurs.
9. Point d'une droite donnée par un point et un vecteur directeur
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : avec des coordonnées ; sur une figure.

`97639918` mêle alignement et coplanarité : il n'est dans aucun paquet et reste dans la série « Configurations de
l'espace · Problèmes ».

**Plans et coplanarité : validé par David le 2026-12-28.** 10 modèles à créer.

10. Deux vecteurs qui dirigent un plan
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, « coche tous les couples de vecteurs qui dirigent le plan » : plan d'une face, avec des vecteurs
      dessinés ailleurs ; plan qui coupe le solide.
11. Trois vecteurs coplanaires ou non
    - M'entraîner : `bd038c3e`.
    - Me tester, à créer, même question et mêmes choix : sur une figure, vecteurs d'origines différentes ; avec des
      coordonnées.
12. Quatre points coplanaires ou non
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer, même question et mêmes choix : sur une figure, avec des milieux ; avec des coordonnées.
13. Point d'un plan donné par un point et deux vecteurs
    - M'entraîner : `ac94a453`.
    - Me tester, à créer : avec des coordonnées ; sur une figure.

`a45a315b` mêle « quatre points coplanaires ? » et « droite parallèle à un plan ? » : dans aucun paquet. Il n'est que dans
deux séries Applications et deux Bilans : y penser à l'étape 5.

**Bases et repères : validé par David le 2026-12-28.** 14 modèles à créer.

14. Deux vecteurs, base d'un plan ou non
    - M'entraîner : `4c19f2cb`.
    - Me tester, à créer, même question et mêmes choix : arêtes et diagonales d'une figure ; vecteurs entre milieux,
      colinéaires avec un coefficient autre que 1 et −1.
15. Trois vecteurs, base de l'espace ou non
    - M'entraîner : `f9df1cd9`.
    - Me tester, à créer, même question et mêmes choix : sur une figure ; vecteurs donnés par des combinaisons linéaires.
      Le système à trois équations reste au chapitre « équations » (`68b13d33`).
16. Coordonnées d'un vecteur dans une base, lues sur une figure
    - M'entraîner : `63669e60`.
    - Me tester, à créer, bases différentes de celle de l'objectif 3 : base d'arêtes partant d'un autre sommet ; base qui
      contient une diagonale.
17. Coordonnées d'un point dans un repère, lues sur une figure
    - M'entraîner : `d2ad4df0`.
    - Me tester, à créer : sommet, avec un repère d'origine autre que A ; milieu ou centre.
18. Coordonnées d'un vecteur ou d'une combinaison linéaire
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer : vecteur entre deux points ; combinaison linéaire de deux vecteurs, avec un signe moins.
19. Coordonnées d'un point défini par une égalité de vecteurs
    - M'entraîner : `d6938108`, `158e5e1a`.
    - Me tester, à créer : quatrième sommet d'un parallélogramme ; `AM = p AB + q AC` ; extrémité d'un segment dont on
      connaît le milieu.

`d6938108` a deux variations sur six qui relèvent de l'objectif 18 (coordonnées d'un vecteur, d'une combinaison) : ce sont
des étapes de l'objectif 19, il est pris là seulement.

**Positions relatives : validé par David le 2026-12-28.** 11 modèles à créer.

20. Deux droites
    - M'entraîner : `d6d9d5f7`.
    - Me tester, à créer, même question et mêmes quatre choix : droites qui se croisent sur le dessin, sécantes ou non
      coplanaires ; droites qui ne se croisent pas sur le dessin (parallèles, sécantes hors du solide, non coplanaires).
21. Une droite et un plan
    - M'entraîner : `f61cd451`, `24341535`.
    - Me tester, à créer, même question et mêmes trois choix : droites et plans passant par des sommets ; droite passant
      par des milieux.
22. Deux plans
    - M'entraîner : `14a02a32`.
    - Me tester, à créer : position relative ; droite d'intersection de deux plans sécants.
23. Choisir la méthode
    - M'entraîner : `e3212625`, `bca34573`.
    - Me tester, à créer, mêmes quatre choix partout (deux vecteurs colinéaires ; un vecteur combinaison de deux autres ;
      deux vecteurs combinaisons de deux autres ; trois vecteurs qui forment une base) : alignement ou droites
      parallèles ; point d'un plan ou droite parallèle à un plan ; deux plans parallèles.
24. Démonstration à remettre dans l'ordre
    - M'entraîner : `2ef75a32`.
    - Me tester, à créer, sur une figure, sans coordonnées : alignement ; droite parallèle à un plan.

**Total : 62 modèles à créer** (16, 11, 10, 14, 11).
