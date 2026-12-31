---
title: Lot d'écarts mathast-ln-facteur (V447) — journal
date: 2026-12-31
status: en cours — phase 0 posée à David
---

# Lot `mathast-ln-facteur` : V447

## Reprendre ici

_Mis à jour le 2026-12-31, avant toute PR._

- **État** : V447 confirmé et mesuré ; aucun code écrit.
- **Prochaine action** : après la réponse de David, tests rouges (preuve `V447` dans `tests/ecarts/mathast.test.ts`, cas dans `normal/__tests__/`), puis correctif dans `normal/normalize.ts`, une seule PR.
- **En attente de David** : valider la phase 0 ci-dessous.
- **Pièges** : V437 (lot `questions-reponses-arrondi-vecteur`, `transforms.ts`) mené en parallèle, accord de David le 2026-12-31 : reprendre `main` et rejouer les tests mathAST avant de merger. La forme normale sert aussi à `.simplifier`, `.dériver`, `.résoudre` : comparer leurs réponses avant / après. Revue `code-reviewer` en `opus`.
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

## Phase 0 (à valider)

1. **Nominal** : un nombre strictement positif en facteur dans un `ln` ou un `log` (entier, fraction, racine) en est sorti pour comparer deux réponses ; toutes les lignes du tableau deviennent égales.
2. **Facteur commun d'une somme** compris : `ln(2x+2)` = `ln 2 + ln(x+1)`.
3. **Limites** : `ln(−2x)` = `ln 2 + ln(−x)`, jamais `ln 2 + ln x` ; `ln(3x²)` = `ln 3 + 2 ln|x|`, jamais `ln 3 + 2 ln x` (décision du 2026-10-08).
4. **Restent faux** : `ln(x+2)` et `ln x + ln 2` ; `ln(2x)` et `2 ln x` ; `ln((e+3)/4)` et `ln(e+3) + ln 4`.
5. **Forme** : ce que l'énoncé impose reste jugé à part ; une réponse égale mais de mauvaise forme passe de « faux » à « mauvaise forme ».
6. **Hors lot** : `ln(1+√2)` et `−ln(√2−1)`, sans cas réel.
