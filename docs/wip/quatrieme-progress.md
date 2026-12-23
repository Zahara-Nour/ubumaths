# Chantier `quatrieme` — modèles de chapitre de 4e

## Reprendre ici

_Mis à jour le 2026-12-23 : chapitre 15 (pyramides et cônes) fait, les 15 chapitres ont leurs séries._

- **État** : 15 modèles `4` en prod (`draft`, aucune classe liée), 82 points reliés ; chapitres 1 à 15 faits (252
  séries, fichiers `scripts/series/chapitres/4-*.json`, journaux archivés)
- **Fait** : 11 Préparations de 3e, 2de et 1re complétées en prod (17 cartes, vérifié), PR #4512
- **Prochaine action** : si David dit oui, compléter de même les quatre Préparations qui attendent des cartes de 5e
  (sous le tableau « Préparations des niveaux suivants »), puis clore ce journal
- **En attente de David** : son accord sur ces quatre Préparations
- **Pièges en cours** : modèles en `draft`, liés à aucune classe (David les publiera et les liera en préparant ses
  classes) · **Worktree / branche** : aucun après le merge de #4512

---

Skill `chapitres-niveau`, niveau `4` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-17)

Aucun modèle de chapitre `4`. Aucun fichier `scripts/series/chapitres/4-*.json`.

82 points `4` non archivés :

