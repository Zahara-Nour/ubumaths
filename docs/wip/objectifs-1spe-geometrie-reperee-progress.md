---
title: Objectifs de « Calculer pour démontrer : la géométrie repérée » (1re spé)
date: 2026-12-29
status: étapes 1 et 2 validées, étape 3 en cours (modèles relus, publication et écriture des objectifs à lancer)
---

# Objectifs du chapitre « Calculer pour démontrer : la géométrie repérée » (1re spé)

## Reprendre ici

- **État** : 42 modèles relus et validés par David le 2026-12-29 ; fichier des 22 objectifs écrit
  (`scripts/objectifs/chapitres/1_SPE-geometrie-reperee.json`, section « Les exercices »). Retrait de quatre séries
  accordé par David le 2026-12-29 : les trois « Applications » et « Configurations dans un repère · Problèmes ».
- **Prochaine action** : une fois les modèles publiés, simuler `creer-objectifs-chapitre.ts` puis donner à David la commande
  `--publier` ; vérifier en base ; puis `retirer-series-remplacees.ts` ; puis étape 6 (`objectifs-lots.md`, archivage).
- **En attente de David** : lancer `publier-lot.ts --publier` sur `scripts/questions/1spe-objectifs-repere-{normal,projete,cercle,figure}`.
- **Pièges** : l'intersection d'un cercle ou d'une parabole avec une droite parallèle à un axe, et les points
  équidistants d'un axe et d'un point, sont des approfondissements, jamais des objectifs. `64f54fc1` sert aussi en 2de.
