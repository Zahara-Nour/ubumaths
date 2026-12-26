# Chantier `seconde` — modèles de chapitre de Seconde

## Reprendre ici

_Mis à jour le 2026-12-17 : chantier clos par David, journal archivé._

- **État** : clos. 14 modèles `2` en prod (`draft`, aucune classe liée) ; ch. 1 à 14 faits (vérifié en prod : 14
  modèles, chacun avec ses séries, 314 en tout) · **Reste** : le tableau « Préparations à revoir » (lignes qui attendent
  des Cours du collège, surtout de 4e et 5e) ; pointeur dans `docs/wip/futurs-chantiers.md` · **En attente de David** :
  publier et lier les modèles de chapitre en préparant ses classes · **Worktree / branche** : aucun.

---

Skill `chapitres-niveau`, niveau `2`.

## Existant (prod, lecture seule, 2026-12-12)

Aucun modèle de chapitre `2`. Aucun fichier `scripts/series/chapitres/2-*.json`. (Un modèle sans niveau,
« Le modèle quadratique - les fonctions polynômes du second degré », `grades = {}` : hors Seconde, pas touché.)

300 points `2` non archivés :

| Rubrique                                                  | Points | Premier code |
| --------------------------------------------------------- | ------ | ------------ |
| Vocabulaire ensembliste et logique (transversale)         | 27     | 2-201        |
| Algorithmique › Variables et instructions (transversale)  | 14     | 2-218        |
| Algorithmique › Notion de fonction (transversale)         | 8      | 2-229        |
| Automatismes (6 blocs, transversale)                      | 14     | 2-489        |
| Nombres et calculs › Arithmétique                         | 10     | 2-235        |
| Nombres et calculs › Nombres réels                        | 20     | 2-243        |
| Nombres et calculs › Algèbre                              | 37     | 2-260        |
| Géométrie › Vecteurs et problèmes de géométrie            | 32     | 2-287        |
| Géométrie › Droites du plan                               | 21     | 2-311        |
| Fonctions › Représentation algébrique et graphique        | 47     | 2-325        |
| Fonctions › Variations et extrémums                       | 24     | 2-345        |
| Stats et probas › Information chiffrée et stat. descript. | 24     | 2-364        |
| Stats et probas › Croisement de deux variables qualit.    | 9      | 2-383        |
| Stats et probas › Probabilités (conditionnelles)          | 13     | 2-389        |

Le BO (§ Organisation) : « pas un plan de cours », enseignement en spirale ; les parties transversales « ne
donnent pas lieu à des séquences de cours spécifiques » ; pas de chapitre de révision du collège.

## Découpage validé (2026-12-12)

| #   | Chapitre                                                                | Contenu du BO                                         | Sem. |
| --- | ----------------------------------------------------------------------- | ----------------------------------------------------- | ---- |
| 1   | Situer et encadrer un nombre : les nombres réels                        | Nombres réels                                         | 2    |
| 2   | Décrire une dépendance : la notion de fonction                          | Représentation des fonctions (notion, lecture graph.) | 2,5  |
| 3   | Raisonner sur les entiers : multiples et diviseurs                      | Arithmétique                                          | 1,5  |
| 4   | Choisir la bonne écriture : le calcul algébrique                        | Algèbre (calcul)                                      | 3    |
| 5   | Mesurer une hausse ou une baisse : l'information chiffrée               | Information chiffrée (proportions, évolutions)        | 2    |
| 6   | Décrire un déplacement : les vecteurs                                   | Vecteurs et problèmes de géométrie                    | 3,5  |
| 7   | Trouver toutes les solutions : équations et inéquations                 | Algèbre (inégalités, comparaisons, résolution)        | 2,5  |
| 8   | Repérer un maximum : variations et extrémums                            | Variations et extrémums                               | 2,5  |
| 9   | Comparer deux séries : moyenne, médiane, dispersion                     | Statistique descriptive                               | 2    |
| 10  | Se faire un répertoire de courbes : les fonctions de référence          | Représentation des fonctions (fonctions de réf.)      | 2,5  |
| 11  | Décrire une droite par un calcul : les équations de droites             | Droites du plan                                       | 2,5  |
| 12  | Résoudre en étudiant le signe : les tableaux de signes                  | Signe (Algèbre) + tableaux de signes (Fonctions)      | 2    |
| 13  | Croiser deux caractères : les tableaux croisés                          | Croisement de deux variables qualitatives             | 1,5  |
| 14  | Ne pas se laisser piéger par un test : les probabilités conditionnelles | Probabilités                                          | 2,5  |

