# Relevé « Organisation et gestion de données » de 6e (2026-11-29)

Chantier [`idees-6e-donnees`](idees-6e-donnees-progress.md). Lecture des exercices 6P1 de l'autre plateforme (copie
locale, code lu, `-old` ignorés), comparés à nos modèles de prod (MCP, lecture seule). BO :
`src/lib/server/programmes/transcriptions/cycle-3/6-donnees.md` ; bornes : `docs/systeme/programmes/bornes/cycle3.md`
(aucune précision pour 6-182 à 6-185, ni pour CM2-107, CM2-123, CM2-125 ; CM2-124 : parts simples).

Leur rubrique compte **5 exercices** et un « flash » :

- 6P1autoA, 6P1autoA-1 à -4 ;
- can6S-01, rangé aussi en 6P1autoA-5.

6P14-NoCapytale porte le préfixe sans être de la rubrique : proportionnalité, sans référence française. Tous les
exercices relèvent de l'**automatisme** de 6e : « lire un tableau, un diagramme en barres, un diagramme circulaire ou
une courbe dans des cas adaptés à une lecture immédiate ». Leurs sous-thèmes 6P1A à 6P1D, les objectifs (6-182 à
6-185), n'ont **aucun exercice**.

## Nos points et nos modèles (prod, 2026-11-29)

