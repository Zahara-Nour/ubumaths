# Lot d'écarts `figure-cercle-fond` (V393)

## Reprendre ici

_Mis à jour le 2026-12-25, avant la PR._

- **État** : V393 confirmé ; tests rouges puis correctif dans `export-typst.ts`.
- **Prochaine action** : revue, PR, merge, puis clore le lot (registre, `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges** : un test qui cherche `circle(` + `fill: rgb` passe grâce au rond d'un POINT ; viser `radius: 2,`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-figure-cercle-fond`, `fix/ecarts-figure-cercle-fond`.

## Journal

### 2026-12-25

- **V393** vérifié : `fill: none` en dur pour les quatre sortes de cercles. Les deux tests « un
  cercle rempli est rempli » étaient verts à tort (rond du point A).
- L'écran (`figure-svg.ts`) dessine cercles, arcs et polygones dans l'ordre du script ; le PDF
  dessinait tous les cercles, puis les arcs, puis les polygones. Avec des cercles remplis, un sol
  rempli les aurait cachés (`2024-09-polynesie-j1-ex3.md` : boules sur un sol gris). Le PDF suit
  donc l'ordre de l'écran.
- TikZ (`export-tikz.ts`) ne remplit pas non plus les cercles : aucun appelant dans l'application,
  laissé tel quel.
- Instantané `figure-repere-invariance` ré-enregistré : seul l'ordre cercle / polygone change.
- Rendu regardé sur PDF compilé (`compile-prod.mjs`) : pyramide de l'annale, disque plein, disque
  à 25 %, cercle vide. Revue Opus : aucun constat bloquant.
