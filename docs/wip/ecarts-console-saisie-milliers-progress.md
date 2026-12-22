---
title: Lot d'écarts console-saisie-milliers (V353)
date: 2026-12-22
status: PR ouverte
---

# Lot `console-saisie-milliers`

## Reprendre ici

- **État** : phase 0 validée, code, tests, doc et relecture faits ; PR ouverte, à merger dès que
  la CI est verte (`pnpm pr:merger`).
- **Prochaine action** : après le merge, clore le lot (barrer V353 au registre,
  `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
- **Pièges** : la calculatrice passe par la même conduite (`runInput`) et ôte déjà les espaces
  elle-même (`THOUSANDS`, `THOUSANDS_BEFORE_FRACTION`, `src/lib/calculator/calculs.ts`) ; le lot
  `calculatrice-milliers` (V354) travaille sur ce fichier en même temps. Dans une commande de loi
  ou `.simuler`, l'espace sépare les arguments.
- **Worktree** : `../ubumaths-wt-ecarts-console-saisie-milliers`, branche
  `fix/ecarts-console-saisie-milliers`.

## Constat (sonde par `runInput`, 2026-12-22)

| Ligne tapée                               | Réponse aujourd'hui                            |
| ----------------------------------------- | ---------------------------------------------- |
| `123 450 + 1`, `1 000 000/4`, `(123 450)` | « Nombre « 450 » écrit après un facteur… »     |
| `0,123 456 + 1`                           | « Nombre « 456 » écrit après un facteur… »     |
| `sqrt(10 000)`, `1 000 km + 1 km`         | 100 ; 1001 km (déjà lus)                       |
| `a = 123 450`, `f(x) = 1 000x`            | déjà lus (`a + 1` → 123 451, `f(2)` → 2000)    |
| `.factoriser 1 000x + 2 000`              | 1000(x+2) (déjà lu)                            |
| `.résoudre x + 1 000 = 2 500`             | réponse vide                                   |
| `.évaluer x + 1 en x = 1 000`             | « Je n'ai pas su lire cette expression… »      |
| `.intégrer x de 0 à 1 000`                | « Une borne s'écrit d'un seul bloc… »          |
| `.binomiale X 1 000 0,5`                  | refusé (l'espace sépare les paramètres)        |
| `.stats 1 000 ; 2 000`                    | « certaines valeurs ne sont pas des nombres… » |

## Phase 0 : comportements proposés

1. **Nominal** : un à trois chiffres puis des groupes de trois exactement se lisent comme un seul
   nombre : `123 450 + 1` → 123 451 ; `1 000 000/4` → 250 000.
2. **Partie décimale**, comme la console l'affiche : `0,123 456 + 1` → 1,123 456.
3. **Limite** : `2 3`, `12 34`, `1 2345` restent refusés avec la phrase actuelle.

Questions à David :

- (a) `2 345` : lu 2345, comme la calculatrice ? Recommandation : oui.
- (b) Commandes : lire les milliers dans celles qui prennent une expression ou une liste à
  points-virgules, pas dans celles où l'espace sépare les paramètres ? Recommandation : oui.
- (c) Copie d'une réponse : `123450` ou `123 450` ? Recommandation : garder sans espace.

## Décision (David, 2026-12-22)

Recommandations acceptées : (a) `2 345` → 2345 ; (b) commandes à expression et listes, pas les
commandes où l'espace sépare les paramètres ; (c) copie sans espace.

## Fait

- `ungroupNumbers` (`digit-grouping.ts`), appelée par `runInput` ; la calculatrice l'utilise aussi.
- Une définition garde l'écriture tapée ; une liste (`L = 1 000 ; 2 000`), jusque-là inutilisable,
  se lit. `3 parmi 1 000`, refusé par V185, se calcule.
- Relecture (`code-reviewer`) : `.intégrer x 1 100` et `.taylor exp(x) 2 100` (sans leurs mots)
  étaient collés ; corrigé, testé.
- À l'écran (ordi-chrome) : mode texte et champ mathématique, fraction comprise.
