---
title: Lot d'écarts questions-reponses-arrondi-vecteur (V435, V436, V437) — journal
date: 2026-12-30
status: en cours — corrigé, revue puis PR
---

# Lot `questions-reponses-arrondi-vecteur` : V435, V436, V437

## Reprendre ici

_Mis à jour le 2026-12-31, avant toute PR._

- **État** : phase 0 validée par David le 2026-12-31 ; les trois écarts corrigés, tests et doc écrits.
- **Prochaine action** : merger #4965, puis clore le lot (registre, `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : V437 est dans mathAST (`transforms.ts`) : pas en même temps qu'un autre lot mathAST (aucun en cours le 2026-12-30). Revue `code-reviewer` en `opus` (correction des réponses, mathAST).
- **Worktree / branche** : `../ubumaths-wt-ecarts-questions-reponses-arrondi-vecteur`, `fix/ecarts-questions-reponses-arrondi-vecteur`.

## Constats (sonde du 2026-12-30, vrai générateur et vrai juge)

- **V435** : attendu `{{eval:972/3125}}`, arrondi à 3 décimales, réponse fausse → solution montrée `\dfrac{972}{3125}`. Même chose avec `\sqrt{2}` et avec un arrondi en chiffres significatifs. Le juge arrondit bien (`0,311` juste, la fraction fausse). Le QCM montre déjà l'arrondi (`correctAnswerShown`, `choice-from-errors.ts`, choix de David du 2026-11-22). Lisent l'attendu brut : `blankViews` (`simple-correction.ts`), `buildInputStatesForCorrection` (`fill-blanks-utils.ts`), `FillBlanksInput.svelte` (deux endroits), `reponse` (`serie-automatismes.ts`, PDF).
- **V436** : `VECTOR_FEEDBACK.notVector` est un texte figé à deux coordonnées ; la dimension attendue est connue à cet endroit.
- **V437** : `needsBracketsAsPowerBase` (`transforms.ts`) ne garde les parenthèses que pour une fraction ou une racine. Plus large que le registre :

| Attendu                | Réponse                | Verdict aujourd'hui                          |
| ---------------------- | ---------------------- | -------------------------------------------- |
| `\frac{(\sin x)^3}{3}` | la même                | demi-point, « parenthèses inutiles »         |
| `\frac{\sin^3(x)}{3}`  | `\frac{(\sin x)^3}{3}` | mauvaise forme (0), « parenthèses inutiles » |
| `\frac{(\sin x)^3}{3}` | `\frac{\sin^3(x)}{3}`  | mauvaise forme (0)                           |
| `\frac{\ln^3(x)}{3}`   | `\frac{(\ln x)^3}{3}`  | mauvaise forme (0)                           |
| `\frac{(\ln x)^3}{3}`  | la même                | juste                                        |

Même constat pour cos et tan (comme sin), log et exp (comme ln).

## Phase 0 (validée par David le 2026-12-31)

- **V435** : case à arrondir (décimales ou chiffres significatifs) → la bonne réponse montrée est l'arrondi, zéros utiles compris (3,50 au centième), à l'écran et dans le PDF. Ordre de grandeur, tolérance ou valeur que le juge refuserait : inchangé. La note ne change pas.
- **V436** : dans l'espace, le message dit « (a ; b ; c) » ; dans le plan, inchangé.
- **V437** : `(\sin x)^3`, `\sin(x)^3` et `\sin^3(x)` sont trois écritures de la même réponse, toutes justes, sans remarque ; de même pour cos, tan, ln, log et exp. Exclu : l'exposant −1 (`\sin^{-1}`), jugé comme avant. Des parenthèses en double, `((\sin x))^3`, restent signalées.

## Fait (2026-12-31)

- V435 : `withShownRoundedAnswers` à la fin de `generateInstance` ; un seul endroit, lu par tous les affichages.
- V436 : `VECTOR_FEEDBACK.notVector(count)`.
- V437 : `unifyFunctionPowerNotationAST`, première étape du pipeline de forme. `stripUnnecessaryBrackets` n'a pas changé (l'Atelier non plus).
- Limite : un attendu exact écrit avec son unité ou en % reste montré tel quel.
- Le contournement `brackets: off` du modèle O9a « u′uⁿ » n'est plus nécessaire ; il ne gêne pas.
- Revue `code-reviewer` (opus) : rien de bloquant ; types d'erreur devinés perdus sur une case à arrondir, corrigé (`exactAnswerLatex`).
- Laissés, sans cas réel connu : `(\arctan x)^2` et les autres fonctions hors liste (jugées comme avant) ; `\log_2^3(x)` mauvaise forme face à lui-même ; arrondi à la centaine (`digits: -2`) refusé par le juge.
- Vu à l'écran (`/dev/correction-simple`, trois cas ajoutés). Relevé hors lot : V451 (colonne encadrée sur une ligne).
- Oracles des dérivées et des primitives : 36 écarts de forme connus éteints par V437 (`cos(x)²` affiché, `cos²(x)` écrit en classe), retirés de leurs listes. CI rouge une fois pour cela : jouer **tout** `src/lib/mathAST` quand `checkForm` change.
