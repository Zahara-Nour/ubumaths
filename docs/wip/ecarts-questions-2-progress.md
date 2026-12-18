---
title: Écarts, lot questions-2 — journal
date: 2026-12-18
status: en cours, phase 0 posée à David
---

## Reprendre ici

_Mis à jour le 2026-12-18, après L182._

- **État** : L159, L167, C54 poussés ; L182 (a et b) commité (test `tirage-relance-calcul.test.ts`, 6 verts ; questions + ubumark : 17 429 verts). Phase 0 tranchée (section « Décisions »). Pas de PR encore.
- **Prochaine action** : comparaison avant/après de L182 sur `data/relecture/` (sonde prête, non suivie : `src/lib/questions/generator/__tests__/tmp/snap.test.ts`, `SNAP_OUT=<f>` ; « avant » = les deux fichiers de `HEAD~1`, restaurés ensuite DEPUIS UNE COPIE). Puis V254, V272 (message modèles + « : »), V315, enquête V287.
- **En attente de David** : chiffre de la requête `pool` en prod (Q5, M65).
- **Pièges** : `cleanCoefficients` se lit dans `shared` ; `SHOWN_FUNCTIONS` sert à la complétion de l'Atelier (ne pas l'étendre) ; une sonde non suivie sous `src/` fait rougir `lint:fast` au push (la sortir avant) ; « rien » dans une formule se lit r·i·e·n.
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

## Décisions de David (2026-12-18, « oui » à mes recos)

- Q1 : oui (20 s, une seule `formatSeriesDuration`, celle de `series-summary.ts`).
- Q2 : (b) fonctions en plus citées dans le message des modèles seulement ; `SHOWN_FUNCTIONS` (Atelier) inchangée.
- Q3 : corriger « : » ; `\colon` laissé (cas voisin, pas de cas réel).
- Q4 : (a) relancer le tirage (`1/a`, a = 0).
- Q5 : retirer `pool` partout si la requête prod rend 0 ; sinon seulement types et générateur, schémas tolérants, et le dire.
- Q6 : oui. Q7 : oui ; si la cause est dans `pnpm voir`, le dire avant d'y toucher.

## L182 (2026-12-18)

- (a) `drawBreaksEval` (`instance-generator.ts`) : dans la boucle des tirages, essai à blanc (source jetable) des `{{eval:…}}` de PREMIER niveau de l'énoncé et des réponses attendues ; erreur ordinaire → tirage refait. Un eval dans une branche de `{{if:…}}` n'est pas essayé (sinon des tirages valides seraient rejetés).
- (b) `hasZeroDenominator` (`questions/generator/variable-resolver.ts`, pas le résolveur partagé, qu'utilisent aussi les exercices) : valeur tirée à dénominateur nul → tirage refait ; `1/0` écrit par l'auteur reste affiché.
- Avant/après sur `data/relecture/` (632 modèles × 15 graines = 9 480 tirages, `generateInstance`) : 0 différence, 0 échec avant comme après.

## V254 (2026-12-18)

- `seriesTotals` (`template-review.ts`) compte `effectiveDelay` ; `ParcoursRow.svelte` affiche `effectiveDelay(delay)` ; la `formatSeriesDuration` de `template-review.ts` est retirée, `/dev/modeles` et `ParcoursRow` prennent celle de `series-summary.ts`. Test `template-review-parcours.test.ts › V254`, rouge sans le correctif. Rendu à voir à l'écran en fin de lot.

## V272 (2026-12-18)

- (1) `TEMPLATE_ONLY_FUNCTIONS` (`tokenizer.ts`) ; `unknownFunctionMessage(name, shown)` ; `generateInstance` réécrit le message « Fonction inconnue » de ses erreurs (`templateErrorMessage`, à la sortie : énoncé, variable, tous chemins). `SHOWN_FUNCTIONS`, message élève et Atelier inchangés. Test `fonction-inconnue-modele.test.ts`, rouge sans le correctif.
- (2) `cleanNamedFormula` (`content-resolver.ts`) accepte une expression après le nom, plus seulement une relation : `P : 1x+0` → `P : x`, `(P) : -1x^2+(1)x` → `(P) : -x^2 + x` (perdait aussi ses parenthèses). `\colon` laissé (décision). Test `clean-coefficients.test.ts › expression après le nom`, rouge sans le correctif.
- Avant/après sur `data/relecture/` : 0 différence (9 480 tirages). questions + ubumark + parser + atelier + conduite : 30 634 verts.

## V315 (2026-12-18)

- `list-parser.ts` : chaque paragraphe tardif retient le dernier item écrit avant lui (`lateAfter`) ; `buildListHierarchy` coupe la sous-liste à cet endroit et pose le paragraphe entre les deux morceaux. Coupe seulement devant un enfant direct ; sinon (sous-item plus profond juste après), le paragraphe reste à la fin, comme avant, rien de perdu. Vaut pour tout ubumark (questions, fiches, Shtam).
- Tests `list-parser.test.ts › paragraphe entre deux sous-listes` (3 rouges sans le correctif + cas « plus profond »). `list-columns.test.ts` : un cas comptait 2 listes, il en compte 3 (la sous-liste coupée par « texte parent ») ; `:colonnes 2` toujours visible et non appliqué.
- ubumark + questions + exercises + server : 22 130 verts ; `data/relecture/` : 0 différence.
