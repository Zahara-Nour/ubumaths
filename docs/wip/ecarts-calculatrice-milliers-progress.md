---
title: Lot d'écarts calculatrice-milliers — groupement des chiffres dans la calculatrice
date: 2026-12-22
status: phase 0 posée, attend David
---

# Lot `calculatrice-milliers` (V354)

## Reprendre ici

- **État** : écart vérifié (toujours vrai), phase 0 posée à David le 2026-12-22. Rien de codé.
- **Prochaine action** : à la réponse de David, tests rouges (`markup.test.ts`), puis le
  groupement dans `src/lib/calculator/markup.ts`.
- **En attente de David** : les deux questions de la phase 0 (a) et (b) ci-dessous.
- **Pièges** : ne pas grouper à la source (conduite) : la calculatrice relit la réponse (`Ans`,
  comparaison exacte / approchée), d'où la session `ungrouped` de `lineSessionOf`
  (`calculs.ts`). « Copier » envoie `choice.latex`, pas ce qui est affiché.
- **Worktree** : `../ubumaths-wt-ecarts-calculatrice-milliers`, branche
  `fix/ecarts-calculatrice-milliers`.

## Écart

- V354 · calculatrice · les réponses ne groupent pas les chiffres (`1 000 000/4` → 250000,
  `binomiale(10;0,5;3)` → 0,1171875). Suite de V341 (lot `atelier-milliers`, #4433 ; journal
  `docs/archive/wip/ecarts-atelier-milliers-progress.md`, § Calculatrice).

## Vérification (2026-12-22)

Toujours vrai, lu dans le code :

- `lineSessionOf` (`src/lib/calculator/calculs.ts`) ouvre la conduite en `ungrouped: true` :
  `writersOf` (`src/lib/conduite/line.ts`) lui rend la virgule seule ;
- rien ne groupe ensuite : tout ce que la calculatrice montre passe par deux fonctions de
  `src/lib/calculator/markup.ts`, qui ne groupent pas.

Où passe l'affichage :

- **formules** : `calculatorMarkup`, appelée par le snippet `math` des huit composants
  (`CalculsApp`, `FonctionsApp`, `SuitesApp`, `ProbabilitesApp`, `ResoudreApp`,
  `StatistiquesApp`, `StatistiquesDeuxVariables`, `QuestionCalculatorPanel`) et de
  `CalculatorGrid` (cases de données) ;
- **phrases** : `withMinusSigns` (`CalculsApp`, `ProbabilitesApp`) ; `outcome.text` de
  `SuitesApp` sort brut ;
- **Hasard** groupe déjà (`groupNumberText`, `hasard.ts`).

« Copier dans la réponse » et `Ans` lisent la donnée (`choice.latex`, réponse de la conduite),
pas l'affichage.

## Phase 0 (posée le 2026-12-22)

Règle du site (BIPM, `digit-grouping.ts`) : espace dès 5 chiffres, de chaque côté de la virgule.
Le groupement se fait au moment d'afficher, dans `markup.ts` ; la donnée ne change pas.

1. **Nominal** : `1000000/4` affiche 250 000 ; `binomiale(10;0,5;3)` affiche 0,117 187 5 ; même
   écriture dans les tableaux de valeurs (Fonctions, Suites), Statistiques, Résoudre, les phrases
   des lois.
2. **Limite** : `1234*1` affiche 1234 et `0,1234` reste tel quel (4 chiffres) ; un indice ou un
   exposant n'est pas groupé (`u_{12345}`) ; « valeur exacte = valeur approchée » se compare
   comme avant, sur la donnée.
3. **Copier** une réponse, ou la reprendre par `Ans`, donne `250000`, sans espace (comme
   l'Atelier).
4. **Erreur** : une formule refusée par la liste blanche s'affiche en texte brut, comme
   aujourd'hui.

Questions à David :

- (a) Ce que l'élève a tapé (la ligne `1000000/4` au-dessus de la réponse, les cases de données
  de Statistiques une fois quittées) : groupé aussi, ou laissé comme tapé ? Recommandation :
  groupé aussi (un seul endroit dans le code, et la calculatrice sait lire `1 000 000/4` depuis
  V232). L'Atelier, lui, laisse la ligne tapée telle quelle.
- (b) La copie et `Ans` restent sans espace (point 3) : d'accord ?
