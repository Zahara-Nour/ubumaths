# Lot d'écarts `atelier-grille` (V226, V227)

## Reprendre ici

_Mis à jour le 2026-12-06, avant la première PR._

- **État** : causes trouvées, correction essayée (non commitée) · **Prochaine action** : coder après la réponse de David à Q-AG-1 et Q-AG-2, tests d'abord · **En attente de David** : phase 0 (Q-AG-1, Q-AG-2) · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-grille`, `fix/ecarts-atelier-grille`

## Causes (2026-12-06)

- **V226** `=ln(1+10^(-12))` → « ≈ 0 » : `ln` se lit comme la fonction LN de la grille. Son
  argument vaut exactement 1000000000001/1000000000000, plus long que `MAX_EXACT_CITED` (24
  caractères) : il entre en décimal (`callValue`, `take`), toute la case passe en calcul approché
  sans le registre (`engineValue`), et le flottant écrit « ≈ 0 » (4 décimales). La limite de
  longueur vise les cases **citées** (colonnes d'intérêts composés) ; ici l'argument est tapé dans
  la formule même.
- **V227** `=-(π^5000)` → « Je n'ai pas su calculer » : le registre répond `-π^5000` avec sa valeur
  approchée `−5,6152 × 10^2485`, mais `registryValue` recalcule l'écriture exacte en flottant ;
  le moteur refuse (« hors d'échelle ») et la case dit ce refus au lieu de la valeur du registre.
  `=π^5000` fait de même.

## Phase 0 (posée le 2026-12-06)

- **Q-AG-1 (V226)** : un argument tapé dans la formule (pas une case citée) garde son écriture
  exacte, et le registre calcule la case → « ≈ 1,0000 × 10^-12 », comme Calcul.
- **Q-AG-2 (V227)** : quand le registre a une valeur approchée que la grille ne sait pas refaire,
  la case dit « Le résultat est trop grand pour être calculé par la grille (≈ −5,6152 × 10^2485). »,
  comme `=sqrt(2)^40000000` et `=2^3000`.
