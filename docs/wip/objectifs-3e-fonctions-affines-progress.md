---
title: Objectifs du chapitre « Lire une droite : les fonctions affines » (3e)
date: 2027-01-01
status: en cours, modèles écrits, brouillons à créer en prod
---

# Objectifs de `3e-fonctions-affines`

## Reprendre ici

- **État** : 25 modèles neufs validés et publiés (2027-01-01) ; fichier des 15 objectifs (50 modèles) généré, commité sur la branche,
  simulation « prêt à écrire » ; sonde des écritures : 61 essayées, 0 refusée. Aucune PR ouverte.
- **Prochaine action** : après l'accord, remplir `SERIES` dans `objectifs.py` (dossier `docs/wip/questions/objectifs-3e-fonctions-affines/`),
  régénérer, ôter ces séries de `scripts/series/chapitres/3-fonctions-affines.json`, simuler `creer-series-chapitre.ts`, PR, merge ;
  puis David lance `creer-objectifs-chapitre.ts --publier`, ensuite `retirer-series-remplacees.ts --publier`.
- **En attente de David** : accord pour retirer du modèle de chapitre 5 séries (servent nulle part ailleurs) : 3 Applications
  (`f1b57bb8`, `5c873085`, `f9eab6c0`) et 2 Problèmes (`4a8d0a7b`, `44601a7c`). Restent 8 séries.
- **Pièges** : notation de 3e `f(x) = ax + b` ; les modèles de 2de écrivent `mx + p`, à ne pas reprendre sans le dire.
- **Worktree** : `../ubumaths-wt-objectifs-3e-fonctions-affines`, branche `feat/objectifs-3e-fonctions-affines-objectifs`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Le chapitre

- Un seul modèle de chapitre de 3e sur ce sujet : `112d8ebb` (brouillon, aucune classe liée, aucun document, 13 séries,
  0 objectif), lu en prod le 2027-01-01.
- Points reliés, tous attendus : 3-044 (reconnaître une fonction affine, expression ou droite), 3-066 (calculer une image),
  3-045 (lire l'ordonnée à l'origine), 3-067 (lire le coefficient directeur).
- BO : « Définir et utiliser les fonctions affines. Déterminer graphiquement les coefficients d'une fonction affine. »
- Séries : `scripts/series/chapitres/3-fonctions-affines.json`.
- Ailleurs dans l'année : notion de fonction (ch. 5 : lire image et antécédents sur une courbe), fonctions linéaires (ch. 7),
  équations et inéquations (ch. 8).

## Liste validée par David (2027-01-01 : « oui », n° 5 et n° 7 compris)

**L'expression d'une fonction affine**

1. Reconnaître une fonction affine à partir de son expression
2. Donner le coefficient directeur et l'ordonnée à l'origine à partir de l'expression
3. Calculer une image par une fonction affine
4. Calculer l'antécédent d'un nombre par une fonction affine
5. Trouver l'expression d'une fonction affine quand on connaît f(0) et une autre image

**La droite d'une fonction affine**

6. Reconnaître une fonction affine à partir de sa représentation graphique
7. Dire si un point est sur la droite d'une fonction affine
8. Tracer la droite d'une fonction affine

**Lire une droite**

9. Lire l'ordonnée à l'origine sur une droite
10. Lire le coefficient directeur sur une droite
11. Trouver l'expression d'une fonction affine à partir de sa droite
12. Retrouver la droite d'une fonction affine parmi plusieurs

**Situations concrètes**

13. Traduire une situation par une fonction affine
14. Résoudre un problème avec une fonction affine
15. Comparer deux tarifs

Couverture : 3-044 par 1 et 6 ; 3-066 par 3 ; 3-045 par 9 ; 3-067 par 10.

- N° 5 : pas écrit au BO de 3e ; limité à f(0) donné, comme la série actuelle (variation 0 de `8725107f`, accord de David du
  2026-12-15). Le cas de deux images quelconques reste en 2de.
- N° 7 : voisin de l'objectif 12 du ch. 5 (« Dire si un point est sur la courbe d'une fonction »), dont les paquets avaient
  renvoyé `7c07749c` à ce chapitre-ci.
- Laissés de côté : lire une image ou un antécédent sur la droite (objectifs 9 et 10 du ch. 5) ; sens de variation et signe
  (2de).

## Paquets (validation 2)

### L'expression d'une fonction affine — validé par David (2027-01-01), reprise de `f12528c8` comprise

