# Chantier `series-1spe-trigonometrie` — séries « Je vérifie que j'ai compris », Trigonométrie (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, fichier des séries prêt._

- **État** : `scripts/series/chapitres/1_SPE-trigonometrie.json` généré (18 séries, 122 q.), simulation prod
  OK, essai local OK · **Prochaine action** : après l'écriture en prod par David, vérifier en prod (18 séries,
  18 rattachements, 0 publication : 0 chapitre lié), commiter les ids, PR sans revue, merge, archiver le journal
  · **En attente de David** : lancer `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie-fichier/scripts/series/chapitres/1_SPE-trigonometrie.json --publier` · **Pièges en cours** : aucun · **Worktree / branche** :
  `ubumaths-wt-series-1spe-trigonometrie-fichier`, `feat/series-1spe-trigonometrie-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Prolonger la notion d'angle : la trigonométrie »**, `fe5096cf-8370-41c8-bb80-0e95e7dbdb06`,
  `1_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Sections : Préparation, Le cours,
  Les exercices, Méthodes, Résumé, Bilan.
- 11 points reliés (ADR 0055), tous de la rubrique Trigonométrie ; aucun point transversal.

## BO (transcription `1_SPE.md`)

- Contenus : cercle trigonométrique, longueur d'arc, radian ; enroulement de la droite, image d'un réel ; cosinus
  et sinus d'un réel, lien avec le triangle rectangle, valeurs remarquables.
- Capacités : placer un point sur le cercle (306) ; lire sur le cercle les cosinus et sinus d'angles associés à
  une valeur remarquable (307).
- **Démonstrations** : cos et sin de π/4 (308) et de π/3 (411).
- **Algorithme** : approximation de π par la méthode d'Archimède (309).
- Pas d'approfondissement. Les fonctions sinus et cosinus (courbes, parité, périodicité) sont en Terminale.
- l1s-3 (chantier `questions-1spe`, D17) : valeurs numériques seulement, **pas de simplification littérale**
  (cos(π − x) + sin(π + x)) en 1re spé.

## Points du programme et rangement (prod)

| Rangement                                               | Points                                                                                             |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| sous-notion cercle et radians (`97e09917`)              | 303 cercle · 408 longueur d'arc · 409 radian · 304 enroulement · 306 placer · 309 Archimède [algo] |
| sous-notion cosinus et sinus d'un réel (`f7e20059`)     | 305 cos et sin d'un réel · 410 valeurs remarquables · 308, 411 [démo]                              |
| sous-notion angles associés (`65d5e095`)                | 307                                                                                                |
| notion Fonctions trigonométriques (`26ca7245`), parente | —                                                                                                  |

## Existant (prod, publiés, 2026-12-13)

15 modèles publiés de 1re spé, tous tagués d'un point du chapitre :

- cercle et radians (8) : `aae5c0fc` cercle trigonométrique · `4b3c1d88` degrés ↔ radians · `ac9b1868` longueur
  d'arc · `aad6c700` réel associé à un point · `558c31a7` placer un point · `6a461989` ramener dans [0 ; 2π[ ·
  `f7194c9d` ramener dans ]−π ; π] · `4b607cdd` Archimède en Python ;
- cosinus et sinus (6) : `5a89b292` valeurs remarquables · `ee4e2ac6` cos x connaissant sin x · `7dba5a1d` sin x
  connaissant cos x · `66ecbb33` démo π/4 · `0931c87e` démo π/3 ;
- angles associés (1) : `679a2e3e` cos et sin d'angles associés.

Brouillons écartés : `174e202b`, `dc4b8d08` (simplification littérale, hors l1s-3). Modèles de Terminale de la
même notion (courbes, parité, équations) : hors chapitre.

