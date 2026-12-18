---
title: Écarts, lot questions-2 — journal
date: 2026-12-18
status: en cours, phase 0 posée à David
---

## Reprendre ici

_Mis à jour le 2026-12-18, à l'ouverture._

- **État** : les 9 écarts vérifiés, tous encore vrais. L159, L167, C54 corrigés (commit `12feff570b`, pas de PR encore).
- **Prochaine action** : L182 a (factorielle d'un négatif → relancer le tirage, comme une variable eval:), puis les réponses de la phase 0 ; enquête V287 avec le serveur.
- **En attente de David** : phase 0 Q1 à Q6 ci-dessous.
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

## Fait sans décision (2026-12-18)

- **L159** : `blockCases` compte `buildBlanks`. Test `generation-choice.test.ts › L159` (rouge sans le correctif ; vérifie aussi que le générateur tire le modèle).
- **L167** : POST et PUT rendent 500, même corps (les trois clients lisent `errors` quel que soit le code ; la duplication lit `ok` et dit maintenant « Impossible de créer la copie »). Test `exception-imprevue.test.ts` (faux client `crash`), rouge sans le correctif.
- **C54** : trois commentaires réécrits d'après le code ; le commentaire de `questions-bulk-status.ts` promettait aussi un refus « pas un plantage » de l'index, inexistant (une erreur de la base rend 500) ; étape « 3. » renumérotée « 2. ».

## Phase 0 (posée le 2026-12-18)

- **Q1 V254** : `/dev/modeles`, ligne de série à durée 0 (= durée par défaut, 20 s) : afficher « 20 s » et la compter 20 s dans le total ; une seule `formatSeriesDuration` (celle de `series-summary.ts`).
- **Q2 V272 message** : `factorial`, `binom`, `gcd`, `mod` cités partout (Atelier compris, message et complétion), ou seulement dans le message des modèles de questions ?
- **Q3 V272 « P : 1 x »** : avec `:` le 1 reste ; attendu `P : x` comme avec `=`. `\colon` (rien nettoyé) traité en même temps ?
- **Q4 L182 b** : `b: 1/a` tiré avec a = 0 : relancer le tirage (comme une variable eval:) ou refuser le modèle à l'enregistrement ?
- **Q5 M65** : retirer `pool` des types, des schémas et du générateur ; un modèle en prod qui l'aurait serait refusé à l'enregistrement → requête prod en lecture par David avant.
- **Q6 V315** : un paragraphe écrit entre deux sous-listes reste entre elles.
- **Q7 V287** : chaque aperçu doit pouvoir tomber sur n'importe quelle variation ; cause encore inconnue, enquête d'abord.
