# Chantier `sixieme` — modèles de chapitre de 6e

## Reprendre ici

_Mis à jour le 2026-12-15, après le ch. 14 (series-6e-probabilites)._

- **État** : ch. 1 à 14 faits (séries en prod) ; 15 modèles `6` en prod, 111 points reliés · **Prochaine action** :
  `/series-chapitre 6` (premier chapitre non coché) · **En attente de David** : rien · **Pièges en cours** : modèles
  sans chapitre de classe lié : leurs séries ne sont publiées nulle part tant qu'une classe n'est pas liée
  · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `chapitres-niveau`, niveau `6` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-13)

Aucun modèle de chapitre `6`. Aucun fichier `scripts/series/chapitres/6-*.json`.

111 points `6` non archivés :

| Rubrique                                             | Points | Premier code |
| ---------------------------------------------------- | ------ | ------------ |
| Nombres › Les nombres entiers et décimaux            | 26     | 6-101        |
| Nombres › Les fractions                              | 20     | 6-125        |
| Nombres › Algèbre                                    | 2      | 6-142        |
| Grandeurs › Les longueurs › Automatismes             | 2      | 6-144        |
| Grandeurs › Les longueurs                            | 5      | 6-145        |
| Grandeurs › Les aires                                | 5      | 6-150        |
| Grandeurs › Les volumes                              | 3      | 6-153        |
| Grandeurs › Le repérage dans le temps › Automatismes | 1      | 6-156        |
| Grandeurs › Le repérage dans le temps et les durées  | 4      | 6-157        |
| Espace et géométrie › Étude de configurations planes | 22     | 6-160        |
| Espace et géométrie › La vision dans l'espace        | 3      | 6-181        |
| Données › Organisation et gestion de données         | 4      | 6-182        |
| Données › Les probabilités                           | 3      | 6-186        |
| La proportionnalité › Automatismes                   | 1      | 6-211        |
| La proportionnalité                                  | 5      | 6-189        |
| Initiation à la pensée informatique (transversale)   | 5      | 6-194        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-3/6-*.md`) et le livret d'accompagnement de 6e ne
donnent ni durées ni ordre annuel (seulement des progressions à l'intérieur d'une notion). Le BO range les
pourcentages sous « Les fractions » et dit que la pensée algébrique « irrigue l'ensemble du programme ».

## Découpage (validé par David le 2026-12-13 : ordre, structure avec le ch. 11 à part, titres recommandés)

| #   | Période       | Titres proposés (1er = recommandé)                                                                                                                            | Contenu du BO                                                                                    | Sem. |
| --- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | ---- |
| 1   | Sept.         | Écrire plus précis que l'unité : les nombres décimaux · Lire et ranger les nombres : les nombres décimaux · Mesurer entre deux entiers : les nombres décimaux | Entiers et décimaux : numération, demi-droite graduée, comparer, arrondir, encadrer              | 3    |
| 2   | Oct.          | Prévoir avant de calculer : opérations sur les décimaux · Calculer avec des virgules : addition, soustraction, multiplication                                 | Entiers et décimaux : +, −, ×, × 0,1, ordres de grandeur, problèmes                              | 2,5  |
| 3   | Oct.          | Tracer à distance égale : le cercle · Repérer par les distances : cercle et disque                                                                            | Configurations planes : distance, milieu, cercle, disque, corde                                  | 2    |
| 4   | Nov.          | Faire des parts égales : la division · Partager équitablement : division euclidienne et décimale                                                              | Entiers et décimaux : division euclidienne, division décimale, problèmes                         | 2    |
| 5   | Nov. – déc.   | Mesurer ce qui ne tombe pas juste : les fractions · Partager l'unité : les fractions · Diviser sans s'arrêter : la fraction quotient                          | Fractions : quotient, demi-droite, égalités, comparer, encadrer, ranger                          | 2,5  |
| 6   | Déc.          | Mesurer une ouverture : les angles · Mesurer un tournant : les angles                                                                                         | Configurations planes : angles, rapporteur, bissectrice                                          | 2    |
| 7   | Janv.         | Passer d'une quantité à l'autre : la proportionnalité · Agrandir et réduire : la proportionnalité                                                             | Proportionnalité (+ automatisme « le tiers »), échelles                                          | 2,5  |
| 8   | Janv. – févr. | Calculer une part : fractions et pourcentages · Prendre une part : fractions et pourcentages                                                                  | Fractions : appliquer, +, −, × entier, problèmes ; pourcentages                                  | 2,5  |
| 9   | Févr.         | Construire en miroir : médiatrice et symétrie axiale · Plier pour construire : la symétrie axiale                                                             | Configurations planes : médiatrice, symétrique d'un point, constructions                         | 2    |
| 10  | Mars          | Faire le tour et couvrir : périmètres et aires · Mesurer une surface : périmètres et aires                                                                    | Longueurs (+ automatismes) et aires : disque, figures composées, conversions                     | 3    |
| 11  | Mars          | Trouver le nombre caché : schémas en barre et motifs · Raisonner sur l'inconnu : schémas en barre et motifs                                                   | Algèbre : schémas en barre, motifs évolutifs                                                     | 1    |
| 12  | Avr.          | Calculer un angle sans le mesurer : les triangles · Construire et prouver : les triangles                                                                     | Configurations planes : construire, triangles particuliers, somme des angles, cercle circonscrit | 2,5  |
| 13  | Avr.          | Organiser son temps : horaires et durées · Compter en soixantaines : horaires et durées                                                                       | Temps et durées (+ automatisme jours, siècles)                                                   | 1,5  |
| 14  | Mai           | Mesurer la chance : données et probabilités · Décider avec des données : tableaux et probabilités                                                             | Données + probabilités                                                                           | 2    |
| 15  | Mai – juin    | Voir dans l'espace : cubes et volumes · Remplir l'espace : les volumes                                                                                        | Vision dans l'espace + volumes                                                                   | 1,5  |

Total 33 semaines. Tous neufs.

Raisons de l'ordre : décimaux d'abord (tout le reste s'y appuie) ; multiplication avant division ; division (ch. 4)
avant la fraction quotient (ch. 5) ; fractions (ch. 5) avant la proportionnalité (le tiers, coefficients) ;
proportionnalité (ch. 7) avant les pourcentages (ch. 8) et avant le périmètre du disque, « proportionnel au
diamètre » (ch. 10) ; cercle (ch. 3) avant le périmètre du disque ; multiplication des décimaux (ch. 2) avant les
aires (aire du rectangle) ; schémas en barre (ch. 11) après les fractions d'une quantité ; angles (ch. 6) et
médiatrice (ch. 9) avant les triangles (somme des angles, cercle circonscrit) ; durées (ch. 13) après la division
(conversions, base 60) ; probabilités (ch. 14) après les fractions ; géométrie et grandeurs intercalées entre les
chapitres de nombres.

## Choix de structure (validés)

- Entiers et décimaux (26 points) coupé en trois : écrire et comparer (ch. 1), +, −, × (ch. 2), division (ch. 4).
- Fractions (20 points) coupé en deux : sens et comparaison (ch. 5), calculs et pourcentages (ch. 8, comme le BO
  qui range les pourcentages sous les fractions).
- Configurations planes (22 points) coupé en quatre : cercle (ch. 3), angles (ch. 6), médiatrice et symétrie
  (ch. 9 : la médiatrice est l'axe de symétrie du segment), triangles (ch. 12).
- Réunions : Longueurs + Aires (ch. 10 : mêmes figures, le BO installe les formules ensemble) ; Données +
  Probabilités (ch. 14 : comparer des résultats observés à une probabilité calculée) ; Vision dans l'espace +
  Volumes (ch. 15 : les deux comptent les cubes d'un assemblage).
- Algèbre (2 points) : petit chapitre propre (ch. 11). Autre choix possible : pas de chapitre, schémas en barre
  au ch. 8 et motifs évolutifs au ch. 2.
- Pensée informatique : pas de chapitre, points répartis (§ répartition). Automatismes : avec leur rubrique.

## Création en prod (2026-12-13)

Script passé par David (une transaction) ; relu en lecture seule : 15 modèles `draft`, `grades = {6}`, auteur =
celui des modèles de 3e, ordre porté par `created_at` (2026-12-13 21:00:01 → 21:00:15 UTC), six sections chacun.

| #   | id                                     | Titre                                                   |
| --- | -------------------------------------- | ------------------------------------------------------- |
| 1   | `43097a09-d04c-47d1-b52d-becd26386393` | Écrire plus précis que l'unité : les nombres décimaux   |
| 2   | `e4e551f6-c9a3-4b9c-97ac-cd47e321a602` | Prévoir avant de calculer : opérations sur les décimaux |
| 3   | `8f1859d2-1577-4b24-b6be-e87e2c4a160b` | Tracer à distance égale : le cercle                     |
| 4   | `b4817adc-7ae3-4f6c-b9e6-04fd00c67251` | Faire des parts égales : la division                    |
| 5   | `7ee146b4-a51b-4436-8032-e03871d7ac9d` | Mesurer ce qui ne tombe pas juste : les fractions       |
| 6   | `8a3f30d6-80d2-4111-a4b1-65d44c485150` | Mesurer une ouverture : les angles                      |
| 7   | `11034122-b23d-4abd-b109-c49c6d21d34d` | Passer d'une quantité à l'autre : la proportionnalité   |
| 8   | `5a022c1f-1ca8-4c19-8430-22ef04eee701` | Calculer une part : fractions et pourcentages           |
| 9   | `83723d23-7e58-4882-905b-e78916866a9a` | Construire en miroir : médiatrice et symétrie axiale    |
| 10  | `d0300d34-8947-4454-82ea-350ec8423009` | Faire le tour et couvrir : périmètres et aires          |
| 11  | `86186bbc-e4c4-44c4-9286-0e20be399acc` | Trouver le nombre caché : schémas en barre et motifs    |
| 12  | `87350288-4554-4b59-8749-ea25ba527b62` | Calculer un angle sans le mesurer : les triangles       |
| 13  | `4d84b36f-8e75-42d5-91ed-219b241e626b` | Organiser son temps : horaires et durées                |
| 14  | `f6b65087-fd5c-4ab2-99b6-66b4b69598c0` | Mesurer la chance : données et probabilités             |
| 15  | `b613d126-0b5b-45e2-9dd9-9eed42becbf1` | Voir dans l'espace : cubes et volumes                   |

Modèles en `draft`, sans chapitre de classe lié : leurs séries ne seront publiées nulle part tant qu'une classe
n'est pas liée.

## Répartition des points (validée par David le 2026-12-13)

Migration `20261213010110_chapter_template_points_6e.sql` (branche `feat/sixieme-points`) : simulée en prod
(lecture seule : 111 points, 0 sans chapitre, 0 code inconnu), jouée sur la pile de test locale dans une
transaction annulée (rien à relier). Question d'accès tranchée par David : personne ne gagne ni ne perd de
lecture. `security-auditor` sans finding bloquant. PR #3945 mergée ; `db:migrate` passé par David le
2026-12-13 (avec `20261213005432`, d'une autre session) ; vérifié en prod : 111 points reliés, 0 sans modèle
(11 · 11 · 5 · 4 · 12 · 6 · 6 · 11 · 5 · 12 · 3 · 7 · 5 · 7 · 6).

Rubriques entières → chapitre : Proportionnalité et son automatisme → 7 · Algèbre → 11 · Longueurs (et
automatismes) + Aires → 10 · Temps et durées (et automatisme) → 13 · Données + Probabilités → 14 · Vision dans
l'espace + Volumes → 15.

Rubriques coupées (point par point) :

- Entiers et décimaux : 6-101 à 6-104, 6-107 à 6-111, 6-113, 6-202 → 1 ; 6-114, 6-198, 6-115 à 6-120 → 2 ;
  6-121 à 6-124 → 4.
- Fractions : 6-125 à 6-130, 6-132, 6-133, 6-203, 6-134, 6-204 → 5 ; 6-131, 6-135, 6-205, 6-136 à 6-141 → 8.
- Configurations planes : 6-160 à 6-164 → 3 ; 6-168 à 6-172 → 6 ; 6-165 à 6-167, 6-179, 6-180 → 9 ;
  6-173 à 6-178, 6-207 → 12.

Exceptions :

| Point | Contenu                                              | Rubrique            | Ch. | Raison                                                   |
| ----- | ---------------------------------------------------- | ------------------- | --- | -------------------------------------------------------- |
| 6-105 | Définition d'un pourcentage                          | Entiers et décimaux | 8   | les pourcentages sont au ch. 8                           |
| 6-106 | Écritures d'un décimal : virgule, fraction, mixte, % | Entiers et décimaux | 8   | demande fractions et pourcentages                        |
| 6-112 | Valeur arrondie de nombres non décimaux              | Entiers et décimaux | 5   | 1/3, 2/7 : avec « a/b peut être non décimal » (6-130)    |
| 6-194 | Identifier une instruction, une séquence             | Informatique        | 2   | programmes de calcul (+, −, ×)                           |
| 6-195 | Exécuter une séquence (nombre de départ donné)       | Informatique        | 2   | idem                                                     |
| 6-210 | Produire une séquence pour un résultat donné         | Informatique        | 2   | idem                                                     |
| 6-196 | Répéter à la main une séquence                       | Informatique        | 11  | motifs évolutifs (le BO cite le tableur pour les suites) |
| 6-197 | Programmer la construction d'un chemin simple        | Informatique        | 6   | tourner d'un angle donné                                 |

Laissés dans leur rubrique malgré un lien : 6-117 (sens du produit par l'aire du rectangle, ch. 2 ↔ ch. 10) ;
6-145 (périmètre du disque proportionnel au diamètre, ch. 10 ↔ ch. 7) ; 6-131 (appliquer une fraction, ch. 8 ↔
ch. 7) ; 6-188 (fréquences et probabilité, ch. 14).

Contrôle : 11 + 11 + 5 + 4 + 12 + 6 + 6 + 11 + 5 + 12 + 3 + 7 + 5 + 7 + 6 = 111 points.

## Chapitres de l'année

`/series-chapitre 6` prend le premier chapitre « à faire », dans l'ordre. Une session propre par chapitre.

| #   | Chapitre                      | Séries                                          | Chantier                     |
| --- | ----------------------------- | ----------------------------------------------- | ---------------------------- |
| 1   | Nombres décimaux              | ✅ 18 (`6-nombres-decimaux.json`)               | `series-6e-decimaux`         |
| 2   | Opérations sur les décimaux   | ✅ 20 (`6-operations-sur-les-decimaux.json`)    | `series-6e-operations`       |
| 3   | Cercle                        | ✅ 16 (`6-cercle.json`)                         | `series-6e-cercle`           |
| 4   | Division                      | ✅ 13 (`6-division.json`)                       | `series-6e-division`         |
| 5   | Fractions                     | ✅ 21 (`6-fractions.json`)                      | `series-6e-fractions`        |
| 6   | Angles                        | ✅ 16 (`6-angles.json`)                         | `series-6e-angles`           |
| 7   | Proportionnalité              | ✅ 19 (`6-proportionnalite.json`)               | `series-6e-proportionnalite` |
| 8   | Fractions et pourcentages     | ✅ 25 (`6-fractions-et-pourcentages.json`)      | `series-6e-pourcentages`     |
| 9   | Médiatrice et symétrie axiale | ✅ 18 (`6-mediatrice-et-symetrie-axiale.json`)  | `series-6e-symetrie`         |
| 10  | Périmètres et aires           | ✅ 21 (`6-perimetres-et-aires.json`)            | `series-6e-perimetres-aires` |
| 11  | Schémas en barre et motifs    | ✅ 19 (`6-nombre-cache-schemas-et-motifs.json`) | `series-6e-algebre`          |
| 12  | Triangles                     | ✅ 22 (`6-triangles.json`)                      | `series-6e-triangles`        |
| 13  | Horaires et durées            | ✅ 17 (`6-horaires-et-durees.json`)             | `series-6e-durees`           |
| 14  | Données et probabilités       | ✅ 24 (`6-donnees-et-probabilites.json`)        | `series-6e-probabilites`     |
| 15  | Cubes et volumes              | ✅ 17 (`6-cubes-et-volumes.json`)               | `series-6e-volumes`          |

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus (CM1, CM2), niveaux antérieurs encore incomplets, date.

| Chapitre                         | Préparation                                                                                                                                                                                                                                                                                                                                           | Ce qui est à revoir                                                                                                                                                                |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Nombres décimaux              | « Les nombres décimaux du CM2 » (2026-12-13) : unités et rangs décimaux (25b269de ×2), lire et écrire (bc2cc245), repérer sur une demi-droite (4a2edffb), comparer (fdf0418e), arrondir à l'unité (e28629a0)                                                                                                                                          | rien de manquant relevé ; encadrer, intercaler et ranger de CM2 existent mais doublent les modèles de 6e du chapitre                                                               |
| 2. Opérations sur les décimaux   | « Calculer avec les décimaux au CM2 » (2026-12-13) : somme avec retenues (ff3ee576), retirer des unités d'un rang (eca617ae), × 10, 100, 1 000 (819df2a9 ×2), multiplication posée décimal × entier (34bfa4b1), × 5 (0fad085e), multiples de 10 (4643ed4a)                                                                                            | soustraction posée de décimaux : seulement en CM1 (1ed5202f, 613817ea), aucun modèle de CM2                                                                                        |
| 3. Cercle                        | « Le cercle au CM2 » (2026-12-13) : tracer un segment de longueur donnée (7d048525), tracer un cercle de rayon donné (2e15c33a), nommer rayon, diamètre, corde, arc et situer un point par rapport au cercle (f988f07a v0, v2)                                                                                                                        | rien de manquant relevé à l'inventaire                                                                                                                                             |
| 4. Division                      | « La division au CM1 et au CM2 » (2026-12-13) : partage exact, valeur et nombre de parts (e55366fc v1-2), partage avec un reste (b3771f79 v0), poser une division euclidienne (4b666c28), diviser par 4 (1f2d5097), moitié d'un décimal (3437286f)                                                                                                    | rien de manquant relevé ; divisions décimales posées de CM2 (d6415687, dfb52584) prises dans les Applications du chapitre                                                          |
| 5. Fractions                     | « Les fractions au CM2 » (2026-12-14) : fraction coloriée d'une figure (46b9aa11 v0, v2), repérer un point par une fraction (de02429a v0), relations entre fractions usuelles (0d011693 v0, v3), forme décimale (dd7db98e)                                                                                                                            | rien de manquant relevé ; les 4 modèles ont reçu leurs erreurs prévues dans le chantier                                                                                            |
| 6. Angles                        | « Les angles au CM2 » (2026-12-14) : sommet, aigu, droit ou obtus (8da9f669 v0, v2), noter un angle marqué (4c1ce174 v0), comparer deux angles aux côtés de longueurs différentes (97f2374b v0), angle droit et nature d'un angle de N° (a741e3dd v0, v2)                                                                                             | rien de manquant relevé ; a741e3dd v1, v3 (plier un angle droit, angle d'un rectangle) écartées, sans erreur prévue                                                                |
| 7. Proportionnalité              | « La proportionnalité au CM1 et au CM2 » (2026-12-14) : proportionnel ou pas, dans une phrase (833b120a v0) et avec des prix (90d6612d v1), linéarité (5343077e v0, v2), prix de croissants (1dd68bdd v1)                                                                                                                                             | rien de manquant relevé ; 5343077e et 1dd68bdd ont reçu leurs erreurs prévues dans le chantier                                                                                     |
| 8. Fractions et pourcentages     | « Calculer avec des fractions au CM1 et au CM2 » (2026-12-14) : fraction d'une quantité (ef1ed0ce v0), fraction d'une quantité (cf85bd1b v0), fraction × entier (c257a672), additionner et soustraire de même dénominateur (13ccf7b1 v0, a14767bc), dénominateurs multiples (1170d061 v0)                                                             | rien de manquant relevé ; les 6 modèles ont reçu leurs erreurs prévues dans le chantier                                                                                            |
| 9. Médiatrice et symétrie axiale | « La symétrie axiale au CM1 et au CM2 » (2026-12-14) : droites perpendiculaires ? (54c0f87f v0), tracer la perpendiculaire par un point (66b4d4ed v0), axe de symétrie d'une figure usuelle (f521ccf8 v2), axes d'une lettre (f521ccf8 v3), compléter une figure symétrique (74e6d19d v0), symétrique d'un point, axe sur une diagonale (0cb5aa4f v0) | rien de manquant relevé ; modèles de CE2 (axes, compléter) écartés au profit de ceux de CM                                                                                         |
| 10. Périmètres et aires          | « Périmètres et aires au CM1 et au CM2 » (2026-12-15) : qu'est-ce que le périmètre ? (a43667e9 v0), périmètre d'un polygone (3a6017c8 v1, v3), conversions de longueurs (da2e705f ×2, v0, v3, v4), aire en carreaux (31d64c00 v0, v1), choisir l'unité d'aire (087df1a4)                                                                              | conversions de longueurs : automatisme de 6e sans point ni modèle de 6e, d'où da2e705f (CM1) ; 3a6017c8, da2e705f, 31d64c00 ont reçu leurs erreurs prévues                         |
| 11. Schémas en barre et motifs   | « Nombres inconnus et motifs au CM1 et au CM2 » (2026-12-15) : schéma en barres, nombre choisi et « k fois plus » (c4011427 v0, v2), balance avec une masse (b28c7f78 v1), égalités à symboles (d962df2c v1, CM2), suite où l'on ajoute toujours le même nombre (b47f2699 v0), motif d'allumettes, étapes suivantes (37dd213b v2)                     | rien de manquant relevé ; les 5 modèles ont reçu leurs erreurs prévues dans le chantier (sur les variations retenues)                                                              |
| 12. Triangles                    | « Les triangles au CM1 et au CM2 » (2026-12-15) : triangle isocèle, côté de même longueur (20907b18 v2, CM1), codes de longueur (6108cc4c v2, CM1), codes d'angle (5834743b v1, CM2), nature d'après les longueurs (5f2c283f v3, CM2), construire un triangle rectangle de côtés donnés (3a888b08, CM1-CM2)                                           | rien de manquant relevé ; variations numérotées depuis 0 ; nommer une figure (5f2c283f v0, 273dce6f) écarté : mélange triangles et quadrilatères                                   |
| 13. Horaires et durées           | « Lire l'heure et calculer des durées au CM1 et au CM2 » (2026-12-15) : lire l'heure à la seconde (16d78592 v0, CM2), placer les aiguilles (35ba6a94 v0, CM2), heure de l'après-midi (9e655e1a v2, CM1), durée entre deux horloges (f3f00294 v1, CM1), secondes en minutes et secondes (2fda6db8 v1, CM2), heure d'arrivée (68134013 v0, CM1)         | lire l'heure et placer les aiguilles : automatismes de 6e sans point de 6e, repris ici ; 5 des 6 modèles ont reçu leurs erreurs prévues (35ba6a94 en avait déjà)                   |
| 14. Données et probabilités      | « Le hasard et les chances au CM2 » (2026-12-15) : toutes les issues possibles (5081e180 v0, CM1-CM2), issues qui réalisent l'évènement (c8ea1f9a v0), « a chances sur b », dé et sac (07fdaf1b v0, v1), plus probable ? (0f60db1a v1), le hasard n'a pas de mémoire (400f5c43 v0)                                                                    | rien de manquant relevé ; lecture de tableaux et graphiques de CM2 prise dans le groupe 1 du chapitre (C1, C2, M1 aussi CM2) ; 5081e180 et 07fdaf1b ont reçu leurs erreurs prévues |
| 15. Cubes et volumes             | « Les solides et les assemblages de cubes au CM1 et au CM2 » (2026-12-16) : nommer un solide, prisme droit compris (b80d1619 v0, v2, CM1-CM2), cube ou pavé d'après ses faces (af2d7e03 v1), faces carrées ou rectangulaires d'un cube, d'un pavé (281ad02d v2, CM1), compter les petits cubes de deux rangées (08337d34 v1)                          | rien de manquant relevé ; patrons du cube écartés (hors des points du chapitre) ; 08337d34 a reçu ses erreurs prévues                                                              |
