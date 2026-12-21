# Lot `formules-virgule` (V345)

## Reprendre ici

_Mis à jour le 2026-12-21, lot clos._

- **État** : lot clos. #4424 mergée (rendu, champ de l'éditeur, doc `docs/systeme/ecriture-des-nombres.md`, ADR 0059) ; listes de la prod réécrites au « ; » par David le 2026-12-21 (6 contenus, relu : plus rien à réécrire).
- **Prochaine action** : aucune.
- **En attente de David** : le `deploy:prod` qui livre #4424, puis la ligne de `verifications-manuelles.md` ; V345 se barre alors.
- **Pièges** : la sauvegarde de la réécriture (`data/migration-output/backups/`, ignorée par git) est partie avec le worktree retiré par `pr:merger` ; la réécriture se défait à la main (`;` → `,` dans les formules listées par `scripts/reecrire-listes-virgule-enonces.ts`).
- **Worktree** : retiré par `pnpm pr:merger`.

## Journal

### 2026-12-21 — relevé

V345 confirmé dans le code : `toLocaleDecimal` ne reconnaît comme décimal que le point (`0.05`) ou la virgule LaTeX `{,}` ; une virgule nue (`0,05`) est laissée telle quelle (LaTeX lui met une espace après : « 0, 05 ») et les chiffres qui la suivent sont groupés comme un entier (`0,12345` → `0,12\,345`).

Énoncés de la base locale (`exercise_versions`) : environ 800 formules avec `{,}`, environ 100 avec une virgule nue entre deux chiffres. Parmi ces 100, la plupart sont des décimaux (`h(x)=-0,05x^2+1,8x+2`, `1,08^n`, `30723,13162`), quelques-unes des listes : `\Omega=\{1,2,3,4,5,6\}`, `A=\{2,4,6\}`, couples de dés `(1,6)`, intervalle `[0,1)`.

Question de phase 0 posée à David : corriger au rendu (virgule nue entre chiffres = décimale), ou réécrire les énoncés.

### 2026-12-21 — décision et correctif du rendu

David a tranché : option C, accolades ajoutées **à l'affichage** (ADR 0059, doc de référence `docs/systeme/ecriture-des-nombres.md`). `toLocaleDecimal` change, en français, une virgule nue entre deux chiffres en `{,}`, hors `\text{…}`. Tests rouges puis verts (`french-math.test.ts`). Vu à l'écran (aperçu de l'éditeur d'exercice, serveur 5177) et au PDF : « −0,05x² + 1,8x + 2 ». Revue `code-reviewer` (Sonnet) : rien de bloquant ; liste `\{1,2,3\}` serrée figée par un test, `\mathrm` précisé dans la doc.

Le champ de formule de l'éditeur (`math-field`, `src/lib/extensions/math-extension.ts`) montrait encore « −0, 05 » (LaTeX brut de l'auteur).

### 2026-12-21 — champ de l'éditeur et listes de la prod

David : corriger aussi le champ de l'éditeur, et relever les listes en prod. Champ : `bareDecimalCommasToLatex` (exporté de `french-math.ts`) à l'affichage du champ, en ligne et centré ; le nœud n'est réécrit qu'à la modification suivante (comme `normaliserCalcul`). Test navigateur rouge puis vert (`math-extension-virgule.svelte.test.ts`) ; vu dans Chrome : « −0,05x² + 1,8x + 2 » dans le champ et dans l'aperçu, aucune modification signalée à l'ouverture.

Relevé de la prod (lecture seule, `scripts/inventaire-virgules-enonces.ts`) : 111 formules décimales, 38 listes probables dont 3 faux positifs (`f(0,31)`, `f''(0,2)` : décimaux des sujets de bac). Restent 35 listes dans 6 contenus : « Deux dés : somme et produit », « Vocabulaire des probabilités », « Notations et vocabulaire », « Simuler et estimer une espérance », « Déterminer une loi », et le **modèle publié** « Entiers naturels, entiers relatifs » (`$\ldots,-2,-1,0,1,2,\ldots$`, dans sa correction). Script `scripts/reecrire-listes-virgule-enonces.ts` (remplacements exacts comptés, sauvegarde, simulation par défaut) : simulation sur la prod conforme. `pr:merger` arrêté : #4424 ne se merge qu'après l'écriture.

### 2026-12-21 — clôture

David a lancé la réécriture des listes en prod (6 lignes, décomptes conformes) ; relecture : 3 formules signalées, les décimaux des sujets de bac, rien d'autre. #4424 mergée. V345 en attente du `deploy:prod` (ligne ajoutée à `verifications-manuelles.md`).
