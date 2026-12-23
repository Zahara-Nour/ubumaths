# Chantier `troisieme` — modèles de chapitre de 3e

## Reprendre ici

_Mis à jour le 2026-12-16 : les 14 chapitres ont leurs séries, niveau clos pour les séries._

- **État** : 14 modèles `3` en prod (`draft`, aucune classe liée) ; ch. 1 à 14 faits (213 séries, fichiers
  `scripts/series/chapitres/3-*.json`, journaux archivés) · **Prochaine action** : aucune pour les séries ; reste
  « Préparations à revoir » (quand la 4e, la 5e ou la 6e auront les Cours attendus) · **En attente de David** : rien ;
  journal laissé ouvert pour les Préparations (David, 2026-12-16) · **Pièges en cours** : modèles de chapitre en
  `draft`, liés à aucune classe (David les publiera et les liera en préparant ses classes) · **Worktree / branche** :
  aucun (journal sur `main`).

---

Skill `chapitres-niveau`, niveau `3` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-12)

Aucun modèle de chapitre `3`. Aucun fichier `scripts/series/chapitres/3-*.json`.

66 points `3` non archivés :

| Rubrique                                              | Points | Premier code |
| ----------------------------------------------------- | ------ | ------------ |
| Nombres et calculs › Nombres rationnels               | 2      | 3-001        |
| Nombres et calculs › Puissances                       | 5      | 3-004        |
| Nombres et calculs › Racine carrée                    | 3      | 3-008        |
| Nombres et calculs › Multiples et diviseurs (aut.)    | 1      | 3-010        |
| Nombres et calculs › Calcul littéral (aut.)           | 1      | 3-011        |
| Nombres et calculs › Calcul littéral et algébrique    | 9      | 3-012        |
| Espace et géométrie › Représentation de l'espace      | 4      | 3-018        |
| Espace et géométrie › Triangles                       | 6      | 3-022        |
| Espace et géométrie › Translations et vecteurs        | 4      | 3-024        |
| Données et probabilités › Statistiques                | 6      | 3-028        |
| Données et probabilités › Probabilités                | 3      | 3-033        |
| Proportionnalité, fonctions › Proportionnalité (aut.) | 2      | 3-068        |
| Proportionnalité, fonctions › Proportionnalité        | 3      | 3-036        |
| Proportionnalité, fonctions › Fonctions               | 12     | 3-039        |
| La pensée informatique (transversale)                 | 5      | 3-047        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-4/3-*.md`) ne donne ni durées ni ordre. Il range les
fonctions linéaires sous « Proportionnalité » (« Connaitre et utiliser les fonctions linéaires ») et relie la
proportionnalité au théorème de Thalès.

## Découpage validé (2026-12-12)

Ordre et structure validés par David (« je valide »). Titres : les recommandations, passées en prod par David.

| #   | Chapitre (titre recommandé)                                | Contenu du BO                                           | Sem. |
| --- | ---------------------------------------------------------- | ------------------------------------------------------- | ---- |
| 1   | Simplifier pour mieux calculer : les fractions             | Nombres rationnels (+ décomposition en facteurs)        | 2    |
| 2   | Écrire l'infiniment grand et petit : les puissances        | Puissances, notation scientifique                       | 2,5  |
| 3   | Calculer une longueur inaccessible : le théorème de Thalès | Triangles (Thalès, réciproque, contraposée)             | 3    |
| 4   | Choisir la bonne écriture : développer et factoriser       | Calcul littéral (calcul, identités remarquables)        | 3    |
| 5   | Décrire une dépendance : la notion de fonction             | Fonctions (représentations, image, antécédent)          | 2    |
| 6   | Résumer une série : médiane et quartiles                   | Statistiques                                            | 2    |
| 7   | Modéliser la proportionnalité : les fonctions linéaires    | Proportionnalité + Fonctions (linéaires)                | 3    |
| 8   | Trouver toutes les solutions : équations et inéquations    | Calcul littéral (produit nul, ax ⩾ b, analyse-synthèse) | 2,5  |
| 9   | Décrire un glissement : translations et vecteurs           | Translations et vecteurs                                | 2,5  |
| 10  | Lire une droite : les fonctions affines                    | Fonctions (affines)                                     | 2    |
| 11  | Relier angles et longueurs : la trigonométrie              | Triangles (trigonométrie)                               | 2,5  |
| 12  | Résoudre x² = a : racine carrée et fonction carré          | Racine carrée + Fonctions (fonction carré)              | 2    |
| 13  | Simuler pour prévoir : les probabilités                    | Probabilités                                            | 2    |
| 14  | Couper un solide : la sphère et les sections               | Représentation de l'espace                              | 2    |

Total 33 semaines ; juin : révisions et brevet. Tous neufs.

Raisons de l'ordre : fractions d'abord (quotients du calcul littéral, probabilités) ; puissances avant le calcul
littéral (expressions avec puissances) ; factoriser (ch. 4) avant le produit nul (ch. 8) ; notion de fonction tôt
(ch. 5) avant linéaires puis affines ; Thalès (ch. 3) avant le lien proportionnalité ↔ Thalès (ch. 7) ;
linéaires (ch. 7) avant la résolution graphique de ax ⩾ b (ch. 8) ; statistiques avant probabilités (fréquence ↔
probabilité) ; x² = a (ch. 12) après le produit nul et les fonctions ; géométrie et données intercalées.

## Choix de structure (validés)

- Triangles coupé en deux : Thalès (ch. 3), trigonométrie (ch. 11), notions distinctes, espacées.
- Calcul littéral coupé en deux : calculer (ch. 4), résoudre (ch. 8), comme en Seconde.
- Fonctions coupé en quatre : notion (ch. 5), linéaires (ch. 7), affines (ch. 10), fonction carré (ch. 12).
- Réunions : Proportionnalité + fonctions linéaires (ch. 7 ; le BO range les linéaires sous Proportionnalité) ;
  Racine carrée + fonction carré (ch. 12 ; résolution graphique de x² = a).
- La pensée informatique : pas de chapitre, points répartis (§ 4). Automatismes isolés : 3-010 → ch. 1,
  3-011 → ch. 4.

## Création en prod (2026-12-12)

Script passé par David (une transaction) ; relu en lecture seule : 14 modèles `draft`, `grades = {3}`, ordre
porté par `created_at` (2026-12-12 21:00:01 → 21:00:14 UTC), six sections chacun.

| #   | id                                     | Titre                                                      |
| --- | -------------------------------------- | ---------------------------------------------------------- |
| 1   | `87b2f192-2acb-4780-93b8-39d086e98fbe` | Simplifier pour mieux calculer : les fractions             |
| 2   | `b2604d73-b9ca-4269-9411-52d42af5529d` | Écrire l'infiniment grand et petit : les puissances        |
| 3   | `983853af-9be7-4f33-9a36-ed038654229c` | Calculer une longueur inaccessible : le théorème de Thalès |
| 4   | `c2d943de-210c-49bc-9565-bb0b4ef21d4c` | Choisir la bonne écriture : développer et factoriser       |
| 5   | `c6382096-af98-4b72-8ddb-8f1befe9dd31` | Décrire une dépendance : la notion de fonction             |
| 6   | `927de39e-4f5e-49e4-b068-3fa9a315002d` | Résumer une série : médiane et quartiles                   |
| 7   | `71427326-b72f-4693-9f11-c5a1740d8049` | Modéliser la proportionnalité : les fonctions linéaires    |
| 8   | `d5d46267-e9a6-4f60-97fe-01a31003d692` | Trouver toutes les solutions : équations et inéquations    |
| 9   | `8a50c265-45bf-4a78-830b-c321b00a7e70` | Décrire un glissement : translations et vecteurs           |
| 10  | `112d8ebb-68c8-4ca2-b96a-d6f2903632fd` | Lire une droite : les fonctions affines                    |
| 11  | `79ca9a2d-f16c-4677-926a-4f0f1ef474fd` | Relier angles et longueurs : la trigonométrie              |
| 12  | `4cdc72a5-0938-48ea-93f0-d570232dfb8b` | Résoudre x² = a : racine carrée et fonction carré          |
| 13  | `6ea00eac-5232-417d-8c4e-86231fa6843c` | Simuler pour prévoir : les probabilités                    |
| 14  | `6bb6a024-982b-4a1d-9e96-0790bbdb29e3` | Couper un solide : la sphère et les sections               |

Modèles en `draft`, sans chapitre de classe lié : leurs séries ne seront publiées nulle part tant qu'une classe
n'est pas liée.

## Répartition des points (validée le 2026-12-12)

Question d'accès tranchée par David : personne ne gagne ni ne perd de lecture. Migration
`20261212202849_chapter_template_points_3e.sql` : simulée en prod (lecture seule, 66 points, 0 sans chapitre),
jouée en local dans une transaction annulée (rien à relier), `security-auditor` sans finding bloquant (mise en
garde du rollback rétablie). PR #3914 mergée ; un lot d'intégration rouge pour une panne réseau Docker de la CI,
relancé vert. `db:migrate` passé par David le 2026-12-12 ; vérifié en prod : 66 points reliés, 0 sans modèle
(3 · 5 · 4 · 7 · 3 · 6 · 10 · 5 · 4 · 4 · 2 · 5 · 4 · 4).

Rubriques entières → chapitre : Nombres rationnels → 1 · Multiples et diviseurs (aut.) → 1 · Puissances → 2 ·
Calcul littéral (aut.) → 4 · Statistiques → 6 · Proportionnalité et ses automatismes → 7 · Translations et
vecteurs → 9 · Probabilités → 13 · Représentation de l'espace → 14.

Rubriques coupées (point par point) :

- Triangles : 3-022, 3-059, 3-060, 3-055 → 3 ; 3-023, 3-061 → 11.
- Calcul littéral : 3-012, 3-013, 3-054, 3-016, 3-058 → 4 ; 3-014, 3-057, 3-015, 3-017 → 8.
- Fonctions : 3-039, 3-040 → 5 ; 3-041, 3-064, 3-042, 3-065, 3-043 → 7 ; 3-044, 3-066, 3-045, 3-067 → 10 ;
  3-046 → 12.
- Racine carrée → 12.

Pensée informatique (transversale) :

| Point | Contenu                              | Ch. | Raison                                                |
| ----- | ------------------------------------ | --- | ----------------------------------------------------- |
| 3-047 | Approfondir la notion de variable    | 4   | variable informatique ↔ lettre d'une expression       |
| 3-050 | Structurer des programmes            | 5   | bloc / sous-programme ↔ fonction (entrée → sortie)    |
| 3-048 | Conditions composées                 | 8   | tester « x ⩾ 2 et x < 5 », encadrements               |
| 3-049 | Boucle conditionnelle                | 12  | approcher √a « tant que x² < a » (prolongement du BO) |
| 3-051 | Écrire un programme pour un problème | 13  | simuler une expérience aléatoire                      |

Laissés dans leur rubrique malgré un lien : 3-037 (proportionnalité ↔ Thalès, ch. 7) ; 3-042, 3-065 (résolution
graphique linéaire, ch. 7) ; 3-057 (ax ⩾ b graphique, ch. 8) ; 3-053 (x² = a graphique, ch. 12).

Contrôle, informatique comprise : 3 + 5 + 4 + 7 + 3 + 6 + 10 + 5 + 4 + 4 + 2 + 5 + 4 + 4 = 66 points.

## Chapitres de l'année

| #   | Chapitre                        | Séries | Chantier                        |
| --- | ------------------------------- | ------ | ------------------------------- |
| 1   | Fractions                       | ✅ 14  | `series-3e-fractions`           |
| 2   | Puissances                      | ✅ 15  | `series-3e-puissances`          |
| 3   | Théorème de Thalès              | ✅ 12  | `series-3e-thales`              |
| 4   | Développer et factoriser        | ✅ 21  | `series-3e-calcul-litteral`     |
| 5   | Notion de fonction              | ✅ 13  | `series-3e-fonctions`           |
| 6   | Médiane et quartiles            | ✅ 14  | `series-3e-statistiques`        |
| 7   | Fonctions linéaires             | ✅ 18  | `series-3e-fonctions-lineaires` |
| 8   | Équations et inéquations        | ✅ 18  | `series-3e-equations`           |
| 9   | Translations et vecteurs        | ✅ 17  | `series-3e-vecteurs`            |
| 10  | Fonctions affines               | ✅ 13  | `series-3e-fonctions-affines`   |
| 11  | Trigonométrie                   | ✅ 13  | `series-3e-trigonometrie`       |
| 12  | Racine carrée et fonction carré | ✅ 13  | `series-3e-racine-carree`       |
| 13  | Probabilités                    | ✅ 15  | `series-3e-probabilites`        |
| 14  | Sphère et sections              | ✅ 17  | `series-3e-espace`              |

## Préparations à revoir

| Chapitre         | Préparation                                                                                                                                                                                                                                                     | Ce qui est à revoir                                                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 Fractions      | « Multiples et diviseurs » (5e : multiple, diviseur, critères par 3 et 9) ; « Fractions égales » (égalité de fractions, même dénominateur en 6e, simplifier en 4e)                                                                                              | rien ne manque pour le chapitre ; calcul de fractions de 4e pris dans les séries mêmes (`niveauxAcceptes` 4, 5) ; 2026-12-19 : « Fractions égales » ouverte par la carte de 4e « Simplifier une fraction » (`5084cdd6`, chantier `series-4e-fractions`) ; 2026-12-19 : 2 cartes de Cours de 5e en tête de « Multiples et diviseurs » (`66a5e797`, `08b91440`, chantier `series-5e-multiples`)                                 |
| 2 Puissances     | « Puissances d'exposant positif » (4e : puissance ↔ produit, (−3)² et −3², produit de puissances, 10ⁿ) ; « Inverse d'un nombre » (4e)                                                                                                                           | rien ne manque ; « Puissance d'un produit » (4e) pris dans les séries mêmes (`niveauxAcceptes` 4) ; ✅ 2026-12-23 (#4512) : cartes de 4e `7f0b4870` (définition), `383a034e` (multiplier), `26faa0a5` (puissances de 10) en tête de la première, `cc4196f2` (inverse) en tête de la seconde                                                                                                                                   |
| 3 Thalès         | « Droite des milieux » (4e : 5 questions `bdcc75c5`) ; « Égalité de deux quotients » (4e)                                                                                                                                                                       | ✅ 2026-12-21 : carte de 4e « Cours : la droite des milieux » (`76e0c4c9`) en tête de « Droite des milieux » (chantier `series-4e-milieux`) ; ✅ 2026-12-22 : carte de 4e « Cours : égalités de rapports et produit en croix » (`d69a5d2a`, chantier `series-4e-ratios`) en tête, #4444                                                                                                                                       |
| 5 Fonction       | « Programmes de calcul » (4e : appliquer, remonter) ; « Lire un tableau ou un graphique » (5e)                                                                                                                                                                  | ✅ 2026-12-19 : cartes de cours de 4e en tête (appliquer `b51c5017`, remonter `df27b508` ; formule-tableau-graphique `2a739ed3`), PR #4341 ; plus rien à revoir                                                                                                                                                                                                                                                               |
| 6 Statistiques   | « Moyenne, médiane, étendue » (4e : moyenne d'un tableau ou d'un diagramme, médiane d'une petite série, étendue)                                                                                                                                                | ✅ fait (2026-12-21) : cartes de 4e `9dc7c5b6` (moyenne pondérée), `81861649` (médiane), `b4c64f82` (étendue) en tête (chantier `series-4e-statistiques`)                                                                                                                                                                                                                                                                     |
| 7 Linéaires      | « Reconnaître et utiliser la proportionnalité » (6e, 5e, 4e : 2 cartes de Cours de 6e en tête, quotients, coefficient, quatrième proportionnelle, droite par l'origine) ; « Pourcentages » (5e, 4e : t % d'une quantité, réduction, coefficient multiplicateur) | ✅ fait (2026-12-14) : « Pourcentages » ouverte par 2 Cours de 6e (`52b7b516`, `f68cfe27`, chantier `series-6e-pourcentages`) ; ✅ 2026-12-22 : carte de 4e « Cours : égalités de rapports et produit en croix » (`d69a5d2a`, chantier `series-4e-ratios`) en n° 3, #4444 ; ✅ 2026-12-23 : carte de 4e « Cours : le coefficient multiplicateur » (`dbfa7d50`, chantier `series-4e-pourcentages`) en n° 3 de « Pourcentages » |
| 8 Équations      | « Équations du premier degré » (4e : ax + b = c, ax + b = cx + d, avec parenthèses, mettre en équation)                                                                                                                                                         | ✅ fait (2026-12-21) : cartes de 4e `a0dab45c` (ax + b = c), `48b84d05` (ax + b = cx + d), `105cef66` (mettre en équation) en tête (chantier `series-4e-equations`)                                                                                                                                                                                                                                                           |
| 9 Vecteurs       | « Parallélogramme » (5e : définition, diagonales qui se coupent en leur milieu, reconnaître aux codages, placer le 4e sommet)                                                                                                                                   | ✅ 2026-12-22 : carte de 5e « Cours : le parallélogramme » (`c71b9765`) en tête, #4465 ; plus rien à revoir                                                                                                                                                                                                                                                                                                                   |
| 10 Affines       | « Repère et coordonnées » (5e : lire les coordonnées d'un point, 4 q.)                                                                                                                                                                                          | ✅ 2026-12-22 : carte de 5e « Cours : le repère du plan » (`25e4403a`) en tête, #4465 ; plus rien à revoir                                                                                                                                                                                                                                                                                                                    |
| 11 Trigo         | « Le triangle rectangle » (4e, 6e : Pythagore, longueur arrondie au dixième, somme des angles) ; « Calculer avec un quotient » (4e, 6e : quatrième proportionnelle, arrondir)                                                                                   | ✅ 2026-12-20 : carte de 4e « Cours : le théorème de Pythagore » (`df0ecc71`) en tête de « Le triangle rectangle » ; ✅ 2026-12-22 : carte de 4e « Cours : égalités de rapports et produit en croix » (`d69a5d2a`, chantier `series-4e-ratios`) en tête, #4444                                                                                                                                                                |
| 12 Racine carrée | « Carrés et racines carrées » (4e, 5e : carrés de 0 à 12, racine d'un carré parfait, (√a)², existence d'une racine, encadrer √n)                                                                                                                                | ✅ 2026-12-20 : carte de 4e « Cours : la racine carrée d'un nombre » (`62812376`) en tête                                                                                                                                                                                                                                                                                                                                     |
| 13 Probabilités  | « Calculer une probabilité » (4e, 6e : carte de Cours de 6e en tête, probabilité d'un évènement, évènement contraire, deux épreuves) ; « Fréquence et probabilité » (4e, 6e : carte de Cours de 6e en tête, fréquences et probabilités, fluctuation)            | cartes de 4e après la carte de 6e (2026-12-23, `series-4e-probabilites`) : probabilité d'un évènement (`38f4e971`) et évènement contraire (`8e25b3bb`) ; distributions (`a6bc7caf`) et fluctuation (`27ff1c98`) ; plus rien à revoir ; modèles de 4e pris aussi dans les séries mêmes (`niveauxAcceptes` 4)                                                                                                                   |
| 14 Espace        | « Volumes du collège » (5e, 4e : pavé droit, cylindre, pyramide, cône, valeurs exactes) ; « Pythagore pour une longueur » (4e : hypoténuse puis côté de l'angle droit)                                                                                          | Pythagore ✅ 2026-12-20 : carte de 4e (`df0ecc71`) en tête de « Pythagore pour une longueur » ; « Volumes du collège » ✅ 2026-12-22 : cartes de 5e pavé droit (`5ea63820`) et cylindre (`0f7d230e`) en tête, #4465 ; ✅ 2026-12-23 (#4512) : cartes de 4e pyramide (`c1c8f6ee`) et cône (`659aa541`) en n° 3 et 4 ; plus rien à revoir                                                                                       |

- 2026-12-13 : chapitre 1 (fractions) fait : 14 séries (12 du bloc + 2 de Préparation), `scripts/series/chapitres/3-fractions.json`, #3930 ; journal archivé (`docs/archive/wip/series-3e-fractions-progress.md`).
- 2026-12-13 : chapitre 2 (puissances) fait : 15 séries (13 du bloc + 2 de Préparation), 18 modèles neufs, `scripts/series/chapitres/3-puissances.json` ; journal archivé (`docs/archive/wip/series-3e-puissances-progress.md`).
- À faire au chapitre 10 (fonctions affines) : déplacer `b213f446` (« Représenter graphiquement une fonction affine »),
  rangé sous 3-039, sous le point des fonctions affines (validé par David le 2026-12-13, chantier `series-3e-fonctions`).
- 2026-12-13 : chapitre 4 (développer et factoriser) fait : 21 séries (18 du bloc + 3 de Préparation), 21 modèles neufs, 10 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-calcul-litteral.json` ; journal archivé (`docs/archive/wip/series-3e-calcul-litteral-progress.md`).
- 2026-12-13 : chapitre 5 (notion de fonction) fait : 13 séries (11 du bloc + 2 de Préparation), 11 modèles neufs, 9 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-fonctions.json`, #4037 ; journal archivé (`docs/archive/wip/series-3e-fonctions-progress.md`).
- 2026-12-14 : chapitre 6 (médiane et quartiles) fait : 14 séries (13 du bloc + 1 de Préparation), 12 modèles neufs, 8 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-statistiques.json` ; journal archivé (`docs/archive/wip/series-3e-statistiques-progress.md`).
- 2026-12-14 : chapitre 7 (fonctions linéaires) fait : 18 séries (16 du bloc + 2 de Préparation), 14 modèles neufs, 15 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-fonctions-lineaires.json`, #4072 ; Préparation de 2de « Information chiffrée » ouverte par 2 Cours de 3e ; journal archivé (`docs/archive/wip/series-3e-fonctions-lineaires-progress.md`).
- 2026-12-14 : chapitre 8 (équations et inéquations) fait : 18 séries (17 du bloc + 1 de Préparation), 14 modèles neufs, 5 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-equations.json`, #4089 ; journal archivé (`docs/archive/wip/series-3e-equations-progress.md`).
- 2026-12-15 : chapitre 10 (fonctions affines) fait : 13 séries (12 du bloc + 1 de Préparation), 11 modèles neufs, 3 publiés complétés (erreurs prévues, `b213f446` corrigé et déplacé de 3-039 à 3-044), `scripts/series/chapitres/3-fonctions-affines.json`, #4130 ; journal archivé (`docs/archive/wip/series-3e-fonctions-affines-progress.md`).
- 2026-12-15 : chapitre 9 (translations et vecteurs) fait : 17 séries (16 du bloc + 1 de Préparation), 19 modèles neufs, 2 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-vecteurs.json`, #4116 ; Préparation de 2de « Vecteurs et translations (3e) » ouverte par 2 Cours de 3e (#4118) ; journal archivé (`docs/archive/wip/series-3e-vecteurs-progress.md`).
- 2026-12-15 : chapitre 11 (trigonométrie) fait : 13 séries (11 du bloc + 2 de Préparation), 13 modèles neufs, 1 publié complété (erreurs prévues de `22d947f4`), `scripts/series/chapitres/3-trigonometrie.json`, #4150 ; journal archivé (`docs/archive/wip/series-3e-trigonometrie-progress.md`).
- 2026-12-15 : chapitre 12 (racine carrée et fonction carré) fait : 13 séries (12 du bloc + 1 de Préparation), 13 modèles neufs, 11 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-racine-carree.json`, #4161 et #4168 ; journal archivé (`docs/archive/wip/series-3e-racine-carree-progress.md`).
- 2026-12-16 : chapitre 13 (probabilités) fait : 15 séries (13 du bloc + 2 de Préparation), 15 modèles neufs, 7 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-probabilites.json`, #4172, #4174, #4180 ; journal archivé (`docs/archive/wip/series-3e-probabilites-progress.md`).
- 2026-12-16 : chapitre 14 (sphère et sections) fait : 17 séries (15 du bloc + 2 de Préparation), 21 modèles neufs, 7 publiés complétés (erreurs prévues), `scripts/series/chapitres/3-espace.json`, #4184, #4187, #4189 ; journal archivé (`docs/archive/wip/series-3e-espace-progress.md`). **Année de 3e complète.**
- 2026-12-16 : Préparations de 2de relues (année de 3e complète). Seule ligne qu'un Cours de 3e peut combler : « 4 · Calcul algébrique », dont les deux Préparations (`2-calcul-algebrique.json`) n'ont aucun Cours. Candidats publiés : `a2aefb40` « Cours : puissance d'exposant négatif », `3ec2075b` « Cours : les règles de calcul sur les puissances » (« Puissances (3e) ») ; `2c1401ae` « Cours : développer une expression », `0bac8c02` « Cours : factoriser une expression » (« Développer et réduire (3e) »). Les autres lignes attendent des Cours que la 3e n'a pas (multiples, résolution d'équation, moyenne, inverse, règle des signes). Ajout validé par David : les deux Préparations complétées en prod (`--publier`, 2 complétées, relance vide).
- 2026-12-16 : niveau clos pour les séries (14/14 chapitres, 213 séries, recomptées contre les fichiers) ; journal laissé ouvert pour les Préparations à revoir (David).
- 2026-12-23 : 4e complète, Préparations de 3e relues : « Somme ou produit ? » ouverte par `1155fc26`, « Réduire une somme » par `51323225` (cartes de 5e, chapitre 4), avec celles des chapitres 2 et 14 (#4512).
