---
title: Chantier ecarts-mathast-decisions — journal
date: 2026-12-24
status: en cours
---

# Chantier `ecarts-mathast-decisions`

## Reprendre ici

- **État** : les quatre écarts vérifiés et cadrés, code en cours (une seule PR)
- **Prochaine action** : tests rouges puis code D31, D32, D34, D36 ; revue `code-reviewer` en Opus ; PR
- **En attente de David** : rien (tout est tranché depuis le 2026-11-24)
- **Pièges** : D36 est plus étroit que sa ligne du registre (voir plus bas)
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-decisions`, `fix/ecarts-mathast-decisions`

## Vérification (2026-12-24, sondes par `runInput`)

- **D31, vrai** : `.domaine 1/(x−cos(π/3))` rend ℝ \ {cos(π/3)}. Voulu : ℝ \ {1/2}. Même forme que
  `.résoudre` et `.développer` (choix de David du 2026-10-27) : l'étape « On utilise une valeur
  remarquable : cos(π/3) = 1/2 » d'abord, puis la contrainte. Aussi dans les corrections d'exercices.
- **D32, vrai** : `correction-generator.ts` n'a pas cette étape ; à ajouter aux cinq résolutions
  (équations du 1er et du 2nd degré, inéquations du 1er degré, du 2nd degré, rationnelles).
- **D34, invisible** : 24 limites et asymptotes à dénominateur négatif sondées, toutes justes.
  Reste un raccourci interne (`limits/sign-tracking.ts`, `classifyAtFinitePoint`) qui lit au point
  même le signe du numérateur : `1/(−x²)` y vaut +∞. À faire suivre les valeurs voisines.
- **D36, vrai, périmètre** : la réponse cochée par David était « seulement les cas qui peuvent
  troubler l'élève (le 1 interdit qui disparaît des étapes de (x − 1)/(x² − 1), P(x) qui ne
  ressemble pas à ce qui est tapé) » (`docs/archive/wip/ecarts-tri/mathast-b.md`, question de
  README:1884). La division par −1 et « on multiplie par 1,5 » ne sont donc **pas** à changer.
  Voulu : P et Q sont ceux de la fraction tapée (ou réduite au même dénominateur). Une forme
  simplifiée ne sert que si la fraction tapée dépasse le degré 2 **et** qu'aucune valeur interdite
  n'est perdue ; sinon pas d'étapes (`x²/(x³+x) > 0` annonce aujourd'hui « D = ℝ »).
