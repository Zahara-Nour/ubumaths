# Lot `formules-virgule` (V345)

## Reprendre ici

_Mis à jour le 2026-12-21._

- **État** : règle tranchée par David (option C, ADR 0059) ; PR du rendu ouverte (`toLocaleDecimal`, doc `docs/systeme/ecriture-des-nombres.md`).
- **Prochaine action** : merger la PR une fois la CI verte et le `deploy:prod` en cours fini ; puis inscrire au registre le défaut du champ d'édition (commande prête dans le journal) ; puis le script de réécriture des listes au « ; » (simulation par défaut, écriture lancée par David).
- **En attente de David** : rien pour la PR ; l'écriture en prod des listes, plus tard.
- **Pièges** : `deploy:prod` en cours le 2026-12-21 au soir : ni commit sur `main` ni merge avant sa fin. V345 reste ouvert jusqu'au `deploy:prod` qui livre la PR.
- **Worktree** : `../ubumaths-wt-ecarts-formules-virgule`, branche `fix/ecarts-formules-virgule`.

## Journal

### 2026-12-21 — relevé

V345 confirmé dans le code : `toLocaleDecimal` ne reconnaît comme décimal que le point (`0.05`) ou la virgule LaTeX `{,}` ; une virgule nue (`0,05`) est laissée telle quelle (LaTeX lui met une espace après : « 0, 05 ») et les chiffres qui la suivent sont groupés comme un entier (`0,12345` → `0,12\,345`).

Énoncés de la base locale (`exercise_versions`) : environ 800 formules avec `{,}`, environ 100 avec une virgule nue entre deux chiffres. Parmi ces 100, la plupart sont des décimaux (`h(x)=-0,05x^2+1,8x+2`, `1,08^n`, `30723,13162`), quelques-unes des listes : `\Omega=\{1,2,3,4,5,6\}`, `A=\{2,4,6\}`, couples de dés `(1,6)`, intervalle `[0,1)`.

Question de phase 0 posée à David : corriger au rendu (virgule nue entre chiffres = décimale), ou réécrire les énoncés.

### 2026-12-21 — décision et correctif du rendu

David a tranché : option C, accolades ajoutées **à l'affichage** (ADR 0059, doc de référence `docs/systeme/ecriture-des-nombres.md`). `toLocaleDecimal` change, en français, une virgule nue entre deux chiffres en `{,}`, hors `\text{…}`. Tests rouges puis verts (`french-math.test.ts`). Vu à l'écran (aperçu de l'éditeur d'exercice, serveur 5177) et au PDF : « −0,05x² + 1,8x + 2 ». Revue `code-reviewer` (Sonnet) : rien de bloquant ; liste `\{1,2,3\}` serrée figée par un test, `\mathrm` précisé dans la doc.

Défaut vu hors lot, à inscrire au registre dès que `main` est libre (bloqué par `deploy:prod`) : le champ de formule de l'éditeur (`math-field`, `src/lib/extensions/math-extension.ts`) montre encore « −0, 05 » (LaTeX brut de l'auteur).
