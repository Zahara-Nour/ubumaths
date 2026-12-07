# Chantier `ecarts-calc-affichage`

## Reprendre ici

_Mis à jour le 2026-12-07, après #3742._

- **État** : V236 à V242 corrigés et mergés (#3742), barrés au registre ; V243 non reproduit · **Prochaine action** : selon la réponse de David sur V243 (reproduire avec sa fonction, ou clore au registre comme non reproduit), puis clore le lot (« Pris par » → `fait`, journal archivé) · **En attente de David** : V243, quelle fonction a remplacé f ? · **Pièges en cours** : `StatChart` partagé avec les exercices (prop `sticks` réservée à la calculatrice) · **Worktree / branche** : retirés par `pr:merger` ; nouveau worktree seulement si V243 demande du code.

## Le lot

Calculatrice, rendu : V236, V237, V238, V239, V240, V241, V242, V243 (`docs/wip/ecarts-lots.md`).

## Vérification (2026-12-06, Chromium sans écran sur le serveur du worktree)

- **V236** vrai : `0,5` tapé s'affiche « 0, 5 » dans le champ (le champ garde une virgule nue,
  que le LaTeX traite en ponctuation) ; l'historique montre « 0,5 » (la lecture la change en
  `{,}`, `withDecimalCommas`). Champ : `NaturalField.svelte`.
- **V237** vrai : la réponse de `.tabuler f` est du texte en chasse fixe, « f(0) = -3 », trait
  d'union U+002D (`CalculsApp.svelte`, réponse `text`). Le « -2 » de Probabilités est dans la
  phrase de la loi d'un tableau (« X prend les valeurs -2 ; 3 … »), texte du registre.
- **V238** vrai : « Loi de X : B(20 ; 0,3) » est la légende (`<caption>`) du tableau de
  `StatChart.svelte`, coupée à la largeur du tableau (deux colonnes étroites).
- **V239** vrai : `runCurveTool` (`src/lib/calculator/fonctions.ts`) rend l'intégrale en titre et
  sa valeur seule sur la ligne suivante (`valueLatex`, sans « = » quand la valeur est exacte).
- **V240** vrai : `ResoudreApp.svelte` met les deux équations l'une sous l'autre avec une bordure
  gauche (`border-l-2`).
- **V241** vrai : le diagramme est le bloc `barres` (`barsOf`, `statistiques.ts`), barres larges
  de 0,6 unité (`BAR_WIDTH`, `stat-chart-scene.ts`). ⚠️ Les bâtons des lois de Probabilités sont
  aussi larges (même `buildBarScene`) : la comparaison de Q-A-6 était fausse ; la décision
  (bâtons fins, calculatrice Statistiques seulement) n'en dépend pas.
- **V242** vrai : le nuage est un `GraphSVG` avec des points en `overlay`, sans lecture au survol.
- **V243** non reproduit (2026-12-07) : f(x) = x² − 4, lecture posée en x = −6 (toucher de la
  courbe), « Modifier » → 2x + 1 → « Remplacer f » : le losange reste sur l'axe en −6 (il y est
  par construction, `ReadingSliders`) et la lecture suit la nouvelle courbe (« f(−6) = −11 »).
  Piste : une nouvelle fonction non définie en −6 (`ln(x)`, `√x`) laisse le losange en −6 avec
  « f n'est pas définie en −6 ». Question posée à David.

## Phase 0 (posée le 2026-12-06, validée le 2026-12-07 : « je valide tes recos »)

- Q-A-1 (a) : virgule entre deux chiffres → `{,}` dès la frappe, tous les champs `NaturalField`.
- Q-A-2 (a) : signe moins « − » partout où la calculatrice affiche un nombre négatif en texte.
- Q-A-3 (a) : titre de la loi sur une ligne, au-dessus du tableau, calculatrice seulement.
- Q-A-4 (a) : intégrale sur une ligne, « ∫₀² f(x) dx = 8/3 ≈ 2,67 ».
- Q-A-5 (a) : accolade à gauche du système.
- Q-A-6 (a) : bâtons fins dans la calculatrice seulement.
- Q-A-7 (a) : bulle « n = 3 ; u(3) = 7 » au survol ou au toucher d'un point du nuage.
- Q-A-8 (a) : le losange suit la nouvelle courbe (non reproduit, voir V243).

## Journal

- 2026-12-07 : corrections V236 à V242, tests d'abord (rouges vérifiés pour V236, V238, V239,
  V240, V241, V242 ; V237 reproduit à l'écran avant). Fichier de tests du lot :
  `src/lib/components/calculator/__tests__/affichage.svelte.test.ts`. Rendu vu à l'écran
  (Chromium, serveur du worktree) pour les sept. Docs : `calculatrice.md`, `atelier.md`,
  `statistiques.md`, `ubumark.md`.
- 2026-12-07, revue `code-reviewer` (Sonnet) : corrigés — curseur quand la virgule est tapée au
  milieu d'un nombre (`1{2,}5`, test rendu déterministe, rouge vérifié) ; bulle dessinée dans le
  SVG (`foreignObject`), elle suit glisser / zoom, phrase dite par une région `sr-only` ; bâtons
  de 3 px au moins, deux séries ou couches restent des barres ; `x-2` → `x−2`. Laissés (rares) :
  virgule dans un `\text{…}` réécrite aussi, pile d'annulation après réécriture du champ.
- Vu en passant, non inscrit (pas de cas réel) : la calculatrice annonce 40 valeurs au plus pour
  les bâtons (`MAX_BARS`), le bloc ``barres en refuse au-delà de 30 : entre 31 et 40 valeurs, pas
  de diagramme.
