---
title: Lot d'écarts mathast-integrales-3
date: 2026-12-06
---

# Lot `mathast-integrales-3`

## Reprendre ici

_Mis à jour le 2026-12-06, avant la première PR._

- **État** : V222 vérifié, toujours vrai (sonde ci-dessous). Phase 0 posée à David.
- **Prochaine action** : coder selon sa réponse (test rouge d'abord, `pipeline.ts`, branche cyclique de `integrateNode`).
- **En attente de David** : réponse à la phase 0 (étape de parité avant l'IPP cyclique).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-integrales-3` · `fix/ecarts-mathast-integrales-3`.

Suite de [`mathast-integrales-2`](../archive/wip/ecarts-mathast-integrales-2-progress.md) (#3702), dont la revue a laissé V222.

## Vérification du 2026-12-06 (« Comment ? » d'aujourd'hui)

| Saisie                  | Étapes aujourd'hui                                                                                                     |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `∫ eˣ cos(−2x) dx`      | « Choix de u et dv » : u = eˣ, v′ = cos(2x) — le passage cos(−2x) = cos(2x) n'est écrit nulle part                     |
| `∫ eˣ sin(−2x) dx`      | « On sort le signe − » : ∫ eˣ sin(−2x) dx = −∫ eˣ sin(2x) dx — aucun moins tapé devant, sin(−2x) = −sin(2x) non montré |
| `∫ −eˣ sin x dx` témoin | « On sort le signe − » : juste, le moins est tapé                                                                      |

## Phase 0 (posée le 2026-12-06)

Proposition : une étape de parité **avant** tout le reste, qui réécrit la saisie ; la suite
déroule comme si l'élève avait tapé la forme réécrite.

- `∫ eˣ cos(−2x) dx` → étape « cos est paire : cos(−2x) = cos(2x) » donnant `∫ eˣ cos(2x) dx`, puis l'IPP cyclique d'aujourd'hui.
- `∫ eˣ sin(−2x) dx` → étape « sin est impaire : sin(−2x) = −sin(2x) » donnant `∫ −eˣ sin(2x) dx`, puis « On sort le signe − » (le moins est alors écrit), puis l'IPP.