| Rubrique                                                | Points | Premier code |
| ------------------------------------------------------- | ------ | ------------ |
| Nombres et calculs › Opérations sur les relatifs (aut.) | 1      | 4-082        |
| Nombres et calculs › Opérations sur les relatifs        | 5      | 4-001        |
| Nombres et calculs › Nombres rationnels                 | 11     | 4-005        |
| Nombres et calculs › Puissances                         | 4      | 4-015        |
| Nombres et calculs › Racine carrée                      | 2      | 4-019        |
| Nombres et calculs › Calcul littéral et algébrique      | 9      | 4-021        |
| Espace et géométrie › Représentation de l'espace        | 4      | 4-027        |
| Espace et géométrie › Parallélogrammes et translations  | 3      | 4-030        |
| Espace et géométrie › Triangles                         | 7      | 4-033        |
| Données et probabilités › Statistiques                  | 9      | 4-039        |
| Données et probabilités › Probabilités                  | 7      | 4-046        |
| Proportionnalité, fonctions › Proportionnalité          | 9      | 4-052        |
| Proportionnalité, fonctions › Fonctions                 | 6      | 4-060        |
| La pensée informatique (transversale)                   | 5      | 4-065        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-4/4-*.md`) ne donne ni durées ni ordre. Liens qu'il
indique : la racine carrée naît de l'aire d'un carré (prolongement) ; la droite des milieux et le théorème de
Varignon (parallélogramme) ; l'enchaînement d'opérations est lu « dans un programme de calcul ».

Le journal de 3e (`troisieme-progress.md`, « Préparations à revoir ») attend des Cours de 4e : programmes de
calcul, moyenne et médiane, équations, Pythagore, racine carrée, volumes. Les séries de 4e les fourniront.

## Découpage validé (2026-12-18)

Ordre, structure et titres recommandés (le premier de chaque ligne) validés par David (« je valide »).

| #   | Période       | Titres proposés (1er = recommandé)                                                                                                   | Contenu du BO                                                        | Sem. |
| --- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ---- |
| 1   | Sept.         | Prévoir le signe : multiplier et diviser les relatifs · Calculer avec les signes : les nombres relatifs                              | Opérations sur les relatifs (+ automatisme), vocabulaire des calculs | 2,5  |
| 2   | Sept. – oct.  | Prendre une part d'une part : multiplier des fractions · Calculer avec des quotients : les nombres rationnels                        | Rationnels : simplifier, rationnel, opposé, produit, fraction de     | 2,5  |
| 3   | Oct.          | Faire glisser une figure : la translation · Déplacer sans tourner : translations et parallélogrammes                                 | Parallélogrammes et translations                                     | 2    |
| 4   | Nov.          | Diviser par une fraction : l'inverse · Calculer avec toutes les fractions : division et expressions                                  | Rationnels : inverse, division, expressions, problèmes               | 2    |
| 5   | Nov.          | Abréger un produit répété : les puissances · Écrire les produits répétés : les puissances                                            | Puissances                                                           | 2    |
| 6   | Déc.          | Suivre et remonter un calcul : les programmes de calcul · Relier deux grandeurs : programmes de calcul et formules                   | Fonctions (programmes de calcul, dépendance)                         | 2    |
| 7   | Janv.         | Calculer une longueur dans un triangle rectangle : le théorème de Pythagore · Prouver un angle droit : Pythagore et la racine carrée | Triangles (Pythagore, réciproque, contraposée) + Racine carrée       | 3    |
| 8   | Janv. – févr. | Transformer une expression : développer et factoriser · Prouver avec des lettres : le calcul littéral                                | Calcul littéral (formules, distributivité, démonstrations)           | 2,5  |
| 9   | Févr.         | Comparer des séries : moyenne, médiane, étendue · Résumer des données : les indicateurs statistiques                                 | Statistiques                                                         | 2    |
| 10  | Mars          | Trouver l'inconnue : les équations du premier degré · Mettre un problème en équation : les équations                                 | Calcul littéral (équations, mise en équation, conjectures)           | 2,5  |
| 11  | Mars          | Démontrer avec les milieux : droite des milieux et cercle circonscrit · Raisonner dans un triangle : milieux et triangle rectangle   | Triangles (droite des milieux, cercle circonscrit, rectangles)       | 2    |
| 12  | Avr.          | Comparer par un rapport : ratios et grandeurs quotients · Partager équitablement : rapports et proportionnalité                      | Proportionnalité (grandeurs quotients, ratios, 4e proport., partage) | 2    |
| 13  | Avr. – mai    | Faire évoluer une quantité : les pourcentages · Augmenter et diminuer : le coefficient multiplicateur                                | Proportionnalité (pourcentages, coefficient multiplicateur)          | 2    |
| 14  | Mai           | Calculer ses chances : les probabilités · Décrire le hasard : évènements et probabilités                                             | Probabilités                                                         | 2    |
| 15  | Mai – juin    | Construire en pointe : pyramides et cônes · Remplir une pointe : volumes de la pyramide et du cône                                   | Représentation de l'espace                                           | 2    |

Total 33 semaines ; juin : révisions. Tous neufs.

Raisons de l'ordre :

- relatifs d'abord : le signe d'un produit sert aux rationnels (opposé, produit), aux puissances ((−3)², −3²) et
  au calcul littéral ;
- multiplier les fractions (ch. 2) avant l'inverse et la division (ch. 4) : diviser, c'est multiplier par l'inverse ;
- puissances (ch. 5) avant Pythagore (ch. 7) : carrés ; et avant le calcul littéral (x × x = x², 3x × 2x = 6x²) ;
- programmes de calcul (ch. 6) avant le calcul littéral (ch. 8) : appliquer un programme à x donne l'expression
  à développer ; et avant les équations (ch. 10) : remonter un programme, c'est résoudre ax + b = c ;
- développer (ch. 8) avant les équations (ch. 10) : ax + b = cx + d avec parenthèses ;
- Pythagore (ch. 7) avant la droite des milieux et le cercle circonscrit (ch. 11) : deux autres façons de
  reconnaître un triangle rectangle, et les rectangles sans équerre (corde 3-4-5 ou diagonales) ;
- ratios (ch. 12) avant les pourcentages (ch. 13) : le coefficient multiplicateur est un rapport ;
- statistiques (ch. 9) avant les probabilités (ch. 14) : fréquences et distributions fréquentielles ;
- espace en dernier (ch. 15) : volume de la pyramide et du cône = fraction (1/3), carré (r²), et hauteur
  calculée par Pythagore ;
- géométrie et données intercalées entre les chapitres de nombres (ch. 3, 7, 9, 11, 14, 15).

## Choix de structure (validés)

- Nombres rationnels (11 points) coupé en deux : multiplier (ch. 2), diviser par l'inverse (ch. 4), comme le
  produit puis la division dans le BO.
- Calcul littéral (9 points) coupé en deux : transformer (ch. 8), résoudre (ch. 10), comme en 3e.
- Triangles (7 points) coupé en deux : Pythagore (ch. 7), droite des milieux et cercle circonscrit (ch. 11).
- Proportionnalité (9 points) coupé en deux : rapports et partages (ch. 12), pourcentages (ch. 13).
- Réunion : Racine carrée + Pythagore (ch. 7) : en 4e, la racine carrée sert d'abord à calculer une longueur par
  Pythagore (« le côté d'un carré d'aire 20 », c² = 20). Autre choix écarté : la racine carrée au ch. 5, avec
  les carrés des puissances.
- Pensée informatique : pas de chapitre, points répartis (validation 2). Automatisme 4-082 (somme des opposés)
  → ch. 1.

## Création en prod (2026-12-18)

Script passé par David (une transaction) ; relu en lecture seule : 15 modèles `draft`, `grades = {4}`, ordre
porté par `created_at` (2026-12-18 21:00:01 → 21:00:15 UTC), six sections chacun (Préparation · Le cours · Les
exercices · Méthodes · Résumé · Bilan).

| #   | id                                     | Titre                                                                       |
| --- | -------------------------------------- | --------------------------------------------------------------------------- |
| 1   | `d309350c-7716-4447-9b15-158a947ef82e` | Prévoir le signe : multiplier et diviser les relatifs                       |
| 2   | `9a4fc290-6429-467e-ac4d-1baae392ac15` | Prendre une part d'une part : multiplier des fractions                      |
| 3   | `4d905b7d-ceaa-4317-a5b4-90860f5b98c9` | Faire glisser une figure : la translation                                   |
| 4   | `b2e6aae7-5556-4825-bfb4-0649622e9d8b` | Diviser par une fraction : l'inverse                                        |
| 5   | `d1d3ccc6-a4dd-4e31-81aa-7bdb47cef369` | Abréger un produit répété : les puissances                                  |
| 6   | `b95ee0da-4949-457f-9464-247fb935ad2e` | Suivre et remonter un calcul : les programmes de calcul                     |
| 7   | `a0cd90ae-b8a5-4e48-a7d7-28f68abcf815` | Calculer une longueur dans un triangle rectangle : le théorème de Pythagore |
| 8   | `80ac6ea5-c3cd-4dc5-8b40-c43dee7be090` | Transformer une expression : développer et factoriser                       |
| 9   | `8aac489a-92a8-40c4-a6b0-0e21cc0d9b6f` | Comparer des séries : moyenne, médiane, étendue                             |
| 10  | `3e0374bf-1041-440b-a4ff-581188f879b6` | Trouver l'inconnue : les équations du premier degré                         |
| 11  | `202454c5-e192-44c3-a71f-9e31fd5d17d6` | Démontrer avec les milieux : droite des milieux et cercle circonscrit       |
| 12  | `526e6420-98d8-400d-9f8b-01b0e0ccb960` | Comparer par un rapport : ratios et grandeurs quotients                     |
| 13  | `15d159d6-b864-4c51-a3ca-3b0a578f899d` | Faire évoluer une quantité : les pourcentages                               |
| 14  | `6cd052a2-227c-4c42-8364-21a46925bd2b` | Calculer ses chances : les probabilités                                     |
| 15  | `c29f19a2-13fb-497d-b161-4f466c49135f` | Construire en pointe : pyramides et cônes                                   |

Modèles en `draft`, sans chapitre de classe lié : leurs séries ne seront publiées nulle part tant qu'une classe
n'est pas liée.

## Répartition des points (validée le 2026-12-18)

Validée par David (« oui »), avec la question d'accès : personne ne gagne ni ne perd de lecture (les liens ne
sont lisibles que par l'auteur des modèles et l'admin). Migration `20261218060249_chapter_template_points_4e.sql` :
simulée en prod (lecture seule, 82 points, 0 sans chapitre), jouée dans une transaction annulée sur la pile de
test (rien à relier). `security-auditor` sans finding bloquant. PR #4225 mergée ; `db:migrate` passé par David le
2026-12-18 (avec `20261218061845_fiche_policies_sans_collegue`, d'une autre session) ; vérifié en prod : 82 points
reliés, 0 sans modèle (7 · 6 · 4 · 5 · 4 · 7 · 6 · 5 · 9 · 4 · 4 · 5 · 4 · 8 · 4).

Rubriques entières → chapitre : Opérations sur les relatifs et son automatisme → 1 · Parallélogrammes et
translations → 3 · Puissances → 5 · Fonctions → 6 · Racine carrée → 7 · Statistiques → 9 · Probabilités → 14 ·
Représentation de l'espace → 15.

Rubriques coupées (point par point) :

- Nombres rationnels : 4-005, 4-006, 4-007, 4-008, 4-009, 4-074 → 2 ; 4-010, 4-011, 4-012, 4-013, 4-014 → 4.
- Triangles : 4-034, 4-072, 4-035 → 7 ; 4-033, 4-036, 4-037, 4-038 → 11.
- Calcul littéral : 4-021, 4-075, 4-022, 4-070, 4-023 → 8 ; 4-024, 4-025, 4-071, 4-026 → 10.
- Proportionnalité : 4-052, 4-053, 4-054, 4-055, 4-059 → 12 ; 4-056, 4-057, 4-080, 4-058 → 13.

Pensée informatique (transversale) :

| Point | Contenu                                 | Ch. | Raison                                                               |
| ----- | --------------------------------------- | --- | -------------------------------------------------------------------- |
| 4-065 | Représenter des conditions simples      | 1   | « x < 0 ? » : la condition qui décide du signe                       |
| 4-069 | Modifier un programme donné             | 3   | translater un tracé : ajouter la même valeur à x et à y du programme |
| 4-067 | Manipuler une variable                  | 6   | la variable reçoit le résultat de chaque étape du programme          |
| 4-066 | Écrire des instructions conditionnelles | 7   | « si AB² + AC² = BC² alors rectangle, sinon non » (réciproque)       |
| 4-068 | Écrire un programme pour un problème    | 14  | simuler une expérience aléatoire répétée (4-050)                     |

Laissés dans leur rubrique malgré un lien : 4-004, 4-073 (vocabulaire des enchaînements, lu dans un programme
de calcul, ch. 6) ; 4-061 (remonter un programme, ch. 10) ; 4-021, 4-075 (formules, ch. 6 et 7) ; 4-035
(réciproque et contraposée, ch. 11) ; 4-026 (conjecturer au tableur, informatique).

Contrôle : 7 + 6 + 4 + 5 + 4 + 7 + 6 + 5 + 9 + 4 + 4 + 5 + 4 + 8 + 4 = 82 points.

## Chapitres de l'année

| #   | Chapitre                      | Séries | Chantier                    |
| --- | ----------------------------- | ------ | --------------------------- |
| 1   | Relatifs                      | ✅ 20  | `series-4e-relatifs`        |
| 2   | Multiplier des fractions      | ✅ 15  | `series-4e-fractions`       |
| 3   | Translation                   | ✅ 13  | `series-4e-translation`     |
| 4   | Inverse et division           | ✅ 14  | `series-4e-inverse`         |
| 5   | Puissances                    | ✅ 12  | `series-4e-puissances`      |
| 6   | Programmes de calcul          | ✅ 16  | `series-4e-programmes`      |
| 7   | Pythagore et racine carrée    | ✅ 16  | `series-4e-pythagore`       |
| 8   | Développer et factoriser      | ✅ 16  | `series-4e-calcul-litteral` |
| 9   | Statistiques                  | ✅ 18  | `series-4e-statistiques`    |
| 10  | Équations                     | ✅ 19  | `series-4e-equations`       |
| 11  | Droite des milieux et cercle  | ✅ 14  | `series-4e-milieux`         |
| 12  | Ratios et grandeurs quotients | ✅ 18  | `series-4e-ratios`          |
| 13  | Pourcentages                  | ✅ 17  | `series-4e-pourcentages`    |
| 14  | Probabilités                  | ✅ 28  | `series-4e-probabilites`    |
| 15  | Pyramides et cônes            | ✅ 16  | `series-4e-espace`          |

## Préparations à revoir

| Chapitre                                                | Préparation                                                                                                                                | Ce qui est à revoir                                                                                                                                                   |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 · Relatifs (`4-relatifs.json`)                        | 5e : « Additionner et soustraire des relatifs » (6), « Priorités opératoires » (2) ; seulement des Applications                            | ✅ fait (2026-12-19, `series-5e-relatifs-calculs`) : cartes ad0e2fb7, 681e2bdc, 8beb9169 en tête de la première, 6342c1a4 en tête de la seconde                       |
| 2 · Multiplier des fractions (`4-fractions.json`)       | 6e : « Fractions de 6e : quotient et fraction d'un nombre » (2 cartes de Cours de 6e en tête, 6 questions)                                 | ✅ fait (2026-12-19, `series-5e-fractions`) : carte de 5e « Cours : le dénominateur commun de deux fractions » (`629a0a85`) en n° 3, après les deux cartes de 6e      |
| 3 · Translation (`4-translation.json`)                  | 5e : « Demi-tour, parallélogramme et angles de 5e » (2 cartes de Cours de 5e en tête, 6 questions)                                         | ✅ fait (2026-12-22, fin de la 5e, #4465) : carte de 5e « Cours : le parallélogramme » (`c71b9765`) en tête                                                           |
| 4 · Inverse et division (`4-inverse.json`)              | 6e et 5e : « Additionner et soustraire des fractions » (1 carte de Cours de 6e en tête, 5 questions de 5e)                                 | ✅ fait (2026-12-22, fin de la 5e, #4465) : carte `e338aa35` (dénominateurs quelconques) en n° 2, après la carte de 6e                                                |
| 5 · Puissances (`4-puissances.json`)                    | 5e : « Carrés et cubes de 5e » (6 questions de 5e, sans Cours)                                                                             | ✅ fait (2026-12-20, `series-5e-puissances`) : cartes `ed1ad4f9` (carré et cube) et `08c5fddb` (calculer) en tête                                                     |
| 6 · Programmes de calcul (`4-programmes.json`)          | 5e : « Programmes de calcul et formules de 5e » (7 questions de 5e, sans Cours)                                                            | ✅ fait (2026-12-21, `series-5e-calcul-litteral`) : cartes `7be2717d` (écrire une formule) et `b97344e7` (calculer pour une valeur) en tête                           |
| 7 · Pythagore (`4-pythagore.json`)                      | 6e et 5e : « Carrés, aire du carré et arrondis » (2 cartes de Cours de 6e en tête, 5 questions de 5e et 6e)                                | ✅ fait (2026-12-20, `series-5e-puissances`) : carte de 5e « les carrés de 0 à 12 » (`f3f33732`) en n° 3, après les deux cartes de 6e                                 |
| 8 · Développer et factoriser (`4-calcul-litteral.json`) | 5e : « Réduire, développer et factoriser en 5e » (7 questions de 5e, sans Cours)                                                           | ✅ fait (2026-12-21, `series-5e-calcul-litteral`) : cartes `1155fc26`, `51323225`, `85433dfd`, `f20431d6` (somme ou produit, réduire, développer, factoriser) en tête |
| 9 · Statistiques (`4-statistiques.json`)                | 5e : « Moyenne et fréquences en 5e » : cartes de 5e 2c4bb8ea (moyenne) et 4a53c856 (effectif et fréquence) en tête, puis 6 questions de 5e | rien : Cours de 5e ajouté le 2026-12-21 (chapitre 12 de 5e)                                                                                                           |
| 10 · Équations (`4-equations.json`)                     | 5e : « Équations et égalités à trou de 5e » (5 questions de 5e, sans Cours)                                                                | ✅ fait (2026-12-22, `series-5e-equations`) : cartes `da75c330` (x + b = c), `ebf5f9ed` (ax = c), `2c9cadb9` (traduire un problème) en tête                           |
| 11 · Droite des milieux et cercle (`4-milieux.json`)    | 6e et 5e : « Milieu, cercle circonscrit et rectangle » (3 cartes de Cours de 6e et 5e en tête, 5 questions de 6e et 5e)                    | rien ne manque pour le chapitre                                                                                                                                       |
| 12 · Ratios et grandeurs quotients (`4-ratios.json`)    | 6e et 5e : « Coefficient, quotients et « par » en 5e » (3 cartes de Cours de 6e et 5e en tête, 5 questions de 6e et 5e)                    | rien ne manque pour le chapitre                                                                                                                                       |
| 13 · Pourcentages (`4-pourcentages.json`)               | 5e : « Appliquer un pourcentage en 5e » (2 cartes de Cours de 5e en tête, 5 questions de 5e)                                               | rien ne manque pour le chapitre                                                                                                                                       |
| 14 · Probabilités (`4-probabilites.json`)               | 5e : « Le hasard en 5e » (3 cartes de Cours de 5e en tête, 5 questions de 5e)                                                              | rien ne manque pour le chapitre                                                                                                                                       |
| 15 · Pyramides et cônes (`4-espace.json`)               | 5e : « Solides, aire du disque et volumes de 5e » (4 cartes de Cours de 5e en tête, 5 questions de 5e)                                     | rien ne manque pour le chapitre                                                                                                                                       |

## Préparations des niveaux suivants (relues le 2026-12-23, 4e complète)

Cartes de Cours publiées qui manquent en tête d'une Préparation déjà en prod ; ajout validé par David (« oui », 2026-12-23) :

| Fichier                       | Préparation                                     | Cartes à ajouter                                                                        |
| ----------------------------- | ----------------------------------------------- | --------------------------------------------------------------------------------------- |
| `3-espace.json`               | Volumes du collège                              | `c1c8f6ee` (volume d'une pyramide), `659aa541` (volume d'un cône)                       |
| `3-puissances.json`           | Puissances d'exposant positif                   | `7f0b4870` (définition), `383a034e` (multiplier), `26faa0a5` (puissances de 10)         |
| `3-puissances.json`           | Inverse d'un nombre                             | `cc4196f2` (inverse d'un nombre)                                                        |
| `3-calcul-litteral.json`      | Somme ou produit ?                              | `1155fc26` (somme ou produit, 5e)                                                       |
| `3-calcul-litteral.json`      | Réduire une somme                               | `51323225` (réduire une expression, 5e)                                                 |
| `2-nombres-reels.json`        | Racines carrées et rationnels                   | `62812376` (racine carrée)                                                              |
| `2-notion-de-fonction.json`   | Formules et grandeurs                           | `b7d93332` (formule qui relie deux grandeurs), `2a739ed3` (formule, tableau, graphique) |
| `2-probabilites.json`         | Évènements et probabilités                      | `38f4e971` (probabilité d'un évènement), `8e25b3bb` (évènement contraire)               |
| `2-statistiques.json`         | Moyenne, médiane et quartiles                   | `9dc7c5b6` (moyenne pondérée), `81861649` (médiane)                                     |
| `1_GEN-ajustement.json`       | Proportions et moyennes                         | `9dc7c5b6` (moyenne pondérée)                                                           |
| `1_SPE-produit-scalaire.json` | Cosinus et Pythagore dans un triangle rectangle | `1044ba78` (cosinus, sinus, tangente, 3e), `df0ecc71` (théorème de Pythagore)           |

Ces onze ajouts sont faits (2026-12-23, #4512). Relecture des journaux : quatre autres Préparations attendent des cartes
de **5e**, publiées depuis (à proposer à David) :

- `2-tableaux-croises.json`, « Fréquences et pourcentages » : `4a53c856` (effectif et fréquence)
- `2-nombres-reels.json`, « Droite graduée et comparaison » : `cce7d1c9` (droite graduée et relatifs), `9fa2af06`
  (comparer deux relatifs), `77a921eb` (comparer deux fractions)
- `T_SPE-integrales.json` et `T_COMP-integration.json`, « Aires des figures usuelles » : `a7cd6a1a` (aire d'un triangle)

## Remarques pour les chapitres suivants

- `d43fda5a` (« Modifier un programme avec condition », 4-069, 4e, publié) a été laissé hors du chapitre 3 (sans lien avec
  la translation ; David, 2026-12-19) : le reprendre dans la série Algorithmes du chapitre 6 (programmes de calcul).
