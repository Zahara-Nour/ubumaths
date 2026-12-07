# Lot d'écarts `mathast-refus-valeurs-2`

## Reprendre ici

_Mis à jour le 2026-12-07, avant l'ouverture de la PR._

- **État** : V224, V225 corrigés, revue Opus lue et appliquée, PR ouverte.
- **Prochaine action** : CI verte → `pnpm pr:merger` → barrer V224, V225 au registre, clore le
  lot.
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

## Revue Opus (2026-12-07)

1. **Important** : `domain/validate.ts` gardait `Math.round` (`1/(round(x)+3)` en x = −2,5 :
   division par zéro manquée) → `roundHalfAwayFromZero`, test vérifié rouge sans le correctif.
2. Mineur : repli flottant de `evaluateRoundingFunctions` → `roundHalfAwayFromZero`.
3. Mineur : commentaires « comme `Math.round` » / « half-up » corrigés.
4. Mineur : `i·ln(sqrt(-4))` refusé avec « pas un nombre réel » plutôt que la phrase du
   logarithme (avant : pas refusé) → inscrit au registre (V246), hors du lot.

Vérifié sans finding : limites de `round` aux demi-entiers (`limits/piecewise.ts`), dénominateur
négatif, encadrement à cheval, −0, calculs de complexes légitimes non refusés.
