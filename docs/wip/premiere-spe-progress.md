# Chantier `premiere-spe` — modèles de chapitre de 1re spécialité

## Reprendre ici

_Mis à jour le 2026-12-13, chapitre 8 fait (géométrie repérée) : tous les chapitres de l'année ont leurs séries._

- **État** : 8 modèles `1_SPE` en prod, 238 points reliés ; séries faites : ch. 1 à 8 · **Prochaine action** : aucune
  pour les séries ; reste « Préparations à revoir » (quand la 2de aura ses Cours) · **En attente de David** : rien ;
  journal laissé ouvert pour les Préparations (David, 2026-12-13) · **Pièges en cours** : modèles de chapitre
  sans chapitre de classe lié (les séries y arriveront au lien) · **Worktree / branche** : aucun (journal sur `main`).

---

Premier essai du skill `chapitres-niveau` (écrit le 2026-12-12 d'après le chantier `terminale-spe`).

## Existant (prod, lecture seule, 2026-12-12)

| Modèle de chapitre                                          | id         | Statut    | Classes liées | Séries |
| ----------------------------------------------------------- | ---------- | --------- | ------------- | ------ |
| Quantifier le hasard - les probabilités                     | `c7546180` | published | 2             | 22     |
| Modéliser un phénomène discret : les suites                 | `8a9cb8f3` | published | 2             | 36     |
| La dérivation                                               | `ce84363c` | draft     | 0             | 34     |
| Modéliser un phénomène explosif : la fonction exponentielle | `e1405a47` | draft     | 0             | 23     |

Aucun point du programme relié. 238 points `1_SPE` ; rubriques sans chapitre : Second degré (22), Trigonométrie
(11), Calcul vectoriel et produit scalaire (23), Géométrie repérée (14). Transversales : vocabulaire et logique
(6), listes (6), automatismes (4), expérimentations (4).

## Choix de structure

- La Dérivation porte aussi la rubrique « Variations et courbes représentatives » (déjà dans ses séries).
- Probabilités : un seul chapitre (conditionnelles + variables aléatoires), comme le modèle existant.
- Parties transversales réparties dans les chapitres, pas de chapitre propre.

## Découpage validé (2026-12-12)

| #   | Chapitre                                                              | État            |
| --- | --------------------------------------------------------------------- | --------------- |
| 1   | Sortir du modèle linéaire : le second degré                           | neuf            |
| 2   | Modéliser un phénomène discret : les suites                           | existe          |
| 3   | Mesurer une vitesse de variation : la dérivation                      | existe, renommé |
| 4   | Quantifier le hasard : les probabilités                               | existe, renommé |
| 5   | Prolonger la notion d'angle : la trigonométrie                        | neuf            |
| 6   | Modéliser un phénomène explosif : la fonction exponentielle           | existe          |
| 7   | Calculer angles et longueurs dans tout triangle : le produit scalaire | neuf            |
| 8   | Calculer pour démontrer : la géométrie repérée                        | neuf            |

Raisons de l'ordre : le second degré sert à la dérivation ; la trigonométrie avant le produit scalaire (cosinus) ;
l'exponentielle après la dérivation et les suites géométriques ; géométrie et probabilités intercalées.

Raisons des titres : David a refusé la première série de titres ; ch. 1 et 8 sont les siens. Ch. 5 : « prolonger
la notion d'angle » (idée de David) — de l'angle du triangle rectangle à tout nombre réel, par l'enroulement ;
les fonctions sinus et cosinus sont en Terminale. Ch. 7 : ce que l'élève en fait (angles, longueurs, Al-Kashi
dans tout triangle), plus large que « l'orthogonalité ».

## Création en prod

SQL (une transaction) : 4 modèles `draft`, `grades = {1_SPE}`, auteur = celui des modèles existants, six sections
chacun ; renommages des ch. 3 et 4 ; `created_at` = 2026-12-12 18:00:00 UTC + rang en secondes, pour les 8.
Passé par David le 2026-12-12. Relu en lecture seule : 8 modèles dans l'ordre, six sections chacun, titres exacts.

| #   | id                                     |
| --- | -------------------------------------- |
| 1   | `0be4f7e7-9e33-48b8-857c-417dcc974dae` |
| 2   | `8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1` |
| 3   | `ce84363c-18c1-43ac-a4da-fca91a9326c8` |
| 4   | `c7546180-0422-4526-a2ec-bf0470f3acfe` |
| 5   | `fe5096cf-8370-41c8-bb80-0e95e7dbdb06` |
| 6   | `e1405a47-2aeb-46a5-891f-9cdf6a6a209c` |
| 7   | `62cbc583-86ab-46a9-8d85-83194574a28c` |
| 8   | `aa4c302c-bfd1-4ba3-b970-f155074f486f` |

## Chapitres de l'année (suivi pour `/series-chapitre`)

Le skill prend ici le premier chapitre non coché, dans l'ordre. Une session propre par chapitre.

