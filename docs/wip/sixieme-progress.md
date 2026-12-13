# Chantier `sixieme` — modèles de chapitre de 6e

## Reprendre ici

_Mis à jour le 2026-12-13, ordre et structure validés._

- **État** : ordre et structure validés (15 chapitres) ; script de création prêt (titres recommandés) · **Prochaine action** : David passe le script de création en prod,
  puis relecture en lecture seule · **En attente de David** : choix des titres, puis
  script de création · **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal sur
  `main`).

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

## Découpage (ordre et structure validés par David le 2026-12-13, ch. 11 en chapitre à part)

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
