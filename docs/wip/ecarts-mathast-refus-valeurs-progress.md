# Lot d'écarts `mathast-refus-valeurs`

## Reprendre ici

_Mis à jour le 2026-12-06, ouverture du lot._

- **État** : écarts sondés (§ « Sonde du 2026-12-06 »). V168, V169, V175 déjà corrigés (à clore
  au registre). Phase 0 validée (§ « Phase 0 »).
- **Prochaine action** : preuves rouges dans
  `tests/ecarts/mathast.test.ts` et corrections.
- **En attente de David** : rien.
- **Pièges en cours** : sonder par `pnpm math` (calcul, refus) ; la valeur approchée (`decimal`,
  `fullDecimal`) se lit par `WebReplEngine.executeTyped` (script `tsx` jetable).
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-refus-valeurs` ·
  `fix/ecarts-mathast-refus-valeurs`.

---

## Sonde du 2026-12-06

Par `pnpm math` (conduite de l'Atelier) et `WebReplEngine.executeTyped` (registre, pour les
valeurs approchées et les degrés).

| Écart | Saisie                                | Réponse aujourd'hui                                 | Verdict       |
| ----- | ------------------------------------- | --------------------------------------------------- | ------------- |
| V168  | `sqrt(-1)`, `sqrt(-4)+1`              | « Le résultat n'est pas un nombre réel. »           | déjà corrigé  |
| V169  | `ln(0)`, `ln(-2)`                     | « Le logarithme n'est défini que pour un nombre … » | déjà corrigé  |
| V175  | `tan(90)` en degrés                   | « tan n'est pas définie en cette valeur (…) »       | déjà corrigé  |
| V170  | `ln(1+10^(-12))`                      | approchée 1,0001 × 10⁻¹²                            | toujours vrai |
| V171  | `e^(10^(-10))-1`                      | approchée 1 × 10⁻¹⁰ déclarée exacte                 | toujours vrai |
| V172  | `tan(1.5707963)`                      | approchée 37320539,6344                             | toujours vrai |
| V173  | `floor(e^40)`, `floor(1-π·10^(-20))`  | 235385266837019168, 1                               | toujours vrai |
| V174  | `f(x)=x^2` puis `f(1,5)=2,25`         | false (`1,5^2=2,25` : true)                         | toujours vrai |
| V193  | `7 mod -3`, `10 mod 3`                | `7dmo-3`, « Nombre « 3 » écrit après un facteur »   | toujours vrai |
| V213  | `exp(i)`, `ln(2i)`, `ln(i)`, `log(i)` | e, ln(2), 0, 0 (`e^(i)` répond bien e^i)            | toujours vrai |
| V214  | `0*ln(0)`, `ln(0)-ln(0)`, `ln(0)^0`   | 0, 0, 1                                             | toujours vrai |

## Phase 0

Posée et **validée par David le 2026-12-06** (« je valide tes recos ») :

1. **V213** : `exp(i)` répond `e^i` comme `e^(i)` ; `ln(i)`, `ln(2i)`, `log(i)` refusés avec la
   phrase de `ln(−2)`.
2. **V214** : un morceau hors du domaine refuse tout le calcul, même multiplié par 0 ou élevé à
   la puissance 0 (`0×ln(0)`, `ln(0)−ln(0)`, `ln(0)^0`, `arcsin(2)×0` dans la grille).
3. **V193** : `a mod b` se lit `mod(a ; b)`, même priorité que × (`2 + 7 mod 3` = 3) ; reste
   positif comme `mod(…)` (`7 mod -3` = 1).
4. **V174, V170 à V173** (sans choix) : `f(1,5) = 2,25` vrai ; valeurs approchées justes au
   dernier chiffre affiché (`≈ 1,0000 × 10⁻¹²`, « ≈ » pour `e^(10⁻¹⁰) − 1`,
   `floor(e^40)` = 235385266837019985, `floor(1 − π·10⁻²⁰)` = 0), refus plutôt qu'un nombre faux.
