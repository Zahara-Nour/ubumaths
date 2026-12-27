# Chantier `ecarts-pnpm-math-reponses` — `pnpm math` écrit la réponse de l'Atelier

## Reprendre ici

_Mis à jour le 2026-12-27, phase 0 posée._

- **État** : V326 et V327 vérifiés, tous deux encore vrais ; corrigés sur la branche, tests verts.
- **Prochaine action** : merge de la PR, puis clore le lot (registre, `ecarts-lots.md`, archivage).
- **En attente de David** : rien.
- **Pièges** : `result.output` de la conduite est le texte brut du moteur, attendu par des tests de `src/lib/atelier` et de `mathAST/cli` : ne pas le changer là, `pnpm math` lit `answerText`.
- **Worktree / branche** : `ubumaths-wt-ecarts-pnpm-math-reponses`, `fix/ecarts-pnpm-math-reponses`.

## Phase 0 (validée par David le 2026-12-27)

Cause : pour `.taylor`, `.intégrer` et `.simplifier`, l'Atelier affiche `latex` (la réponse du
registre), `pnpm math` écrit `output` (le texte du moteur).

| Ligne tapée                    | Aujourd'hui                                                             | Proposé        |
| ------------------------------ | ----------------------------------------------------------------------- | -------------- |
| `.s (x+1)^2-x^2`               | `Simplified: 2x+1`                                                      | `2x+1`         |
| `.taylor exp(x) 2`             | `Taylor series of exp(x) at x=0 (Maclaurin), order 2:` + `1+x+{1/2}x^2` | `1+x+{1/2}x^2` |
| `.intégrer x^2`                | `∫ x^2 dx = {1/3}x^3 + C`                                               | `{1/3}x^3 + C` |
| `.intégrer x^2 de 0 à 1`       | `∫[0→1] x^2 dx = 1/3` + `Primitive: {1/3}x^3`                           | `1/3`          |
| `.intégrer exp(-x^2) de 0 à 1` | `∫[0→1] exp(-x^2) dx ≈ 0,746 824 (numérique)`                           | `≈ 0,7468`     |

- Les notes (« On peut simplifier davantage pour x ≠ 0… ») et les refus ne changent pas.
- **Accolades : tranché par David (2026-12-27), elles restent partout.** Elles lèvent les ambiguïtés
  sans ajouter de parenthèses inutiles quand MathLive affiche l'expression : `{1/4}x^2`, jamais
  `(1/4)x^2`. Ce n'est pas un défaut ; la partie « accolades » de V326 est sans objet.

## Journal

- 2026-12-27 : ouverture ; sondes `pnpm math` et `runInput` (texte et formule comparés).
- 2026-12-27 : David : les accolades sont voulues, elles restent. Tableau à valider.
- 2026-12-27 : tableau validé par David.
- 2026-12-27 : champ `answerText` (registre → conduite → `session.ts`), tiré du même arbre que
  `answer`. Il fallait plus qu'ôter un préfixe : `.intégrer 0,5x` écrivait `{1/4}x^2` là où
  l'Atelier dit `0,25 x^2`. L'Atelier et la calculatrice ne changent pas (`output` intact).
- Reste, hors du lot : `.dériver` rappelle la question (`d/dx(x^3/2) = …`), noté dans `pnpm-math.md`.
- 2026-12-27 : revue (`code-reviewer`) sans défaut introduit ; deux écritures déjà là sur des lignes de sonde (`.s x*0/x`, `.s x/x+20° avec x ≠ 0`), pas inscrites : aucun cas réel.