| #   | Modèle de chapitre (titre court) | Séries                                                                      | Chantier |
| --- | -------------------------------- | --------------------------------------------------------------------------- | -------- |
| 1   | Second degré                     | ✅ 25 séries (`scripts/series/chapitres/1_SPE-second-degre.json`)           | —        |
| 2   | Suites                           | ✅ 36 séries (`scripts/series/chapitres/1_SPE-suites.json`)                 | —        |
| 3   | Dérivation                       | ✅ 34 séries (`scripts/series/chapitres/1_SPE-derivation.json`)             | —        |
| 4   | Probabilités                     | ✅ 22 séries (`scripts/series/chapitres/1_SPE-quantifier-le-hasard.json`)   | —        |
| 5   | Trigonométrie                    | ✅ 18 séries (`scripts/series/chapitres/1_SPE-trigonometrie.json`)          | —        |
| 6   | Fonction exponentielle           | ✅ 23 séries (`scripts/series/chapitres/1_SPE-fonction-exponentielle.json`) | —        |
| 7   | Produit scalaire                 | ✅ 27 séries (`scripts/series/chapitres/1_SPE-produit-scalaire.json`)       | —        |
| 8   | Géométrie repérée                | ✅ 16 séries (`scripts/series/chapitres/1_SPE-geometrie-reperee.json`)      | —        |

Les chapitres 2, 3, 4 et 6 ont été faits avant ce journal : pas de Préparation, titres de modèle à jour dans leurs
fichiers de séries seulement si on les rouvre.

## Répartition des points du programme entre les chapitres (validée par David le 2026-12-12)

238 points `1_SPE` en prod. **Règle : la rubrique du BO donne le chapitre** — second degré → 1 ; suites et listes →
2 ; dérivation et variations → 3 ; probabilités conditionnelles, variables aléatoires et expérimentations → 4 ;
trigonométrie → 5 ; exponentielle → 6 ; produit scalaire → 7 ; géométrie repérée → 8. Rubriques partagées point
par point :

| Point                                                                | Rubrique     | Chapitre | Raison                                        |
| -------------------------------------------------------------------- | ------------ | -------- | --------------------------------------------- |
| 1SPE-202 statut des égalités · 1SPE-366 statut des lettres           | Vocabulaire  | 1        | trinôme à paramètre, identité ou équation     |
| 1SPE-201 condition nécessaire / suffisante · 1SPE-205 contraposée    | Vocabulaire  | 1        | « si Δ < 0, pas de racine » et sa contraposée |
| 1SPE-203 quantifications implicites · 1SPE-204 négation              | Vocabulaire  | 2        | « pour tout n » : croissante, majorée         |
| 1SPE-438 développer, factoriser · 1SPE-432 signe lu sur un graphique | Automatismes | 1        | formes d'un trinôme, signe d'une parabole     |
| 1SPE-433 tracer une droite · 1SPE-434 coefficient directeur          | Automatismes | 3        | tangentes, sécantes                           |

Points laissés dans leur rubrique malgré un lien avec un autre chapitre : variations d'un trinôme par la dérivée
(1SPE-287, 402, 403) → ch. 3 ; E((X − x)²) fonction du second degré (1SPE-361) → ch. 4 ; intersection parabole
et droite (1SPE-420) → ch. 8 ; pentes des sécantes en Python (1SPE-279) → ch. 3 ; exponentielle et suites
géométriques (1SPE-293, 374) → ch. 6.

Question d'accès (David, 2026-12-12) : les liens se lisent par les policies de `chapter_template_points` (prof
auteur, admin) ; personne ne gagne ni ne perd de lecture.

Migration `20261212161212_chapter_template_points_1spe.sql` : simulée contre la prod en lecture seule (238 points,
0 sans chapitre : 28 · 55 · 48 · 41 · 11 · 18 · 23 · 14) ; jouée en local (rien à relier, modèles absents). Mergée (#3906), `db:migrate` passé par David le 2026-12-12 :
238 points reliés, 0 sans chapitre.

## Préparations à revoir

Une ligne par chapitre fait : prérequis retenus, niveaux antérieurs encore incomplets, date.

| Chapitre                           | Prérequis mis en Préparation                                                                                                                                                                                                                                                                               | À revoir quand                                                                                                                                                                                                                                                                                                             |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 · Second degré (2026-12-12)      | 2de, 4 séries : identités remarquables ; produit nul et x² = a ; signe d'un produit ; fonction carré. Aucun modèle de **Cours** de 2de (définitions, cartes) sur ces notions : seulement des Applications « Produit nul et x² = a » ouverte par 2 Cours de 2de (`0d18da49`, `3cf9da89`, 2026-12-14, #4082) | ✅ produit nul et x² = a (2026-12-14) ; ✅ fonction carré, ouverte par 2 Cours de 2de (`88e0b0b9`, `f4fd3a1a`, 2026-12-15, chantier `series-seconde-reference`) ; ✅ signe d'un produit, ouverte par 2 Cours de 2de (`cbee0276`, `5c0ae49c`, 2026-12-16, chantier `series-seconde-signe`) ; reste : identités remarquables |
| 7 · Produit scalaire (2026-12-13)  | 2de, 3e, 4e, 2 séries : vecteurs et distances dans un repère orthonormé (coordonnées de AB⃗, norme, distance, base orthonormée) ; cosinus et Pythagore dans un triangle rectangle. Aucun modèle de **Cours** de 2de sur les vecteurs, aucun sur le projeté orthogonal d'un point                           | quand la 2de aura ses Cours : un Cours de vecteurs, et un modèle sur le projeté orthogonal                                                                                                                                                                                                                                 |
| 8 · Géométrie repérée (2026-12-13) | 2de, 2 séries : équations de droites dans un repère (vecteur directeur, équation par un point et un vecteur directeur, équation cartésienne, intersection) ; milieu et distance dans un repère orthonormé. Aucun modèle de **Cours** de 2de sur les équations de droites ni sur le repère                  | ✅ fait (2026-12-15) : « Équations de droites » ouverte par 2 Cours de 2de (`396096fe`, `c48be9fb`, chantier `series-seconde-droites`) ; reste : rien de manquant en 2de pour le repère                                                                                                                                    |
