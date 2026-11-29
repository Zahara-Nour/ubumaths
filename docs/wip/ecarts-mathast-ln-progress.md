---
title: Chantier ecarts-mathast-ln — simplification des logarithmes
date: 2026-11-29
status: ouvert le 2026-11-29
---

# Chantier `ecarts-mathast-ln`

## Reprendre ici

_Mis à jour le 2026-11-29, avant l'ouverture de la PR._

- **État** : les 7 écarts corrigés (preuves vertes), revue `code-reviewer` Opus faite deux fois (justesse : rien de bloquant), rendu vu à l'écran (Playwright, console de l'Atelier) · **Prochaine action** : PR, CI, merge ; puis clore le lot (registre barré par la tâche de nuit ou `pnpm ecarts rejouer --barrer`, `fait (#PR)` dans `ecarts-lots.md`, journal archivé) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-ln`, `fix/ecarts-mathast-ln`

## Écarts du lot (7)

V80, V81, V82, V84, L62, L63, L65 — simplification des logarithmes (registre `docs/ecarts/registre.md`).

## Phase 0 (posée le 2026-11-29)

Règle suivie (atelier.md § 4.2, panel-simplifications.md) : quand le résultat change le domaine,
la ligne garde l'écriture tapée et le bouton « Simplifier pour … » donne le résultat.

| Écart | Saisie                             | Aujourd'hui                                                                           | Proposé                                                               |
| ----- | ---------------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| V80   | `.factoriser ln(xy) − ln(xy)`      | refus + bouton « pour x > 0 et y > 0 » → ln x + ln y − (ln x + ln y), étape en double | bouton « pour xy > 0 » → 0 (comme `.simplifier`), étapes sans doublon |
| V81   | `.simplifier ln x + ln y − ln(xy)` | bouton « pour xy > 0 » → ln x + ln y − (ln x + ln y)                                  | bouton « pour x > 0 et y > 0 » → 0                                    |
| V82   | `.simplifier ln(2x) − ln(2x)`      | ligne ln x − ln x (calcul commencé) ; bouton « pour x > 0 » → 0                       | ligne : l'écriture tapée ; bouton inchangé                            |
| V84   | `.simplifier ln(6x) − ln(2x)`      | ligne ln 6 + ln x − (ln x + ln 2), aucun bouton                                       | ligne : l'écriture tapée ; bouton « pour x > 0 » → ln 3               |
| L62   | `.simplifier ln((x+y)z)`           | aucun bouton                                                                          | bouton « pour x + y > 0 et z > 0 » → ln(x + y) + ln z                 |
| L63   | `.simplifier e^{ln(x²)}`           | bouton « pour x ≠ 0 » → x², sans étape                                                | même bouton, une étape : e^{ln(x²)} = x² (car e^{ln a} = a)           |
| L65   | `.simplifier ln(xy) − ln y`        | aucun bouton                                                                          | bouton « pour x > 0 et y > 0 » → ln x                                 |

Questions :

- **Q1** (V82, V84) : la ligne garde l'écriture tapée, le résultat est derrière le bouton ?
- **Q2** (V81) : la condition du bouton est le vrai domaine, « x > 0 et y > 0 » (et non « xy > 0 », faux pour x = y = −1) ?
- **Q3** (V80) : `.factoriser` d'une différence nulle : bouton vers 0 (comme `.simplifier`) plutôt que la ligne « je ne sais pas factoriser » seule ?
- **Q4** (V84) : ln 3 ou ln 6 − ln 2 ? (proposé : ln 3, la preuve l'attend)

### Réponses de David (2026-11-29) — NE PAS reposer

« Je te suis » : les quatre recommandations.

- **Q1** : la ligne garde l'écriture tapée, le résultat derrière le bouton.
- **Q2** : condition du bouton = domaine de l'écriture tapée (« x > 0 et y > 0 » pour ln x + ln y − ln(xy)).
- **Q3** : `.factoriser ln(xy) − ln(xy)` : le refus reste sur la ligne, le bouton « pour xy > 0 » rend 0.
- **Q4** : ln 3, avec des étapes qui montrent le chemin (ln(6x/2x) ou ln 6 − ln 2 = ln(6/2)).

## Journal

- 2026-11-29 : lot pris, worktree ouvert.
- 2026-11-29 : correctifs (agent `mathast-expert`) : bouton fini sous condition (`pedagogical-simplify/finish.ts`), ligne ramenée à la saisie quand le développement de ln ne sert qu'à une annulation qui change le domaine (`keep-domain.ts`, `asTyped`), conditions lues lettre par lettre (`tidy/conditions.ts`), `exp-ln` en passage descendant, une étape par réécriture (`applyRulesDeepOnceLimited`), `.factoriser` prend le bouton de `.simplifier`, règle `ln-quotient-combine`.
- 2026-11-29 : revue Opus (≈ 80 saisies sondées, aucune condition ni étape fausse) ; ses points A à F corrigés.

## Laissés (cas voisins sans cas réel, hors registre)

Relevés par la revue, pas corrigés (règle : pas de chasse aux cas voisins) :

- `.factoriser ln(2x) − ln(2x)` : la ligne montre `ln x + ln 2 − (ln x + ln 2)` (déjà sur `main`) ; le bouton « pour x > 0 » → 0 est juste.
- `.simplifier ln(6y) − ln(2y) + x/x` : bouton `1 + ln 6 − ln 2`, pas `1 + ln 3`.
- `ln(x+y) + ln z − ln((x+y)z)` : condition redondante « et z(x+y) > 0 ».
- `ln(−(x+y)z)` : condition écrite « −(x+y) > 0 » au lieu de « x+y < 0 ».
- `ln(xy) + ln(−x) − ln(−x)` : ligne réordonnée (pas de développement de ln, donc pas `asTyped`).
