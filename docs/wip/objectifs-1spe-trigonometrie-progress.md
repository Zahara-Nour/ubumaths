---
title: Objectifs du chapitre « La trigonométrie » (1re spé)
date: 2026-12-29
status: étape 3, liste et paquets validés, 42 modèles à écrire
---

# Objectifs du chapitre « Prolonger la notion d'angle : la trigonométrie » (1re spé)

## Reprendre ici

- **État** : 18 objectifs et trois groupes de paquets validés (2026-12-29) ; 42 modèles neufs écrits (15 + 18 + 9),
  specs, formules, figures et simulation vertes, tous vus au format iPhone (une image par variation).
- **Prochaine action** : fichiers (#4815) et rangement (#4818) mergés ; 42 brouillons rangés en prod, vérifiés le 2026-12-29.
  Après la relecture : corrections, `publier-lot.ts` (David), puis étape 4 (fichier des objectifs).
  Générateurs : `docs/wip/questions/objectifs-1spe-trigonometrie/g1.py`, `g2.py`, `g3.py` (puis prettier).
- **En attente de David** : la relecture dans `/dev/modeles` (`?statut=draft&noeud=1_SPE~<nœud>`, trois nœuds : `97e09917…`,
  `f7e20059…`, `65d5e095…`). Deux vieux brouillons sans point sur « angles associés » ne sont pas du lot.
- **Pièges** : les équations cos x = a sont en Terminale (`tspe-trigo`), pas ici ; `9a57f548`, `dbd5debf`, `1044ba78`,
  `1e018c93`, `57c73be1` (série de préparation) sont de 3e.
- **Worktree** : aucun ouvert ; en rouvrir un (`../ubumaths-wt-objectifs-1spe-trigonometrie`) pour la suite.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en 1re spé : `fe5096cf-8370-41c8-bb80-0e95e7dbdb06`, en brouillon, aucune
  classe liée, 18 séries, aucun objectif, aucun document, 11 points du programme (10 attendus, 1 approfondissement).
- Six sections, dont « Les exercices » (`21e1c65c`).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Radians et cercle trigonométrique**

1. Convertir un angle de degrés en radians ou de radians en degrés
2. Calculer la longueur d'un arc de cercle
3. Trouver l'angle ou le rayon à partir de la longueur d'un arc
4. Placer sur le cercle trigonométrique le point associé à un réel
5. Lire le réel associé à un point du cercle trigonométrique
6. Dire si deux réels sont associés au même point du cercle
7. Trouver le réel de ]−π ; π] ou de [0 ; 2π[ associé au même point qu'un réel donné

**Cosinus et sinus d'un réel**

8. Lire une valeur approchée du cosinus et du sinus d'un réel sur le cercle trigonométrique
9. Trouver le signe du cosinus et du sinus d'un réel
10. Donner la valeur exacte du cosinus et du sinus d'un réel comme 5π/6 ou −π/4
11. Donner la valeur exacte du cosinus et du sinus d'un réel plus grand qu'un tour, comme 17π/6 ou −7π
12. Trouver cos(−x), cos(π − x), sin(π + x)… quand on connaît cos x et sin x
13. Calculer cos x quand on connaît sin x, ou sin x quand on connaît cos x
14. Trouver un réel dont on connaît le cosinus et le sinus

**Résoudre un problème**

15. Calculer la distance parcourue par un point qui tourne
16. Trouver de quel angle ou de combien de tours un objet a tourné
17. Calculer la hauteur ou la position d'un point qui tourne sur un cercle
18. Calculer une longueur exacte dans un triangle rectangle dont un angle est donné en radians

### Points du programme

| Objectifs      | Points (1SPE-) |
| -------------- | -------------- |
| 4 à 7          | 303, 304, 306  |
| 2, 3, 15, 16   | 408            |
| 1, 2, 3, 16    | 409            |
| 8, 9, 13, 18   | 305            |
| 10, 11, 14, 17 | 410            |
| 10, 11, 12     | 307            |

- Pas d'objectif pour 308 et 411 (démonstrations de cos π/4, cos π/3…) : la série « Démonstrations » reste.
- Pas d'objectif pour 309 (Archimède) : approfondissement, la série « Algorithmes » reste.
- Les valeurs de 0, π/6, π/4, π/3, π/2 seules sont une question de cours : pas d'objectif à part, elles servent dans 10.
- Au-delà de la lettre du programme : 12 (le programme se limite aux valeurs remarquables de x) et 14.
- Sans modèle publié repéré : 3, 8, 12, 14, 18.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**. Les modèles neufs de « Me tester » servent aussi à
« M'entraîner » partout, et portent un coup de pouce.

**Radians et cercle trigonométrique : validé par David le 2026-12-29.** 15 modèles à créer.

1. Convertir degrés et radians
   - M'entraîner : `3d760445`, `4b3c1d88`.
   - Me tester, à créer : degrés vers radians (tiré de v0, v2, v4 de `4b3c1d88`) ; radians vers degrés (tiré de v1, v3).
2. Longueur d'un arc
   - M'entraîner : `70d5c443`, `ac9b1868`.
   - Me tester, à créer : angle en radians, rayon quelconque ; angle en degrés, à convertir d'abord ; arc du cercle
     trigonométrique entre deux points, y compris quand il passe par I (tiré de v1 de `ac9b1868`).
3. Angle ou rayon à partir d'un arc (aucun modèle publié)
   - M'entraîner : les deux modèles neufs de « Me tester ».
   - Me tester, à créer : trouver l'angle ; trouver le rayon, angle en radians ou en degrés.
4. Placer un point
   - M'entraîner : `09f75312`, `558c31a7`.
   - Me tester, à créer : réel de ]−π ; π] (tiré de v0 de `558c31a7`) ; réel hors de cet intervalle (tiré de v1).
