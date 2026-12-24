---
title: Lot d'écarts ubumark-formules (V362, V363, L248)
date: 2026-12-24
status: en cours
---

# Lot `ubumark-formules`

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : L248 fait. V363 : migration `20261224003924` écrite, 5 tests d'intégration verts, pas encore jouée en prod. V362 : cause trouvée, correctif essayé sur une copie de MathLive (juste sous WebKit et Chromium), rien de codé.
- **Prochaine action** : coder V362 selon la réponse de David, revue (`code-reviewer` + `security-auditor` pour la migration), PR unique.
- **En attente de David** : V362, corriger notre copie de MathLive par `pnpm patch` ?
- **Pièges** : le chapeau est faux dans tous les navigateurs, pas seulement WebKit.
- **Worktree / branche** : `../ubumaths-wt-ecarts-ubumark-formules`, `fix/ecarts-ubumark-formules`.

## Constats (2026-12-24)

- **L248**, registre inexact : `A:0,25` ne s'affiche pas en code brut. Le parseur lit la virgule comme
  le séparateur de l'issue : probabilité 0, issue « 25 », aucune erreur. Le code brut vient d'une
  ligne sans deux-points (`A 0.25`). `check:ubumark` signale maintenant les deux, les autres blocs
  refusés, et toute commande inconnue de MathLive. Joué sur `data/` (evaluations, annales-bac,
  corrections, fiches ; environ 24 000 formules) : aucune alerte des nouveaux contrôles.
- **V363** : MathLive 0.111.4 ne définit pas `\dots` (ni `\dotsc`, `\dotsb`). Au PDF, `\dots` donne
  déjà des points bas (`typst-generator.ts`). Un modèle qui porte `\dots` est refusé à la
  publication (`dots-command.ts`) ; rien de tel pour les exercices.
- **V362** : mesuré sous WebKit et Chromium, même décalage (`\widehat{ABC}` : lettres de 325 à
  363 px, chapeau de 343 à 363). Cause : `AccentAtom.render` de MathLive calcule la marge par
  `(base.width - accentBox.width) / 2` alors que la boîte SVG a une largeur nulle et s'étire déjà
  sur toute la base. `\widetilde` a le même défaut. 0.111.4 est la dernière version publiée.

## Décisions

- **V363 (David, 2026-12-24)** : la règle du 2026-11-29 (modèles) vaut pour les exercices : jamais `\dots`,
  le rendu du site ne change pas. Les 15 `\dots` de prod sont tous dans une somme → `\cdots`.
  Rendre `\dots` à l'écran a été proposé puis écarté.

## Essai pour V362

Dans `AccentAtom.render`, marge à 0 quand `this.svgAccent` : le chapeau couvre exactement les lettres
(`\widehat{ABC}` : 325 à 363 px pour les deux), `\widetilde` aussi ; `\hat`, `\vec`, `\overline`
inchangés. Fichiers à patcher : `mathlive.mjs`, `mathlive.min.mjs`, `mathlive-ssr.min.mjs` (et les `.js`).