E = « M'entraîner », T = « Me tester ». (2de) = modèle de Seconde, repris tel quel, sans y toucher.

| Objectif | Modèle                                                                                | Paquets | État    |
| -------- | ------------------------------------------------------------------------------------- | ------- | ------- |
| 1        | `0d43f797` Reconnaître une fonction affine (oui ou non, sur l'expression)             | E       | existe  |
| 1        | O1a : cocher les fonctions affines, cas 1 (écritures directes : b − ax, x/3, x², a/x) | E, T    | à créer |
| 1        | O1b : cocher les fonctions affines, cas 2 (il faut développer pour le savoir)         | E, T    | à créer |
| 2        | `2d29792b` Vocabulaire des fonctions affines                                          | E       | existe  |
| 2        | `9414e0a3` Lire les coefficients d'une fonction affine sur son expression             | E       | existe  |
| 2        | O2a : donner a et b, cas 1 (ordre b − ax, −x, x/4)                                    | E, T    | à créer |
| 2        | O2b : donner a et b, cas 2 (a ou b nul : f(x) = 5x, f(x) = 5)                         | E, T    | à créer |
| 2        | O2c : donner a et b, cas 3 (il faut d'abord développer ou réduire)                    | E, T    | à créer |
| 3        | `15ddcc75` Déterminer une image par une fonction affine                               | E       | existe  |
| 3        | O3a = `3a5e4e20`, déjà publié (calculer une image, nombres négatifs)                  | E, T    | existe  |
| 3        | O3b : calculer une image, cas 2 (coefficient en fraction)                             | E, T    | à créer |
| 4        | `c94c0a9d` Méthode : image ou antécédent, quel calcul ?                               | E       | existe  |
| 4        | `f12528c8` Calculer l'antécédent d'un nombre : fonction affine (2de)                  | E, T    | existe  |
| 4        | O4a : calculer un antécédent, coefficient en fraction                                 | E, T    | à créer |
| 5        | O5a : f(0) et une autre image données : trouver b, puis a (deux cases)                | E       | à créer |
| 5        | O5b : f(0) et une autre image données : donner f(x), cas 1 (a entier)                 | E, T    | à créer |
| 5        | O5c : f(0) et une autre image données : donner f(x), cas 2 (a en fraction)            | E, T    | à créer |

Écartés : `d2f5d635` (ses trois variations portent sur trois objectifs différents ; il reste dans la série Méthodes) ;
`8725107f` (une seule de ses cinq variations donne f(0)) ; `d91b23fc`, `610298b0`, `8dc55a44`, `637a8592`, `d49de3f3` (2de,
notation mx + p ou ensemble de solutions). `0d43f797`, `9414e0a3`, `15ddcc75` mélangent les cas, donc pas dans T.

### La droite d'une fonction affine — validé par David (2027-01-01), reprise de `cb6ffb18` et `6696fe6a` comprise

(1re) = modèle de 1re générale, repris tel quel, sans y toucher.

| Objectif | Modèle                                                                                 | Paquets | État    |
| -------- | -------------------------------------------------------------------------------------- | ------- | ------- |
| 6        | `1c5bce2c` Reconnaître une fonction affine (oui ou non, sur la courbe)                 | E       | existe  |
| 6        | O6a : cocher les tracés qui représentent une fonction affine (horizontale, brisée…)    | E, T    | à créer |
| 7        | `7c66b3fa` Un point est-il sur la courbe ? Formule du premier degré (ch. 5)            | E       | existe  |
| 7        | `7c07749c` Déterminer si un point appartient à la courbe d'une fonction affine         | E       | existe  |
| 7        | O7a : cocher les points de la droite, cas 1 (entiers ; piège : coordonnées inversées)  | E, T    | à créer |
| 7        | O7b : cocher les points de la droite, cas 2 (coefficient en fraction)                  | E, T    | à créer |
| 8        | `3b107d4d` Méthode : quels points pour tracer la droite d'une fonction affine ?        | E       | existe  |
| 8        | `b213f446` Représenter graphiquement une fonction affine                               | E       | existe  |
| 8        | `cb6ffb18` Tracer la droite d'une fonction affine : cas 1 (1re ; f(x) = b + ax)        | E, T    | existe  |
| 8        | `6696fe6a` Tracer la droite d'une fonction affine : cas 2 (1re ; coefficient fraction) | E, T    | existe  |
| 8        | O8a : tracer la droite, cas 3 (fonction constante : droite horizontale)                | E, T    | à créer |

`1c5bce2c`, `7c07749c` : oui ou non, une chance sur deux, donc pas dans T. Le bloc `courbe` ne trace une verticale qu'en
pointillés (asymptote) : pas de droite verticale dans O6a. `216555e7` (1re) écarté : doublon de `b213f446`.

### Lire une droite — validé par David (2027-01-01), reprise de `e13e163a` et trois coups de pouce compris

| Objectif | Modèle                                                                                    | Paquets | État    |
| -------- | ----------------------------------------------------------------------------------------- | ------- | ------- |
| 9, 10    | `bd86ee42` Méthode : lire a et b sur la droite d'une fonction affine                      | E       | existe  |
| 9        | `c64028b0` Lire l'ordonnée à l'origine                                                    | E, T    | existe  |
| 9        | O9a : lire l'ordonnée à l'origine, graduations autres que 1                               | E, T    | à créer |
| 10       | `0d0e88f5` Lire un coefficient directeur entier                                           | E, T    | existe  |
| 10       | `b9771108` Lire un coefficient directeur fractionnaire                                    | E, T    | existe  |
| 10       | O10a : lire le coefficient directeur, graduations autres que 1                            | E, T    | à créer |
| 11       | `51a8db37` Lire l'expression d'une fonction affine sur sa droite                          | E       | existe  |
| 11       | O11a : trouver l'expression, cas 1 (a entier)                                             | E, T    | à créer |
| 11       | `e13e163a` Trouver l'expression d'une fonction affine à partir de sa droite (1re)         | E, T    | existe  |
| 12       | O12a : calculer f(0) et f(1), puis choisir la droite                                      | E       | à créer |
| 12       | O12b : choisir la droite parmi quatre, cas 1 (a entier ; pièges : signe, a et b échangés) | E, T    | à créer |
| 12       | O12c : choisir la droite parmi quatre, cas 2 (a en fraction ; piège : fraction renversée) | E, T    | à créer |

- `c64028b0`, `0d0e88f5`, `b9771108` n'ont aucun coup de pouce : en ajouter un à chacun (modèles publiés ; rien d'autre ne
  change ; simulation par la session, écriture par David).
- Écartés : `78837d2d`, `38d799f3` (2de : coup de pouce et correction en m et p) ; `e7476d57` (signes de m et p, 2de) ;
  `27ac630c` (brouillon « Relier une droite à sa fonction affine », en attente de l'essai de David).

### Situations concrètes — validé par David (2027-01-01), reprise de `0b8bc905` et `2d014bcb` comprise

| Objectif | Modèle                                                                                      | Paquets | État    |
| -------- | ------------------------------------------------------------------------------------------- | ------- | ------- |
| 13       | `0b8bc905` Exprimer une grandeur en fonction d'une autre : cas 1 (2de)                      | E, T    | existe  |
| 13       | O13a : traduire par une fonction affine, le prix par unité étant annoncé avant le prix fixe | E, T    | à créer |
| 14       | `1250978f` Problème : un tarif affine, image et antécédent                                  | E       | existe  |
| 14       | `2d014bcb` Modéliser une situation par une fonction affine (2de ; trois questions)          | E       | existe  |
| 14       | `8df7498a` Problème : lire a et b sur une droite en contexte                                | E, T    | existe  |
| 14       | O14a : problème sans formule donnée, cas 1 (il faut une image)                              | E, T    | à créer |
| 14       | O14b : problème sans formule donnée, cas 2 (il faut un antécédent)                          | E, T    | à créer |
| 15       | `d65fe544` Problème : comparer deux tarifs (prix, puis tarif le moins cher)                 | E, T    | existe  |
| 15       | O15a : pour combien d'unités les deux tarifs coûtent-ils le même prix ?                     | E, T    | à créer |
| 15       | O15b : deux droites tracées : à partir de combien d'unités le tarif B est-il moins cher ?   | E, T    | à créer |

Écartés : `cb545bd7` (4e : deux de ses variations ne sont pas affines) ; `db8158bd` (2de : mélange les objectifs 14 et 15) ;
`e004ffae`, `bc10c7a1` (2de : inéquation ; équation de droite par deux points).

Bilan des quatre groupes : 25 modèles neufs (10, 4, 6, 5 ; O3a existait déjà à l'identique, `3a5e4e20`, chapitre 5) et 3 modèles publiés à compléter d'un coup de pouce.
