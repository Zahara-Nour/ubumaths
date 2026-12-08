# Chantier `ecarts-mathast-commandes-4`

## Reprendre ici

_Mis à jour le 2026-12-08, avant toute PR._

- **État** : lot pris (V250, V251), les deux écarts reproduits dans `pnpm math`, phase 0 posée à David, aucun code écrit.
- **Prochaine action** : à la réponse de David, tests rouges dans `src/lib/math-terminal/__tests__/evaluer-apres-une-expression.test.ts`, puis correctif (`eval.command.ts`, `variable-argument.ts`).
- **En attente de David** : la phase 0 ci-dessous (trois réponses attendues).
- **Pièges en cours** : `pnpm -s math` ne marche pas (pnpm lit `-s` pour lui) : `pnpm math "ligne 1" "ligne 2"`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-commandes-4` · `fix/ecarts-mathast-commandes-4`.

## Journal

### 2026-12-08

- Lot réservé et worktree créé par `pnpm ecarts lancer` ; suite de `ecarts-mathast-commandes-3` (#3765).
- Reproduit dans `pnpm math` :
  - V250 : `.évaluer en` → « Il manque la valeur : .évaluer en en n=3, par exemple. » ; `.évaluer pour` → « … .évaluer pour en o=3 … » ; même réponse après `x+1`.
  - V251 : `x+1` puis `.évaluer en x=2 ; y=1` → « Pour remplacer y par 1, écris : .évaluer en x=2 en y=1 » (et cette écriture est refusée : « en » est écrit deux fois). Avec l'expression écrite, `.évaluer x+1 en x=2 ; y=1` répond déjà « « y » n'apparaît pas dans x+1. ».
- Phase 0 posée à David :
  1. `.évaluer en` (ou `pour`) sans expression avant → « Rien à évaluer : écris une expression avant « en », comme évaluer x^2 en x=3. » (écrit au registre).
  2. `x+1` puis `.évaluer en` → « Il manque la valeur : .évaluer x+1 en x=3, par exemple. » (comme `.évaluer` seul, V248).
  3. `x+1` puis `.évaluer en x=2 ; y=1` → « « y » n'apparaît pas dans x+1. » ; `x+y` puis `.évaluer en x=2 ; y=1` → 3 (comme avec l'expression écrite).
