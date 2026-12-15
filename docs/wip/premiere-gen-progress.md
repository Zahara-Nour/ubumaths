# Chantier `premiere-gen` — modèles de chapitre de 1re générale (maths de l'enseignement scientifique)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage validé, SQL de création donné à David._

- **État** : découpage validé (6 chapitres, titres compris) ; aucun modèle `1_GEN` encore en prod · **Prochaine
  action** : relire la création en prod, noter les ids, puis proposer la répartition des points (exceptions)
  · **En attente de David** : passer le SQL de création (une transaction) dans l'éditeur Supabase · **Pièges en
  cours** : aucun · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `chapitres-niveau`, lancé depuis `/series-chapitre 1_GEN` (pas de journal d'année pour le niveau).

## Existant (prod, lecture seule, 2026-12-15)

- **Aucun modèle de chapitre** `1_GEN`, aucun fichier `scripts/series/chapitres/1_GEN-*.json`.
- Une classe `1_GEN` en prod ; 75 modèles de questions publiés portent le niveau `1_GEN`.
- **64 points** `1_GEN` non archivés, tous rangés dans l'arbre (`node_id`) :

| Rubrique                                          | Points | Premier code |
| ------------------------------------------------- | ------ | ------------ |
| Automatismes > Fonctions et représentations       | 3      | 1GEN-062     |
| Analyse de l'information chiffrée                 | 9      | 1GEN-001     |
| Phénomènes aléatoires                             | 6      | 1GEN-009     |
| Phénomènes d'évolution > Variation linéaire       | 13     | 1GEN-013     |
| Phénomènes d'évolution > Modélisation quadratique | 10     | 1GEN-022     |
| Phénomènes d'évolution > Variation exponentielle  | 23     | 1GEN-028     |

Automatismes en base : seulement 3 points (signe d'une fonction lu sur la courbe 062, droite par un point et son
coefficient directeur 063, coefficient directeur par deux points 064). Les autres automatismes du BO (évolutions,
calcul, statistiques, probabilités) n'ont pas de point `1_GEN` : sans doute portés par les points de 2de.

BO (`src/lib/server/programmes/transcriptions/1_GEN.md`) : trois parties thématiques (information chiffrée,
phénomènes aléatoires, phénomènes d'évolution) et une transversale (automatismes, « pas de chapitre
spécifique »). Pas de durée indiquée. Module de 1 h 30 par semaine.

## Découpage validé (2026-12-15)

Ordre, coupe de la variation exponentielle et titres validés par David le 2026-12-15.

| #   | Période      | Chapitre                                                       | Contenu du BO                                             | Sem. | État |
| --- | ------------ | -------------------------------------------------------------- | --------------------------------------------------------- | ---- | ---- |
| 1   | sept. – oct. | Ajouter la même quantité : la variation linéaire               | Variation linéaire (13) + automatismes droites (063, 064) | 6    | neuf |
| 2   | nov.         | Prévoir à partir de données : l'ajustement affine              | Analyse de l'information chiffrée (9)                     | 4    | neuf |
| 3   | déc. – janv. | Trouver un sommet : les fonctions du second degré              | Modélisation quadratique (10) + automatisme signe (062)   | 6    | neuf |
| 4   | févr. – mars | Évoluer au même taux : les suites géométriques                 | Variation exponentielle, partie discrète                  | 5    | neuf |
| 5   | mars         | Répéter une expérience : l'indépendance                        | Phénomènes aléatoires (6)                                 | 4    | neuf |
| 6   | avr. – mai   | Évoluer en continu au même taux : les fonctions exponentielles | Variation exponentielle, partie continue                  | 6    | neuf |

Raisons des titres : 1, 4 et 6 forment un fil (ajouter la même quantité → évoluer au même taux → en continu au
même taux), qui suit le BO (exponentielle = prolongement des suites géométriques). Ch. 2 : l'ajustement sert à
prévoir (interpoler, extrapoler). Ch. 3 : le sommet est la question du chapitre (discriminant hors programme) ;
« trajectoire » trop physicien ; « Sortir du modèle linéaire : le second degré » écarté, c'est déjà le titre du
modèle de 1re spé. Ch. 5 : le geste (répéter une épreuve de Bernoulli) et la notion (indépendance).

Total : 31 semaines (+ 2 de marge ; juin : révisions et épreuves).

Raisons de l'ordre :

- Variation linéaire d'abord : droites et fonctions affines servent à l'ajustement affine (ch. 2).
- Information chiffrée juste après : l'ajustement affine réinvestit la droite tout de suite.
- Quadratique avant l'exponentielle : le BO l'ordonne ainsi (linéaire, quadratique, exponentielle).
- Probabilités entre les deux moitiés de l'exponentielle : domaines intercalés ; la répétition d'épreuves
  (`p^n`) profite des puissances revues avec les suites géométriques.
- Fonctions exponentielles en dernier : le BO les présente comme le prolongement des suites géométriques.

Choix de structure :

- **Variation exponentielle coupée en deux** (23 points, plus d'un tiers du programme) : suites géométriques
  (discret) puis fonctions `a^x`, exposant `1/n` et taux moyen (continu). Raison : rubrique trop longue pour un
  chapitre, et la coupe suit celle du BO lui-même (« prolongement des suites géométriques »).
- Automatismes répartis : 063, 064 au ch. 1 ; 062 au ch. 3.

## Chapitres de l'année

À remplir après la validation et la création en prod.

## Répartition des points

À proposer après la création en prod.

## Préparations à revoir

| Chapitre | Prérequis retenus | Manquants | À revoir quand… |
| -------- | ----------------- | --------- | --------------- |
