# Chantier `cinquieme` — modèles de chapitre de 5e

## Reprendre ici

_Mis à jour le 2026-12-18, découpage validé._

- **État** : découpage validé ; script SQL de création prêt (essayé en local, transaction annulée) ·
  **Prochaine action** : relire la création en prod, noter les ids, puis répartition des points (validation 2) ·
  **En attente de David** : passer le script de création dans l’éditeur SQL de Supabase · **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal sur `main`).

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
