---
title: Lot d'écarts mathast-integrales-3
date: 2026-12-06
---

# Lot `mathast-integrales-3`

## Reprendre ici

_Mis à jour le 2026-12-06, PR de V222 ouverte._

- **État** : V222 corrigé (étape `apply-trig-parity` avant l'IPP cyclique), revue Opus sans bloquant, son point mineur corrigé (pente x/2 écrite comme tapée).
- **Prochaine action** : PR mergée → barrer V222 au registre, `fait (#PR)` dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien.
- **Pièges en cours** : `tabuler.test.ts` et `grille-registre.test.ts` échouent parfois sous charge (suite complète), verts seuls ; sans rapport avec le lot.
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

**Validée par David le 2026-12-06** (« je valide »), deux étapes pour le sinus.

## Correction (2026-12-06)

- Règle neuve `apply-trig-parity` (`pipeline.ts`, `integrateTrigParity`) : réécrit la saisie, puis intègre la forme réécrite ; titres « La fonction cosinus est paire : … », « La fonction sinus est impaire : … » ; la ligne écrit `∫ eˣ cos(−2x) dx = ∫ eˣ cos(2x) dx`.
- `exp-trig.ts` : champ `typedTrig` (posé seulement quand la parité sert) ; pente fractionnaire écrite `x/2`, plus `½x` (point mineur de la revue).
- Tests : `__tests__/ipp-cyclique-parite.test.ts` (rouge avant, vert après).
- Revue `code-reviewer` (Opus) : aucun bloquant ; cas sondés justes : 3eˣ sin(−2x), −eˣ cos(−x), cos(−2x)eˣ, −sin(−x)eˣ, arguments avec constante (pas d'étape), intégrale définie.
- Écran : `e2e/verifs/atelier-integrer-registre.spec.ts` (« IPP cyclique : la parité du sinus est une étape »), vert sur `ordi-chrome` ; capture lue : « Étape 2 La fonction sinus est impaire : sin(−2x) = −sin(2x) », formule rendue.
