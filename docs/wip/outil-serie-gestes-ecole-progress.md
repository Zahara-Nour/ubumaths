---
title: Lot d'outils serie-gestes-ecole (outil 112 : gestes d'école et de collège dans une série imprimée)
date: 2026-12-01
status: PR 1 mergée (#3525, 2026-12-01) ; PR 2 (figure à compléter) à faire
---

# Lot `serie-gestes-ecole` — outil 112

## Reprendre ici

_Mis à jour le 2026-12-01, après #3525._

- **État** : PR 1 mergée (#3525 : opération, partage, collection, monnaie, cubes, patron) · **Prochaine action** : PR 2, figure à compléter (44 modèles) : recréer le worktree `../ubumaths-wt-outil-serie-gestes-ecole` (branche `feat/outil-serie-gestes-ecole-figure`), puis corrigé en vert à partir des `solution*` de `drawing.ts` (écran) traduits pour le PDF, impression en vraie grandeur (1 unité = 1 cm, décision A), « Une construction possible » (B), figure de travail imprimée seule · **En attente de David** : rien · **Pièges en cours** : `mesurer-refus.ts` pour recompter ; la ligne 112 d'`outils-manquants.md` reste « À faire » jusqu'à la PR 2 · **Worktree / branche** : retirés après #3525

## Mesure (2026-12-01, base locale)

`pnpm tsx scripts/series/mesurer-refus.ts <sortie.json>` : chaque modèle publié figé seul en
série, graines 1 à 6. 2 676 modèles, 115 refusés :

| Refus                                      | Modèles |
| ------------------------------------------ | ------- |
| ```figure-a-completer                      | 42      |
| ```operation (opération posée)             | 21      |
| ```partage (colorier une fraction)         | 9       |
| ```monnaie                                 | 8       |
| ```collection                              | 4       |
| ```patron                                  | 4       |
| ```cubes                                   | 2       |
| `figure-de-travail (rien noté) + `choix    | 1       |
| ```choix `plusieurs: oui` → en fait figure | 1       |
| question à programme (refus voulu)         | 22      |
| correction générée (mode B, refus voulu)   | 1       |

Figure à compléter, par vérification : triangle 7, cercle 6, segment 4, droite (perpendiculaire,
parallèle, médiatrice, médiane, bissectrice) 8, carré / rectangle 5, symétrique 6, point 2,
angle 1, mesure 1, droite par deux points 1.

Ce qui existe déjà au PDF : partage colorié (`solved`), opération toute écrite (`cases: aucune`),
patron et cubes résolus (`generateEspaceTypst`, `solved`), collection la plus simple
(`solutionBuild`). La figure à compléter n'a son corrigé qu'à l'écran (`showSolution`, dessins
SVG de `drawing.ts`) ; le PDF de ```figure n'est pas en vraie grandeur (largeur fixe).

## Phase 0 (envoyée le 2026-12-01)

Règle commune : à l'énoncé le dessin sans la réponse, au corrigé la réponse en vert.

1. Opération posée : carreaux du résultat vides ; corrigé = opération toute écrite.
2. Partage : figure vide ; corrigé = bonnes parts coloriées.
3. Collection, monnaie : réserve + cadre vide ; corrigé = « Une réponse possible », le moins
   d'objets (34 → 3 barres 4 cubes ; 3,45 € → 2 € + 1 € + 20 c + 20 c + 5 c).
4. Patron, cubes : à compléter ; corrigé = résolu.
5. Figure à compléter : figure de départ ; corrigé = construction attendue en vert. Figure de
   travail : imprimée seule.

Limite / erreur : bloc en retrait, cité, illisible, réponse masquée → refus avec message.

## Décisions de David (2026-12-01, « je te suis »)

- **A** : dans une série, la figure à compléter est imprimée en vraie grandeur (1 unité = 1 cm).
- **B** : construction « où tu veux » → corrigé « Une construction possible ».
- **C** : PR 1 = points 1 à 4 ; PR 2 = figure à compléter.
- **D** : le choix `plusieurs: oui` compté à tort est corrigé dans la PR 1.

**D, corrigé après coup** : pas de défaut. « Cercle et disque » a plusieurs variations ; celle qui
est refusée est une figure à compléter (le premier classement ne lisait que le début du modèle).
Classement refait sur l'énoncé tiré (`blocs` de `mesurer-refus.ts`) : PR 1 = 48 modèles
(opération 21, partage 9, monnaie 8, collection 4, patron 4, cubes 2) ; PR 2 = 44 (figure à
compléter 43, figure de travail 1).

## PR 1 — gestes d'école sans figure à compléter (2026-12-01)

- `serie-automatismes.ts` : `blocsRemplaces` (le corrigé remplace le bloc entier) pour
  `operationsAPoser` (`cases: aucune` ; deux cases pour une division euclidienne),
  `partagesAColorier` (`colorier:` → `gris: N`), `collectionsAConstruire` et
  `monnaiesAConstruire` (« Une réponse possible : » + bloc d'affichage, `solutionBuild`, coupures
  de la réserve seulement) ; `cubesAConstruire`, `patronsAConstruire` via `reponsesDessinees`.
- `cubes et `patron : clé `solution: oui` (avec geste, sans `case:`, `readSolution` dans
  `patron-parser.ts`) ; `findEspaceToBuild` écarte tout bloc résolu ; écran (`Espace.svelte` →
  `CubesGeste` / `PatronGeste` `solution`) ; PDF (`solved` d'office).
- Tests : `serie-automatismes-gestes-ecole.test.ts` (11), `solution-oui-patron-cubes.test.ts` (8),
  rouges avant ; écran `serie-gestes-ecole.svelte.test.ts` (3), rouge sans `Espace.svelte`.
- Mesure après : 67 refus sur 2 676 (115 avant) : figure à compléter 42, figure + figure à
  compléter 1, figure de travail 1, programmes 22, mode B 1.
- Vérifié : PDF compilé (`compile-prod.mjs`) d'une série de 7 vrais modèles (addition, division
  euclidienne, partage, collection 3 300, monnaie, patron, vue de cubes) : énoncé vide, corrigé
  juste ; écran (captures du rendu Markdown) : réponse absente de l'énoncé, présente au corrigé.
- Remarque : à l'écran, l'énoncé d'une série garde les gestes manipulables (pas de case : rien
  n'est noté), comme les gestes du lycée.
- Revue (`code-reviewer`, Sonnet) : rien de bloquant. Repris : une opération déjà résolue
  (`cases: aucune`, un exemple) était comptée comme une case → écartée (`isSolvedOperation`
  exporté d'`assign-blank-indices.ts`), test rouge puis vert ; nombre de cases par
  `operationCaseCount` (celui du générateur) ; sélecteur du test d'écran ciblé (`.cubes-geste`,
  `.patron-geste`) ; doc : `solution: oui` réservée aux corrigés de séries.
- Mergée : #3525 (2026-12-01).

## PR 2 — figure à compléter et figure de travail (2026-12-01)

- `serie-automatismes.ts` : `figuresACompleter` (énoncé : `case:` retirée, `vraie-grandeur: oui` ;
  corrigé : `solution: oui` en plus, dans l'en-tête avant `---`), `figuresDeTravail` (imprimée
  seule, `vraie-grandeur: oui`). Refus, message à l'appui : région à colorier, codes à poser
  (corrigé non dessiné) ; figure illisible.
- Parseur (`construction-parser.ts`) : clés `solution: oui` (jamais avec `case:`, jamais dans une
  figure de travail) et `vraie-grandeur: oui`, réservées aux séries.
- Vraie grandeur limitée aux séries par `vraie-grandeur: oui` : la décision du 2026-11-12 (1 cm
  pour « mesure AB » seulement, ailleurs réduite) reste vraie hors des séries.
- Correction commune écran / PDF : `questions/construction/correction-steps.ts` (étapes, points,
  noms du pavé), lue par `FigureACompleterView` et `figure-correction-typst.ts`.
- PDF (`figure-correction-typst.ts`) : réponse en vert plein, traits de construction en tirets
  fins, codages en vert ; pas de règle ni de rapporteur posés (l'élève a les siens) ; segment de
  longueur donnée : son bout nommé et sa longueur écrite (sur une demi-droite tracée, le trait
  vert ne se voyait pas). Découpé à la fenêtre (`clippedOverlay` d'`export-typst.ts`).
- Écran : `FigureBlock` traite `solution: oui` comme `showSolution`.
- Deux défauts trouvés par le PDF réel : (1) une figure à compléter dans un item de liste
  sortait en code (`markdown-parser.ts`, `parseConstructionFigureContent`) ; (2) `\widehat{AOy}`
  donnait `hat(A Oy)`, PDF en échec (`addImplicitMultiplicationSpaces`).
- Mesure après : 23 refus sur 2 676 (programmes 22, mode B 1) ; les 44 modèles passent.
- Vérifié : série des 44 modèles compilée (`compile-prod.mjs`), énoncé et corrigé, pages
  regardées : figures en vraie grandeur, corrigés justes (médiatrice, cercle circonscrit,
  triangle au compas, symétries, carré coté, angle, bissectrice, parallélogramme).
- Tests : `serie-automatismes-figures.test.ts` (5, rouges sans le changement),
  `figure-a-completer-corrige-typst.test.ts` (9), `typst-generator.test.ts` (`AOy`),
  écran `serie-figures.svelte.test.ts` (2).
- Revue (`code-reviewer`, Opus) : rien de bloquant. Repris : `solution:` et `vraie-grandeur:`
  écrites dans un modèle sont refusées par le générateur (sinon une case impossible à l'écran,
  ou la vraie grandeur hors série), test rouge puis vert ; noms du fond d'un pavé décalés comme
  à l'écran (7 px). Noté : une figure à compléter dans un item de liste est désormais une figure
  partout (avant : du code), le générateur refusant déjà ce placement dans un modèle.