- **Worktree** : `../ubumaths-wt-objectifs-1spe-geometrie-reperee`, branche `feat/objectifs-1spe-geometrie-reperee-suite`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[équations dans l'espace (Tle spé)](../archive/wip/objectifs-tspe-equations-espace-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `aa4c302c-bfd1-4ba3-b970-f155074f486f`, en brouillon, aucune classe liée, 16 séries, dont
  3 « Applications » (`b76665b7`, `9b1bd5da`, `9d168495`).
- 14 points du programme : 11 attendus, 3 approfondissements.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Vecteur normal et équations de droites**

1. Donner un vecteur normal à une droite
2. Dire si deux droites données par leurs équations sont perpendiculaires
3. Écrire une équation d'une droite avec un point et un vecteur normal
4. Écrire une équation de la perpendiculaire à une droite passant par un point
5. Écrire une équation d'une médiatrice ou d'une hauteur
6. Choisir un point et un vecteur normal pour écrire une équation de droite

**Projeté orthogonal et distance**

7. Dire si un point est le projeté orthogonal d'un autre sur une droite
8. Calculer les coordonnées du projeté orthogonal d'un point sur une droite
9. Calculer la distance d'un point à une droite
10. Calculer les coordonnées du symétrique d'un point par rapport à une droite

**Équations de cercles**

11. Écrire une équation d'un cercle avec son centre et son rayon
12. Écrire une équation d'un cercle avec son centre et un point, ou avec un diamètre
13. Lire le centre et le rayon d'un cercle sur son équation
14. Trouver le centre et le rayon d'un cercle à partir de son équation développée
15. Dire si une équation est celle d'un cercle, d'un point ou de l'ensemble vide
16. Dire si un point est sur un cercle, à l'intérieur ou à l'extérieur
17. Écrire une équation de la tangente à un cercle en un point

**Étudier une figure dans un repère**

18. Choisir un repère adapté à une figure
19. Donner les coordonnées des points d'une figure dans un repère choisi
20. Trouver la nature d'un triangle ou d'un quadrilatère avec des coordonnées
21. Résoudre un problème concret à l'aide d'un repère
22. Résoudre un problème qui enchaîne droites, projeté orthogonal et cercle

### Points du programme

| Objectifs | Points (1SPE-)          |
| --------- | ----------------------- |
| 1 à 6     | 327, 330, 417           |
| 7 à 10    | 328, 331                |
| 11 à 17   | 329, 332, 333, 418, 419 |
| 18 à 22   | 437                     |

Tous les points attendus sont couverts. Approfondissements, donc jamais objectifs : 334, 335, 420.

Le programme ne nomme ni le symétrique (10) ni la tangente à un cercle (17) : ce sont des usages du projeté et du
vecteur normal. La tangente a déjà des modèles dans le chapitre (`9901905a` v4, `c244ebc1`), le symétrique aucun.

## Étape 2 : les deux paquets

`71d10661`, `e710f32f` et `ecb6c280` servent aussi en Tle spé : ne pas les découper sur place.

**Vecteur normal et équations de droites : validé par David le 2026-12-29.** 13 modèles à créer.

1. Donner un vecteur normal
   - M'entraîner : `71d10661`.
   - Me tester, à créer : équation cartésienne, avec une variable absente ou des termes des deux côtés ; équation
     réduite ; « coche tous les vecteurs normaux à la droite », vecteurs directeurs parmi les choix.
2. Droites perpendiculaires ou non
   - M'entraîner, à créer : un modèle guidé (les deux vecteurs normaux, leur produit scalaire, la conclusion).
   - Me tester, à créer, mêmes trois choix partout (perpendiculaires ; parallèles ; sécantes, mais pas
     perpendiculaires) : deux équations cartésiennes ; deux équations réduites, ou une de chaque.
3. Équation avec un point et un vecteur normal
   - M'entraîner : `03e2dd42`, `e710f32f`.
   - Me tester, à créer : un modèle, dont le cas d'une coordonnée nulle.
4. Perpendiculaire passant par un point
   - M'entraîner : `518f7f0b`.
   - Me tester, à créer : droite donnée par une équation cartésienne ; par une équation réduite ; par deux points.
5. Médiatrice ou hauteur
   - M'entraîner : `c2add21a`, `81811b59`.
   - Me tester, à créer, sans figure : médiatrice, dont « l'ensemble des points M tels que MA = MB » ; hauteur.
6. Choisir un point et un vecteur normal
   - M'entraîner : `9901905a`.
   - Me tester, à créer, mêmes quatre choix partout (vecteur AB et A ; vecteur AB et C ; vecteur AB et le milieu de
     [AB] ; vecteur BC et A) : un modèle, où l'on demande une médiatrice, une hauteur, une perpendiculaire ou une tangente.

`ecb6c280` n'est dans aucun paquet : question de cours, elle reste dans la série Cours.

**Projeté orthogonal et distance : validé par David le 2026-12-29.** 8 modèles à créer. `e0f35980` sert aussi en Tle spé ;
question de cours, il n'est dans aucun paquet.

7. Projeté orthogonal ou non
   - M'entraîner, à créer : un modèle guidé (H est-il sur d ? le vecteur MH est-il colinéaire au vecteur normal ?).
   - Me tester, à créer : un modèle à trois choix (oui ; non, H n'est pas sur d ; non, (MH) n'est pas perpendiculaire à d).
8. Coordonnées du projeté orthogonal
   - M'entraîner : `bd4bf029`, `9bea5ec2`.
   - Me tester, à créer : droite donnée par une équation, dont une droite parallèle à un axe ; droite donnée par deux
     points, ou par un point et un vecteur directeur.
9. Distance d'un point à une droite
   - M'entraîner : `4cb98be9`, `f6c423de`.
   - Me tester, à créer, en valeur exacte et sans parler du projeté : droite donnée par une équation ; droite donnée par
     deux points.
10. Symétrique d'un point par rapport à une droite
    - M'entraîner, à créer : un modèle guidé (le projeté H, puis H milieu de [MM′]).
    - Me tester, à créer : un modèle.

**Équations de cercles : validé par David le 2026-12-29.** 13 modèles à créer. Les modèles repris ne servent que dans ce
chapitre.

11. Équation avec le centre et le rayon
    - M'entraîner : `3a6583b5`.
    - Me tester, à créer : rayon entier ou décimal ; rayon avec une racine carrée.
12. Équation avec le centre et un point, ou un diamètre
    - M'entraîner : `9982b4f8`, `a6d7b414`.
    - Me tester, à créer : centre et point ; diamètre.
13. Lire le centre et le rayon
    - M'entraîner : `72ae4d67`.
    - Me tester, à créer : un modèle, dont une coordonnée du centre nulle et un rayon avec une racine carrée.
14. Centre et rayon depuis l'équation développée
    - M'entraîner : `fbdb68f9`, `60a428b9`.
    - Me tester, à créer : équation complète ; équation où un terme manque (pas de x, pas de y ou pas de constante).
15. Cercle, point ou ensemble vide
    - M'entraîner : `d7ad48d8`.
    - Me tester, à créer : un modèle à trois choix (cercle ; un seul point ; ensemble vide) ; « coche toutes les équations
      de cercles », avec des équations comme x² − y² = 4 ou x² + 2y² = 9 parmi les choix.
16. Sur le cercle, à l'intérieur ou à l'extérieur
    - M'entraîner : `1602c40d`.
    - Me tester, à créer : un modèle à trois choix, avec l'équation du cercle ou avec son centre et son rayon.
17. Tangente à un cercle en un point
    - M'entraîner, à créer : un modèle guidé (le rayon donne un vecteur normal, puis l'équation).
    - Me tester, à créer : centre donné ; cercle donné par son équation.