Total 32,5 semaines ; juin : révisions. Tous neufs.

Raisons de l'ordre : réels d'abord (intervalles et valeur absolue servent partout) ; notion de fonction tôt
(spirale, lecture graphique seule) ; arithmétique avant le calcul (fractions irréductibles) ; information chiffrée
avant le 1er degré (comparaison additive / multiplicative) ; 1er degré avant les variations (inégalité × négatif ↔
sens de variation affine) ; vecteurs avant les droites (déterminant) ; affines (ch. 8) avant les droites (pente =
m) ; signe en ch. 12 (produit nul, signe affine et des fonctions de référence) ; tableaux croisés juste avant les
probabilités (fréquence conditionnelle → P_A(B)) ; géométrie et statistiques intercalées.

## Choix de structure (validés)

- Algèbre coupée en deux : calculer (ch. 4), résoudre (ch. 7).
- Représentation des fonctions coupée en trois : notion (ch. 2), fonctions de référence (ch. 10), signe (ch. 12).
  Variations et signe de carré / inverse / valeur absolue → ch. 10 (exception à la répartition).
- Information chiffrée et statistique coupée en deux (ch. 5, ch. 9) : deux notions distinctes.
- Réunion : signe de A·B et A/B (Algèbre) avec les tableaux de signes (Fonctions), ch. 12 (le BO les lie).
- Tableaux croisés et probabilités : deux chapitres qui se suivent (fréquence observée ≠ modèle).
- Pas de variables aléatoires en Seconde (1re spé) : l'aléatoire de l'algorithmique va au ch. 14.

Raisons des titres : recommandations validées par David. Ch. 4 « choisir la bonne écriture » (capacité du BO) ;
ch. 6 « déplacement » (vecteur déplacement du BO) ; ch. 7 pas « le premier degré » (produit nul, x² = a) ; ch. 9
« comparer deux séries » (le BO insiste sur la comparaison) ; ch. 10 « répertoire » (mot du BO) ; ch. 14 les faux
positifs, situation phare du BO.

## Création en prod

Script SQL (une transaction, garde 14 modèles / 84 sections) passé par David le 2026-12-12 ; `created_at` =
2026-12-12 20:00:00 UTC + rang en secondes. Relu en lecture seule : 14 modèles `draft`, `grades = {2}`, dans
l'ordre, six sections chacun, titres exacts.

| #   | id                                     |
| --- | -------------------------------------- |
| 1   | `ce0c5746-a661-42fa-9cd2-9e5f38aaec5e` |
| 2   | `cba078c0-df82-4a8c-bc3f-8be528108081` |
| 3   | `f7cfea35-469c-49f7-b233-4d374430abf6` |
| 4   | `b84ee4d9-a6f8-4549-992a-9708bfeb47f4` |
| 5   | `35bbd2f5-fc0d-48f7-a1df-c6549c407873` |
| 6   | `9eb23326-de05-4de3-9adf-12c17027565a` |
| 7   | `4b91988c-8224-46e6-9072-4cc6b6d30bb3` |
| 8   | `c7424f00-a538-4254-a08b-74c2fdd5f73d` |
| 9   | `ed666574-7068-4e80-bc6e-d5007aea392a` |
| 10  | `aef53772-76b8-44d2-a2a4-0bd695ced66c` |
| 11  | `468e3166-e709-4c7e-b4bb-65d96d25670f` |
| 12  | `c68283e0-744f-4f6a-8db3-6f38ce7b080f` |
| 13  | `2bd7ed41-9e2d-4a0f-af85-c648ecf52208` |
| 14  | `bdd185ce-4efd-42dd-8d02-ee05c68b4548` |

