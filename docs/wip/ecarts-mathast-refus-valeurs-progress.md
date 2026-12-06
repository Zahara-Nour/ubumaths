# Lot d'écarts `mathast-refus-valeurs`

## Reprendre ici

_Mis à jour le 2026-12-06, PR 1 (refus et lecture) codée et commitée, pas encore ouverte._

- **État** : PR 1 = V174, V193, V213, V214 corrigés (tests ordinaires dans
  `cli/web/__tests__/refus-hors-du-domaine.test.ts`, grille dans `grille-registre.test.ts`) ;
  V168, V169, V175 clos sans code. Reste V170 à V173 (valeurs approchées), PR 2.
- **Prochaine action** : PR 1 : relancer la revue `code-reviewer` (Opus) sur `git diff origin/main` si son rapport n'est pas noté ici, et le run de non-régression (`pnpm test:server src/lib/mathAST src/lib/atelier src/lib/conduite src/lib/math-terminal src/lib/calculator src/lib/questions src/lib/ubumark`) ; puis ouvrir la PR et `pnpm pr:merger`. Ensuite PR 2 — évaluateur en haute précision pour les valeurs approchées et
  `floor`/`ceil`/`round` d'une valeur venue d'un flottant (preuves rouges dans
  `tests/ecarts/mathast.test.ts › V170…V173`).
- **En attente de David** : rien.
- **Pièges en cours** : `findFirst` rend `undefined`, pas `null`. `normalize` : seuls `exp`, `ln`,
  `log` d'un complexe sont opaques (`conj`, `cabs`, `Re`, `Im` ont leurs règles). Un refus pris sur
  l'exact non évaluable casse `1/0` (« Erreur de calcul : … » attendu) : ne pas y revenir.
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

## PR 1 — refus et lecture (2026-12-06)

- **V214** : `domainRefusalIn` (`cli/core/value-refusal.ts`) essaie seul, en décimal, chaque appel
  sans variable avant le calcul exact ; appelé par `executeTyped` (et donc la grille par le
  registre). Une expression avec `i` n'est pas jugée (calcul de complexes, revue de C10c).
- **V213** : `normalize` laisse `exp`, `ln`, `log` d'un complexe opaques (avant : coefficient de i
  seul) ; `exp(i)` s'affiche `e^i` par `toEulerPowers` ; `ln`/`log` d'un complexe refusés par
  `domainRefusalIn`.
- **V174** : la comparaison algébrique de la console (`=`) recevait `g(1/2)` non déplié ; elle
  déplie les fonctions de la session.
- **V193** : jeton `MOD` du parseur maison (`mod` seul, sans `(`), priorité de × ; le détecteur
  de format envoie `mod` au parseur maison.