`47d451b4` et `8162b904` ne sont dans aucun paquet : questions de cours. `c244ebc1` (la route tangente au rond-point)
attend l'objectif 21.

**Étudier une figure dans un repère : validé par David le 2026-12-29.** 8 modèles à créer.

18. Choisir un repère
    - M'entraîner : `75d7d754`.
    - Me tester, à créer : « coche tous les repères orthonormés » pour une figure donnée (carré, rectangle, triangle
      rectangle, triangle isocèle).
19. Coordonnées des points d'une figure
    - M'entraîner : `9f4c4a19`.
    - Me tester, à créer : repère formé par deux côtés d'un carré, avec des coordonnées en fractions ; repère d'unité 1
      dans un rectangle ou un triangle dont on donne les longueurs.
20. Nature d'un triangle ou d'un quadrilatère
    - M'entraîner : `31af88ed` ; à créer : un modèle guidé sur un quadrilatère.
    - Me tester, à créer : triangle (rectangle ; isocèle ; rectangle isocèle ; quelconque) ; quadrilatère
      (parallélogramme sans plus ; losange ; rectangle ; carré).
21. Problème concret
    - M'entraîner et Me tester, mêmes modèles, sans indice dans Me tester : `376b97ef`, `c244ebc1`.
22. Problème qui enchaîne droites, projeté et cercle
    - M'entraîner : `75a03073`, `bbafb6dd`.
    - Me tester, à créer : cercle de centre donné, tangent à une droite ; cercle passant par trois points.

`31af88ed` sert au chapitre du produit scalaire, pris par une autre session : repris tel quel. `f60d5079` et `67c491ca`
traitent le même sujet que l'objectif 20, mais pour la 2de seulement : pas repris.

## Étape 3 : les modèles (2026-12-29)

- Écrits par `docs/wip/questions/objectifs-1spe-repere-<groupe>.py` et `objectifs_repere_commun.py` (tout est calculé).
  ⚠️ Relancer un script réécrit les fichiers **sans leur `id`** : le remettre avant de commiter.
- Vérifié : simulation contre la prod (42 verts), LaTeX (4 643 formules, 0 en défaut), affichage des 42 fiches en base
  locale à la largeur d'un téléphone (0 formule en erreur, 0 débordement), énoncé de 13 modèles et correction de 6 lus à l'écran.
- « Projeté orthogonal » : titres « Dans le plan, calculer… », le titre court est déjà pris par la Terminale.
