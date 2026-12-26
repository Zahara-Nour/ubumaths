---
title: Écarts — lot mathast-second-degre
date: 2026-11-29
status: clos le 2026-11-29 (#3417)
---

# Écarts — lot `mathast-second-degre`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3417._

- **État** : lot clos, 8 écarts corrigés (#3417), lignes barrées au registre.
- **Écarts (8)** : V40, V93, V94, V95, V96, L70, L71, L120.
- **Prochaine action** : aucune ; points laissés par la revue en bas de l'historique.
- **En attente de David** : rien pour l'instant.
- **Pièges en cours** : sondes par le chemin de l'Atelier (`runInput`), jamais `pnpm math` ; un seul lot mathAST à la fois.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-second-degre` · `fix/ecarts-mathast-second-degre`.

## Historique

- 2026-11-29 : lot pris, worktree ouvert.
- 2026-11-29 : preuves rejouées, toutes rouges (L70 : commande de preuve en échec).
- 2026-11-29 : **phase 0 validée par David** (« je valide ») :
  - V93 : `x² − 4α = 0` → « S = {2√α ; −2√α} si α ⩾ 0 » (comme `x² − 4a = 0`).
  - V94 : `x² + a = 0` → « S = {√(−a) ; −√(−a)} si a ⩽ 0 ».
  - V95 : `x³ + a²x = 0` → « S = {0} », sans condition.
  - V96 : seulement quand le paramètre contient a, b ou c, les étapes écrivent « coefficient de x² : 1, coefficient de x : 0, terme constant : −ab » (discriminant écrit avec ces valeurs) ; sinon « a = …, b = …, c = … » inchangé.
- 2026-11-29 : correctifs (agent `mathast-expert`) : `literal-parameter.ts` (V93), `solvers/quadratic.ts` (V94, V95, L71), `cli/commands/solve.command.ts` (V96), `absolute-value.ts` + `inequality/index.ts` (V40), `pattern/rule-sets/sqrt.ts` (L70), `normal/normalize.ts` (L120). `pnpm test:server src/lib/mathAST` : 26 837 verts.
  - Effet visible de V40 : l'Atelier répond désormais `|x|=x+1` → {−1/2}, `|x²−1|=3` → {−2 ; 2}, `|x|>x` → ]−∞ ; 0[ (avant : refus), sans « Comment ? ».
  - L70 : commande de preuve périmée (numéros de lignes), réécrite au registre.
  - `valeur-absolue.test.ts` assertait le refus de V40 : cas sortis du bloc des refus.
- 2026-11-29 : revue Opus, aucun bloquant. Corrigé : `4*(-1)` au lieu de `4*-1` dans le Δ des étapes. **Laissés (antérieurs à la PR, pas de cas réel, à dire à David)** :
  - `√(12ab)` et `2√(3ab)` non reconnus équivalents par `normalFormsEquivalent` (même chose sur main) ;
  - lettres grecques : `x²+α=0` → √(−4α)/2, `x²−αβ=0` → « 4αβ ⩾ 0 » (justes, mal écrits) ;
  - `ax²+a=0` par l'API : `no-real-solution` sans condition (a = 0 : tout x) ; l'Atelier refuse en amont ;
  - `|1/x|=2`, `|x/(x+1)|=x` : débordement de pile dans `solve` (même sur main).
- 2026-11-29 : #3417 mergée ; lot clos, journal archivé.
