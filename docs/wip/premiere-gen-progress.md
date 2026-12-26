# Chantier `premiere-gen` — modèles de chapitre de 1re générale (maths de l'enseignement scientifique)

## Reprendre ici

_Mis à jour le 2026-12-18, ch. 6 fait : les 6 chapitres de l'année ont leurs séries._

- **État** : 6 modèles `1_GEN` en prod, 64 points reliés ; séries des 6 chapitres en prod (24, 23, 18, 17, 19, 21) ·
  **Prochaine action** : aucune série à faire ; archiver ce journal une fois les 6 modèles publiés et liés à une classe (David, 2026-12-18) ·
  **En attente de David** : rien · **Pièges en cours** : les 6 modèles de chapitre sont en
  brouillon et liés à aucun chapitre de classe : les séries n'atteindront les élèves qu'une fois les modèles publiés
  et instanciés dans une classe · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `chapitres-niveau`, lancé depuis `/series-chapitre 1_GEN` (pas de journal d'année pour le niveau).

## Existant (prod, lecture seule, 2026-12-15)

- **Aucun modèle de chapitre** `1_GEN`, aucun fichier `scripts/series/chapitres/1_GEN-*.json`.
- Une classe `1_GEN` en prod ; 75 modèles de questions publiés portent le niveau `1_GEN`.
- **64 points** `1_GEN` non archivés, tous rangés dans l'arbre (`node_id`) :

| Rubrique                                          | Points | Premier code |
| ------------------------------------------------- | ------ | ------------ |
| Automatismes > Fonctions et représentations       | 3      | 1GEN-062     |
| Analyse de l'information chiffrée                 | 9      | 1GEN-001     |
| Phénomènes aléatoires                             | 6      | 1GEN-009     |
| Phénomènes d'évolution > Variation linéaire       | 13     | 1GEN-013     |
| Phénomènes d'évolution > Modélisation quadratique | 10     | 1GEN-022     |
| Phénomènes d'évolution > Variation exponentielle  | 23     | 1GEN-028     |

Automatismes en base : seulement 3 points (signe d'une fonction lu sur la courbe 062, droite par un point et son
coefficient directeur 063, coefficient directeur par deux points 064). Les autres automatismes du BO (évolutions,
calcul, statistiques, probabilités) n'ont pas de point `1_GEN` : sans doute portés par les points de 2de.

BO (`src/lib/server/programmes/transcriptions/1_GEN.md`) : trois parties thématiques (information chiffrée,
phénomènes aléatoires, phénomènes d'évolution) et une transversale (automatismes, « pas de chapitre
spécifique »). Pas de durée indiquée. Module de 1 h 30 par semaine.

## Découpage validé (2026-12-15)

Ordre, coupe de la variation exponentielle et titres validés par David le 2026-12-15.

| #   | Période      | Chapitre                                                       | Contenu du BO                                             | Sem. | État |
| --- | ------------ | -------------------------------------------------------------- | --------------------------------------------------------- | ---- | ---- |
| 1   | sept. – oct. | Ajouter la même quantité : la variation linéaire               | Variation linéaire (13) + automatismes droites (063, 064) | 6    | neuf |
| 2   | nov.         | Prévoir à partir de données : l'ajustement affine              | Analyse de l'information chiffrée (9)                     | 4    | neuf |
| 3   | déc. – janv. | Trouver un sommet : les fonctions du second degré              | Modélisation quadratique (10) + automatisme signe (062)   | 6    | neuf |
| 4   | févr. – mars | Évoluer au même taux : les suites géométriques                 | Variation exponentielle, partie discrète                  | 5    | neuf |
| 5   | mars         | Répéter une expérience : l'indépendance                        | Phénomènes aléatoires (6)                                 | 4    | neuf |
| 6   | avr. – mai   | Évoluer en continu au même taux : les fonctions exponentielles | Variation exponentielle, partie continue                  | 6    | neuf |

Raisons des titres : 1, 4 et 6 forment un fil (ajouter la même quantité → évoluer au même taux → en continu au
même taux), qui suit le BO (exponentielle = prolongement des suites géométriques). Ch. 2 : l'ajustement sert à
prévoir (interpoler, extrapoler). Ch. 3 : le sommet est la question du chapitre (discriminant hors programme) ;
« trajectoire » trop physicien ; « Sortir du modèle linéaire : le second degré » écarté, c'est déjà le titre du
modèle de 1re spé. Ch. 5 : le geste (répéter une épreuve de Bernoulli) et la notion (indépendance).

Total : 31 semaines (+ 2 de marge ; juin : révisions et épreuves).

Raisons de l'ordre :

- Variation linéaire d'abord : droites et fonctions affines servent à l'ajustement affine (ch. 2).
- Information chiffrée juste après : l'ajustement affine réinvestit la droite tout de suite.
- Quadratique avant l'exponentielle : le BO l'ordonne ainsi (linéaire, quadratique, exponentielle).
- Probabilités entre les deux moitiés de l'exponentielle : domaines intercalés ; la répétition d'épreuves
  (`p^n`) profite des puissances revues avec les suites géométriques.
- Fonctions exponentielles en dernier : le BO les présente comme le prolongement des suites géométriques.

Choix de structure :

- **Variation exponentielle coupée en deux** (23 points, plus d'un tiers du programme) : suites géométriques
  (discret) puis fonctions `a^x`, exposant `1/n` et taux moyen (continu). Raison : rubrique trop longue pour un
  chapitre, et la coupe suit celle du BO lui-même (« prolongement des suites géométriques »).
- Automatismes répartis : 063, 064 au ch. 1 ; 062 au ch. 3.

## Création en prod

SQL (une transaction) passé par David le 2026-12-15 : 6 modèles `draft`, `grades = {1_GEN}`, auteur = celui des
autres modèles de chapitre, six sections chacun, `created_at` = 2026-12-15 18:00:00 UTC + rang en secondes. Relu
en lecture seule : 6 modèles dans l'ordre, six sections chacun, titres exacts. Aucun chapitre de classe lié : les
séries n'arriveront dans la classe `1_GEN` qu'au lien.

| #   | Modèle                                                         | id                                     |
| --- | -------------------------------------------------------------- | -------------------------------------- |
| 1   | Ajouter la même quantité : la variation linéaire               | `33488b06-ef58-4d3c-9c89-6e6e63759c65` |
| 2   | Prévoir à partir de données : l'ajustement affine              | `d2bf309e-47fa-4bb4-a7b5-f1a09ba978f5` |
| 3   | Trouver un sommet : les fonctions du second degré              | `3c92b11e-8268-4bf6-9442-74ea904980f0` |
| 4   | Évoluer au même taux : les suites géométriques                 | `c26b9e6b-1987-47a0-bb5f-8656d2a41e23` |
| 5   | Répéter une expérience : l'indépendance                        | `2410d7cc-4c64-4937-b38f-fce28f6cb667` |
| 6   | Évoluer en continu au même taux : les fonctions exponentielles | `3962d3c0-575d-4db0-af9f-369f490f87f5` |

## Chapitres de l'année

| #   | Chapitre                 | Séries                                        | Chantier                     |
| --- | ------------------------ | --------------------------------------------- | ---------------------------- |
| 1   | Variation linéaire       | ✅ 24 séries, `1_GEN-variation-lineaire.json` | `series-1gen-lineaire`       |
| 2   | Ajustement affine        | ✅ 23 séries, `1_GEN-ajustement.json`         | `series-1gen-ajustement`     |
| 3   | Second degré             | ✅ 18 séries, `1_GEN-second-degre.json`       | `series-1gen-second-degre`   |
| 4   | Suites géométriques      | ✅ 17 séries, `1_GEN-geometriques.json`       | `series-1gen-geometriques`   |
| 5   | Indépendance             | ✅ 19 séries, `1_GEN-independance.json`       | `series-1gen-independance`   |
| 6   | Fonctions exponentielles | ✅ 21 séries, `1_GEN-exponentielles.json`     | `series-1gen-exponentielles` |

## Répartition des points (validée le 2026-12-15)

Migration `20261215113912_chapter_template_points_1gen.sql` (#4135) : essai local 64/64, garde rouge si un point
manque, rien sans les modèles ; `security-auditor` sans finding bloquant.

Règle : la rubrique du BO donne le chapitre (linéaire → 1, information chiffrée → 2, quadratique → 3, aléatoire
→ 5). La rubrique « Variation exponentielle » est coupée entre 4 et 6 : ses 23 points sont tous listés.

Exceptions (automatismes) :

| Point    | Chapitre | Raison                                                       |
| -------- | -------- | ------------------------------------------------------------ |
| 1GEN-063 | 1        | tracer une droite par un point et son coefficient directeur  |
| 1GEN-064 | 1        | coefficient directeur par deux points                        |
| 1GEN-062 | 3        | signe lu sur la courbe, avec le signe d'une forme factorisée |

Variation exponentielle → ch. 4 (12) : 028, 029, 030, 031 (définition, terme de rang n, variation, représentation
des suites géométriques), 039, 057 (terme de rang donné), 041, 058 (représentation des termes), 038, 056
(reconnaître, modéliser un phénomène discret ou continu : introduit avec les suites), 044 (seuil par le calcul :
termes successifs), 061 (seuil avec un outil numérique : tableur sur la suite).

Variation exponentielle → ch. 6 (11) : 032 à 036 (fonctions a^x, propriétés, variations, courbe, exposant 1/n),
037, 040 (taux moyen, qui demande l'exposant 1/n), 042, 059 (courbe d'une exponentielle), 043 (ordres de
grandeur), 060 (seuil sur la courbe).

Laissés dans leur rubrique malgré un lien : 003, 007, 045 (ajustement affine, réinvestit les droites du ch. 1) ;
017, 048 (phénomène linéaire discret ou continu, ch. 1).

## Préparations à revoir

| Chapitre                    | Prérequis retenus                                                                                                                                                                                                                                                                                                  | Manquants | À revoir quand…                                                               |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------- | ----------------------------------------------------------------------------- |
| 1. Variation linéaire       | Fonctions affines et inéquations : image et coefficients d'une fonction affine (3e : 15ddcc75, 9414e0a3), inéquation ax + b > 0 et mise en inéquation (2de : 75439740, ab668c94)                                                                                                                                   | aucun     | —                                                                             |
| 2. Ajustement affine        | Proportions et moyennes : proportion d'une partie dans un tout (2de : 45a3c8bd carte, 526af634, 5b3bef9f, c2497d96), moyenne d'un tableau d'effectifs, somme = effectif × moyenne (4e : d751d7b3, 8a679d73)                                                                                                        | aucun     | — ; ✅ 2026-12-23 (#4512) : carte de 4e `9dc7c5b6` (moyenne pondérée) en n° 2 |
| 3. Second degré             | Fonction carré : carte, vrai/faux, courbe, variations, signe (2de : 88e0b0b9 carte, f4fd3a1a, 602bd8d7, a1cd5403, 71c7933f) ; produit nul et signe d'un produit (2de : 3cf9da89, bb3b8e76, f0163416, 6bb5ff09)                                                                                                     | aucun     | —                                                                             |
| 4. Suites géométriques      | Évolutions en pourcentage : carte variation absolue, coefficient, taux ; coefficient multiplicateur et taux, vrai/faux ; appliquer une évolution ; coefficient d'une évolution répétée ; évolutions successives, vrai/faux et composition (2de : c42c5055 carte, ab45b11e, c4372fd8, 8b59ca4b, 8f3f3640, 36abc642) | aucun     | —                                                                             |
| 5. Indépendance             | Évènements et probabilités : carte réunion et intersection, évènement contraire (dont « au moins une fois »), vrai/faux réunion et intersection, P(A ∪ B) et P(A ∩ B), probabilité « et » dans un tableau d'effectifs (3e, 2de : 72267870 carte, 247fddd1, 964ccd10, cd2ffd9b, 2c0bc696)                           | aucun     | —                                                                             |
| 6. Fonctions exponentielles | Puissances et évolutions répétées : carte des règles de calcul, produit et quotient de puissances, vrai/faux, quelle règle (3e : 3ec2075b carte, 50c3bc2f, 31f959ed, 78029184), puissance d'une puissance (2de : a1ae1558), coefficient d'une évolution répétée (2de : 8b59ca4b)                                   | aucun     | —                                                                             |
