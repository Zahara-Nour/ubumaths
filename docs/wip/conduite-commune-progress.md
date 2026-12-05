---
title: La conduite d'une ligne sort de l'Atelier (module commun pour l'Atelier, pnpm math, la calculatrice) — journal
date: 2026-12-05
status: ouvert ; phase 0 validée, PR en préparation
---

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture de la PR._

- **État** : extraction, aperçu, pleine précision, doc `docs/systeme/conduite.md` ; revue opus
  faite et corrigée (§ « Revue »). Écart V217 (phrase de `.dériver` seul) au registre.
- **Prochaine action** : CI de la PR puis merge (`pnpm pr:merger`) ; prévenir « calc » (B1 peut
  partir : `bareHolderOf`, `previewInput`, `fullPrecision`) ; versement du journal (chantier clos).
- **En attente de David** : rien.
- **Pièges** : une nouvelle façon de ranger doit entrer dans `HOLDER_WRITES` / `MEMORY_WRITES`
  (`conduite/line.ts`), sinon l'aperçu rangerait.
- **Worktree / branche** : `ubumaths-wt-conduite-commune`, `refactor/conduite-commune`.

## Pourquoi

Sonde du 2026-12-05 (`docs/wip/calculatrice-progress.md`, § « sonde calculatrice face à
l'Atelier ») : sur 54 lignes, la calculatrice diverge de l'Atelier sur 15 sans raison voulue
(`f'(x) = 3x` → « faux », `c(2)` → `2 c`, `A = (0;0)` → « Les listes… », `(1 ; 2)` → « Il manque
« ) » »…). Elle appelle le registre directement ; les contrôles de l'Atelier (dérivée définie,
points, constructions, grandeurs, objets en attente) ne sont écrits que dans la conduite.
`pnpm math` passe déjà par `runInput` depuis `registre-reference` (D1, D2) : la conduite ne
dépend plus de la classe `Atelier` (type `CalcHolder`, `atelier/calc-holder.ts` ; `screen`
facultatif), mais elle vit dans `atelier/calcul.ts`, mêlée à ce qui ne sert qu'à l'Atelier
(étapes, LaTeX, grille, cartes `f⁻¹`).

## Ce que la calculatrice demande au module (message de « calc », 2026-12-05)

1. **Un passage à blanc avant de ranger** : « Remplacer f ? » (décision 32 de la calculatrice)
   et annuler une définition qui attend un nom (Q-K7-4). Aujourd'hui la calculatrice le fait
   elle-même par `planDefinition` / `storeDefinition`, sans `runInput`.
2. **L'approchée brute ou l'arbre du résultat**, pas seulement la chaîne : la calculatrice affiche
   7 chiffres significatifs, la conduite rend « ≈ 0,9167 » (4 décimales).
3. Phrase à revoir peut-être : `.dériver` seul → « Je n'ai pas su lire cette expression » ;
   proposition de « calc » : « Rien à dériver : écris une expression après « dériver », comme
   dériver x^3. » (lié à V216, `.résoudre 2+2`). Changement de réponse : hors de la PR
   d'extraction, ou question de phase 0.

« calc » garde la phase 0 du BRANCHEMENT (refus de préréglage avant la conduite, affichage après,
Q-B1 à Q-B4) ; elle ne touche pas à l'extraction. La prévenir quand la PR est mergée.

## Phase 0 (2026-12-05)

### Ce qu'on a mesuré

