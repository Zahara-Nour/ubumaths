---
title: Lot d'écarts « descente-traces » (V361)
date: 2026-12-24
status: phase 0, question d'accès posée à David
---

# Lot `descente-traces`

## Reprendre ici

_Mis à jour le 2026-12-24, avant tout code._

- **État** : V361 relu dans le code, toujours vrai ; aucun code écrit.
- **Prochaine action** : à la réponse de David, tests d'intégration rouges, puis migration.
- **En attente de David** : la question d'accès ci-dessous.
- **Pièges** : la fiche de révision est écrite avant la trace, donc un refus de la base passe
  inaperçu (`recorded: false`) ; les tests du combat envoient `answerParts: null`, d'où le vert.
- **Worktree / branche** : `../ubumaths-wt-ecarts-descente-traces`, `fix/ecarts-descente-traces`.

## Constat

- `chk_trace_answer_by_place` (`20261111092522`) admet une réponse tapée aux lieux `typing`,
  `mock_test`, `number_race`. Le lieu `descente` (`20261118060323`) a été ajouté à
  `chk_trace_place_values` seulement ; aucune migration suivante ne touche la contrainte.
- `sendAnswer` (`combat-client.ts`) envoie `answer_parts` et `part_verdicts` : la trace est refusée.
- `tests/integration/descente-combat.test.ts` ne joue que `answerParts: null`.
- Côté prof, la réponse tapée n'est lue que par `stats/point-errors.ts` (erreurs d'un point), qui
  filtre sur `ANSWERED_PLACES`, sans `descente`. L'export de compte la lit sans filtre de lieu.
- La purge de fin d'année (`purge_trace_answers`) ne filtre pas le lieu : rien à y changer.

## Phase 0 : question d'accès (posée le 2026-12-24, sans réponse)

Le prof pourra-t-il lire ce qu'un élève a tapé en combat, comme en Saisie ?

- **Oui (recommandé)** : contrainte élargie à `descente`, et `descente` ajouté aux lieux lus par les
  erreurs d'un point. Lecteurs : l'élève, son prof, l'admin.
- **Non** : le serveur n'écrit que réussi / raté ; aucune migration.

Dans les deux cas, la réponse en combat compte dans le suivi des points.
