# Lot d'écarts `mathast-refus-valeurs-2`

## Reprendre ici

_Mis à jour le 2026-12-07, à l'ouverture du lot._

- **État** : V224 et V225 vérifiés, toujours vrais (sonde ci-dessous). Phase 0 posée à David.
- **Prochaine action** : réponse de David → tests rouges (`tests/ecarts/mathast.test.ts`) →
  correctif → revue `code-reviewer` Opus → PR.
- **En attente de David** : la phase 0 (§ Phase 0).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-refus-valeurs-2` ·
  `fix/ecarts-mathast-refus-valeurs-2`.

---

## Sonde du 2026-12-07

Par `pnpm math` (conduite de l'Atelier) et lecture du code.

| Écart | Saisie                       | Réponse aujourd'hui                                                                                  | Verdict       |
| ----- | ---------------------------- | ---------------------------------------------------------------------------------------------------- | ------------- |
| V224  | `i + ln(-1)`                 | `ln(-1)+i` (seul, `ln(-1)` est refusé)                                                               | toujours vrai |
| V224  | `2i*ln(-3)`                  | `2iln(-3)`                                                                                           | même cause    |
| V225  | `round(-2,5)`, `round(-0,5)` | −3, −1 dans l'Atelier (normalize : la moitié s'éloigne de zéro)                                      | voir ci-après |
| V225  | code                         | `evaluate` (`rationalIntegerPart`) et l'encadrement (`integerPart`) : moitié vers le haut, −2,5 → −2 | toujours vrai |

Autres lieux de V225 lus : le repli flottant de `normalize` (`Math.round`, moitié vers le haut) ;
`numtype/rules/functions.ts` (`Math.round`). L'arrondi à n décimales (`round(x ; n)`, `;aN`)
s'éloigne déjà de zéro.

## Phase 0

Posée le 2026-12-07 :

1. **V224** : `i + ln(-1)` refusé avec la phrase de `ln(-1)` (« Le logarithme n'est défini que
   pour un nombre strictement positif. »), comme `ln(-1)` seul ; de même `2i × ln(-3)`.
2. **V225** : partout, la moitié s'éloigne de zéro, comme l'Atelier aujourd'hui :
   `round(-2,5)` = −3, `round(2,5)` = 3, `round(-0,5)` = −1.
