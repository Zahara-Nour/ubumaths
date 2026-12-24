---
title: Lot d'écarts « descente-traces » (V361)
date: 2026-12-24
status: fini (#4526)
---

# Lot `descente-traces`

## Reprendre ici

_Mis à jour le 2026-12-24, après #4526 : lot fini._

- **État** : #4526 mergée, migration `20261224004420` appliquée en prod, V361 clos.
- **Prochaine action** : aucune.
- **En attente de David** : le prochain `deploy:prod` montre au prof les réponses de combat dans
  les erreurs d'un point ; l'enregistrement, lui, marche dès la migration.

## Constat

- `chk_trace_answer_by_place` (`20261111092522`) admet une réponse tapée aux lieux `typing`,
  `mock_test`, `number_race`. Le lieu `descente` (`20261118060323`) a été ajouté à
  `chk_trace_place_values` seulement ; aucune migration suivante ne touche la contrainte.
- `sendAnswer` (`combat-client.ts`) envoie `answer_parts` et `part_verdicts` : la trace est refusée.
- `tests/integration/descente-combat.test.ts` ne joue que `answerParts: null`.
- Côté prof, la réponse tapée n'est lue que par `stats/point-errors.ts` (erreurs d'un point), qui
  filtre sur `ANSWERED_PLACES`, sans `descente`. L'export de compte la lit sans filtre de lieu.
- La purge de fin d'année (`purge_trace_answers`) ne filtre pas le lieu : rien à y changer.

## Phase 0 : question d'accès (posée et tranchée le 2026-12-24 : « oui »)

Le prof pourra-t-il lire ce qu'un élève a tapé en combat, comme en Saisie ?

- **Oui (recommandé)** : contrainte élargie à `descente`, et `descente` ajouté aux lieux lus par les
  erreurs d'un point. Lecteurs : l'élève, son prof, l'admin.
- **Non** : le serveur n'écrit que réussi / raté ; aucune migration.

Dans les deux cas, la réponse en combat compte dans le suivi des points.
