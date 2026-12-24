---
title: Lot d'écarts ubumark-formules (V362, V363, L248)
date: 2026-12-24
status: en cours
---

# Lot `ubumark-formules`

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : L248 corrigé et testé sur la branche. V362 et V363 reproduits, rien de codé.
- **Prochaine action** : coder V363 puis V362 selon les réponses de David ; une seule PR pour le lot.
- **En attente de David** : (1) V363, que faire de `\dots` ; puis (2) V362, corriger MathLive par un patch pnpm.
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
