---
title: Écarts, lot questions-2 — journal
date: 2026-12-18
status: en cours, phase 0 posée à David
---

## Reprendre ici

_Mis à jour le 2026-12-18, à l'ouverture._

- **État** : les 9 écarts vérifiés, tous encore vrais (détail ci-dessous). Rien codé.
- **Prochaine action** : sans décision : L159, L167, C54 (et L182 si Q3 tranchée), en tests rouges puis correctifs, sur `fix/ecarts-questions-2`.
- **En attente de David** : phase 0 Q1 à Q6 (V254, V272 ×2, L182 b, M65, V315, V287).
- **Pièges** : `cleanCoefficients` se lit dans `shared`, pas dans `options` (une sonde sans `shared` ne nettoie rien) ; `SHOWN_FUNCTIONS` (tokenizer mathAST) sert aussi à la complétion de l'Atelier ; MCP Supabase prod non authentifié dans cette session.
- **Worktree** : `../ubumaths-wt-ecarts-questions-2`, branche `fix/ecarts-questions-2`.

---

## Vérification des écarts (2026-12-18)

- **V254** : vrai. `seriesTotals` (`template-review.ts` l. 501) fait `quantity * delay` sans `effectiveDelay` ; `ParcoursRow.svelte` l. 67 affiche `delay` brut ; `formatSeriesDuration` en double (`series-summary.ts`, `template-review.ts`), même code.
- **V272** : vrai, deux parties. (1) `unknownFunctionMessage` (`mathAST/parser/custom/tokenizer.ts` l. 347) cite `SHOWN_FUNCTIONS`, liste « d'un élève », partagée avec la complétion de l'Atelier : ni factorial, ni binom, ni gcd, ni mod. (2) Sonde, `shared.cleanCoefficients`, a = 1, c = 0 : `$P : {{a}}x+{{c}}$` → `P : 1 x` ; `$P = …$` → `P = x` ; `$P\colon …$` → `P\colon 1x+0` (rien nettoyé).
- **L159** : vrai à la lecture : `blockCases` de `choice-answer-count.ts` oublie `buildBlanks` (le générateur, `isBlockCase`, les compte).
- **L167** : vrai, POST l. 233 et PUT l. 252 rendent `{ success: false }` en 200.
- **C54** : vrai ; l'index `idx_question_templates_unique_category` est supprimé par `20261104224856_automaths_fin_ancienne_forme.sql` ; la borne est `MAX_BULK_TEMPLATE_IDS = 100`.
- **L182** : vrai. Sonde : `{{eval:factorial(n)}}`, n ∈ −2..3 → 22 échecs sur 60 graines (« factorial requires a non-negative argument ») ; `b: 1/a`, a ∈ 0..1 → `\dfrac{1}{0}` affiché.
- **M65** : vrai : `pool` dans `types.ts`, deux schémas Zod, recopié par `instance-generator.ts:1821`, lu par aucun `.svelte` ; aucune migration ne l'écrit. Prod non vérifiée (MCP non authentifié).
- **V315** : vrai à la lecture : `buildListHierarchy` pousse toutes les sous-listes puis toutes les `lateContinations`.
- **V287** : cause non trouvée à la lecture : la page tire `Math.floor(Math.random() * 1e6)`, l'API passe la graine à `generateInstance`, qui tire la variation par `randomIndex`. À sonder avec le serveur.