## Répartition des points (validée le 2026-12-12)

Rubrique entière → chapitre : Nombres réels → 1 · Arithmétique → 3 · Vecteurs → 6 · Variations → 8 (sauf
exceptions) · Droites → 11 · Croisement → 13 · Probabilités → 14.

Rubriques coupées :

- **Algèbre** (37) : ch. 4 = 2-260, 261, 423, 262, 270, 271, 272, 273, 274, 275, 282, 283, 284, 285 · ch. 5 =
  comparaisons additive / multiplicative 2-264, 425, 276, 427, 277, 428 · ch. 7 = 2-263, 424, 265, 266, 267, 278,
  279, 429, 430, 280, 431, 432, 281, 286 · ch. 12 = 2-268, 426, 269.
- **Représentation des fonctions** (47) : ch. 2 = 2-325, 326, 327, 331, 447, 495, 336, 448, 338, 452, 453, 454 ·
  ch. 8 = fonction affine f(x) = k 2-339, 455, 456, 457 · ch. 10 = 2-329, 333, 334, 335 et les 20 points « f(x) =
  k » des fonctions valeur absolue, carré, inverse, racine, cube (2-340 à 344, 458 à 472) · ch. 12 = 2-328, 330,
  446, 337, 449, 450, 451.
- **Information chiffrée et statistique** (24) : ch. 5 = 2-364 à 368, 478, 375 à 379 · ch. 9 = 2-369 à 372, 479,
  480, 380, 481, 381, 482, 382, 483, 484.

Exceptions de Variations (→ ch. 10) : 2-475, 354, 476, 355, 359, 360, 358, 363, 356, 477.

Transversales :

- **Vocabulaire et logique** (27) : ch. 1 = 2-201, 403, 202, 404, 405, 203, 204, 407, 210, 408, 217 · ch. 2 =
  2-205 · ch. 3 = 2-208, 209, 211, 212, 214, 411, 215, 412, 216 · ch. 7 = 2-213, 409, 410 · ch. 14 = 2-406, 206, 207.
- **Algorithmique, variables** (14) : ch. 3 = 2-221, 415 · ch. 4 = 2-218, 223, 219, 224, 220, 414, 225 · ch. 5 =
  2-222, 226 · ch. 8 = 2-413, 227 · ch. 14 = 2-228.
- **Algorithmique, fonctions** (8) : ch. 2 = 2-229, 231, 416, 232 · ch. 9 = 2-233, 417 · ch. 14 = 2-230, 234.
- **Automatismes** (14) : ch. 1 = 2-502, 503 · ch. 2 = 2-491, 492 · ch. 4 = 2-489, 496 · ch. 5 = 2-501, 490 · ch.
  6 = 2-401 · ch. 9 = 2-402 · ch. 14 = 2-497 à 500.

Points par chapitre : 33 · 19 · 21 · 23 · 21 · 33 · 17 · 20 · 16 · 34 · 21 · 10 · 9 · 23 = 300.

Points laissés dans leur rubrique malgré un lien avec un autre chapitre : signe d'une fonction affine (2-328) → ch.
12 et lien sens de variation / signe / droite (2-352) → ch. 8 ; déterminant et alignement → ch. 6 (resservent au
ch. 11) ; construire un tableau croisé (2-394) → ch. 14.

Question d'accès (David, 2026-12-12) : les liens se lisent par les policies de `chapter_template_points` (prof
auteur, admin) ; personne ne gagne ni ne perd de lecture.