Prérequis publiés (Préparation) : 3e, trigonométrie du triangle rectangle (`dbd5debf` écrire cos, sin, tan ;
`57c73be1` calculer une longueur ou un angle ; `1e018c93` quel calcul donne la longueur) ; 2de, `b30c4428`
longueur exacte avec un angle remarquable ; 6e, périmètre du disque (`ccb4f5e5` formule, `cfb4c692` calcul,
`4343af4c` proportionnel au diamètre, `8ac28cf5` portion de disque).

## Découpage proposé (validation 1)

| Partie                    | Groupe                          | Rangement                         | Nom de groupe | Types                                         |
| ------------------------- | ------------------------------- | --------------------------------- | ------------- | --------------------------------------------- |
| Le cercle trigonométrique | Radians et longueur d'arc       | sous-notion cercle et radians     | oui           | Cours · Méthodes · Applications · Algorithmes |
| Le cercle trigonométrique | Image d'un réel sur le cercle   | sous-notion cercle et radians     | oui           | Cours · Méthodes · Applications               |
| Le cercle trigonométrique | Bilan                           | sous-notion cercle et radians     | —             | Bilan                                         |
| Cosinus et sinus          | Cosinus et sinus d'un réel      | sous-notion cosinus et sinus      | non           | Cours · Applications · Démonstrations         |
| Cosinus et sinus          | Angles associés                 | sous-notion angles associés       | non           | Cours · Méthodes · Applications               |
| Cosinus et sinus          | Trigonométrie en situation (Q3) | notion Fonctions trigonométriques | oui           | Problèmes                                     |
| Cosinus et sinus          | Bilan                           | notion Fonctions trigonométriques | —             | Bilan                                         |

**16 séries** (15 sans Q3), plus 2 de Préparation (compte corrigé à la composition : 14 annoncé à tort). Choix faits :

- Méthodes des Radians : convertir degrés ↔ radians par proportionnalité (180° ↔ π) ; longueur d'arc ℓ = r × θ,
  θ en radians seulement — quelle formule, quelle unité.
- Méthodes de l'Image d'un réel : placer le point image de 17π/6 (enlever les tours, repérer la fraction de
  demi-tour, le sens) — étapes à ranger ; un réel et son image : même point si l'écart est un multiple de 2π.
- Méthodes des Angles associés : quelle symétrie du cercle utiliser pour π − x, π + x, −x, et ce qu'elle change
  (cosinus ou sinus changé de signe) ; lecture sur le cercle seulement, valeurs numériques (l1s-3).
- Pas de Méthodes pour Cosinus et sinus d'un réel : la définition (coordonnées du point image) et les valeurs
  remarquables vont en Cours ; cos² + sin² = 1 (Pythagore dans le cercle de rayon 1) en Applications avec
  `ee4e2ac6`, `7dba5a1d`.
- Algorithmes : Archimède (309) seul, rangé avec le cercle et les radians (π, périmètre du cercle). Hors bilan.
- Démonstrations : π/4 et π/3 (308, 411). Hors bilan.

### Préparation (prérequis de 3e, 2de et 6e, séries neuves et courtes)

| Série de Préparation                        | Ce qu'elle reprend (modèles publiés)                       |
| ------------------------------------------- | ---------------------------------------------------------- |
| Cosinus et sinus dans un triangle rectangle | `dbd5debf`, `57c73be1`, `1e018c93` (3e) ; `b30c4428` (2de) |
| Périmètre du cercle et arcs                 | `ccb4f5e5`, `cfb4c692`, `8ac28cf5` (6e)                    |

## Questions posées à David (validation 1)

1. **Deux parties** (le cercle, puis cosinus et sinus), chacune avec son bilan, ou **une seule partie** et un
   seul bilan (chapitre court : 11 points, 15 modèles) ? Recommandation : deux parties.
2. **Radians et Image d'un réel** : deux groupes (proposé) ou un seul « Cercle trigonométrique » ? Ils partagent
   la même sous-notion ; séparés, chacun a sa démarche propre (convertir, placer).
