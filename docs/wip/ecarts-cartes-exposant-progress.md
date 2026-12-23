---
title: Lot d'écarts cartes-exposant — exposant de plusieurs chiffres dans une carte
date: 2026-12-23
status: en cours
---

# Lot `cartes-exposant` (V359)

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : code, doc et tests écrits dans le worktree, **pas encore commités** ; pas de PR.
  Revue `code-reviewer` sans défaut, `check:incremental` 0 erreur, `types:cliquet` tenu, tests des
  cartes verts sauf un cas neuf (ci-dessous).
- **Prochaine action** :
  1. `exposant-carte.svelte.test.ts` : retirer le cas `9^0,5+1` de la carte d'une **valeur**. Défaut
     antérieur, sans lien avec l'exposant : `0,5+1` y est refusé aussi (vu dans la page). L'inscrire
     au registre (`pnpm ecarts ajouter V`, depuis le dépôt principal).
  2. Finir l'essai dans la page : au premier essai, `x^12+3x` dans la carte de f a donné `x12+3x`
     (« ^ » perdu), sans cause trouvée ; à rejouer. La carte d'une valeur montre bien `2^{20}+1`.
  3. Rejouer les tests des cartes, commiter, pousser, ouvrir la PR, `pnpm pr:merger`.
- **En attente de David** : rien avant le `deploy:prod`.
- **Pièges** : l'ordre des écouteurs de `DefinitionField` compte (sortir de l'exposant avant que
  l'espace ne cherche « sur » ou « pour »). Une suite de tests client s'est figée une fois à 0 % de
  CPU : la jouer en deux moitiés, avec un délai. Serveur de dev du worktree lancé sur 5177.
- **Worktree** : `../ubumaths-wt-ecarts-cartes-exposant`, branche `fix/ecarts-cartes-exposant`.

## Écart

- V359 · Atelier (cartes) · `x^12` tapé au clavier dans une carte affiche « x¹2 », rangé juste.

## Règle

Celle de V357, tranchée par David le 2026-12-23 : un nombre reste entier en haut (signe et virgule
compris), la suite redescend seule ; un exposant avec une lettre se quitte par →.

## Fait

- `src/lib/atelier/leave-exponent.ts` : `leaveNumberExponent` sorti de `NaturalField`, partagé.
- `DefinitionField` : `smartSuperscript` coupé, sortie de l'exposant à la frappe (toutes les cartes).
- Test au vrai clavier : `exposant-carte.svelte.test.ts` (9 rouges avant le code).
