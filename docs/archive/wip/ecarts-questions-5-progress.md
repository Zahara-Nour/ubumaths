---
title: Lot d'écarts questions-5 (L257)
date: 2026-12-25
status: clos (#4578)
---

# Lot d'écarts `questions-5`

## Reprendre ici

- **État** : lot clos, L257 corrigé (#4578 mergée le 2026-12-25) et barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : un catch qui réemballe une erreur du générateur doit passer `{ cause }`, sinon le bug redevient une raison d'auteur.
- **Worktree** : retiré.

## L257

- Vérifié : vrai, et plus large que la ligne. La `TypeError` était perdue avant même les catch de
  `generateInstance`, dans `variable-resolver`, `variable-conditionals`, `condition-evaluator` et
  `choice-errors`, qui refont tous une `Error`.
- Correctif : chaque réemballage garde l'originale dans `cause` ; `isGeneratorBug` remonte la chaîne.
  Messages inchangés pour l'auteur ; la case citée est dans le journal du serveur, avec la pile.
- Tirage des variables : une panne sur un tirage le fait refaire, comme avant (l'élève garde sa
  question, rien au journal) ; elle n'est rendue que si aucun tirage n'aboutit.
- Hors lot, laissé : `evaluateConditions` lit toute erreur non syntaxique comme « faux ».
