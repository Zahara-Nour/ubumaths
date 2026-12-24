---
title: Lot d'écarts « descente-traces » (V361)
date: 2026-12-24
status: question d'accès tranchée, correction en PR
---

# Lot `descente-traces`

## Reprendre ici

_Mis à jour le 2026-12-24, à l'ouverture de la PR._

- **État** : migration, lecture par les erreurs d'un point et tests écrits (rouges sans la
  migration, verts avec).
- **Prochaine action** : merger la PR, `db:migrate`, clore V361 et le lot.
- **En attente de David** : rien avant le merge ; ensuite `deploy:prod` pour la page du prof.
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

## Phase 0 : question d'accès (posée et tranchée le 2026-12-24 : « oui »)

Le prof pourra-t-il lire ce qu'un élève a tapé en combat, comme en Saisie ?

- **Oui (recommandé)** : contrainte élargie à `descente`, et `descente` ajouté aux lieux lus par les
  erreurs d'un point. Lecteurs : l'élève, son prof, l'admin.
- **Non** : le serveur n'écrit que réussi / raté ; aucune migration.

Dans les deux cas, la réponse en combat compte dans le suivi des points.
