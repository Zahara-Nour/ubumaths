---
title: Lot d'écarts mathast-atelier-fige
date: 2026-12-24
status: en cours
---

# Lot `mathast-atelier-fige` (V369)

## Reprendre ici

_Mis à jour le 2026-12-24, PR ouverte._

- **État** : V369 corrigé (`groupIntegerDigits` en temps linéaire), revue faite, PR ouverte.
- **Prochaine action** : CI verte → `pnpm pr:merger`, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien ; le défaut reste en prod jusqu'au prochain `deploy:prod`.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-atelier-fige`, `fix/ecarts-mathast-atelier-fige`.

## Mesures (2026-12-24)

- Avant : 4,3 s pour 90 000 chiffres, quadratique. Après : 77 ms pour 3 010 300 chiffres.
- À l'écran (Chrome, `.simplifier exp(10000000 ln(2))`) : réponse `2^{10000000}` en 0,9 s, ligne
  suivante en 27 ms. Les 0,8 s restantes sont dans le moteur (`normalize` et `hashNormalForm`,
  environ 0,4 s chacun, qui écrivent l'entier géant) et ne viennent pas de V341.
- Seuil de la preuve V86 passé de 1 s à 5 s : à 0,9 s, une nuit chargée l'aurait mise au rouge à tort.
- Seule différence de sortie avec l'ancien code : une lettre collée devant le nombre dans `\np{…}`
  (`a123456` → `a123 456`, avant `a 123 456`).
