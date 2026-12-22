---
title: Lot d'écarts atelier-milliers — groupement des chiffres dans l'Atelier
date: 2026-12-21
status: revue puis PR
---

# Lot `atelier-milliers` (V341)

## Reprendre ici

- **État** : code fini, tests verts (13 212 sur Atelier, conduite, terminal, calculatrice),
  types tenus, vu à l'écran ; revue `code-reviewer` puis PR.
- **Prochaine action** : PR, CI, merge ; puis clore le lot (V341 barré, journal archivé).
- **En attente de David** : rien.
- **Pièges** : la console refuse un nombre groupé tapé (`123 450 + 1` → « Nombre « 450 » écrit
  après un facteur ») ; la copie de la réponse (`copy-text.ts`, `answerToCopy`) doit donc rester
  sans espaces, ou la saisie apprendre à les lire.
- **Worktree** : `../ubumaths-wt-ecarts-atelier-milliers`, branche `fix/ecarts-atelier-milliers`.

## Écart

- V341 · Atelier · pas de groupement des chiffres dans les réponses de la console (`12345*10` →
  123450 ; `0,123456+1000` → 1000,123456) ni dans les effectifs de `.simuler` (« 20179 fois ») ; le
  tableur sans format garde la saisie, et c'est voulu.

## Vérification (2026-12-21)

Toujours vrai : `pnpm math '12345*10' '0,123456+1000' '2^20'` → `123450`, `1000,123456`,
`1048576`.

Où est le défaut :

- **Console** : `resultWithDecimalComma` (`src/lib/conduite/line.ts`) met la virgule française
  dans tout ce que montre une ligne (réponse, étapes, autre écriture), sans grouper les chiffres.
  Cette conduite est commune à l'Atelier, à la calculatrice et à `pnpm math`.
- **`.simuler`** : `src/lib/atelier/simulate.ts`, ligne de chaque valeur : `${count} fois` sans
  `grouped()` (alors que le nombre de tirages l'est déjà, « 100 000 tirages »).

## Phase 0

Comportements proposés (règle du BIPM, comme le reste du site : espace dès 5 chiffres, de
chaque côté de la virgule) :

1. **Nominal** : `12345*10` affiche 123 450 ; `0,123456+1000` affiche 1000,123 456 ;
   `.simuler` écrit « 2 : 20 179 fois ».
2. **Limite** : `1234*1` affiche 1234 (4 chiffres, pas d'espace) ; les étapes et la valeur
   approchée (« ≈ 33 333,333 ») sont groupées de la même façon.
3. **Copier** la réponse donne `123450`, sans espace : la console refuse aujourd'hui
   `123 450 + 1`, la copie doit pouvoir se coller dans une ligne.

Questions à David :

- (a) La calculatrice et `pnpm math` suivent-ils aussi (même conduite), ou l'Atelier seul ?
- (b) La copie reste sans espace (point 3) : d'accord ?

## Décision (David, 2026-12-22)

Recommandation acceptée : les fonctions d'écriture de la conduite groupent les chiffres
(`displayLatex`, `displayText`, `displayStep` dans `mathAST/cli/core/decimal-comma.ts`, règle de
`digit-grouping.ts`) ; `.simuler` groupe ses effectifs ; la copie reste sans espace ; doc de
référence `ecriture-des-nombres.md` complétée ; écart neuf au registre pour la saisie groupée.

Écart à la recommandation, vu en codant : `decimalCommaLatex` reste sans groupement, car elle
remplit aussi des champs que l'élève réédite (`mathfield.ts`, `formula.ts`). Les fonctions
`display*` ne servent qu'aux réponses (réponse, autre écriture, étapes, actions). `fullDecimal`
reste sans espace.

## Calculatrice (2026-12-22)

La calculatrice relit la réponse de la conduite comme une donnée (25 lectures de
`result.latex` / `result.output` dans `src/lib/calculator/`) et a ses propres affichages par
application. Groupée à la source, elle montre « 250 000 = 250000 » (la comparaison exacte /
approchée de `dressed` ne se reconnaît plus). David (2026-12-22) : la calculatrice reste telle
quelle (session `ungrouped: true` dans `lineSessionOf`) ; son groupement est V354, la saisie
groupée dans la console V353 (lots `calculatrice-milliers`, `console-saisie-milliers`).

## Tests et écran (2026-12-22)

- 45 attentes mises à jour (agent Sonnet, relu) : affichages groupés, ou `ungrouped(…)` quand le
  test compare l'Atelier au registre (moteur brut, non groupé). Aucun échec étranger au
  groupement.
- `tabuler.test.ts` (« ≈ 2,9 ») rouge une fois dans le passage complet, vert seul et au passage
  suivant : rouge de charge.
- Chrome, serveur 5176 : `12345*10` → 123 450, `0,123456+1000` → 1000,123 456, `1234*1` → 1234.
