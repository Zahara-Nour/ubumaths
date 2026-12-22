# Chantier `cinquieme` — modèles de chapitre de 5e

## Reprendre ici

_Mis à jour le 2026-12-22 : les 15 chapitres de 5e ont leurs séries._

- **État** : 15 modèles `5` en prod (`draft`), 143 points reliés ; séries des 15 chapitres faites · **Prochaine
  action** : cinq Préparations de 3e et de 4e à ouvrir par des cartes de cours de 5e (validé par David ; branche
  `feat/preparations-cours-5e`), puis PR et merge · **En attente de David** : lancer
  `creer-series-chapitre.ts --publier` sur `3-espace`, `3-vecteurs`, `3-fonctions-affines`, `4-translation`,
  `4-inverse` · **Pièges** : aucun chapitre de classe lié, donc séries publiées nulle part tant qu’une classe n’est pas
  liée · **Worktree** : `../ubumaths-wt-preparations-cours-5e`.

---

Skill `chapitres-niveau`, niveau `5` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-18)

Aucun modèle de chapitre `5`. Aucun fichier `scripts/series/chapitres/5-*.json`.

143 points `5` non archivés :

| Rubrique                                                  | Points | Premier code |
| --------------------------------------------------------- | ------ | ------------ |
| Nombres et calculs › Opérations                           | 15     | 5-001        |
| Nombres et calculs › Nombres relatifs                     | 16     | 5-012        |
| Nombres et calculs › Nombres rationnels                   | 4      | 5-025        |
| Nombres et calculs › Puissances                           | 6      | 5-028        |
| Nombres et calculs › Calcul littéral et algébrique        | 16     | 5-034        |
| Espace et géométrie › Repérage sur une droite et le plan  | 4      | 5-046        |
| Espace et géométrie › Représentation de l'espace (+ aut.) | 9      | 5-144        |
| Espace et géométrie › Transformations                     | 2      | 5-054        |
| Espace et géométrie › Angles (+ aut.)                     | 2      | 5-056        |
| Espace et géométrie › Triangles                           | 12     | 5-058        |
| Espace et géométrie › Parallélogrammes                    | 10     | 5-067        |
| Données et probabilités › Statistiques                    | 18     | 5-075        |
| Données et probabilités › Probabilités                    | 3      | 5-082        |
| Proportionnalité, fonctions › Proportionnalité            | 9      | 5-085        |
| Proportionnalité, fonctions › Fonctions                   | 10     | 5-092        |
| La pensée informatique (transversale)                     | 7      | 5-100        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-4/5-*.md`) ne donne ni durées ni ordre annuel. Il range
l'aire du disque (5-052) sous « Représentation de l'espace », avec le volume du cylindre.

## Découpage validé (David, 2026-12-18 : ordre, structure avec les puissances à part, titres recommandés)

| #   | Période      | Titres proposés (1er = recommandé)                                                                                                       | Contenu du BO                                                                                                       | Pts | Sem. |
| --- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | --- | ---- |
| 1   | Sept.        | Calculer dans le bon ordre : les priorités opératoires · Écrire un calcul en une ligne : enchaîner les opérations                        | Opérations : sens, ÷ décimal, enchaîner, traduire en expression, somme/produit, priorités, distributivité numérique | 12  | 2,5  |
| 2   | Sept. – oct. | Aller sous zéro : les nombres relatifs · Se repérer de part et d'autre de zéro : nombres relatifs et coordonnées                         | Relatifs : définir, opposé, valeur absolue, droite graduée, comparer, ranger + Repérage (droite, repère)            | 13  | 2,5  |
| 3   | Oct.         | Faire un demi-tour : la symétrie centrale · Reconnaître des parallèles : symétrie centrale et angles                                     | Transformations (demi-tour) + Angles (équerre, alternes-internes, correspondants)                                   | 4   | 2    |
| 4   | Nov.         | Calculer sous zéro : additionner et soustraire des relatifs · Mesurer des écarts : addition et soustraction des relatifs                 | Relatifs : +, −, parenthèses, enchaîner, problèmes                                                                  | 7   | 2    |
| 5   | Nov.         | Tester une division sans la poser : multiples et diviseurs · Repérer les nombres divisibles : critères de divisibilité                   | Opérations : multiples, diviseurs, critères par 3 et par 9                                                          | 3   | 1,5  |
| 6   | Déc.         | Prouver avec les angles : les triangles · Tracer les droites d'un triangle : hauteurs et médianes                                        | Triangles : somme des angles (et sa démonstration), construire, médiatrices, aire, hauteurs, médianes               | 12  | 2,5  |
| 7   | Déc. – janv. | Ajouter des parts différentes : les fractions · Mettre au même dénominateur : additionner des fractions                                  | Rationnels : comparer, +, −, problèmes                                                                              | 4   | 2    |
| 8   | Janv.        | Raisonner sur des parts : proportionnalité et pourcentages · Reconnaître la proportionnalité : tableaux, graphiques et pourcentages      | Proportionnalité : proportions, pourcentages, coefficient, tableau, graphique                                       | 9   | 2,5  |
| 9   | Févr.        | Reconnaître un quadrilatère : les parallélogrammes · Prouver la nature d'une figure : les parallélogrammes                               | Parallélogrammes : définition, propriétés, particuliers, aires, conversions                                         | 10  | 2,5  |
| 10  | Févr.        | Écrire un produit répété : carrés et cubes · Multiplier un nombre par lui-même : les puissances                                          | Puissances : carré, cube, carrés de 0 à 12, calculs                                                                 | 6   | 1,5  |
| 11  | Mars         | Écrire une règle pour tous les nombres : le calcul littéral · Calculer avec des lettres : les expressions littérales                     | Calcul littéral : formules, substitution, développer, factoriser, réduire, prouver, contre-exemple                  | 11  | 2    |
| 12  | Mars – avr.  | Résumer des données et prévoir le hasard : statistiques et probabilités · Lire et représenter des données : statistiques et probabilités | Statistiques (effectifs, fréquences, graphiques, moyenne) + Probabilités                                            | 21  | 3    |
| 13  | Avr.         | Trouver le nombre inconnu : les équations · Retrouver le nombre de départ : les équations                                                | Calcul littéral : lettre inconnue, modéliser, x + b = c, ax = c                                                     | 5   | 1,5  |
| 14  | Mai          | Relier deux grandeurs : la notion de fonction · Lire une dépendance : tableaux, formules et graphiques                                   | Fonctions : « en fonction de », tableau de valeurs, graphique, formule                                              | 10  | 2    |
| 15  | Mai – juin   | Mesurer ce que contient un solide : les volumes · Déplier pour construire : solides, patrons et volumes                                  | Représentation de l'espace : perspective, patrons, volumes, conversions, aire du disque, cylindre                   | 9   | 2,5  |

Total 32,5 semaines ; juin : révisions. Tous neufs. Points : 136 + 7 de pensée informatique, à répartir
(validation 2).

Raisons de l'ordre :

- Priorités d'abord (ch. 1) : tout calcul de l'année les suppose (relatifs, fractions, calcul littéral).
- Relatifs en deux temps, espacés : sens et ordre (ch. 2) puis opérations (ch. 4), la symétrie centrale entre les
  deux.
- Symétrie centrale et angles (ch. 3) avant les triangles (ch. 6) : la somme des angles se démontre avec les
  angles alternes-internes, eux-mêmes justifiés par le demi-tour ; et avant les parallélogrammes (ch. 9 : centre de
  symétrie).
- Multiples et diviseurs (ch. 5) avant les fractions (ch. 7) : dénominateur commun.
- Fractions (ch. 7) avant la proportionnalité et les pourcentages (ch. 8) : proportions sous forme de fraction.
- Triangles (ch. 6, aire du triangle) avant les parallélogrammes (ch. 9, aire du parallélogramme = deux triangles).
- Priorités (ch. 1) et puissances (ch. 10) avant le calcul littéral (ch. 11) : expressions avec carrés ; ch. 11
  avant les équations (ch. 13) : la lettre comme nombre avant la lettre comme inconnue.
- Statistiques (ch. 12, fréquences) avec les probabilités : fréquences observées ↔ probabilité.
- Fonctions (ch. 14) après le repérage (ch. 2), la proportionnalité (ch. 8, graphiques) et les formules (ch. 11).
- Espace en fin d'année (ch. 15) : il reprend les aires (ch. 6, 9), les puissances (cm³) et la proportionnalité
  (conversions).
- Géométrie et données intercalées entre les chapitres de nombres.

## Choix de structure (validés)

- Relatifs (16 points) coupé en deux : sens et ordre (ch. 2), addition et soustraction (ch. 4).
- Opérations (15 points) coupé en deux : calculs et priorités (ch. 1), multiples et diviseurs (ch. 5).
- Calcul littéral (16 points) coupé en deux : expressions (ch. 11), équations (ch. 13), comme en 3e.
- Réunions : Relatifs (sens) + Repérage (ch. 2 : les abscisses et coordonnées de 5e sont relatives ; 5-046 et
  5-127 doublent 5-016 et 5-121) ; Transformations + Angles (ch. 3 : deux petites rubriques, le demi-tour justifie
  les angles alternes-internes) ; Statistiques + Probabilités (ch. 12, comme en 6e).
- Puissances (6 points) : petit chapitre propre (ch. 10). Autre choix : au début du ch. 11.
- Pensée informatique : pas de chapitre, points répartis (validation 2). Automatismes : avec leur rubrique.

## Création en prod (2026-12-18)

Script passé par David (une transaction) ; relu en lecture seule : 15 modèles `draft`, `grades = {5}`, auteur =
celui des modèles de 6e, ordre porté par `created_at` (2026-12-18 09:00:01 → 09:00:15 UTC), six sections chacun.

| #   | id                                     | Titre                                                                   |
| --- | -------------------------------------- | ----------------------------------------------------------------------- |
| 1   | `408d79e6-9957-4925-9077-c3815ef8d912` | Calculer dans le bon ordre : les priorités opératoires                  |
| 2   | `da401496-75f6-4e56-b337-05c589fa5bba` | Aller sous zéro : les nombres relatifs                                  |
| 3   | `c1265c44-be1d-4490-830d-7f29c7c9dfe7` | Faire un demi-tour : la symétrie centrale                               |
| 4   | `14fc8659-c9c9-4a82-8028-5a3627fb067c` | Calculer sous zéro : additionner et soustraire des relatifs             |
| 5   | `b1e8fdbd-da42-4e04-a6d6-e32867ec9289` | Tester une division sans la poser : multiples et diviseurs              |
| 6   | `d54c9a30-cf75-4da0-9823-438ebad11eb3` | Prouver avec les angles : les triangles                                 |
| 7   | `9fdd8984-fa1b-4662-93e1-5c26be7d421a` | Ajouter des parts différentes : les fractions                           |
| 8   | `a703e2b8-7f74-4138-bda0-3cdc2a49183b` | Raisonner sur des parts : proportionnalité et pourcentages              |
| 9   | `deb56f6d-79a3-435c-b0ce-ba3adf1fa4af` | Reconnaître un quadrilatère : les parallélogrammes                      |
| 10  | `6d31ea5a-b58e-4d68-8347-31c41253108a` | Écrire un produit répété : carrés et cubes                              |
| 11  | `f9a03ec7-8286-4446-a991-322675913099` | Écrire une règle pour tous les nombres : le calcul littéral             |
| 12  | `033b3463-da20-4af4-ae33-d30e08a0f462` | Résumer des données et prévoir le hasard : statistiques et probabilités |
| 13  | `808c66f8-4726-4552-a0a8-7cd0a8d17ab6` | Trouver le nombre inconnu : les équations                               |
| 14  | `8637466b-6e87-4113-b3fc-de5164e6e1c6` | Relier deux grandeurs : la notion de fonction                           |
| 15  | `e8148409-22ca-42ed-abc4-bc6bf2a772bf` | Mesurer ce que contient un solide : les volumes                         |

Modèles en `draft`, sans chapitre de classe lié : leurs séries ne seront publiées nulle part tant qu'une classe
n'est pas liée.

## Répartition des points (validée par David le 2026-12-18)

Migration `20261218055828_chapter_template_points_5e.sql` : simulée en prod (lecture seule : 143 points, 0 sans
chapitre, 0 code ni rubrique inconnus), jouée en local dans une transaction annulée (rien à relier).
`security-auditor` sans finding. PR #4224 mergée ; `db:migrate` passé par David le 2026-12-18 (avec `20261218055024`, de la session de
l’indépendance 1re G) ; vérifié en prod : 143 points reliés, 0 sans modèle (14 · 13 · 4 · 7 · 3 · 14 · 4 · 9 · 10 · 5 ·
14 · 21 · 5 · 11 · 9).

Rubriques entières → chapitre : Nombres rationnels → 7 · Proportionnalité → 8 · Parallélogrammes → 9 ·
Puissances → 10 (sauf 5-033) · Statistiques + Probabilités → 12 · Fonctions → 14 · Représentation de l'espace (et
automatisme) → 15 · Triangles → 6 · Transformations + Angles (et automatisme) → 3 · Repérage → 2.

Rubriques coupées (point par point) :

- Opérations : 5-009, 5-010, 5-119 → 5 ; les 12 autres (5-001 à 5-008, 5-011, 5-116, 5-117, 5-118) → 1.
- Nombres relatifs : 5-012 à 5-017, 5-120, 5-121, 5-122 → 2 ; 5-018 à 5-024 → 4.
- Calcul littéral : 5-043, 5-044, 5-125, 5-045, 5-126 → 13 ; les 11 autres → 11.

Exceptions :

| Point | Contenu                                                     | Rubrique     | Ch. | Raison                                                            |
| ----- | ----------------------------------------------------------- | ------------ | --- | ----------------------------------------------------------------- |
| 5-033 | Valeur d'une expression littérale contenant une puissance   | Puissances   | 11  | la substitution (5-035) s'apprend au ch. 11, après les puissances |
| 5-100 | Manipuler des instructions simples, les séquencer           | Informatique | 1   | programmes de calcul (5-117)                                      |
| 5-104 | Prévoir la valeur d'une expression informatique             | Informatique | 1   | priorités opératoires dans un programme par blocs                 |
| 5-105 | Analyser un programme simple, modifier ses paramètres       | Informatique | 6   | programme de tracé d'un triangle : changer une longueur, un angle |
| 5-106 | Boucle inconditionnelle simple                              | Informatique | 6   | « répéter 3 fois » : triangle équilatéral (tourner de 120°)       |
| 5-102 | Représenter des formules en expression par blocs            | Informatique | 11  | formules littérales                                               |
| 5-103 | Calculer la valeur de formules par une suite d'instructions | Informatique | 11  | substitution                                                      |
| 5-101 | Identifier les entrées et sorties d'un programme            | Informatique | 14  | « en fonction de » : la sortie dépend de l'entrée                 |

Laissés dans leur rubrique malgré un lien : 5-008 (distributivité numérique, ch. 1 ↔ ch. 11) ; 5-011 (algorithme
de calcul numérique, ch. 1 ↔ ch. 5) ; 5-052 (aire du disque, ch. 15 ↔ ch. 9, aires de figures) ; 5-099 (caractériser
graphiquement la proportionnalité, ch. 14 ↔ ch. 8) ; 5-114 (graphique cartésien, ch. 12 ↔ ch. 14) ; 5-134
(fréquence en pourcentage, ch. 12 ↔ ch. 8).

Contrôle : 14 + 13 + 4 + 7 + 3 + 14 + 4 + 9 + 10 + 5 + 14 + 21 + 5 + 11 + 9 = 143 points.

Question d’accès de la migration (tranchée par David) : `chapter_template_points` n'est lu que par l'admin et
par le prof auteur du modèle (policies lues en prod) ; personne ne gagne ni ne perd de lecture.

## Chapitres de l'année

`/series-chapitre 5` prend le premier chapitre « à faire », dans l'ordre. Une session propre par chapitre.

| #   | Chapitre                              | Séries                                        | Chantier                     |
| --- | ------------------------------------- | --------------------------------------------- | ---------------------------- |
| 1   | Priorités opératoires                 | ✅ 20 séries, `5-priorites-operatoires.json`  | `series-5e-priorites`        |
| 2   | Nombres relatifs                      | ✅ 16 séries, `5-nombres-relatifs.json`       | `series-5e-relatifs`         |
| 3   | Symétrie centrale                     | ✅ 16 séries, `5-symetrie-centrale.json`      | `series-5e-symetrie`         |
| 4   | Addition et soustraction des relatifs | ✅ 17 séries, `5-relatifs-calculs.json`       | `series-5e-relatifs-calculs` |
| 5   | Multiples et diviseurs                | ✅ 13 séries, `5-multiples-et-diviseurs.json` | `series-5e-multiples`        |
| 6   | Triangles                             | ✅ 28 séries, `5-triangles.json`              | `series-5e-triangles`        |
| 7   | Fractions                             | ✅ 15 séries, `5-fractions.json`              | `series-5e-fractions`        |
| 8   | Proportionnalité et pourcentages      | ✅ 21 séries, `5-proportionnalite.json`       | `series-5e-proportionnalite` |
| 9   | Parallélogrammes                      | ✅ 28 séries, `5-parallelogrammes.json`       | `series-5e-parallelogrammes` |
| 10  | Carrés et cubes                       | ✅ 14 séries, `5-puissances.json`             | `series-5e-puissances`       |
| 11  | Calcul littéral                       | ✅ 36 séries, `5-calcul-litteral.json`        | `series-5e-calcul-litteral`  |
| 12  | Statistiques et probabilités          | ✅ 33 séries, `5-statistiques.json`           | `series-5e-statistiques`     |
| 13  | Équations                             | ✅ 15 séries, `5-equations.json`              | `series-5e-equations`        |
| 14  | Notion de fonction                    | ✅ 25 séries, `5-fonctions.json`              | `series-5e-fonctions`        |
| 15  | Volumes                               | ✅ 30 séries, `5-volumes.json`                | `series-5e-volumes`          |

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus (6e, CM2), niveaux antérieurs encore incomplets, date.

| Chapitre                                              | Préparation                                                                                                                                                                                                                                            | Ce qui est à revoir                                                                                                                                                     |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Priorités opératoires (2026-12-18)                 | « Calculer avec des parenthèses en 6e » : e0f6b04e ×2, 6ca011c9, 26d4c7c5, bf774c82, 571ca739, 26aceb03 (6e, CM)                                                                                                                                       | rien : les prérequis de 6e existent (parenthèses, distributivité, produits, division par un entier)                                                                     |
| 2. Nombres relatifs (2026-12-18)                      | « Repérer et comparer des décimaux en 6e » : 85bd1a70 ×2, ef73bd99, a1b46489 ×2 (v0, v2), 92db5823, 6dba93c8 (v1), 03c5df14 (v0), a434bd68 (CM1)                                                                                                       | rien : les prérequis de 6e et CM existent (comparer, ranger, droite graduée, repère du premier quart)                                                                   |
| 3. Symétrie centrale (2026-12-19)                     | « Symétrie axiale et angles en 6e » : d5e7c9f6, 4855cf55, 9e83ea34 (v0), ec5f54a1, e9b966de ×2 (v0, v2), a12524c2, 9afeabba, c8741112 ×2 (v1, v2), 816e2b9a (v1)                                                                                       | rien : les prérequis de 6e existent (symétrique par rapport à une droite, ce que conserve la symétrie axiale, angles adjacents, opposés par le sommet, supplémentaires) |
| 4. Addition et soustraction des relatifs (2026-12-19) | « Additionner et soustraire des décimaux en 6e » : e5f7989a (carte), a8565b30 ×2, b586bdf8 ×2 (v0, v1), 4b0b03b7 ×2 (v0, v1), 7d57fb3b, 6a16303a, 6661b9ae (CM2)                                                                                       | rien : les prérequis de 6e et CM2 existent (poser, additionner, soustraire des décimaux, addition à trou)                                                               |
| 5. Multiples et diviseurs (2026-12-19)                | « Multiples, diviseurs et division euclidienne en CM et en 6e » : 5dbcc8dd (v0), 6dbea912 (v0), 16056d25, d6e49340, 58cf29a1 (CM1), c04b78f8 ×2 (v0, v1) (6e)                                                                                          | rien : les prérequis de CM et de 6e existent ; aucun Cours de CM sur multiple et diviseur (les cartes de 5e `66a5e797`, `08b91440` ouvrent le bloc)                     |
| 6. Triangles (2026-12-19)                             | « Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e » : 050cfad9 (v0), 7b64a012 (carte), 3ec74bbc (v1), 66b4d4ed, 2f8cec2b (carte), 15f9d78b (v1), 9e90342c (v3), 5969f1a7 (carte), ec11ca90 (v0), 1cc0d48a (carte), 6aef6255 ×2 (v1, v2) | rien : les prérequis de 6e existent (figure codée, milieu, perpendiculaire, médiatrice, cercle circonscrit, aire du rectangle)                                          |
| 7. Fractions (2026-12-19)                             | « Fractions égales, comparer et additionner en 6e » : e4a21734 (carte), c6fe3cbf (v0), afebbb91 (v0), 228b1620, 7ff1ac44 (v0), 58bbee5d (v0), c99be374 (v0), ddf5d292 (v0)                                                                             | rien : les prérequis de 6e existent (fractions égales, comparer à même dénominateur et à dénominateurs multiples, encadrer, additionner et soustraire)                  |
| 8. Proportionnalité et pourcentages (2026-12-20)      | « Proportionnalité et pourcentages en 6e » : dabfc4a5 (carte), 057a1424 (v0), 3cfccd63 (v0), 33d2cad7 (v0), 52b7b516 (carte), f9e9637c (v0), 892540a1, 0e4284e3                                                                                        | rien : les prérequis de 6e existent (trois procédures, linéarité, retour à l'unité, tableau, sens d'un pourcentage, 10 % et 50 %)                                       |
| 9. Parallélogrammes (2026-12-20)                      | « Quadrilatères usuels et aires avant la 5e » : 273dce6f (v0, CM1), 20907b18 (v1, CM1), 5c13d53e (v2, CM2), 1cc0d48a (carte), fdd849f5 (v7), 57720668 (v1), f8606374 (v0)                                                                              | rien : les prérequis de CM et de 6e existent (figures usuelles par leurs côtés et angles, aire du rectangle, relations entre unités d'aire)                             |
| 10. Carrés et cubes (2026-12-20)                      | « Multiplier et calculer une aire avant la 5e » : 50a9d91c ×2 (CM), 7caa084f (v6, v9, v11 ; CM1), 819df2a9 (v0), 1cc0d48a (carte), 6243c462 (v0, v1 ; CM2), 650dcfc6 (v3)                                                                              | rien : les prérequis de CM et de 6e existent (tables, produit de deux facteurs, multiplier par 10, 100, 1 000, aire du carré, volume en petits cubes)                   |
| 11. Calcul littéral (2026-12-21)                      | « Formules, distributivité et motifs avant la 5e » : 6aef6255 (v0), 0d55c1de (v0), 533bb8d0 (v0), 26d4c7c5, 98f54315 (v1, CM2), 5a9211c9 (carte), 3ffa86cd (CM2), 39bafe0e (v0)                                                                        | rien : formules d'aire et de périmètre (6e), distributivité, programme de calcul et motif évolutif (CM2, 6e) existent                                                   |
| 12. Statistiques et probabilités (2026-12-21)         | « Lire des données et calculer une probabilité en 6e » : c382e240 (v0), 9d601156 (v0), d8a1484c (v0), 4e196673, c1da3261 (carte), 101cd4bd ×2 (v0, v2), 4290259a (v1)                                                                                  | rien : lire un tableau, un diagramme, une courbe et calculer une probabilité simple existent (CM2, 6e) ; les cartes de lecture de 6e ouvrent le bloc                    |
| 13. Équations (2026-12-22)                            | « Égalités à trou et choix du calcul avant la 5e » : 6661b9ae (CM2), 818d5e6b ×2 (v0, v2 ; CM2, 6e), 9e0a8c36 ×2 (v0, v3)                                                                                                                              | rien : addition à trou, égalité à deux membres et choix du calcul existent (CM2, 6e) ; aucun Cours d'égalité à trou avant la 5e (les cartes de 5e ouvrent le bloc)      |
| 14. Notion de fonction (2026-12-22)                   | « Lire un tableau, une courbe et appliquer une formule avant la 5e » : 8435e844 (carte), c382e240, 4e196673, d88cabf0 (CM2), a434bd68 (CM1), 98f54315 (CM2), 6aef6255                                                                                  | rien : lire un tableau et une courbe, placer des points, exécuter un programme de calcul et appliquer une formule existent (CM1, CM2, 6e)                               |
| 15. Volumes (2026-12-22)                              | « Solides, aires, cercles et contenances avant la 5e » : b80d1619, 0a155341, 2bbf37c8 (carte), 650dcfc6, 1cc0d48a (carte), 8cf3a394 (carte), cfb4c692, e297293d (CM1, CM2, 6e)                                                                         | rien : solides, aires, périmètre du disque, cm³ et contenances existent (CM1, CM2, 6e)                                                                                  |

- 2026-12-22 : chapitre 13 (Équations) fait : 15 séries (14 du bloc + 1 de Préparation), 15 modèles neufs, 6 publiés complétés (erreurs prévues), `scripts/series/chapitres/5-equations.json` ; Préparation de 4e « Équations » complétée de 3 cartes ; journal archivé (`docs/archive/wip/series-5e-equations-progress.md`).
- 2026-12-22 : chapitre 14 (Notion de fonction) fait : 25 séries (24 du bloc + 1 de Préparation), 19 modèles neufs, 3 publiés complétés (erreurs prévues, consigne de 832df844 corrigée, V355), `scripts/series/chapitres/5-fonctions.json` ; rien à compléter dans les Préparations de 4e ; journal archivé (`docs/archive/wip/series-5e-fonctions-progress.md`).
- 2026-12-22 : chapitre 15 (Volumes) fait : 30 séries (29 du bloc + 1 de Préparation), 29 modèles neufs, 7 publiés complétés (erreurs prévues), `scripts/series/chapitres/5-volumes.json` ; journal archivé (`docs/archive/wip/series-5e-volumes-progress.md`). Année complète : relecture des Préparations de 3e et de 4e qui attendaient un Cours de 5e, cinq à compléter.
