# Lot d'écarts `atelier-grille` (V226, V227)

## Reprendre ici

_Mis à jour le 2026-12-07, avant l'ouverture de la PR._

- **État** : V226 et V227 corrigés sur la branche (tests, doc, rendu vu à l'écran) · **Prochaine action** : PR, CI, merge ; puis clore le lot (registre barré, « fait » dans `ecarts-lots.md`, journal archivé) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-grille`, `fix/ecarts-atelier-grille`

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

## Décisions de David (2026-12-07)

- La grille garde en interne toute la précision (c'était déjà le cas : valeur complète et
  écriture exacte ; les 4 décimales ne sont que l'affichage) ; le nombre de décimales se choisit
  déjà à la main (format « Nombre », 0 à 6).
- **Q-AG-1 (a)**, en notation scientifique de cours (pas `1E-12`) : une valeur approchée trop petite
  pour 4 décimales s'écrit avec la règle de Calcul — 4 chiffres significatifs sous 10⁻⁴
  (`≈ 0,00004540`), notation scientifique sous 10⁻⁶ (`≈ 2,0612 × 10^-9`).
- **Q-AG-2** : « ok ».
- Gardé en plus, signalé à David : un argument tapé dans la formule n'est plus arrondi pour sa
  longueur (sans quoi `=ln(1+10^(-12))` montrait `≈ 1,0001 × 10^-12`, dernier chiffre faux).
  Effet de bord heureux : `=RESTE(10^30+1;7)` donne 2 au lieu d'un refus.

## Fait

- Commit `fix(atelier): …` : `formula.ts` (`take`, `registryValue`, `approximateWriting`), tests
  dans `grille-registre.test.ts` et `formules-tableur-reste-et-ou.test.ts`, doc
  `docs/systeme/atelier.md`. 9 336 tests serveur et 303 tests client de l'Atelier verts,
  `check:incremental` 0 erreur, cliquet tenu.
- Vu à l'écran (Chrome, lien du tailnet, serveur de la branche) : A1 `≈ 1,0000 × 10^-12`, A2 le
  message « trop grand… (≈ -5,6152 × 10^2485) ».
- Limite connue, non inscrite (aucun cas réel) : D1 `=1+10^(-12)`, D2 `=ln(D1)` reste approché en
  flottants (D1 cité, trop long) : `≈ 1,0001 × 10^-12`.
- Revue `code-reviewer` (Sonnet, 2026-12-07) : aucun gel (23 arguments exacts énormes tapés,
  ≤ 20 ms), aucun refus légitime masqué, bords de l'écriture justes. Un défaut mineur corrigé :
  `=π^(-5000)` gardait la valeur 0 (`=1/D1` répondait « Division par zéro ») → refus « trop proche
  de zéro pour être calculé par la grille (≈ 1,7809 × 10^-2486) ».