3. **Problèmes « Trigonométrie en situation »** : une série en contexte (roue de vélo et distance parcourue, arc
   sur la Terre, aiguille d'une horloge, nacelle d'une grande roue : hauteur par le sinus), ou pas de Problèmes
   (le BO n'en demande pas) ? Recommandation : la série, courte (4 modèles à écrire), dans le bilan 2.
4. **Préparation** : les deux séries ci-dessus, avec des modèles de 6e pour le périmètre du cercle
   (`niveauxPreparation: ["2", "3", "6"]`) ? Aucun modèle de Cours de 3e sur la trigonométrie (même manque qu'au
   chapitre 1).

## Réponse de David (validation 1, 2026-12-13)

« Je valide » : découpage validé tel que proposé — deux parties (Q1), deux groupes Radians et Image d'un réel (Q2),
la série de Problèmes « Trigonométrie en situation » dans le bilan 2 (Q3), les deux séries de Préparation avec les
modèles de 6e, `niveauxPreparation: ["2", "3", "6"]` (Q4).

## Inventaire (prod, publiés, 2026-12-13)

22 modèles exportés (`export-question-templates.ts`, scratchpad) et lus variation par variation : les 15 publiés
de 1re spé du chapitre et les 7 de la Préparation (cf. « Existant » ci-dessus). Aucun modèle de **Cours** hormis
`aae5c0fc` (cercle) et `5a89b292` (valeurs remarquables) ; **aucune Méthode** ; aucun **Problème** en contexte.
Applications couvertes : conversions, longueur d'arc, placer et lire un point, ramener un réel, cos x connaissant
sin x, angles associés.

## Composition (validation 2)

Page à cocher par série : https://claude.ai/artifact/RXBier89f6wZYzgsyzRpLw (22 fiches, export de la prod en
lecture seule, `page-a-cocher.ts`, fiches dans l'ordre des séries, étiquetées de leur première série ; capacité
`db`). Données : [`questions/series-1spe-trigonometrie-composition.py`](questions/series-1spe-trigonometrie-composition.py).
`×n` = `quantity`. **18 séries (dont 2 de Préparation), 21 modèles à écrire.**

