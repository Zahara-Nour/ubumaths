---
title: Lot d'écarts mathast-integrales-2
date: 2026-12-06
---

# Lot `mathast-integrales-2`

## Reprendre ici

_Mis à jour le 2026-12-06, revue faite, PR ouverte._

- **État** : V219 clos sans code (décision de David). V220 et V221 codés, tests verts (mathAST + atelier + math-terminal + questions : 45 510), `check:incremental` 0 erreur.
- **Prochaine action** : CI verte → merge, puis clore le lot (V220, V221 barrés au registre, `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : `pnpm math` en zsh : `print -r` et tableau `L=(…)`, sinon `\c` de `\cos` est mangé par `echo` ; `pnpm -s` refusé, lancer `./node_modules/.bin/tsx src/lib/math-terminal/cli.ts`. `pipeline.ts` ne peut pas importer `integrators/parts.ts` (cycle d'initialisation) : la reconnaissance commune vit dans `integration/exp-trig.ts`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-integrales-2` · `fix/ecarts-mathast-integrales-2`.

Suite de [`mathast-integrales`](../archive/wip/ecarts-mathast-integrales-progress.md) (#3700), dont la revue a laissé ces trois écarts.

## Vérification du 2026-12-06 (ce que répond l'Atelier)

| Écart | Saisie                                 | Réponse aujourd'hui                                                          |
| ----- | -------------------------------------- | ---------------------------------------------------------------------------- |
| V219  | `.intégrer floor(x) de 0 à 1`          | `≈ 0` (juste : un saut posé sur une borne n'est pas vu, il ne change rien)   |
| V219  | `.intégrer floor(x) de 0 à 1+10^{-13}` | « Je ne sais pas calculer […] : la fonction n'est pas définie en x = 1 »     |
| V219  | `.intégrer floor(x) de 0 à 2,5`        | « […] la fonction n'est pas continue en x ≈ 1 » (témoin, saut à l'intérieur) |
| V220  | `.intégrer e^{-3x}\cos(2x)`            | « Je ne sais pas calculer cette intégrale »                                  |
| V220  | `.intégrer 3e^x\sin x`                 | idem                                                                         |
| V220  | `.intégrer -e^x\sin x`                 | idem                                                                         |
| V220  | `.intégrer e^x\cos(-2x)`               | idem                                                                         |
| V220  | `.intégrer e^{x/2}\sin(x/3)`           | idem                                                                         |
| V220  | `.intégrer e^{2x}\sin(3x)` (témoin)    | `1/13 (2 sin 3x − 3 cos 3x) e^{2x} + C`                                      |
| V221  | `.intégrer e^x\sin x+x`                | `½x² − ½cos x eˣ + ½eˣ sin x + C` (développée)                               |
| V221  | `.intégrer e^x\sin x` (témoin)         | `½(sin x − cos x)eˣ + C`                                                     |

V219 ne se voit que si le saut tombe à moins de 10⁻¹² de la borne (borne `1 + 10⁻¹³`) : aucun élève ne tape ça. Il vient de la revue de #3700, pas d'un cas réel.

## Phase 0 (posée le 2026-12-06)

Comportements proposés :

- **V220** : toute la famille eᵃˣ·sin(bx), eᵃˣ·cos(bx), avec un coefficient devant, s'intègre, sous la même forme que `e^{2x} sin 3x` (sin d'abord) :
  - `e^{-3x} cos 2x` → `1/13 (2 sin 2x − 3 cos 2x) e^{−3x}`
  - `3eˣ sin x` → `3/2 (sin x − cos x) eˣ`
  - `eˣ cos(−2x)` → `1/5 (2 sin 2x + cos 2x) eˣ`
  - `e^{x/2} sin(x/3)` → `6/13 (3 sin(x/3) − 2 cos(x/3)) e^{x/2}`
  - le « Comment ? » de `e^{2x} sin 3x` et `eˣ sin 2x` ne plante plus et finit sur la même forme.
- **V221** : `eˣ sin x + x` → `½(sin x − cos x)eˣ + ½x² + C`, termes dans l'ordre tapé, comme la dernière étape du « Comment ? ».

Questions :

1. **V219** : clore sans code (cas artificiel, venu d'une revue), ou corriger quand même (deux lignes : « pas continue en x = 1 » au lieu de « pas définie ») ?
2. **V220, signe moins devant** : `−eˣ sin x` → `−½(sin x − cos x)eˣ` (même parenthèse que pour `eˣ sin x`) ou `½(cos x − sin x)eˣ` (sans moins devant) ?
3. **V221, ordre des termes** : ordre tapé (`½(sin x − cos x)eˣ + ½x²`) ou polynôme d'abord (`½x² + ½(sin x − cos x)eˣ`) ?

### Décisions de David (2026-12-06)

« tes recos ? » puis « je valide » : les trois recommandations.

- **V219** : clos sans code (saut à moins de 10⁻¹² d'une borne, venu d'une revue ; le refus actuel ne dit rien de faux sur la valeur).
- **V220** : sinus toujours en tête, le signe devant : `−eˣ sin x` → `−½(sin x − cos x)eˣ`.
- **V221** : ordre tapé : `eˣ sin x + x` → `½(sin x − cos x)eˣ + ½x²`.

## 2026-12-06 — code

- `integration/exp-trig.ts` (neuf) : `extractExpTrigPattern` reconnaît c·e^{ax+p}·sin/cos(bx+q), facteurs dans tout ordre, signe moins compris, a, b, c rationnels exacts ; `cos(−2x)` → `cos(2x)`, `sin(−2x)` → `−sin(2x)`.
- `integrators/parts.ts` : formule en rationnels exacts (plus de `parseFloat`), `canIntegrate` accepte le motif (3eˣ sin x n'était pas un produit « à deux facteurs variables »).
- `class-form.ts` : `trigFactorForm` met le sinus toujours en tête (k < 0 quand le sinus est négatif) ; `exponentialFactorFormInSum` met en facteur les seuls termes exponentiels d'une somme, ordre tapé (`startsWithExponential`). Vaut aussi pour `xeˣ + x` → `(x − 1)eˣ + ½x²` (même fonction, même décision du 2026-10-08).
- `pedagogical-integration/pipeline.ts` : l'IPP cyclique prend un coefficient c₁ rationnel exact (elle ne savait que ±1, donc a = b = 1) ; coefficient devant sorti par « On sort la constante » ; `isCyclicIppPattern` (`_helpers.ts`) supprimée, plus appelée.
- Reste différent entre les deux moteurs, hors de V221 : `.intégrer` écrit `½x²`, le « Comment ? » `x²/2` (écart global, `e^{2x} + x` aussi) ; pour `x + eˣ sin x`, le « Comment ? » met le facteur exponentiel en tête.
- `e^{x/2} sin(x/3)` : la normalisation écrit `sin(⅓x)` (comme partout dans le moteur), test sur le début de la forme seulement.

## 2026-12-06 — revue `code-reviewer` (Opus)

Aucun bug de correction (F′ = f sur ~45 entrées : décalages, signes, `exp(…)`, coefficients non rationnels refusés proprement, sommes à bases différentes). Trois points d'affichage :

1. Parité non montrée dans le « Comment ? » (`cos(−2x)`, `sin(−2x)`) → inscrit au registre, **V222**, laissé hors de la PR.
2. `e^{x/2}` rendu `e^{x / 2}` par `.intégrer` → corrigé : exposant sans constante réécrit `e^{½x}`, comme `∫ e^{x/2}` ; test sur la chaîne entière.
3. Terme exponentiel seul négatif renvoyé derrière (`positiveLeadForm`, règle du 2026-10-08) → règle existante gardée, commentaire du test V221 précisé.
