# Lot d'écarts `mathast-refus-valeurs-2`

## Reprendre ici

_Mis à jour le 2026-12-07, avant l'ouverture de la PR._

- **État** : phase 0 validée ; V224 et V225 corrigés sur la branche (commits locaux, non poussés), tests verts ; revue `code-reviewer` Opus lancée, à lire avant la PR (relancer si perdue).
- **Prochaine action** : findings de la revue → push → PR ouverte → CI verte → `pnpm pr:merger` → barrer V224, V225 au
  registre, clore le lot.
- **En attente de David** : rien.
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

**Validée par David le 2026-12-07** (« je valide »).

## Correctif

1. **V224** : `domainRefusalIn` (`cli/core/value-refusal.ts`) ne saute plus un calcul qui
   contient i : ses appels à `ln`/`log` sont contrôlés, les autres (`sqrt(-4)·i`) restent des
   calculs de complexes.
2. **V225** : un seul arrondi, la moitié loin de zéro : `rationalIntegerPart` (`evaluate`) passe
   par `roundRational` ; `integerPart` (encadrement) traite le signe ; `roundHalfAwayFromZero`
   (`normal/rational.ts`) remplace `Math.round` dans le repli flottant de `normalize`, `compile`
   et `numtype`.
3. Tests : `eval/__tests__/round-entier.test.ts` (cinq chemins), V224 dans
   `cli/web/__tests__/refus-hors-du-domaine.test.ts`. Preuves rouges avant le correctif (12
   échecs), vertes après ; suite mathAST entière verte (27 551 tests).
