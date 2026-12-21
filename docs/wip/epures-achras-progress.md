# Les Épures d'Achras — journal

## Reprendre ici

- **État** : chantier ouvert le 2026-12-21. Étape 1 (le bloc), **phase 0 posée à David**, rien codé.
- **Prochaine action** : réponses de David aux questions Q1 à Q7 (§ Phase 0 de l'étape 1).
- **En attente de David** : Q1 à Q7.
- **Pièges** : la case `figure` n'est pas dans `CHALLENGE_KINDS` (une construction courte doit
  rester dans les jeux de classe) : il faudra un marqueur « épure » (Q2) ; le juge rend déjà
  faux un point « placé à l'œil ».
- **Worktree** : `../ubumaths-wt-epures-achras`, branche `feat/epures-achras`.

Démarche : [nouveau-defi.md](../pratiques/nouveau-defi.md) · piste 3 de
[jeux-mathematiques-idees.md](jeux-mathematiques-idees.md).

## Le relevé (2026-12-21)

Ce que la figure à compléter (` ```figure-a-completer `, case `figure`) fait déjà :

- instruments sur papier uni : règle (droite), équerre, compas, report, rapporteur, règle
  graduée ; `outils:` restreint la palette ;
- aimantation : un toucher va à un point nommé, sinon à une intersection de deux traits, sinon
  sur un trait ; un point qui n'est rien de cela est « placé à l'œil », **faux même s'il est bien
  placé** ; une droite doit passer par deux points construits ;
- juge par positions (1e-9), tout ou rien, `judgeConstruction`
  (`src/lib/questions/construction/judge.ts`) ;
- sur papier uni, constructions jugées : médiatrice, milieu par la médiatrice, bissectrice,
  cercle circonscrit, symétriques, image par rotation, homothétie, translation, triangles,
  programmes de construction.

Ce qui manque pour une épure :

- compter les gestes, un budget, les étoiles ;
- des constructions pas encore jugées sur papier uni : perpendiculaire et parallèle **au compas
  et à la règle seuls**, centre d'un cercle donné, tangente, triangle équilatéral, carré sur un
  côté, report d'angle… ;
- un marqueur qui dit « défi » au tirage des jeux de classe (Q2).

## Phase 0 de l'étape 1 (le bloc)

Questions posées à David le 2026-12-21 (voir la conversation) :

- **Q1** : nouveau bloc ou réglage du bloc existant ?
- **Q2** : comment les jeux de classe reconnaissent une épure ?
- **Q3** : qu'est-ce qu'un geste ?
- **Q4** : budget de gestes dans une série : note, ou seulement indication ?
- **Q5** : instruments permis (règle et compas seuls, ou aussi l'équerre) ?
- **Q6** : les premières épures (liste et niveaux) ?
- **Q7** : figure tirée d'une graine, ou épures fixes ? Faut-il un juge « on déforme » ?
