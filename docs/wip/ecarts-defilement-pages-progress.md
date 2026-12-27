---
title: Lot defilement-pages — une page neuve s'ouvre en haut (V423)
date: 2026-12-27
status: phase 0, en attente de la réponse de David
---

# Lot `defilement-pages` (V423)

## Reprendre ici

_Mis à jour le 2026-12-27, avant toute PR._

- **État** : défaut reproduit et mesuré ; aucun code écrit.
- **Prochaine action** : après la réponse de David, tests d'abord (rouges), puis le code.
- **En attente de David** : la question de la phase 0 ci-dessous (retour en arrière).
- **Pièges en cours** : remettre seulement les pages en haut casserait le retour, qui ne retrouve la
  liste au bon endroit que parce que rien n'est remis en haut.
- **Worktree / branche** : `../ubumaths-wt-ecarts-defilement-pages`, `fix/ecarts-defilement-pages`.

## Mesures (Chromium, 393 × 852, base locale)

| Essai                                          | Avant le clic | Après le clic | Après « Précédent » |
| ---------------------------------------------- | ------------- | ------------- | ------------------- |
| Exercices → un exercice                        | 4212          | 4212          | 4212                |
| Exercices → un exercice, remonté en haut avant | 4212          | 4212, puis 0  | 0                   |
| Fiches → une fiche                             | 1388          | 1388          | 1388                |
| Shtam, `/shtam` → `/shtam?page=2` (même page)  | 1036          | 2817          | non mesuré          |

`window.scrollY` vaut 0 partout. Cause : le défilement vit dans le `<main id="contenu-principal">`
(`src/routes/+layout.svelte` et `src/routes/(protected)/dashboard/+layout.svelte`), alors que
SvelteKit ne remet en haut, ne mémorise et ne rétablit que la fenêtre. Passage d'une page publique
à une autre : même structure dans le code, pas encore mesuré.

## Phase 0 (à valider)

- **Nominal** : un clic vers une autre page l'ouvre en haut, tableau de bord et reste du site.
- **Retour (question posée)** : « Précédent » retrouve la page là où on l'avait laissée.
- **Nominal** : page suivante d'une liste (`/shtam?page=2`) : en haut aussi. Aujourd'hui on arrive
  tout en bas de la page 2 du Shtam.
- **Limite** : filtre ou onglet qui change l'adresse sans changer de page : rien ne bouge.
- **Limite** : lien vers une ancre (`#…`) : l'ancre reste visée.
- **Limite** : au retour, si la page est devenue plus courte, on s'arrête à son bas.
