---
title: Lot d'écarts cartes-decimaux — un décimal dans un calcul, carte d'une valeur
date: 2026-12-24
status: en cours
---

# Lot `cartes-decimaux` (V360)

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : phase 0 validée par David le 2026-12-24 ; code, tests et doc écrits, revue sans défaut.
- **Prochaine action** : (1) `pnpm check:incremental` puis `pnpm types:cliquet` (non rejoués sur
  le dernier code) ; (2) `pnpm test:client src/lib/components/atelier src/lib/components/calculator
--maxWorkers=3` (suite entière non finie ; les fichiers touchés sont verts) ; (3) la vérification
  à l'écran, jamais jouée : `VERIFS_PORT=<libre> pnpm test:verifs
e2e/verifs/atelier-frontiere-virgule.spec.ts --project=ordi-chrome` ; puis PR, `pnpm pr:merger`,
  et clore le lot (registre, `ecarts-lots.md`).
- **En attente de David** : rien.
- **Pièges en cours** : machine chargée = délais dépassés (serveur de dev, tests à 17 s), pas de
  vrais rouges : rejouer seul. Verrou des types : exit 2, attendre ; `| tail` cache ce code.
- **Worktree / branche** : `ubumaths-wt-ecarts-cartes-decimaux`, `fix/ecarts-cartes-decimaux`.

## Phase 0 (validée le 2026-12-24)

- Nominal : `a = 0,5+1` est accepté ; de même `2,5×10^3`, une fraction, une racine ou un exposant
  qui contient un décimal. Une courbe aussi : `y = 0,5x+1` (même cause, même ligne de code).
- Inchangé : `0,5` seul, `2,5 m`, `(1,5 ; 2)`, `cercle(A ; 2,5)`.
- Erreur : `1,2,3` reste refusé.
- `max(1,2)` : refusé dans toutes les cartes en demandant « ; », comme la console.

## Fait

- `DefinitionField` : virgule décimale pour tous les types de carte, sans liste de types.
- `tidy-decimal.ts` : la réécriture pendant la frappe, sortie de `NaturalField` et partagée. Sans
  elle, `1,5/2` devenait 1,(5/2), dans la carte d'une fonction aussi ; faite avant chaque touche,
  car `input` arrive trop tard à une frappe rapide.
- `commaRefusalLatex` (`decimal-comma.ts`) : le refus de `max(1,2)` pour le LaTeX d'une carte.
- Tests au vrai clavier sur les cinq types de carte (`carte-virgule-decimale.svelte.test.ts`),
  vérification à l'écran dans `e2e/verifs/atelier-frontiere-virgule.spec.ts`.

## Mesures (sonde du 2026-12-24, LaTeX du champ simulé, pas au clavier)

| Saisie                              | Aujourd'hui | Avec `withDecimalCommas` |
| ----------------------------------- | ----------- | ------------------------ |
| valeur `0,5+1`, `2,5\times10^3`     | refusé      | accepté                  |
| valeur `\frac{1,5}{2}`, `\sqrt{…}`  | refusé      | accepté                  |
| courbe `y=0,5x+1`, `x^2+y^2=2,5`    | refusé      | accepté                  |
| grandeurs `2,5\,m`, `2,5\,m+1,5\,m` | accepté     | accepté, même définition |
| point `(1,5;2)`, `cercle(A;2,5)`    | accepté     | accepté                  |
| valeur `\max(1,2)`                  | accepté     | accepté, lu `max(1{,}2)` |

Avant ce lot, la carte d'une fonction rangeait `\max(1{,}2)`, donc 1,2, sans rien dire.
