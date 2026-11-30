---
title: Lot d'outils associer-blocs — autres blocs d'affichage dans un élément d'associer
date: 2026-11-30
status: outil 27 codé, PR à ouvrir
---

# Lot `associer-blocs` (outil 27)

## Reprendre ici

_Mis à jour le 2026-11-30, outil 27 codé, PR à ouvrir._

- **État** : outil 27 codé et testé sur `feat/outil-associer-blocs` (phase 0 validée par David : « je te suis » = les 4 recommandations)
- **Prochaine action** : PR, `pnpm pr:merger`, puis outil 27 au § 4 « Livré » d'`outils-manquants.md` et lot clos (`fait (#PR, date)`)
- **En attente de David** : rien
- **Pièges en cours** : aperçu PDF d'une figure hors appli = importer `figure-typst-setup.ts` (sinon « Figure indisponible ») ; compiler avec `node scripts/fiches/compile-prod.mjs --polices-corrige`
- **Worktree / branche** : `../ubumaths-wt-outil-associer-blocs`, `feat/outil-associer-blocs`

## Contexte

Lot pris le 2026-11-30 (`docs/wip/outils-lots.md`). Outil 27 d'`outils-manquants.md` : aujourd'hui
seul ` ```courbe ` peut aller dans un élément d'un bloc ` ```associer ` (lot 2 du chantier
[`associer`](../archive/wip/associer-progress.md), décisions du 2026-11-14 : courbes à gauche
seulement, au plus 6 éléments dès qu'un élément a un bloc, éléments numérotés dans une série).

Ce que le code fait déjà (vérifié) :

- `associer-parser.ts` : `ITEM_BLOCK_LANGUAGE = 'courbe'`, refus de tout autre bloc (« seul un bloc
  ```courbe peut aller dans un élément ») et d'une courbe à `placer:`/`tracer:`.
- Écran (`AssocierContenu.svelte`) : déjà générique, l'élément est rendu par `MarkdownRenderer`
  dans une case de 180 px au plus.
- PDF (`generateAssocierTypst`) : générique aussi, sauf la taille : seule la courbe passe en
  `size: 'petite'`.
- `assign-blank-indices.ts` : une courbe à placer dans un associer n'ouvre pas de case (le bloc
  associer la refuse) ; à étendre aux autres blocs à geste.

## Phase 0 de l'outil 27 (proposée le 2026-11-30)

**Nominal.** Le prof écrit, comme pour une courbe (suite de l'élément en retrait de 2 espaces,
bloc associer fermé par ```` ) :

`````
````associer
- ```figure
  …un triangle isocèle codé…
  ```
  -> triangle isocèle
- ```figure
  …un losange codé…
  ```
  -> losange
- ```figure
  …un rectangle codé…
  ```
  -> rectangle
- -> carré
````
`````

L'élève de 6e voit à gauche trois petites figures codées numérotées, à droite quatre noms ; il
relie chaque figure à son nom (ou pose les étiquettes, `geste: étiquettes`). Même juge, même
corrigé (« 1 → triangle isocèle »), même PDF qu'avec les courbes.

Autres exemples : un tableau de variation ↔ « croissante puis décroissante » (1re) ; un diagramme
circulaire ↔ le tableau d'effectifs (5e) ; une horloge ↔ « 3 h 15 » (CE2) ; un solide ↔ son nom
(CM1).

**Limite.**

- Un élément peut mêler les sortes : une courbe, une figure et un texte dans le même associer.
- Téléphone : deux colonnes gardées, le bloc rétrécit (pas en dessous de ~ 130 px), comme la
  courbe.
- Au plus 6 éléments dès qu'un élément a un bloc (inchangé).

**Erreur (message au prof).**

- Bloc qui n'est pas dans la liste (question 1) : « seul un bloc d'affichage (`figure,
`variation…) peut aller dans un élément (pas ```python-a-ecrire) ».
- Bloc à geste dans un élément (droite graduée à `placer:`, barres à construire, horloge à régler,
  figure à compléter…) : « un bloc dans un élément ne doit rien demander à l'élève (pas de case
  dedans) ».
- Bloc en erreur : son message, sur le bloc (comme la courbe aujourd'hui).
- Bloc dans une étiquette ou un intrus : refus (inchangé, si question 3 = gauche seulement).

**Questions à David** (tranchées le 2026-11-30 : « je te suis » = les quatre recommandations).

1. **Quels blocs** dans un élément ?
   - **(reco)** les blocs qui montrent une image : ` ```figure `, ` ```courbe `, ` ```variation `,
     tableaux de signes, ` ```line ` (droite graduée), diagrammes (` ```barres `, circulaire,
     nuage, boîte à moustaches), ` ```solide `, ` ```cubes `, ` ```patron `, ` ```horloge `,
     ` ```trig `, ` ```probtree `, ` ```partage `, ` ```collection `, ` ```monnaie `,
     ` ```schema-barres ` ; pas les blocs de programme ni de jeu (Python, Scratch, tableur, robot,
     tortue, labyrinthe, yohaku, échiquier, engrenages, opération posée, QR code).
   - ou une courte liste pour commencer (figure, variation, diagrammes), les autres quand un
     modèle en aura besoin.
2. **Taille à l'écran** : un tableau de variation à 180 px est illisible.
   - **(reco)** 180 px pour les figures, courbes, horloges, solides… ; 300 px pour les blocs larges
     (tableaux de variation et de signes, droite graduée, arbre, schéma en barres), la colonne de
     gauche s'élargit d'autant ;
   - ou la même largeur pour tous.
3. **Des blocs à droite aussi** (étiquettes = figures, éléments = noms) ?
   - **(reco)** non, à gauche seulement, comme décidé pour les courbes : « nom → figure » s'écrit
     en mettant les figures à gauche ;
   - ou oui.
4. **PDF** : chaque bloc en petit (une courbe passe déjà en `petite`, 4,5 cm).
   - **(reco)** même largeur que la courbe (4,5 cm), 7 cm pour les blocs larges de la question 2 ;
   - ou leur taille normale (page plus haute).

## Historique

- 2026-11-30 : lot réservé, worktree ouvert, phase 0 de l'outil 27 écrite.
- 2026-11-30 : David suit les 4 recommandations. Codé : `ASSOCIER_ITEM_BLOCKS` / `ASSOCIER_WIDE_ITEM_BLOCKS`
  (`utils/associer.ts`), `associerItemAsksSomething` (`parser/associer-item-gesture.ts`, chercheurs du
  générateur), générateur sans case pour un bloc dans un associer fermé (`inAssocierOf`), écran 300 px pour
  les blocs larges et coupure des étiquettes avec tiret (`hyphens: auto`, « rec-tangle » au téléphone),
  PDF `fitAssocierBlockTypst` (4,5 cm / 7 cm ; un tableau de variation se mesure nul → boîte de 7 cm,
  sinon son numéro s'éloignait), catalogue (exemple figures + horloge, erreur « bloc à case »).
  Vérifié : `pnpm voir` du catalogue (iPhone), PDF compilé par le compilateur de la prod (figure, horloge,
  tableau de signes, courbe), compilation réelle hors réseau de 7 sortes de blocs en test. Revue
  `code-reviewer` (sonnet) : rien de bloquant ; associer non fermé → filtre sur les seuls blocs fermés,
  compilation élargie.