Migration `20261212201826_chapter_template_points_seconde.sql` : simulée contre la prod en lecture seule (300
points, 0 sans chapitre, 0 code ni rubrique inconnus, répartition ci-dessus) ; jouée en local (rien à relier,
modèles absents) ; `security-auditor` sans finding bloquant. Mergée (#3913, un lot d'intégration relancé : port 54322 occupé sur la machine de CI, aucun test joué). Jouée en prod le 2026-12-12 (par le `db:migrate` d'une autre session, avant celui de David, « à jour ») : 300 points reliés, 0 sans modèle, 33 · 19 · 21 · 23 · 21 · 33 · 17 · 20 · 16 · 34 · 21 · 10 · 9 · 23.

## Chapitres de l'année

`/series-chapitre 2` prend le premier non coché. Les modèles sont en `draft` et liés à aucune classe : leurs séries
ne seront publiées nulle part tant qu'une classe n'est pas liée.

| #   | Chapitre                     | Séries                                                                                         | Chantier                          |
| --- | ---------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------- |
| 1   | Nombres réels                | ✅ 26 (23 + 3 de Préparation), `scripts/series/chapitres/2-nombres-reels.json`, #3928          | `series-seconde-reels`            |
| 2   | Notion de fonction           | ✅ 17 (15 + 2 de Préparation), `scripts/series/chapitres/2-notion-de-fonction.json`, #3948     | `series-seconde-fonctions`        |
| 3   | Multiples et diviseurs       | ✅ 21 (20 + 1 de Préparation), `scripts/series/chapitres/2-multiples-et-diviseurs.json`, #3994 | `series-seconde-arithmetique`     |
| 4   | Calcul algébrique            | ✅ 27 (25 + 2 de Préparation), `scripts/series/chapitres/2-calcul-algebrique.json`, #4014      | `series-seconde-calcul`           |
| 5   | Information chiffrée         | ✅ 20 (19 + 1 de Préparation), `scripts/series/chapitres/2-information-chiffree.json`, #4033   | `series-seconde-information`      |
| 6   | Vecteurs                     | ✅ 24 (23 + 1 de Préparation), `scripts/series/chapitres/2-vecteurs.json`, #4048               | `series-seconde-vecteurs`         |
| 7   | Équations et inéquations     | ✅ 20 (19 + 1 de Préparation), `scripts/series/chapitres/2-equations-inequations.json`, #4078  | `series-seconde-equations`        |
| 8   | Variations et extrémums      | ✅ 20 (19 + 1 de Préparation), `scripts/series/chapitres/2-variations-extremums.json`, #4098   | `series-seconde-variations`       |
| 9   | Statistiques                 | ✅ 22 (21 + 1 de Préparation), `scripts/series/chapitres/2-statistiques.json`, #4113           | `series-seconde-statistiques`     |
| 10  | Fonctions de référence       | ✅ 29 (28 + 1 de Préparation), `scripts/series/chapitres/2-fonctions-de-reference.json`, #4132 | `series-seconde-reference`        |
| 11  | Équations de droites         | ✅ 22 (21 + 1 de Préparation), `scripts/series/chapitres/2-droites.json`, #4154                | `series-seconde-droites`          |
| 12  | Tableaux de signes           | ✅ 20 (19 + 1 de Préparation), `scripts/series/chapitres/2-tableaux-de-signes.json`, #4181     | `series-seconde-signe`            |
| 13  | Tableaux croisés             | ✅ 15 (14 + 1 de Préparation), `scripts/series/chapitres/2-tableaux-croises.json`, #4193       | `series-seconde-tableaux-croises` |
| 14  | Probabilités conditionnelles | ✅ 31 (30 + 1 de Préparation), `scripts/series/chapitres/2-probabilites.json`, #4218           | `series-seconde-probabilites`     |

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus, niveaux antérieurs encore incomplets, date.

| Chapitre                                       | Prérequis mis en Préparation                                                                                                                                                                                                                                                                                                                                                                                                  | À revoir quand                                                                                                                                                                                                                                                                                                                   |
| ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 · Nombres réels (2026-12-13)                 | collège, 3 séries : droite graduée et comparaison (5e) ; racines carrées et rationnels (4e) ; inéquations ax ⩾ b (3e). Seulement des Applications, aucun modèle de Cours du collège retenu                                                                                                                                                                                                                                    | « Inéquations » ouverte par 2 Cours de 3e (`b9f25c01`, `d3f013a5`, 2026-12-14, #4095) ; « Racines carrées et rationnels » ouverte par la carte de 4e `62812376` (2026-12-23, #4512) ; « Droite graduée et comparaison » ouverte par les cartes de 5e `cce7d1c9`, `9fa2af06`, `77a921eb` (2026-12-23, #4514) ; plus rien à revoir |
| 2 · Notion de fonction (2026-12-13)            | collège, 2 séries : image et antécédent (3e) ; formules et grandeurs (5e, 4e). « Image et antécédent » ouverte par 2 Cours de 3e (`5864581f`, `2d56e75d`, 2026-12-14, #4042)                                                                                                                                                                                                                                                  | ✅ fait (2026-12-14) ; « Formules et grandeurs » ouverte par les cartes de 4e `b7d93332`, `2a739ed3` (2026-12-23, #4512)                                                                                                                                                                                                         |
| 3 · Multiples et diviseurs (2026-12-13)        | collège, 1 série : multiples, diviseurs, critères de divisibilité (5e, 3e). Seulement des Applications, aucun modèle de Cours du collège retenu. 2026-12-19 : ouverte par 2 cartes de Cours de 5e (`66a5e797`, `08b91440`, chantier `series-5e-multiples`)                                                                                                                                                                    | quand le collège aura des Cours sur multiples et critères : en ajouter un en tête de la Préparation                                                                                                                                                                                                                              |
| 4 · Calcul algébrique (2026-12-13)             | 3e, 2 séries : puissances (a⁻ⁿ, a⁰, base négative, puissances de 10) ; développer et réduire (parenthèses, (b ± ax)², factoriser a² ± 2ab + b²). Seulement des Applications, aucun modèle de Cours du collège retenu ; les séries de 2de empruntent aussi 8 Cours, Méthodes et Problèmes de 3e (puissances)                                                                                                                   | ✅ fait (2026-12-16) : « Puissances (3e) » ouverte par `a2aefb40`, `3ec2075b` ; « Développer et réduire (3e) » par `2c1401ae`, `0bac8c02` (Cours de 3e)                                                                                                                                                                          |
| 5 · Information chiffrée (2026-12-13)          | 4e et 3e, 1 série : comparer des pourcentages de quantités (4e) ; augmentation, diminution et coefficient multiplicateur (4e, 3e). Ouverte par 2 Cours de 3e (`e15a2da1`, `2338ae38`, 2026-12-14, chantier `series-3e-fonctions-lineaires`) ; les séries de 2de empruntent aussi une Méthode de 4e (p % de N)                                                                                                                 | ✅ fait (2026-12-14)                                                                                                                                                                                                                                                                                                             |
| 6 · Vecteurs (2026-12-14)                      | 3e, 1 série : vecteurs égaux, opposés, nul ; somme de deux vecteurs (translations). Ouverte par 2 Cours de 3e (`435230fc`, `5acd7521`, 2026-12-15, chantier `series-3e-vecteurs`, #4118) ; les séries de 2de empruntent aussi « Relation de Chasles » (3e)                                                                                                                                                                    | ✅ fait (2026-12-15)                                                                                                                                                                                                                                                                                                             |
| 7 · Équations et inéquations (2026-12-14)      | 4e et 3e, 1 série : équations du premier degré (x/u = v, k(ax + b) = cx + d, problèmes d'âges et d'entiers consécutifs). Seulement des Applications, aucun modèle de Cours d'équations du collège ; les séries de 2de empruntent aussi « Résoudre un problème par une équation » (4e-3e)                                                                                                                                      | ouverte par 2 Cours de 3e sur l'analyse-synthèse (`2ceb0932`, `b102a557`, #4095) ; ✅ 2026-12-21 : cartes de 4e `a0dab45c` (ax + b = c), `48b84d05` (ax + b = cx + d) en tête (chantier `series-4e-equations`)                                                                                                                   |
| 8 · Variations et extrémums (2026-12-14)       | 3e, 1 série : fonctions affines (vocabulaire, reconnaître une fonction affine, image, tracer la droite). Seulement des Applications, aucun modèle de Cours de fonctions affines au collège (fonctions linéaires seulement) ; les séries de 2de empruntent aussi 5 modèles de 3e (droites tracées, coefficients sur l'expression)                                                                                              | ✅ fait (2026-12-15) : ouverte par 2 Cours de 3e (`6dbcc10a`, `7a596506`, chantier `series-3e-fonctions-affines`)                                                                                                                                                                                                                |
| 9 · Statistiques (2026-12-15)                  | 4e et 3e, 1 série : carte de la boîte à moustaches (3e) en tête ; moyenne pondérée (4e) ; médiane d'une série à effectifs, effectifs cumulés, quartiles, lire une boîte à moustaches (3e). Les séries de 2de empruntent aussi 10 modèles du collège (cartes et vrai/faux de la médiane et des quartiles, rangs, interpréter la médiane)                                                                                       | ✅ 2026-12-23 (#4512) : cartes de 4e `9dc7c5b6` (moyenne pondérée), `81861649` (médiane) en tête                                                                                                                                                                                                                                 |
| 10 · Fonctions de référence (2026-12-15)       | 4e et 3e, 1 série : carré et racine carrée d'un nombre, inverse d'un nombre (4e) ; courbe de la fonction carré, résoudre x² = a graphiquement (3e). Seulement des Applications, aucun modèle de Cours du collège sur ces fonctions                                                                                                                                                                                            | ✅ fonction carré (2026-12-15) : ouverte par 2 Cours de 3e (`53a974d3`, `30483b6a`, chantier `series-3e-racine-carree`, #4170) ; Cours de l'inverse d'un nombre ajoutés le 2026-12-19 (`cc4196f2`, `f9c0b7ed`, chantier `series-4e-inverse`, #4306)                                                                              |
| 11 · Équations de droites (2026-12-15)         | 3e, 1 série « Lire une droite (3e) » : carte et vrai/faux « lire a et b sur une droite » en tête, méthode de lecture, expression d'une fonction affine lue sur sa droite. Aucun manque relevé au collège                                                                                                                                                                                                                      | rien de manquant                                                                                                                                                                                                                                                                                                                 |
| 12 · Tableaux de signes (2026-12-16)           | 4e, 1 série « Règle des signes (4e) » : signe d'un produit de deux, de trois facteurs, d'un quotient, facteur manquant. Seulement des Applications, aucun modèle de Cours de la règle des signes au collège                                                                                                                                                                                                                   | ✅ fait le 2026-12-18 (#4251) : 3 Cours de 4e en tête (`d03efe8b`, `ad9b0dc4`, `b77d597c`), 7 modèles                                                                                                                                                                                                                            |
| 13 · Tableaux croisés (2026-12-16)             | 6e, 5e, 1 série « Fréquences et pourcentages (6e, 5e) » : carte « exprimer une proportion en pourcentage » (6e) en tête ; pourcentage d'une partie (5e) ; fréquence d'une modalité dans un tableau d'effectifs, en fraction, en décimal, en % (5e) ; lire un tableau à double entrée (CM2-6e). Aucun Cours de fréquence au collège hors probabilités ; les séries de 2de empruntent aussi 7 modèles de 1re G et de 1re techno | ✅ 2026-12-23 (#4514) : carte de 5e `4a53c856` (effectif et fréquence) en n° 2                                                                                                                                                                                                                                                   |
| 14 · Probabilités conditionnelles (2026-12-17) | 4e et 3e, 1 série « Évènements et probabilités (4e, 3e) » : carte « réunion et intersection d'évènements » (3e) en tête ; lire A ∩ B, A ∪ B, Ā (4e) ; P(A ∪ B), P(A ∩ B) (3e) ; probabilités « et », « ou » dans un tableau d'effectifs (3e). Les séries de 2de empruntent aussi 5 modèles de 3e (stabilisation des fréquences, estimer une probabilité)                                                                      | rien de manquant ; ✅ 2026-12-23 (#4512) : cartes de 4e `38f4e971` (probabilité d'un évènement), `8e25b3bb` (contraire) en tête                                                                                                                                                                                                  |