5. Lire le réel associé à un point
   - M'entraîner : `aad6c700`.
   - Me tester, à créer : réel de ]−π ; π] (tiré de v0 à v3) ; réel de [0 ; 2π[ (tiré de v6).
6. Deux réels associés au même point
   - M'entraîner : `523dd21b`.
   - Me tester, à créer : deux réels donnés, choisir entre même point, points diamétralement opposés, ni l'un ni l'autre ;
     un réel donné, trouver parmi plusieurs réels ceux qui ont le même point.
7. Ramener un réel dans un intervalle
   - M'entraîner : `f7194c9d`, `6a461989`.
   - Me tester, à créer, réels positifs ou négatifs : dans ]−π ; π] (tiré de `f7194c9d`) ; dans [0 ; 2π[ (tiré de
     `6a461989`).

`f7194c9d`, `6a461989` et `aad6c700` servent aussi à une série de préparation de Tle spé : ni découpés ni modifiés. Aucun de
ces modèles n'est dans un objectif. `34e9cd14`, `eb4f8168`, `b13ea56f` sont gardés pour le groupe « Résoudre un problème ».

**Cosinus et sinus d'un réel : validé par David le 2026-12-29.** 18 modèles à créer, 33 en tout.

8. Lire une valeur approchée (aucun modèle publié)
   - M'entraîner : les deux modèles neufs de « Me tester ».
   - Me tester, à créer, cercle sur un quadrillage gradué au dixième, réponse acceptée à 0,05 près : point M déjà marqué ;
     réel comme 2 ou 4,5 à repérer d'abord sur un cercle gradué en radians.
9. Signe du cosinus et du sinus
   - M'entraîner : `2985f0c7`.
   - Me tester, à créer : réel écrit avec π, comme 7π/5 ; réel sans π, comme 2 ou −4.
10. Valeur exacte, réel d'un seul tour
    - M'entraîner : `5a89b292`, `14e2512c`, `84885d6f`, `679a2e3e`.
    - Me tester, à créer : multiple de π/2 (tiré de `9e1f0575`) ; point symétrique d'un point remarquable par rapport à l'axe des
      ordonnées, comme 5π/6 (tiré de v0 de `679a2e3e`) ; par rapport à l'axe des abscisses, comme −π/6 (v1) ; par rapport à
      O, comme 7π/6 (v2).
11. Valeur exacte, réel de plus d'un tour
    - M'entraîner : `9e1f0575`, `679a2e3e`.
    - Me tester, à créer : multiple de π/2, comme −7π (tiré de `9e1f0575`) ; dénominateur 3, 4 ou 6, comme 17π/6 (tiré de v3
      de `679a2e3e`).
12. Angles associés, cos x et sin x connus
    - M'entraîner : `b4dd83ff`.
    - Me tester, à créer, donner le cosinus et le sinus : de −x ; de π − x ; de π + x ; d'un réel comme 4π/5 quand on
      connaît cos(π/5) et sin(π/5), la symétrie étant à trouver.
13. cos x à partir de sin x, ou l'inverse
    - M'entraîner : `ee4e2ac6`, `7dba5a1d`.
    - Me tester, à créer, résultat entier sous la racine ou non, signe à trouver par l'intervalle : cos x cherché (tiré de
      `ee4e2ac6`) ; sin x cherché (tiré de `7dba5a1d`).
14. Réel dont on connaît le cosinus et le sinus (aucun modèle publié)
    - M'entraîner : les deux modèles neufs de « Me tester ».
    - Me tester, à créer : réel de ]−π ; π] ; réel de [0 ; 2π[.

`679a2e3e` mêle un seul tour et plus d'un tour : il ne sert qu'à l'entraînement. `9e1f0575`, `2985f0c7`, `5a89b292` et `679a2e3e`
servent aussi à une série de préparation de Tle spé : ni découpés ni modifiés. Écartés : `c86a9989`, `8841143f` (cours),
`32696595` (Tle spé). π/2 − x et π/2 + x ne sont pas demandés.

À vérifier avant d'écrire les deux modèles de l'objectif 8 : la figure (cercle, quadrillage au dixième) se lit-elle sur
téléphone ? Sinon, revenir vers David.

**Résoudre un problème : validé par David le 2026-12-29.** 9 modèles à créer, 42 en tout.

15. Distance parcourue par un point qui tourne
    - M'entraîner : `eb4f8168`, `34e9cd14`, `b13ea56f`.
    - Me tester, à créer, autres contextes : nombre de tours ou fraction de tour donnés ; angle donné, en degrés ou en radians.
16. Angle ou nombre de tours
    - M'entraîner : `eb4f8168`, `34e9cd14`, `b13ea56f`.
    - Me tester, à créer, à partir de la distance parcourue : trouver l'angle ; trouver le nombre de tours complets.
17. Hauteur ou position d'un point qui tourne
    - M'entraîner : `1fd789e2`.
    - Me tester, à créer : hauteur, réel donné, axe plus haut que le rayon ; coordonnées du point sur un cercle de rayon R ;
      hauteur après une durée, le réel étant à trouver d'abord.
18. Longueur exacte, triangle rectangle, angle en radians (aucun modèle publié)
    - M'entraîner : les deux modèles neufs de « Me tester ».
    - Me tester, à créer, sur une figure, angle π/6, π/4 ou π/3 : hypoténuse connue ; hypoténuse cherchée.

Les trois problèmes publiés mêlent distance et angle : ils servent à l'entraînement de 15 et de 16.