| #   | Série                                                     | Modèles publiés (× quantité) (questions)                                               | À écrire                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --- | --------------------------------------------------------- | -------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Préparation · Cosinus et sinus dans un triangle rectangle | `dbd5debf` ×2, `1e018c93`, `57c73be1` ×2, `b30c4428` ×2 (7)                            | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 2   | Préparation · Périmètre du cercle et arcs                 | `ccb4f5e5` ×2, `cfb4c692` ×2, `4343af4c`, `8ac28cf5` (6)                               | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 3   | Radians et longueur d'arc · Cours                         | `aae5c0fc` ×3 (3)                                                                      | A1 · Radian : un angle au centre de 1 rad intercepte un arc de longueur le rayon ; π rad = 180° ; sur le cercle trigonométrique, l'arc de x rad mesure x ; A2 · Carte : cercle trigonométrique                                                                                                                                                                                                                                                        |
| 4   | Radians et longueur d'arc · Méthodes                      | — (0)                                                                                  | B1 · Convertir : quelle opération ? degrés → radians : multiplier par π/180 ; radians → degrés : remplacer π par 180 ; pièges 180/π, oubli de π ; B2 · Longueur d'un arc d'angle donné en degrés sur un cercle de rayon r : étapes à ranger                                                                                                                                                                                                           |
| 5   | Radians et longueur d'arc · Applications                  | `4b3c1d88` ×4, `ac9b1868` ×4 (8)                                                       | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 6   | Radians et longueur d'arc · Algorithmes                   | `4b607cdd` ×3 (3)                                                                      | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 7   | Image d'un réel sur le cercle · Cours                     | — (0)                                                                                  | C1 · Enroulement : x et x + 2kπ ont la même image ; images de π, π/2, −π/2 ; mesure principale dans ]−π ; π] ; C2 · Carte : enroulement de la droite, image d'un réel, même point à 2π près                                                                                                                                                                                                                                                           |
| 8   | Image d'un réel sur le cercle · Méthodes                  | — (0)                                                                                  | D1 · Placer l'image de 17π/6 : étapes à ranger ; D2 · Deux réels ont-ils la même image ? Calculer leur différence et regarder si c'est un multiple de 2π                                                                                                                                                                                                                                                                                              |
| 9   | Image d'un réel sur le cercle · Applications              | `558c31a7` ×2, `aad6c700` ×3, `f7194c9d` ×3, `6a461989` ×2 (10)                        | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 10  | Le cercle trigonométrique · Bilan                         | `aae5c0fc`, `4b3c1d88`, `ac9b1868`, `558c31a7`, `aad6c700`, `f7194c9d`, `6a461989` (7) | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 11  | cosinus et sinus d'un réel · Cours                        | `5a89b292` ×3 (3)                                                                      | E1 · Définition : cos x abscisse, sin x ordonnée du point image ; −1 ⩽ cos x ⩽ 1 ; cos²x + sin²x = 1 ; E2 · Lien avec le triangle rectangle : pour x dans ]0 ; π/2[, dans le triangle OHM, cos x = OH/OM = côté adjacent / hypoténuse ; E3 · Signe de cos x et de sin x selon le quart de cercle où est le point ; E4 · Carte : cos et sin d'un réel, valeurs remarquables                                                                            |
| 12  | cosinus et sinus d'un réel · Applications                 | `ee4e2ac6` ×4, `7dba5a1d` ×3 (7)                                                       | F1 · Cosinus et sinus des réels repérés sur les axes                                                                                                                                                                                                                                                                                                                                                                                                  |
| 13  | cosinus et sinus d'un réel · Démonstrations               | `66ecbb33` ×4, `0931c87e` ×4 (8)                                                       | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14  | angles associés · Cours                                   | — (0)                                                                                  | G1 · Symétries du cercle : l'image de −x est la symétrique par rapport à l'axe des abscisses ; π − x, par rapport à l'axe des ordonnées ; π + x, par rapport à O ; G2 · Carte : les angles associés sur le cercle, cos et sin de −x, π − x, π + x                                                                                                                                                                                                     |
| 15  | angles associés · Méthodes                                | — (0)                                                                                  | H1 · Pour calculer cos(5π/6) : quel réel remarquable et quelle symétrie ? ; H2 · Calculer cos(−2π/3) et sin(−2π/3) : étapes à ranger                                                                                                                                                                                                                                                                                                                  |
| 16  | angles associés · Applications                            | `679a2e3e` ×5 (5)                                                                      | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 17  | Trigonométrie en situation · Problèmes                    | — (0)                                                                                  | J1 · Roue de vélo de rayon r : distance parcourue en n tours, puis pour un angle donné en radians ; J2 · Arc sur la Terre : deux villes du même méridien, latitudes en degrés, distance le long du méridien ; J3 · Aiguille d'horloge de longueur ℓ : angle balayé en radians en m minutes, longueur parcourue par la pointe ; J4 · Grande roue de rayon R, axe à hauteur R : hauteur de la nacelle repérée par un angle remarquable, h = R + R sin θ |
| 18  | Cosinus et sinus · Bilan                                  | `5a89b292`, `ee4e2ac6`, `7dba5a1d`, `679a2e3e` (4)                                     | —                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Recommandations (à valider) :

1. **`5a89b292` (valeurs remarquables) en Cours**, pas en Applications : c'est un « à savoir » du BO (410).
2. **Bilans** : partie 1, 7 existants + 4 neufs à choix (A1, B1, C1, D2) ≈ **11 q.** ; partie 2, 4 existants + 10
   neufs (E1, E2, E3, F1, G1, H1, J1–J4) ≈ **14 q.** Sans Archimède, démonstrations, cartes ni étapes à ranger.
   Courts, comme le chapitre : pas de minimum.
3. **Séries courtes** acceptées : Algorithmes (3 q., Archimède seul), Angles associés · Applications (5 q., les 5
   variations de `679a2e3e`).
4. **Séries au-delà d'une dizaine** : Image d'un réel · Applications (10 q., quatre gestes distincts) ; Cos et sin ·
   Cours (≈ 10 q. : définition, lien avec le triangle, signes, valeurs remarquables, carte).
5. **Écartés** : `174e202b`, `dc4b8d08` (simplification littérale, l1s-3).
6. `b30c4428` (2de, Préparation) n'a pas de point : signalé, rien à faire ici.

### Questions (validation 2)

- **Q5** : les 21 modèles à écrire, tels que listés (A à J) ?
- **Q6** : E2 (lien avec le triangle rectangle) en Cours, ou le laisser à la Préparation de 3e ?
- **Q7** : J2 (distance entre deux villes du même méridien, R = 6 400 km) : contexte gardé, ou trop loin du BO ?

## Réponse de David sur la composition (2026-12-13)

« Je valide » : composition validée telle que listée, 18 séries, 21 modèles à écrire (Q5). Q6 (E2 en Cours) et Q7
(J2, méridien) **sans réponse explicite** : reposées avec la phase 0 ; ils restent dans le lot tels que listés
d'ici là.

## Lot des modèles : phase 0 (validation 3)

**21 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé par modèle, rangés sous le nœud de
leur point. Marqueur « question de cours » sur les Cours et les Méthodes ; **4 cartes** (`courseCard`, modèles à
part, jamais en bilan). Chaque variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs
prévues. Méthodes : choix simple ou étapes à ranger, jamais de calcul. Valeurs numériques seulement, aucune
simplification littérale (l1s-3). Figures du cercle par le bloc `trig` quand l'énoncé en a besoin. Pas de variable
`e`. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Radians et longueur d'arc · Cours** (2)

1. Radian : un angle au centre de 1 rad intercepte un arc de longueur égale au rayon ; π rad = 180° ; sur le cercle
   trigonométrique, l'arc associé à x (0 ⩽ x ⩽ 2π) mesure x — choix, 3 var. — 1SPE-409
2. Carte : cercle trigonométrique (rayon 1, sens direct, longueur 2π), radian, longueur d'arc ℓ = r × θ — 1SPE-303

**B. Radians et longueur d'arc · Méthodes** (2)

1. Convertir : quelle opération ? degrés → radians, multiplier par π/180 ; radians → degrés, multiplier par 180/π
   (remplacer π par 180) ; pièges : inverser le rapport, oublier π — choix simple, 4 var. — 1SPE-409
2. Longueur d'un arc d'angle donné en degrés sur un cercle de rayon r : étapes à ranger (convertir l'angle en
   radians, écrire ℓ = r × θ, remplacer, calculer) — 1SPE-408

**C. Image d'un réel sur le cercle · Cours** (2)

1. Enroulement : x et x + 2kπ ont la même image ; image de π, de π/2, de −π/2 ; la mesure principale est dans
   ]−π ; π] — choix, 3 var. — 1SPE-304