- `atelier/calcul.ts` : 3 401 lignes. Environ 3 000 forment la conduite d'une ligne (`runInput` et
  tout ce qu'elle appelle : définitions, commandes, contrôles, approchée, virgule, degrés,
  hypothèses). Il reste à peu près 400 lignes propres à l'Atelier : `CalcSession` (la session
  avec l'Atelier lui-même), `valueAnswerOf` (la carte d'une mesure), `runReciprocal` (la carte
  `f⁻¹`), `promote` (« Garder »), `runAction` (les boutons d'une carte : Dériver, Résoudre…).
- La conduite parle à l'écran par un seul trou, `CalcHolder.screen` (facultatif) :
  `.tabuler`, `.relever` et `.réciproque` répondent « seulement dans l'Atelier » sans lui. Rien
  d'autre ne lit l'écran.
- Elle appelle une quarantaine de modules de `atelier/` (étapes, lecture, grille…), tous
  sans Svelte, sauf `commands`, `survey`, `tabulate` et `reciprocal-command`, qui n'importent que
  le _type_ `Atelier`.
- `pnpm math` passe déjà par elle et fabrique son `CalcHolder` sur la mémoire nue
  (`holderOf`, `math-terminal/session.ts`). La calculatrice, non : elle lit les définitions
  (`calculator/names.ts`, `planDefinition` / `storeDefinition`) et appelle le registre
  (`calculator/calculs.ts`) elle-même, avec `fullPrecision: true` dans son contexte.

### Ce que je propose

1. **Un module `src/lib/conduite/`** : `ligne.ts` (`runInput`, `LineSession`, `CalcResult`,
   `Alternative`), `outil.ts` (le `CalcHolder` d'aujourd'hui) et `memoire-nue.ts` (le `holderOf`
   de `pnpm math`, que la calculatrice reprendra telle quelle).
2. **Reste dans `atelier/calcul.ts`** : ce qui est propre à l'Atelier (liste ci-dessus), qui
   appelle la conduite.
3. **Les ~40 modules d'aide restent dans `atelier/` pour cette PR** : les déplacer ferait
   ~15 000 lignes de diff sans rien changer. La conduite les importe, comme la calculatrice importe
   déjà `atelier/engine`, `commands`, `natural-input`. Un rangement plus tard, si David le veut.
4. **Ce que la calculatrice demande** (message de « calc ») :
   - **un aperçu** : `runInput(session, ligne, provenance, { apercu: true })`. Une définition passe
     tous les contrôles et rend ce qu'elle _ferait_ (créer f, remplacer f qui valait …), sans rien
     ranger ; un calcul se fait sans toucher à la mémoire (ni mode, ni dernière réponse, comme
     `quiet`). La calculatrice demande « Remplacer f ? », puis relance la ligne pour de vrai.
   - **l'arbre du résultat** : il est déjà dans la réponse d'un calcul (`ast`) ; à ajouter aux
     commandes qui rendent une valeur. La calculatrice en tire ses 7 chiffres (`significant.ts`).
5. **Aucune réponse ne change** : les tests existants passent sans retouche, à part leur ligne
   `import`.

### Comportements

- **Nominal** : dans l'Atelier et `pnpm math`, chaque ligne reçoit exactement la réponse d'avant.
  Aperçu : avec `f(x) = x^2` gardée, `f(x) = 2x` en aperçu rend « remplace f (valait x²) », et f
  vaut toujours x².
- **Limite** : un aperçu sur une ligne qui n'est pas une définition (`2+3`) calcule et répond 5,
  sans changer la dernière réponse. Un aperçu sur une définition qui cite un nom inconnu
  (`g(x) = k x`) dit « en attente de k », sans rien ranger.
- **Erreur** : une définition refusée en aperçu donne le même refus, mot pour mot, qu'en vrai
  (`f(x) = ` → la même phrase).

### Questions à David

- **Q1. La place** : `src/lib/conduite/` (recommandé : la conduite sert aux trois outils, son nom
  le dit), ou la laisser dans `atelier/` sous un autre nom de fichier ?
- **Q2. Les modules d'aide** restent dans `atelier/` pour cette PR (recommandé), ou on les
  déplace aussi (une PR énorme, aucune réponse changée) ?
- **Q3. L'aperçu** comme ci-dessus (une option de `runInput`) : d'accord ?
- **Q4. La phrase de `.dériver` seul** (proposition de « calc ») : elle change une réponse, donc
  hors de cette PR. Je recommande de la mettre au registre des écarts, à côté de V216.

### Tests, revue, doc

- Tests d'abord : l'aperçu (rouge), et une garde « les trois outils importent `runInput` du même
  module » (la calculatrice n'y passera qu'en B1, la garde vise l'Atelier et `pnpm math`).
- Revue : `code-reviewer` en opus (gros diff, réponses des élèves).
- Doc : `docs/systeme/atelier.md`, `pnpm-math.md`, `grandeurs.md`, `mathast/README.md` citent
  `atelier/calcul.ts` ; une doc `docs/systeme/conduite.md` (ou une section de `atelier.md`).

## Réponse de David et réalisation (2026-12-05)

David, à Q1–Q4 : « je te suis ». Ses réponses sont donc les recommandations écrites sous chaque
question : `src/lib/conduite/`, modules d'aide laissés dans `atelier/`, l'aperçu, la phrase de
`.dériver` seul au registre des écarts.

En codant, trois points s'écartent de la lettre de la phase 0 (aucune réponse ne change, à dire
à David) :

1. **`promote`, `runAction` et `runReciprocal` sont restés dans la conduite.** Ils travaillent sur
   n'importe quelle `LineSession` et partagent une dizaine de fonctions privées de la conduite
   (`calculate`, l'écriture à la virgule, les étapes…). Seuls `CalcSession` et `valueAnswerOf`
   demandent l'Atelier lui-même : ce sont eux qui restent dans `atelier/calcul.ts`.
2. **L'aperçu est une fonction à part, `previewInput`**, et non une option de `runInput`. Il rend
   `definition` (avec le plan), `ranger` (la ligne range autre chose : à lancer pour de vrai) ou
   `reponse`. Il passe par la même conduite sur un outil gardé (`Proxy`) : ce qui range arrête
   l'aperçu. La réponse est donc mot pour mot celle du vrai passage. Un refus du rangement
   lui-même, et l'objet « en attente » (Q-K7-4), ne se lisent qu'au vrai passage : la calculatrice
   garde son retour en arrière actuel pour Q-K7-4.
3. **Besoin 2 de « calc »** : plutôt que l'arbre, la conduite porte `fullDecimal` /
   `fullDecimalExact` du registre (ce que lit `dressed`, `calculator/calculs.ts`) quand la session
   le demande (`fullPrecision: true`). Lignes de calcul seulement ; les commandes, si B1 en a
   besoin.

Fait : `src/lib/conduite/{line,holder,bare-holder}.ts`, `atelier/calcul.ts` réduit à l'Atelier,
plus de 200 imports suivis (dont 7 gardes qui lisaient `../calcul.ts` par son chemin : elles lisent
la conduite), tests `conduite/__tests__/apercu.test.ts` (rouges d'abord) et
`une-seule-conduite.test.ts`, doc `docs/systeme/conduite.md`.

## Revue (code-reviewer, opus, 2026-12-05)

Le déplacement ne change aucune ligne de logique (ancien `calcul.ts` comparé à `line.ts`).
Corrigé : (1) `.décimal` en aperçu rendait `reponse` alors que le vrai passage change le mode →
`ranger`, test rouge puis vert ; la doc dit que `reponse` ne retient pas la dernière réponse ;
(3) `MEMORY_WRITES` complétée (`setTitle`, `setSeed`, `recomputeAll`, `sweep`) ; (4)
`fullDecimalExact: false` sur une ligne dite « ≈ » ; (5) une mémoire gardée par mémoire
(cache du contexte). Laissé, écrit dans `conduite.md` : (2) sur l'Atelier, toute commande en
aperçu donne `ranger` (lecture de `screen` avant le tri) ; sans effet pour la calculatrice.
