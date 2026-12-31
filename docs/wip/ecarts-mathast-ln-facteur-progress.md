---
title: Lot d'écarts mathast-ln-facteur (V447) — journal
date: 2026-12-31
status: en cours — PR ouverte
---

# Lot `mathast-ln-facteur` : V447

## Reprendre ici

_Mis à jour le 2026-12-31, à l'ouverture de la PR._

- **État** : phase 0 validée par David (six points) ; correctif, tests, doc et revue faits ; PR ouverte depuis `fix/ecarts-mathast-ln-facteur`.
- **Prochaine action** : CI verte → `pnpm pr:merger <n>` ; puis barrer V447 au registre, `fait (#PR, date)` dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien. Effet pour les élèves au prochain `deploy:prod`.
- **Pièges** : la règle vit derrière `splitLogNumericFactors`, posé par la comparaison seule ; dans `normalize` elle alourdit les primitives de l'Atelier. V437 (lot `questions-reponses-arrondi-vecteur`) touche aussi mathAST : la seconde PR reprend `main`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-ln-facteur`, `fix/ecarts-mathast-ln-facteur`.

## Constats (sonde du 2026-12-31, `areEquivalent`)

Jugés **différents** aujourd'hui, à tort :

| Écriture 1       | Écriture 2                                                      |
| ---------------- | --------------------------------------------------------------- |
| `2 ln((e+3)/4)`  | `2 ln(e+3) − 2 ln 4`, `2(ln(e+3) − ln 4)`, `2 ln(e+3) − 4 ln 2` |
| `ln(2x)`         | `ln 2 + ln x`                                                   |
| `ln(x/4)`        | `ln x − ln 4`                                                   |
| `ln(2e)`         | `1 + ln 2`                                                      |
| `ln(3e²)`        | `2 + ln 3`                                                      |
| `ln(2π)`         | `ln 2 + ln π`                                                   |
| `ln √2`          | `½ ln 2`                                                        |
| `ln(2√3)`        | `ln 2 + ½ ln 3`                                                 |
| `ln(2x+2)`       | `ln 2 + ln(x+1)`                                                |
| `ln((x+1)/(2x))` | `ln(x+1) − ln x − ln 2`                                         |
| `ln(3x²)`        | `ln 3 + 2 ln abs(x)`                                            |
| `ln(−2x)`        | `ln 2 + ln(−x)`                                                 |
| `log(100x)`      | `2 + log x`                                                     |
| `log √10`        | `½`                                                             |

- `ln(4/3)` et `ln 4 − ln 3`, `ln(xy)` et `ln x + ln y` sont déjà reconnus égaux.
- Sonde des écritures (`sonde-ecritures.ts`) sur les quatre chapitres d'intégrales et de logarithme : seul `e1633c5c` v1 refuse un `ln` séparé (`incorrect`).
- Énoncé recopié : sur les 379 modèles du dépôt qui contiennent `ln` ou `log` (cases uniques, 3 tirages), une formule de l'énoncé recopiée n'est jamais comptée juste ; elle rend `bad_form` quand la valeur est reconnue. À rejouer après le correctif.

## Phase 0 (validée par David le 2026-12-31)

1. **Nominal** : un nombre strictement positif en facteur dans un `ln` ou un `log` (entier, fraction, racine) en est sorti pour comparer deux réponses ; toutes les lignes du tableau deviennent égales.
2. **Facteur commun d'une somme** compris : `ln(2x+2)` = `ln 2 + ln(x+1)`.
3. **Limites** : `ln(−2x)` = `ln 2 + ln(−x)`, jamais `ln 2 + ln x` ; `ln(3x²)` = `ln 3 + 2 ln|x|`, jamais `ln 3 + 2 ln x` (décision du 2026-10-08).
4. **Restent faux** : `ln(x+2)` et `ln x + ln 2` ; `ln(2x)` et `2 ln x` ; `ln((e+3)/4)` et `ln(e+3) + ln 4`.
5. **Forme** : ce que l'énoncé impose reste jugé à part ; une réponse égale mais de mauvaise forme passe de « faux » à « mauvaise forme ».
6. **Hors lot** : `ln(1+√2)` et `−ln(√2−1)`, sans cas réel.

## Fait

- `normal/normalize.ts` : le facteur numérique sort de `ln` et `log`, y compris sous une valeur absolue (`ln|2x+2|`), pour la comparaison seule.
- Revue (Opus) : deux régressions trouvées et corrigées avant la PR. `ln((2x+2)²)` n'était plus égal à `2 ln|2x+2|` ; `e^{½ ln(2x)}` ne l'était plus à `√(2x)`. Dans un exposant, le logarithme n'est donc pas découpé.
- Mesures : 29 613 verdicts sur 379 modèles, 4 changements (réponses justes de `e1633c5c` v1) ; 264 réponses de l'Atelier identiques ; 7 161 paires croisées avec `main`, 0 égalité perdue, 48 gagnées, 0 faux positif.

## Connus, non corrigés (déjà là avant, sans cas réel d'élève)

- `sin(ln(2x))` et `sin(ln 2 + ln x)` ; `ln((x+1)/(2−2x))` et `ln(x+1) − ln 2 − ln(1−x)` ; `ln((2x+2)³)` et `3 ln(2x+2)` ; `ln(2+√2)` et `½ ln 2 + ln(1+√2)`.
- `e^{½ ln 2 + ½ ln x}` et `√(2x)`.