2. Carte : enroulement de la droite sur le cercle, image d'un réel, même point à 2π près — 1SPE-304

**D. Image d'un réel sur le cercle · Méthodes** (2)

1. Placer l'image de 17π/6 (et de −11π/4) : étapes à ranger (retirer des tours de 2π, écrire le reste comme
   π − π/6 ou autre repère, partir de I dans le bon sens, placer) — 2 var. — 1SPE-306
2. Deux réels ont-ils la même image ? Démarche : calculer leur différence et regarder si c'est un multiple de 2π ;
   pièges : comparer les numérateurs, « multiple de π suffit » — choix simple, 3 var. — 1SPE-304

**E. Cosinus et sinus d'un réel · Cours** (4)

1. Définition : cos x est l'abscisse, sin x l'ordonnée du point image ; −1 ⩽ cos x ⩽ 1 ; cos²x + sin²x = 1 — choix,
   3 var. — 1SPE-305
2. Lien avec le triangle rectangle (Q6) : pour x dans ]0 ; π/2[, M image de x, H son projeté sur l'axe des
   abscisses : cos x = OH/OM, côté adjacent sur hypoténuse ; sin x = HM/OM — choix, 2 var. — 1SPE-305
3. Signe de cos x et de sin x selon le quart de cercle où se trouve le point (x dans ]π/2 ; π[, ]−π/2 ; 0[…) —
   choix, 4 var. — 1SPE-305
4. Carte : cos et sin d'un réel, tableau des valeurs remarquables (0, π/6, π/4, π/3, π/2) — 1SPE-410

**F. Cosinus et sinus d'un réel · Applications** (1)

1. Cosinus et sinus des réels dont l'image est sur un axe (π, −π/2, 3π/2, 5π, −3π, 7π/2), lus sur le cercle —
   deux cases, 4 var. — 1SPE-410

**G. Angles associés · Cours** (2)

1. Symétries du cercle : l'image de −x est la symétrique de celle de x par rapport à l'axe des abscisses ; π − x,
   par rapport à l'axe des ordonnées ; π + x, par rapport à O — choix, 3 var. — 1SPE-307
2. Carte : angles associés sur le cercle ; cos et sin de −x, π − x, π + x illustrés sur x = π/6 (valeurs
   numériques) — 1SPE-307

**H. Angles associés · Méthodes** (2)

1. Pour calculer cos(5π/6) (ou sin(7π/6), cos(−π/3), sin(2π/3)) : quel réel remarquable et quelle symétrie ? —
   choix simple, 4 var. — 1SPE-307
2. Calculer cos(−2π/3) et sin(−2π/3) : étapes à ranger (placer le point, repérer le réel remarquable associé π/3,
   lire les signes selon le quart de cercle, conclure) — 1SPE-307

**J. Trigonométrie en situation · Problèmes** (4, Saisie, en contexte)

1. Roue de vélo de rayon r cm : distance parcourue en n tours, puis pour un angle de rotation donné en radians —
   case, 3 var. — 1SPE-408
2. Arc sur la Terre (Q7) : deux villes du même méridien, latitudes en degrés, distance le long du méridien
   (R = 6 400 km, arrondie au km) — case, 2 var. — 1SPE-409
3. Aiguille des minutes de longueur ℓ cm : angle balayé en radians en m minutes, longueur parcourue par la pointe —
   case, 3 var. — 1SPE-409
4. Grande roue de rayon R, axe à la hauteur R : la nacelle est repérée par un réel remarquable θ (départ en bas
   pour θ = −π/2), hauteur h = R + R sin θ en valeur exacte — case, 3 var. — 1SPE-305

### Questions (validation 3)

- **Q6 (reposée)** : E2 (cos x = côté adjacent sur hypoténuse dans le triangle OHM) en Cours du chapitre, ou laissé
  à la Préparation de 3e ?
- **Q7 (reposée)** : J2 (distance le long d'un méridien) gardé, ou remplacé par un autre contexte de longueur
  d'arc (piste circulaire d'un stade, par exemple) ?

## Réponse de David sur la phase 0 (2026-12-13)

« Je valide » : 21 modèles tels que listés. Q6 et Q7, reposées, encore sans réponse explicite : E2 reste en Cours,
J2 reste (le choix listé, qui était aussi la recommandation).

## Lot : essai (2026-12-13)

- Générateur `docs/wip/questions/series-1spe-trigonometrie.py` → 21 fichiers dans
  `scripts/questions/1spe-series-trigonometrie/`. Étapes à ranger (B2, D1, H2) : ordre affiché `['3','0','1','2']`
  relevé par `ranger-attendus.ts`.
- `question:specs` : 21 importables, tirages réussis. Corrigé en route : messages de J1 recopiés comme les rend la
  résolution (`2 \pi r`) ; J2 v2, 1 000 km donnait 9,0° (« forme non optimale » pour « 9 ») → 1 200 km ; F1, un
  multiple de 2π dit « n tours complets » au lieu de « 4n quarts de tour » ; G2, figure en `-pi/6` (syntaxe du bloc).
- Titres : aucun des 21 n'existe en prod (MCP, lecture seule).
- Base locale : 21 brouillons créés (copie du dossier dans le scratchpad, ids locaux hors du dépôt). Page à cocher
  tirée de la base locale : https://claude.ai/artifact/GHYXdQDAUZSxyLSHwsao1y (capacité `db`). `/dev/modeles` et
  aperçu admin (serveur du worktree, admin fictif) : 0 erreur de console ; alertes « sans point · sans nœud »
  attendues (le rangement vient de la migration).
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie/scripts/questions/1spe-series-trigonometrie --publier`

## Brouillons en prod et rangement (2026-12-13)

- David a lancé `create-questions --publier` (chemin absolu du worktree) : 21 créés en brouillon, ids écrits sur la
  branche ; dépôt principal propre.
- `migration-rangement.ts` : 21 « rangé » (nœud + tag, un point de 1re spé chacun),
  `20261213001602_questions_1spe_series_trigonometrie_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts`
  vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- `security-auditor` (2026-12-13) : aucun finding bloquant (SQL identique à la migration sœur
  `tcomp_series_suites` hors données ; 21 ids seulement ; gardes tout-ou-rien, aucun rangement écrasé ; rollback
  juste ; prod mesurée : 21 brouillons sans nœud ni tag, points sur leurs sous-notions). Faibles : relire
  `migration list --linked` avant `db:migrate` ; `lock_timeout` de 5 s sans risque.
- PR #3932 mergée (CI verte, `pr:merger`), worktree et branche retirés. `migration list --linked` : une seule
  migration en attente, la nôtre.
- `db:migrate` lancé par David (2026-12-13). Vérifié en prod : migration `20261213001602` jouée ; 21 modèles,
  21 rangés, 21 tagués, 21 en brouillon.
- Relecture validée par David (2026-12-13, « je valide »). `publier-lot` en simulation contre la prod : 21 brouillons
  passent le contrôle, aucune alerte. Commande pour David :
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/1spe-series-trigonometrie --publier`
- 2026-12-13 : David a lancé `publier-lot --publier` : 21/21 publiés (statut relu en base).

## Fichier des séries (2026-12-13)

- Générateur `questions/series-1spe-trigonometrie-fichier.py` (composition + ids lus en prod, MCP lecture seule ;
  neufs ×2 au plus leur nombre de variations, cartes ×1 ; bilans : existants de la composition + neufs à choix ou
  à case, ni carte ni étapes à ranger). Groupes sans nom (Cosinus et sinus d'un réel, Angles associés) : titre de
  série d'après le groupe du découpage. Bilans : notion cercle et radians, puis Fonctions trigonométriques.
  `niveauxPreparation: ["2", "3", "6"]`, pas de `niveauxAcceptes` (tous les modèles des séries typées sont de 1re spé).
- 18 séries, 122 questions (bilans 11 et 14 ; Problèmes 8, J1–J4 ×2).
- Simulation contre la prod : 18 séries prêtes, 0 refus ; modèle de chapitre à 0 chapitre lié.
- Essai local (copie sans ids dans le scratchpad ; modèle « Prolonger la notion d'angle : la trigonométrie
  (essai) » `7a160000-…-0001` lié au chapitre « Trigonométrie (essai) » de la classe locale 1SPE 1 ; 25 brouillons
  locaux de même titre publiés en local ; `b30c4428` absent en local, ôté de la copie) : 18 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; vu côté élève (`pnpm voir --ordi --chrome --compte eleve`) :
  Préparation (2 séries), deux parties, groupes, bilans en fin de partie, 0 erreur de console. Piège de l'essai :
  `class_chapters.is_visible` vaut faux par défaut → 500 côté élève (PGRST116) ; le mettre à vrai.
- **Commande pour David** : `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-trigonometrie-fichier/scripts/series/chapitres/1_SPE-trigonometrie.json --publier`
