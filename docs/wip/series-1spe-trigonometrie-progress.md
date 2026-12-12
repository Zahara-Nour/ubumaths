# Chantier `series-1spe-trigonometrie` — séries « Je vérifie que j'ai compris », Trigonométrie (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage proposé._

- **État** : découpage proposé (validation 1) · **Prochaine action** : réponse de David au découpage, puis
  inventaire détaillé et composition · **En attente de David** : validation 1 (questions Q1 à Q4) · **Pièges en
  cours** : 2 brouillons d'angles associés « littéraux » (`174e202b`, `dc4b8d08`) écartés par l1s-3, à ne pas
  reprendre · **Worktree / branche** : aucun (journal sur `main`).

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

**14 séries** (13 sans Q3), plus la Préparation. Choix faits :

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
