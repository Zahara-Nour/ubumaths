---
title: Objectifs de « De la figure aux calculs » (Tle spé)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « De la figure aux calculs : représenter les objets de l'espace par des équations » (Tle spé)

## Reprendre ici

- **État** : 56 brouillons relus et validés par David (2026-12-29) ; fichier des 28 objectifs écrit.
- **Prochaine action** : modèles publiés → simuler `creer-objectifs-chapitre.ts` (0 refus attendu), David l'écrit, puis retrait des 6 séries.
- **En attente de David** : publier les cinq lots (`publier-lot.ts --publier`), puis écrire les objectifs.
- **Pièges** : l'intersection de deux plans, le vecteur orthogonal à deux vecteurs et les sphères sont des
  approfondissements, jamais des objectifs. `dcabc409`, `8767110f`, `4f056eb3`, `aaa16821`, `d6eebe08` servent aussi au
  chapitre du produit scalaire : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-equations-espace`, branche `feat/objectifs-tspe-equations-espace-fichier`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[produit scalaire](../archive/wip/objectifs-tspe-produit-scalaire-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `fa1c9ed9-0d46-4eea-858d-5b478e9a4296`, en brouillon, aucune classe liée, aucun document,
  20 séries (dont 6 « Applications »), aucun objectif.
- 19 points du programme : 15 attendus, 4 approfondissements.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Droites et représentations paramétriques**

1. Écrire une représentation paramétrique d'une droite
2. Donner un point et un vecteur directeur d'une droite donnée par une représentation paramétrique
3. Dire si un point appartient à une droite donnée par une représentation paramétrique
4. Dire si deux représentations paramétriques décrivent la même droite

**Plans et équations cartésiennes**

5. Donner un vecteur normal à un plan donné par une équation
6. Écrire une équation d'un plan avec un point et un vecteur normal
7. Écrire une équation d'un plan parallèle à un plan, orthogonal à une droite ou médiateur d'un segment
8. Dire si un point appartient à un plan donné par une équation
9. Reconnaître l'ensemble des points décrit par une équation
10. Choisir la démarche pour représenter une droite ou un plan

**Systèmes d'équations**

11. Écrire le système qui traduit un problème de géométrie dans l'espace
12. Dire si trois vecteurs forment une base, avec leurs coordonnées
13. Calculer les coordonnées d'un vecteur dans une base
14. Interpréter géométriquement les solutions d'un système

**Positions relatives et intersections**

15. Trouver la position relative de deux droites données par des représentations paramétriques
16. Calculer les coordonnées du point d'intersection de deux droites
17. Trouver la position relative d'une droite et d'un plan donné par une équation
18. Calculer les coordonnées du point d'intersection d'une droite et d'un plan
19. Trouver la position relative de deux plans donnés par des équations
20. Choisir la démarche pour étudier une position relative ou une intersection

**Orthogonalité, projetés et distances**

21. Dire si deux droites données par des représentations paramétriques sont orthogonales
22. Dire si une droite est orthogonale à un plan donné par une équation
23. Dire si deux plans donnés par des équations sont perpendiculaires
24. Écrire une représentation paramétrique d'une droite orthogonale à un plan
25. Calculer les coordonnées du projeté orthogonal d'un point sur un plan
26. Calculer les coordonnées du projeté orthogonal d'un point sur une droite
27. Calculer la distance d'un point à un plan donné par une équation
28. Remettre dans l'ordre les étapes du calcul d'un projeté orthogonal

### Points du programme

| Objectifs | Points (TSPE-)          |
| --------- | ----------------------- |
| 1 à 4     | 363, 365, 366           |
| 5 à 10    | 364, 367, 368, 565      |
| 11 à 14   | 371, 372, 566, 567, 568 |
| 15 à 20   | 372, 567, 568           |
| 21 à 28   | 365, 369, 370, 567      |

Attendu sans objectif : 373, la démonstration de l'équation d'un plan, qui reste dans la série Démonstrations.
Approfondissements, donc jamais objectifs : 374, 375, 376, 377.

L'alignement, la colinéarité et la coplanarité ont déjà leurs objectifs au chapitre des vecteurs (7, 8, 11, 12), avec des
coordonnées ; ici, ils n'apparaissent que comme systèmes à écrire (11). L'objectif 12 est la méthode par système que ce
chapitre-là avait laissée à celui-ci.

## Étape 2 : les deux paquets

**Droites et représentations paramétriques : validé par David le 2026-12-29.** 9 modèles à créer. Les modèles repris ne
servent qu'en Tle spé, dans ce chapitre.

1. Écrire une représentation paramétrique
   - M'entraîner : `6c2e48c3`.
   - Me tester, à créer : un point et un vecteur directeur, dont une coordonnée nulle ; deux points ; un point et une
     droite parallèle donnée par une représentation paramétrique.
2. Donner un point et un vecteur directeur
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : donner un point et un vecteur directeur, avec une coordonnée constante ou sans terme constant ;
     « coche tous les vecteurs directeurs de la droite ».
3. Point d'une droite ou non
   - M'entraîner : `33be404b`.
   - Me tester, à créer : un modèle, dont le cas où une seule des trois équations échoue.
4. Même droite ou non
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : un modèle à trois choix (la même droite ; deux droites strictement parallèles ; deux droites de
     directions différentes).

`33be404b` a deux variations sur cinq qui relèvent de l'objectif 2 ; il n'est pas découpé. `0003deae` (vecteur directeur
de (AB)) n'est dans aucun paquet. `bc200726` attend l'objectif 10.

**Plans et équations cartésiennes : validé par David le 2026-12-29.** 15 modèles à créer.

5. Donner un vecteur normal
   - M'entraîner : `91c7b083`.
   - Me tester, à créer : lire un vecteur normal, avec une variable absente ou des termes des deux côtés ; « coche tous les
     vecteurs normaux au plan ».
6. Équation avec un point et un vecteur normal
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : un point et un vecteur normal donnés ; un vecteur normal et une droite contenue dans le plan.
7. Équation d'un plan parallèle, orthogonal à une droite ou médiateur
   - M'entraîner, à créer : un modèle guidé.
   - Me tester, à créer : plan parallèle à un plan ; plan orthogonal à une droite donnée par une représentation
     paramétrique ; plan médiateur.
8. Point d'un plan ou non
   - M'entraîner : `35697e01`, et un modèle neuf guidé.
   - Me tester, à créer : « coche tous les points du plan ».
9. Reconnaître l'ensemble des points
   - M'entraîner : `86efd357`.
   - Me tester, à créer : plan ou droite, dont une équation sans z ; plan x = k, y = k ou z = k, parallèle à un plan du
     repère.
10. Choisir la démarche
    - M'entraîner : `424177e5`, `bc200726`.
    - Me tester, à créer, mêmes quatre choix partout (vecteur directeur lu dans l'énoncé ; vecteur directeur formé avec deux
      points ; vecteur normal lu dans l'énoncé ; vecteur normal formé avec deux points) : une droite ; un plan.

`d192da3e` n'est dans aucun paquet : deux de ses huit variations sont des approfondissements (trouver un vecteur normal) et
servent à « Pour aller plus loin ». `8767110f` : partagé avec le chapitre du produit scalaire.

**Systèmes d'équations : validé par David le 2026-12-29.** 9 modèles à créer. Aucun modèle guidé neuf : chaque objectif a
déjà le sien.

11. Écrire le système qui traduit un problème
    - M'entraîner : `12effd34`.
    - Me tester, à créer, même question partout (« Quel système traduit ce problème ? ») : coordonnées d'un vecteur dans une
      base ; point d'un plan défini par trois points ; intersection de deux droites, avec deux paramètres différents.
12. Trois vecteurs, base ou non
    - M'entraîner : `68b13d33`.
    - Me tester, à créer : un modèle à trois choix (une base ; non, deux des vecteurs sont colinéaires ; non, ils sont
      coplanaires sans que deux soient colinéaires).
13. Coordonnées d'un vecteur dans une base
    - M'entraîner : `0027cea7`.
    - Me tester, à créer : système qui se résout de proche en proche ; système où il faut combiner deux équations.
14. Interpréter les solutions d'un système
    - M'entraîner : `833cf1f1`.
    - Me tester, à créer, même question partout (« Que peut-on en déduire ? ») : une droite et un plan ; deux droites ; deux
      plans. Les solutions sont données, l'élève ne les cherche pas.

**Positions relatives et intersections : validé par David le 2026-12-29.** 12 modèles à créer.

15. Position relative de deux droites
    - M'entraîner : `35c6fad0`.
    - Me tester, à créer, même question et mêmes quatre choix (sécantes ; strictement parallèles ; confondues ; non
      coplanaires) : vecteurs directeurs colinéaires ; vecteurs directeurs non colinéaires.
16. Point d'intersection de deux droites
    - M'entraîner, à créer : un modèle guidé.
    - Me tester, à créer : deux représentations paramétriques ; une droite donnée par deux points et une représentation.
17. Position relative d'une droite et d'un plan
    - M'entraîner : `3bace561`.
    - Me tester, à créer : un modèle à trois choix (sécants ; strictement parallèles ; droite contenue dans le plan).
18. Point d'intersection d'une droite et d'un plan
    - M'entraîner : `0808e518`.
    - Me tester, à créer : droite donnée par une représentation paramétrique ; par deux points ; dans un cube ou un pavé
      muni d'un repère.
19. Position relative de deux plans
    - M'entraîner : `3bace561`.
    - Me tester, à créer : un modèle à trois choix (sécants ; strictement parallèles ; confondus).
20. Choisir la démarche
    - M'entraîner : `7744065b`.
    - Me tester, à créer, même question (« Quel est le calcul le plus direct ? ») et mêmes cinq choix partout (comparer les
      vecteurs directeurs ; comparer les vecteurs normaux ; produit scalaire d'un vecteur directeur et d'un vecteur normal ;
      remplacer x, y, z dans l'équation du plan ; égaler les deux représentations paramétriques) : parallélisme ; point
      d'intersection.

`35c6fad0` et `3bace561` mêlent deux objectifs, sans être découpés. `6af86b6c` (diagonale d'un cube) reste dans la série
Problèmes.

**Orthogonalité, projetés et distances : validé par David le 2026-12-29.** 11 modèles à créer.

21. Deux droites orthogonales ou non
    - M'entraîner : `dcabc409`, partagé avec le chapitre du produit scalaire, pris tel quel.
    - Me tester, à créer : un modèle à trois choix (perpendiculaires ; orthogonales mais non sécantes ; pas orthogonales).
22. Droite orthogonale à un plan ou non
    - M'entraîner : `23644a9c`.
    - Me tester, à créer : un modèle à trois choix (orthogonale au plan ; parallèle au plan ; ni l'un ni l'autre).
23. Deux plans perpendiculaires ou non
    - M'entraîner : `536db399`.
    - Me tester, à créer : un modèle à trois choix (perpendiculaires ; parallèles ; sécants mais pas perpendiculaires).
24. Droite orthogonale à un plan : représentation paramétrique
    - M'entraîner : `c22cea08`.
    - Me tester, à créer : un modèle, dont une équation où une variable est absente.
25. Projeté orthogonal sur un plan
    - M'entraîner : `95f04c3e`.
    - Me tester, à créer : plan quelconque ; plan parallèle à un plan du repère.
26. Projeté orthogonal sur une droite
    - M'entraîner : `eae25eba`.
    - Me tester, à créer : droite donnée par un point et un vecteur directeur ; droite donnée par deux points.
27. Distance d'un point à un plan
    - M'entraîner : `31b49cdf`.
    - Me tester, à créer : un modèle, valeur exacte.
28. Étapes à remettre dans l'ordre
    - M'entraîner : `2171a1cb`.
    - Me tester, à créer, avec des données chiffrées : projeté sur un plan ; projeté sur une droite.

`4f056eb3` et `aaa16821` ne sont dans aucun paquet : partagés avec le chapitre du produit scalaire, où sont la distance à une
droite et les aires.

**Total : 56 modèles à créer** (9, 15, 9, 12, 11).

## Étape 3 : les 56 modèles (2026-12-29)

Générateurs `docs/wip/questions/objectifs-tspe-equations-<groupe>.py`, briques dans `objectifs_equations_commun.py`,
contrôles par `controler-equations.sh <groupe>`. Dossiers `scripts/questions/tspe-objectifs-equations-<groupe>/` : droites
(9), plans (15), systemes (9), positions (12), projetes (11).

Contrôles du 2026-12-29 :

- specs vertes et simulation sans refus pour les 56 ; 1 708 formules lues par MathLive, aucune en erreur ;
- à l'écran, en base locale : 56 modèles joués, la bonne réponse acceptée et une mauvaise refusée à chaque fois ;
- les 56 regardés (au moins une variation) ; aucun élément trop large sur les planches. Après les photos, seules des
  tournures et des coupures de ligne ont changé (objectifs 1, 10, 14, 16, 18, 19, 21, 23, 24, 26) ; pas rephotographiées.

Rangement : migration `20261229100731`. Points corrigés avant la PR : objectif 21 sur TSPE-357 et objectif 22 sur TSPE-563
(ils visaient TSPE-559, la connaissance « orthogonalité d'un plan et d'une droite »). `security-auditor` : rien de bloquant.

## Relecture des 56 brouillons

- `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~8f7d9107-69f8-42ab-bfaa-db1f65e8b5dd` (Espace, 32)
- `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~77bce7c1-9774-44f8-a188-e497a50632d7` (Orthogonalité et
  distances dans l'espace, 24)

## Étape 4 : le fichier des objectifs

`scripts/objectifs/chapitres/T_SPE-equations-espace.json` : 28 objectifs, 79 modèles (56 neufs, tous utilisés, et 23
repris), section « Les exercices ». Les 6 séries « Applications » sont dans `seriesRemplacees` et ôtées de
`scripts/series/chapitres/T_SPE-equations-espace.json` (16 séries restent).
