# Chantier `ecarts-pnpm-math-reponses` — `pnpm math` écrit la réponse de l'Atelier

## Reprendre ici

_Mis à jour le 2026-12-27, phase 0 posée._

- **État** : V326 et V327 vérifiés, tous deux encore vrais ; rien de codé.
- **Prochaine action** : après la réponse de David, tests rouges dans `math-terminal/__tests__`, puis correctif dans `math-terminal/session.ts`.
- **En attente de David** : valider la phase 0 ci-dessous (réponse seule, accolades).
- **Pièges** : `result.output` de la conduite est le texte brut du moteur, attendu par des tests de `src/lib/atelier` et de `mathAST/cli` : ne pas le changer là, corriger dans la session du terminal.
- **Worktree / branche** : `ubumaths-wt-ecarts-pnpm-math-reponses`, `fix/ecarts-pnpm-math-reponses`.

## Phase 0 (proposée le 2026-12-27, non validée)

Cause : pour `.taylor`, `.intégrer` et `.simplifier`, l'Atelier affiche `latex` (la réponse du
registre), `pnpm math` écrit `output` (le texte du moteur).

| Ligne tapée                    | Aujourd'hui                                                             | Proposé        |
| ------------------------------ | ----------------------------------------------------------------------- | -------------- |
| `.s (x+1)^2-x^2`               | `Simplified: 2x+1`                                                      | `2x+1`         |
| `.taylor exp(x) 2`             | `Taylor series of exp(x) at x=0 (Maclaurin), order 2:` + `1+x+{1/2}x^2` | `1+x+(1/2)x^2` |
| `.intégrer x^2`                | `∫ x^2 dx = {1/3}x^3 + C`                                               | `(1/3)x^3 + C` |
| `.intégrer x^2 de 0 à 1`       | `∫[0→1] x^2 dx = 1/3` + `Primitive: {1/3}x^3`                           | `1/3`          |
| `.intégrer exp(-x^2) de 0 à 1` | `∫[0→1] exp(-x^2) dx ≈ 0,746 824 (numérique)`                           | `≈ 0,7468`     |

- Les notes (« On peut simplifier davantage pour x ≠ 0… ») et les refus ne changent pas.
- Question : les accolades sortent aussi ailleurs (`x^3/3` → `{x^3}/3`, `.développer (x/2+1)^2` →
  `{1/4}x^2+x+1`, `.dériver x^3/2` → `d/dx(x^3/2) = {3x^2}/2`). Les remplacer par des parenthèses
  partout dans `pnpm math`, ou seulement dans les trois commandes du lot ?

## Journal

- 2026-12-27 : ouverture ; sondes `pnpm math` et `runInput` (texte et formule comparés).