| Point                                | Modèles                                                                                                                                                                              |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 6-182 Planifier une enquête          | **aucun**                                                                                                                                                                            |
| 6-183 Mesures consignées en tableau  | **aucun**                                                                                                                                                                            |
| 6-184 Construire un tableau simple   | 6cabd2db (3 var. : sport préféré de 18 élèves listés → effectifs ; idem avec total ; pluie de la semaine donnée en phrases, dans le désordre → tableau)                              |
| 6-185 Filtrer selon un critère       | b371908d (3 var. : villes à plus de q mm de pluie, choix multiple ; nombre de villes d'au moins u °C ; forfait à moins de b € **et** au moins h Go)                                  |
| CM2-107 Lire une donnée (tableau)    | c382e240 (4 var. : habitants, inverse en choix, masses décimales, pluie en tableau croisé), `grades` = CM2                                                                           |
| CM2-123 Lire un diagramme en barres  | 9d601156 (4 var. : axe de 100, 500, 200 ; mois d'une valeur en choix), `grades` = CM2 ; valeurs **toujours sur une graduation**                                                      |
| CM2-124 Lire un diagramme circulaire | d8a1484c (3 var. : fraction en quarts, fraction n/(10t) avec effectifs, « la moitié » en choix), `grades` = CM2                                                                      |
| CM2-125 Lire une courbe              | 4e196673 (4 var. : température, heure d'une température, masse d'un bébé, distance), `grades` = CM2                                                                                  |
| CM2-157 / 158 Interpréter            | aff8498b (différence de deux mois, mois du minimum, mois au-dessus d'un seuil) ; ebd55761 (plus utilisé, moins utilisé, différence, « plus de la moitié en bus ? » en **Oui / Non**) |
| CM2-108 Problèmes                    | dd7065d9 (cantine, distances en tableau, visiteurs manquants) ; 837b6cfb (cocktail, transports, cuve, randonneur)                                                                    |
| CE1 à CM1                            | lecture et interprétation de tableaux à double entrée (7369d049, 29edb833, 7e60148e, f0f681c4, 62389b29, e1d59914), totaux à compléter (4aa224bd, CE2-076)                           |

L'automatisme de 6e est rangé sur **CM2-107, CM2-123, CM2-124 et CM2-125** (`curriculum_point_automatismes`). Mais
leurs modèles n'ont que `grades` = CM2 : **aucun modèle de 6e n'affiche un diagramme ni une courbe** (requête sur
`grades @> {6}` : seuls des tableaux de proportionnalité, d'écritures, et 6cabd2db, b371908d).

## Les exercices

| Id                    | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Forme chez eux                          | Nos modèles                                                      | Verdict                                                                                                                          | Fiche  |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 6P1autoA              | Diagramme en bâtons des animaux d'un parc, 4 à 6 espèces, effectifs de 2 à 100 (ou ×10), jamais sur une dizaine ni proches entre eux ; grille de 10 en 10 (ou 100 en 100). (1) l'espèce la plus nombreuse ; (2) la moins nombreuse ; (3) **encadrer à la dizaine** (ou à la centaine) l'effectif d'une espèce                                                                                                                                                                                     | 3 QCM (le 3e : quatre encadrements)     | aff8498b v1, ebd55761 v0/v1 (min, max)                           | 🟡 min / max ✅ ; une barre **entre deux graduations** jamais lue, nos valeurs tombent toujours sur une graduation               | F1     |
| 6P1autoA-1            | Diagramme circulaire, semi-circulaire, en barres ou « cartésien » (points sur des catégories), 2 à 4 espèces, effectifs 5 à 40, une fois sur trois une espèce à 125 % des autres réunies. (1) la moins nombreuse ; (2) la plus nombreuse ; (3) la plus nombreuse est-elle **plus, moins ou exactement la moitié** ?                                                                                                                                                                               | 3 QCM                                   | ebd55761 v0, v1, v3 ; d8a1484c v2                                | 🟡 min / max ✅ ; la moitié : Oui / Non chez nous (v3), sans le cas « exactement » ; demi-disque : outil n° 88 déjà listé        | F2     |
| 6P1autoA-2            | Tableau simple (températures de la semaine 4 à 18 °C, tri des déchets 5 à 40 kg avec total, effectifs du collège 85 à 135) ou à double entrée (emploi du temps de 4 créneaux × 5 jours ; tournoi, 4 équipes × 3 tours). Lire une case, colonne du max, du min ; matière à un créneau, jour d'une matière unique, **nombre de créneaux d'une matière** ; total d'une équipe, équipe qui a **le même score** à deux tours                                                                           | 4 questions, saisie ou liste déroulante | c382e240, e1d59914 (CM1), b371908d                               | 🟡 lecture, min / max, total ✅ ; un **emploi du temps** (cases de texte) jamais lu ; « même score à deux tours » : critère neuf | F3, F4 |
| 6P1autoA-3            | Le même tableau, à compléter d'après des phrases : une valeur donnée, une directe, une **somme** de deux valeurs, les autres « celle de lundi **augmentée de 5** » ou « diminuée de 3 », et la colonne Total. Double entrée : emploi du temps d'après des indices (« un cours de SVT a lieu le mardi »), tournoi d'après les scores des matchs                                                                                                                                                    | cases du tableau (saisie, listes)       | 6cabd2db v2 (phrases à valeurs directes), 4aa224bd (totaux, CE2) | 🟡 valeurs directes ✅ ; valeurs **à déduire** d'une relation (écart, somme) absentes                                            | F5     |
| 6P1autoA-4            | Emploi du temps réaliste (6 créneaux × 5 jours, récréation, déjeuner, mercredi après-midi libre, tirets) : matière d'un créneau, jour et heure d'une matière unique, **jour le plus chargé**, le moins chargé, **nombre d'heures d'une matière**. Températures d'une semaine selon le mois (6..29 °C) : lecture, jour d'une température, max, min, **écart max − min**. Tournoi : lecture, équipe d'un score, plus grand et plus petit total sur trois matchs, total d'une équipe. Déchets : idem | 5 questions, saisie ou QCM              | c382e240, dd7065d9, e1d59914 v3                                  | 🟡 températures et tournoi ✅ (lecture, écart, total : CM) ; emploi du temps absent                                              | F3     |
| can6S-01 (6P1autoA-5) | Diagramme en barres **horizontales**, 3 catégories (fruits, voitures, vêtements), effectifs 2 à 10 : combien en tout ?                                                                                                                                                                                                                                                                                                                                                                            | saisie                                  | dd7065d9 v2, e1d59914 v2 (sommes)                                | ✅ la somme est faite ; barres verticales chez nous, l'idée n'y perd rien                                                        | —      |

## Ce que leur format fait et pas le nôtre

- **Diagramme semi-circulaire** (6P1autoA-1) : déjà l'outil n° 88 de `outils-manquants.md` (ajouté le 2026-11-29 par
  `idees-2de-statistiques`). Rien à ajouter.
- **Barres horizontales** (can6S-01) : notre ` ```barres ` ne dessine que des barres verticales (`sens:` sert à
  l'ordre : `croissantes`, `décroissantes`). Pour lire une donnée, l'orientation ne change rien : pas d'outil proposé.
- **Graphique « cartésien » sur des catégories** (points reliés au-dessus d'espèces, 6P1autoA-1) : une courbe sur
  une variable qualitative n'a pas de sens ; on ne le reprend pas.
- **Liste déroulante dans une case de tableau** (emploi du temps à compléter, 6P1autoA-3) : nos cases de tableau
  (`| $?$ |`, `table-with-blanks`) se tapent. Pour une matière, la saisie de texte suffit si l'on accepte les
  écritures voisines ; c'est la question F5 b.
- Le reste se fait chez nous : tableaux markdown à cases de texte (emploi du temps), cases dans les cellules,
  ` ```barres ` avec `axe: 0 à 100, de 10 en 10` et des valeurs quelconques, case choix à plusieurs réponses.

## Hors rubrique

6-182 (planifier une enquête) et 6-183 (réaliser des mesures et les consigner dans un tableau) n'ont **aucun modèle**,
et leur rubrique n'a aucun exercice pour eux. Je le note pour une session `couvrir-niveau` ; je ne propose pas de
modèle sans idée reprise.
