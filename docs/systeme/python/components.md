---
rubrique: outils
couvre:
  - 'src/lib/components/python/**'
  - 'src/lib/components/notebook/**'
verifie: 2026-12-08
---

## En clair

La liste des **morceaux d'écran** du Python : l'éditeur, la barre de boutons, la zone de
résultat, la séparation qu'on fait glisser, les fenêtres « Ouvrir » et « Enregistrer », les
panneaux du mode Debug, l'éditeur à trous des exercices, et ceux des Notebooks (cellules,
vérifications, sommaire, présentation). Rien à faire pour David : c'est le plan pour qui
retouche ces écrans. Vue d'ensemble : [Python](README.md).

# Python : les morceaux d'écran

Documentation des composants Svelte 5 de `src/lib/components/python/`. Tous utilisent **Svelte 5 runes** + Shadcn-svelte + Tailwind + MathLive.

_Revérifiée en entier le 2026-12-08 (`verifie:`)._

> Les composants du notebook sont dans `src/lib/components/notebook/`. Une vue d'ensemble dédiée se trouve [plus bas](#composants-notebook).

---

## Arborescence

```
src/lib/components/python/
├── index.ts                          # Re-exports : Playground, Toolbar, Editor, Output, Splitter
├── __tests__/                        # PythonOutput.svelte.test.ts, editor-theme.test.ts
├── PythonPlayground.svelte           # Container principal
├── PythonToolbar.svelte              # Barre d'actions
├── PythonEditor.svelte               # CodeMirror 6 + autocomplete Pyodide
├── PythonOutput.svelte               # stdout/stderr/plot/latex/plotly
├── PythonToAtelier.svelte            # « Ouvrir dans l'atelier » : menu des listes du programme
├── PythonSplitter.svelte             # Splitter draggable horizontal
├── PythonSettings.svelte             # Modale paramètres (thème, font, errors)
├── PythonFileManager.svelte          # Dialog "Mes fichiers / Assignés / Bibliothèque"
├── PythonSaveDialog.svelte           # Dialog sauvegarde cloud (titre, public)
├── PythonMigrationPrompt.svelte      # Bandeau "Migrer ton localStorage vers le cloud"
├── LockedPythonEditor.svelte         # Éditeur "fill-in-the-blanks" (locked zones)
├── editor-theme.ts                   # Résolution thème + lazy-load CodeMirror
├── debug/                            # Sous-système debugger
│   ├── index.ts
│   ├── DebugToolbar.svelte
│   ├── DebugPanel.svelte
│   ├── VariablesPanel.svelte
│   ├── VariablesHistory.svelte
│   ├── CallStackPanel.svelte
│   ├── FramesPanel.svelte
│   ├── HeapPanel.svelte
│   ├── MemoryDiagramView.svelte
│   ├── RecursionTreeView.svelte
│   ├── FrameCard.svelte / HeapCard.svelte   # cartes du diagramme mémoire
│   ├── heap-utils.ts, diagram-graph.ts, diagram-layout.ts, call-tree.ts, call-tree-layout.ts
│   └── __tests__/                    # un test par module .ts
├── exercises/                        # Système d'exercices (création + résultat)
│   ├── ASTRequirementsPanel.svelte
│   ├── ExerciseForm.svelte
│   ├── ExerciseStrategyEditor.svelte
│   ├── ExerciseValidationResult.svelte
│   ├── form-mapping.ts
│   └── __tests__/ExerciseValidationResult.svelte.test.ts
└── library/
    └── LibraryBrowser.svelte         # Bibliothèque d'exemples (100 exemples, src/lib/data/python-examples/)
```

_Vérifié le 2026-12-08._

---

## Composants principaux

### `PythonPlayground.svelte`

Container du playground complet.

```typescript
{
  user?: User | null,
  profile?: Profile | null
}
```

Orchestre :

- `PythonToolbar` + `PythonEditor` + `PythonOutput` + `PythonSplitter` ; l'éditeur est lié à
  `pythonStore.editorCode` (pas `code`) : chaque frappe range un brouillon dans le navigateur
  (voir [store.md](store.md))
- Modales : `PythonSaveDialog`, `PythonFileManager`, `PythonSettings`, `PythonMigrationPrompt`
- Mode debug (« enregistrer puis rejouer ») : `DebugToolbar` + `DebugPanel` quand `debugStore.isDebugging === true`. Le bouton Run (et Ctrl+Entrée) exécute `pythonStore.execute()` en mode normal ; en mode debug il enregistre toute l'exécution (`pythonStore.recordDebugSession`), puis l'élève parcourt la trace. En mode debug, le code est ré-enregistré tout seul 600 ms après la dernière frappe (enregistrement « live »). Raccourcis en mode debug : F5 réenregistre, F10 pas suivant, F11 pas précédent. Clic dans la gouttière de l'éditeur = point d'arrêt.
- Fullscreen (Échap pour quitter) + splitter persisté en localStorage (`chiphre-python-splitter`, entre 20 et 80 %)
- Au mount : `pythonStore.initPyodide()` + `pythonStore.initWithProfile(profile)`

### `PythonToolbar.svelte`

Barre d'actions. 13 boutons : Run, Toggle Debug, Clear, Copy, Share, Reset, font ±, New File, Open Files, Save Cloud, Settings, Fullscreen. Indicateur de statut (`Prêt` / `Chargement…`), nom du fichier cloud actif, indicateur `*` modifié.

```typescript
{
  onExecute, onToggleDebug, onClear, onCopy, onReset, onShare,
  onToggleFullscreen, onIncreaseFontSize, onDecreaseFontSize,
  onSaveToCloud?, onOpenFiles?, onNewFile?, onOpenSettings?,
  canExecute: boolean,
  isExecuting: boolean,
  isDebugging?, isDebugPaused?, isDebugRunning?: boolean,
  isModified?, isFullscreen?: boolean,
  fontSize?: number,                       // 14 par défaut
  isLoggedIn?: boolean,                    // grise les actions cloud
  currentFileName?: string | null,
  isModifiedFromCloud?, isSaving?: boolean
}
```

### `PythonEditor.svelte`

CodeMirror 6, lazy-loadé (repli sur un `<textarea>` tant qu'il n'est pas chargé). Auto-complétion via Pyodide (debounce 150 ms, côté executor). Highlight rouge sur `errorLine`, jaune/ambre sur `debugLine`, gouttière cliquable de points d'arrêt. Un `$effect` sur le thème effectif (thème choisi + `appTheme.dark`) détruit puis recrée l'éditeur au changement.

```typescript
{
  value: string,                          // $bindable
  errorLine?: number | null,
  debugLine?: number | null,
  breakpoints?: number[],                 // lignes des points d'arrêt
  disabled?: boolean,
  fontSize?: number,                      // 14 par défaut
  theme?: EditorTheme,                    // 'default' par défaut
  executor?: CompletionProvider | null,   // pour autocomplete contexte-aware (notebook) ; repli sur `pythonStore`
  onExecute?: () => void,                 // Ctrl+Entrée
  onSave?: () => void,                    // Ctrl+S
  onToggleBreakpoint?: (line: number) => void
}
```

Extensions installées : `lineNumbers`, `highlightActiveLineGutter`, `highlightActiveLine`, `history`, `bracketMatching`, `closeBrackets`, `autocompletion`, `indentOnInput`, `python()`, `syntaxHighlighting`, gouttières custom (erreur, debug, points d'arrêt), raccourcis Ctrl+Entrée / Ctrl+S.

### `LockedPythonEditor.svelte`

Éditeur "fill-in-the-blanks" pour les exercices avec marqueurs `{{id | "default"}}`. Le `value` exposé est le **code reconstruit** (`reconstructCode(template, zones)`), prêt pour le worker Pyodide. Utilise `EditorState.transactionFilter` pour bloquer toute édition hors des zones (et toute insertion contenant `\n`, single-line only en V1).

```typescript
{
  template: string,                       // avec marqueurs {{id | "default"}}
  value: string,                          // $bindable, code reconstruit
  onExecute?: () => void,
  fontSize?: number,
  resetAll?: (() => void) | null,         // $bindable, exposé au parent
  hasUnmodifiedZones?: boolean            // $bindable, true tant que ≥ 1 zone = défaut
}
```

Annuler/rétablir et la réinitialisation par `resetAll` passent le filtre. Utilitaires purs : `parseTemplate`, `reconstructCode`, `renderDefaults` dans `src/lib/utils/locked-zones.ts` (38 tests dans `src/lib/utils/__tests__/locked-zones.test.ts`). Le thème suit celui de l'appli (pas de réglage utilisateur).

### `PythonOutput.svelte`

Affichage 5-en-1 : stdout, stderr (+ message pédagogique français basé sur 14 patterns regex), figure matplotlib (avec bouton Télécharger), expression SymPy en LaTeX (MathLive), graphe Plotly interactif. Plotly est lazy-loadé depuis `https://cdn.plot.ly/plotly-2.27.0.min.js` au premier usage et purgé à l'unmount (script distant : il faut le réseau).

```typescript
{
  stdout?: string,
  stderr?: string,
  plotData?: string | null,
  latexOutput?: string | null,
  plotlyData?: string | null,
  errorLine?: number | null,
  executionTime?: number,
  showPedagogicErrors?: boolean
}
```

### `PythonToAtelier.svelte`

« Ouvrir dans l'atelier » (phase 0 [python-vers-atelier-phase0.md](../../archive/wip/python-vers-atelier-phase0.md)),
rendu sous `PythonOutput` dans les deux mises en page du playground, avec `lists={pythonStore.atelierLists}`.
Rien n'apparaît tant que la dernière exécution réussie n'a affecté aucune liste. Le menu montre une
entrée par liste (`offerOf`, `#lib/atelier/from-python.ts`) : « lancers (12 valeurs) », « lancers : ses
effectifs (1000 valeurs, 6 différentes) », ou la liste refusée, atteignable au clavier, avec sa raison
(`aria-disabled`, motif de `FunctionCard`). Le clic dépose les listes (`postToAtelier`,
`#lib/atelier/python-mailbox.ts`) et ouvre `/atelier?depuis-python=<clé>` dans un **nouvel onglet** ;
stockage plein ou bloqué → toast, rien d'ouvert. Le playground ne bouge pas.

```typescript
{ lists: readonly PythonListReport[] }
```

### `PythonSplitter.svelte`

Séparateur vertical de 6 px, draggable (Pointer Events API). Double-clic → callback de reset (50 % par défaut). Accessible : `role="separator"`, `aria-orientation`, `tabindex`.

```typescript
{
  onDrag: (deltaX: number) => void,
  onDoubleClick?: () => void
}
```

_Vérifié le 2026-12-08._

---

## Dialogs cloud

### `PythonSettings.svelte`

Modale paramètres éditeur : sélecteur de thème (`MySelect` sur `EDITOR_THEMES`), boutons font ±, switch "Messages d'erreur en français". Les changements appellent les setters du store (`setTheme`, `increaseFontSize`, `decreaseFontSize`, `togglePedagogicErrors`) qui persistent localStorage + DB.

```typescript
{
	open: boolean;
} // $bindable
```

### `PythonFileManager.svelte`

Dialog à onglets : `my-files`, `assigned` (visible pour les élèves seulement), `library` (`LibraryBrowser`). Suppression avec confirmation en ligne dans la liste. Le clic sur un fichier cloud (ou assigné) appelle `pythonStore.loadCloudFile()` après `GET /api/python-files/<id>` ; le clic sur un exemple de la bibliothèque demande confirmation (`ConfirmDialog`) si l'éditeur a des changements non sauvegardés, puis appelle `pythonStore.loadExample()`.

```typescript
{
  open: boolean,                          // $bindable
  profile: Profile | null,
  onFileOpened?: () => void
}
```

### `PythonSaveDialog.svelte`

Dialog "Sauvegarder / Mettre à jour". Quand `pythonStore.currentFile !== null`, pré-remplit avec `title` / `description` / `is_public` et bascule en mode "Mettre à jour" (PUT). Sinon crée un nouveau fichier (POST).

```typescript
{
  open: boolean,                          // $bindable
  onSaved?: () => void
}
```

### `PythonMigrationPrompt.svelte`

Bandeau qui s'affiche au login si `pythonStore.hasLocalCodeToMigrate()` (code localStorage ≠ `DEFAULT_CODE`). Dismissed → `sessionStorage` (`chiphre-python-migration-dismissed`), n'apparaît plus jusqu'au prochain onglet.

```typescript
{
  isLoggedIn: boolean,
  onSaveToCloud?: () => void,
  onDismiss?: () => void
}
```

_Vérifié le 2026-12-08._

---

## Sous-système Debug (`debug/`)

Le débogueur est en « enregistrer puis rejouer » : un Run en mode debug enregistre toute l'exécution (borné par `DEBUG_CONFIG.STEP_BUDGET`, 1000 pas) dans `debugStore` (`src/lib/stores/pythonDebug.svelte.ts`), que les composants parcourent ensuite (pas de pas-à-pas en direct dans le worker).

| Composant                | Props                                                         | Rôle                                                                                                                                                                                                                                                             |
| ------------------------ | ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `DebugToolbar`           | `disabled?`                                                   | Navigation dans la trace : pas précédent / suivant / enjamber, saut au point d'arrêt précédent / suivant, lecture automatique, curseur sur toute la trace avec marqueurs d'événements (appel / retour / exception), compteur « Pas i/N », avis de trace tronquée |
| `DebugPanel`             | `onSelectFrame?`, `class?`                                    | Container avec 3 vues à bascule (Liste, Historique, Diagramme mémoire) + « Arbre d'appels » quand la trace contient des appels                                                                                                                                   |
| `VariablesPanel`         | `locals`, `globals`, `class?`                                 | Tables locals/globals avec badges type + new/modified                                                                                                                                                                                                            |
| `VariablesHistory`       | `class?`                                                      | Historique des changements de variables (lit `debugStore`)                                                                                                                                                                                                       |
| `CallStackPanel`         | `callStack`, `onSelectFrame`, `class?`                        | Liste des frames, click → frame active                                                                                                                                                                                                                           |
| `FramesPanel`            | `callStack`, `hoveredObjectId?`, `onVariableHover?`, `class?` | Frames + variables (style Python Tutor)                                                                                                                                                                                                                          |
| `HeapPanel`              | `heap`, `hoveredObjectId?`, `onObjectHover?`, `class?`        | Objets sur la heap (lists, dicts, instances)                                                                                                                                                                                                                     |
| `MemoryDiagramView`      | `callStack`, `heap`, `class?`                                 | Diagramme Frames + Heap + flèches SVG cubic-Bezier                                                                                                                                                                                                               |
| `RecursionTreeView`      | `trace`, `currentStepIndex`                                   | Arbre d'appels sur toute la trace (`call-tree.ts`, `call-tree-layout.ts`)                                                                                                                                                                                        |
| `FrameCard` / `HeapCard` | `frame` / `obj`, survol                                       | Cartes du diagramme mémoire (`diagram-graph.ts`, `diagram-layout.ts`)                                                                                                                                                                                            |

Helpers : `heap-utils.ts` (24 tests), `diagram-graph.ts`, `diagram-layout.ts`, `call-tree.ts`, `call-tree-layout.ts`, chacun avec son test dans `debug/__tests__/`. `debug/index.ts` ne ré-exporte ni `RecursionTreeView`, ni les cartes.

_Vérifié le 2026-12-08._

---

## Sous-système Exercices (`exercises/`)

| Composant                  | Rôle                                                                                                                                                                                                                                                                                                                                                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `ExerciseForm`             | Formulaire création + édition (réutilisable). Props : `initialForm`, `mode`, `cancelHref?`, `onSubmit`, `supabase`, `userId`. Embarque son propre `PlaygroundExecutor` pour le bouton "Vérifier". Clone `initialForm` (`structuredClone`) à l'initialisation pour éviter l'aliasing parent. Ré-exporte `ExerciseFormState`, `emptyExerciseForm()`, `buildInitialForm`, `buildSubmitBody` depuis `<script module>`. |
| `ExerciseStrategyEditor`   | Éditeur teacher de la `ValidationConfig` V2. Props : `config` (`$bindable`). Sélecteur de behavior (`none` / `output` / `unit_test` / `variable_check` / `reference_solution`), panneau dédié par stratégie, JSON drafts pour args/expected, presets `output`.                                                                                                                                                     |
| `ASTRequirementsPanel`     | Panneau "AST requirements" : liste de requirements (ajout / suppression), chacun avec un type à choisir parmi 8 (`uses_loop`, `defines_function`, …) et un champ message. Props : `requirements`, `onchange`.                                                                                                                                                                                                      |
| `ExerciseValidationResult` | Affichage du verdict côté élève. Props : `result`, `loading?`. Surface `failed_layer` (`'ast'` / `'behavior'` / `null`) et `behavior_kind`. Mode opaque pour les tests cachés.                                                                                                                                                                                                                                     |
| `form-mapping.ts`          | Source unique pour `DB row ↔ ExerciseFormState ↔ PUT body` (`buildInitialForm`, `buildSubmitBody`, `emptyExerciseForm`). Utilisé par `ExerciseForm` (dont les pages create/edit importent les ré-exports) et par le script `scripts/test-exercise-round-trip.ts`.                                                                                                                                                  |

_Vérifié le 2026-12-08._

---

## Bibliothèque (`library/`)

| Composant        | Props    | Rôle                                                                                                                                                                                                                                                  |
| ---------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `LibraryBrowser` | `onLoad` | Liste filtrée de 100 exemples (`PYTHON_EXAMPLES`), recherche dans titre / description / tags, chips de tags. Le clic propage l'exemple sélectionné au parent (`PythonFileManager`) qui demande confirmation puis appelle `pythonStore.loadExample()`. |

_Vérifié le 2026-12-08._

---

## Helper : `editor-theme.ts`

Gère les 12 thèmes CodeMirror disponibles (`'default'` + 11). Deux fonctions exportées :

- `resolveEffectiveTheme(userTheme, dark)` — `'default'` + dark → `'oneDark'`, sinon retourne `userTheme`.
- `loadThemeExtension(name)` — lazy-load dynamique du package CodeMirror correspondant (`@codemirror/theme-one-dark`, `@uiw/codemirror-theme-dracula`, etc.), retourne `null` si nom inconnu.

Utilisé par `PythonEditor` ET `LockedPythonEditor`.

```typescript
export const DEFAULT_DARK_THEME: EditorTheme = 'oneDark';
export function resolveEffectiveTheme(userTheme: EditorTheme, dark: boolean): EditorTheme;
export function loadThemeExtension(name: EditorTheme): Promise<Extension | null>;
```

5 tests dans `__tests__/editor-theme.test.ts`.

_Vérifié le 2026-12-08._

---

## Conventions communes

- **Svelte 5 runes uniquement** : `$state`, `$derived`, `$props`, `$bindable`, `$effect`. Aucun `let count = 0` réactif, aucun `$:`.
- **Lowercase event handlers** : `onExecute`, `onSave`, etc. (pas de `on:execute`).
- **Pas de `<select>` natif** : `MySelect` partout (voir `PythonSettings`, `ExerciseStrategyEditor`).
- **Pas d'`any`** : types issus de `#lib/types/database.ts`, `#lib/shared/python/index.ts`, `#lib/types/python-exercises.ts` (et `#lib/types/notebook.ts` pour le notebook).
- **Theme switching** : `PythonEditor` et `LockedPythonEditor` lisent `appTheme.dark` (`#lib/stores/theme.svelte.ts`, qui suit la classe `dark` de `document.documentElement` par `MutationObserver`) dans un `$effect` et recréent CodeMirror quand le thème effectif change.
- **Messages en français** côté UI ; props et code en anglais.

_Vérifié le 2026-12-08._

---

## Tests

```bash
# Output component (translation des erreurs pédagogiques)
pnpm test:client src/lib/components/python/__tests__/PythonOutput.svelte.test.ts   # 36 tests

# Heap utils (debug)
pnpm test:client src/lib/components/python/debug/__tests__/heap-utils.test.ts     # 24 tests (+ call-tree, diagram-graph, diagram-layout)

# Editor theme
pnpm test:client src/lib/components/python/__tests__/editor-theme.test.ts         # 5 tests

# Exercise validation result
pnpm test:client src/lib/components/python/exercises/__tests__/ExerciseValidationResult.svelte.test.ts
```

Composants sans tests (essentiellement des wrappers UI) : `PythonPlayground`, `PythonToolbar`, `PythonSplitter`, `PythonSettings`, `PythonFileManager`, `PythonSaveDialog`, `PythonMigrationPrompt`, `LockedPythonEditor`, la plupart des composants debug. Couverts indirectement par les tests des stores qu'ils consomment (E2E : non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

---

## Composants notebook

`src/lib/components/notebook/` — composants spécifiques à l'écosystème notebook. Tous Svelte 5 runes.

### Arborescence

```
src/lib/components/notebook/
├── NotebookView.svelte                  # Container principal, mount du store, dndzone réordonnance
├── NotebookToolbar.svelte               # Tout exécuter / Arrêter / Ajouter / Réinitialiser / Enregistrer / PDF / Présentation / Template
├── NotebookStatusBar.svelte             # Indicateurs save status + kernel state
├── NotebookCell.svelte                  # Dispatcher cellule (code / markdown / checkpoint)
├── CodeCell.svelte                      # PythonEditor + outputs + timer "Exécution… Ns"
├── MarkdownCell.svelte                  # View: MarkdownRenderer ; Edit: MarkdownEditor split-view
├── CellGutter.svelte                    # Colonne [In N] avec bouton ▶ au hover + dirty dot
├── CellOutputs.svelte                   # Rendu stream/error/display + fold long outputs
├── KeyboardShortcutsHelp.svelte         # Aide des raccourcis (dans la toolbar)
├── NotebookOutline.svelte               # Sommaire auto (headings markdown), navigation rapide
├── ShareNotebookDialog.svelte           # Partage enseignant → classes
├── NotebookPdfDialog.svelte             # 4 toggles (outputs, checkpoints, hints, cover)
├── CheckpointCell.svelte                # Vue élève (badge statut + bouton Vérifier + reveal indice)
├── CheckpointEditor.svelte              # Édition prof (3 modes + textarea indice)
├── notebook-dnd.ts                      # Réordonnancement (svelte-dnd-action) : cellulesApresGeste, estOmbre
├── __tests__/                           # CheckpointCell, carnet élève lu par autrui, cell-outputs, notebook-dnd
├── presentation/
│   ├── NotebookPresentation.svelte      # Corps de la route /python-notebook/[id]/present (UbuSlides)
│   ├── NotebookCodeSlide.svelte         # Slide code read-only + bouton ▶
│   └── NotebookCheckpointSlide.svelte   # Wrapper autour de CheckpointCell pour la slide
└── templates/
    ├── TemplateCard.svelte              # Card avec titre + catégorie + bouton Utiliser
    ├── TemplateGallery.svelte           # 2 sections affichées (mes templates / partagés)
    └── SaveAsTemplateDialog.svelte      # Modal créer template depuis l'éditeur
```

### Checkpoints, présentation, templates

#### `CheckpointCell.svelte`

Vue élève d'un checkpoint. Lit `notebook.getCheckpointStatus(cellId)`, `notebook.checkpointError`, `notebook.checkpointRunning`, `notebook.checkpointFailedAttempts` pour rendre badge statut + bouton Vérifier + (conditionnellement) bouton Lightbulb « Voir l'indice » après ≥2 échecs.

```typescript
{ cell: CheckpointCell, notebook: NotebookStore | null, isReadonly?: boolean }
```

Mode-spécifique : `assert` montre le code, `unit_test` liste `function_name(args) → expected`, `variable_check` liste `name == value`. `handleRevealHint()` flip un `$state` local `hintRevealed` (reset auto à `passed`). Auto-collapse de l'indice quand l'élève réussit. La révélation de l'indice est signalée au serveur (`PATCH /api/python-notebooks/<id>/checkpoint-runs/<cellId>/hint-revealed`, `<id>` = `notebook.checkpointTargetId` : le carnet d'origine dans la copie d'un élève, V265 ; silencieux en cas d'échec, ignoré en `previewMode`).

20 tests (`__tests__/CheckpointCell.svelte.test.ts`) : rendering 3 modes + status badge + Vérifier button + hint reveal threshold.

#### `CheckpointEditor.svelte`

Vue prof. Titre, indice, sélecteur de mode (`assert` / `unit_test` / `variable_check`, la config est remise à zéro au changement de mode) et formulaire propre au mode. Met à jour `cell.title`, `cell.hint`, `cell.checkpoint` (discriminated union) avec `notebook.markModified()`. Preview live via `<CheckpointCellPreview>` (le même `CheckpointCell` rendu pour WYSIWYG).

#### `NotebookPdfDialog.svelte`

Modal 4 cases pour l'export PDF (sorties, checkpoints, indices, page de garde). Prop `canRevealHints` : la case des indices est désactivée pour les élèves (defense in depth). `$effect` resync `includeHints` sur l'ouverture du dialog (le prof peut avoir flip Vue élève entre deux exports).

```typescript
{ open: boolean, canRevealHints: boolean, onExport: (opts: NotebookExportOptions) => Promise<void> }
```

#### `presentation/NotebookCodeSlide.svelte`

Slide code en mode présentation. `PythonEditor` en `disabled={true}` + bouton ▶ (exécution live via le `NotebookStore` propre à la présentation, contexte Pyodide distinct de l'onglet éditeur ; « Lecture seule » si `executionLocked`). Affiche les outputs sauvegardés au load.

#### `presentation/NotebookCheckpointSlide.svelte`

Wrapper très fin autour de `CheckpointCell` (`isReadonly` = `notebook.executionLocked`). Centre + `max-w-4xl` pour rester lisible en grand écran.

#### `templates/TemplateCard.svelte`

Card individuelle dans la gallery. Bouton « Utiliser » → `POST /api/python-notebooks/from-template/[templateId]` + `goto(/python-notebook/[new_id])` + toaster. `isOwn` détecte si l'utilisateur courant est l'auteur (cache le byline auteur).

#### `templates/TemplateGallery.svelte`

Deux sections affichées (Mes templates / Templates partagés, c.-à-d. publics d'un autre auteur) ; la section « système » annoncée en commentaire du composant n'existe pas dans le rendu. Sections vides cachées. Empty state global si aucun template → pointe vers « Enregistrer comme template » dans la toolbar.

#### `templates/SaveAsTemplateDialog.svelte`

Modal pour packager le notebook courant en template. Inputs (titre / description / catégorie texte libre / `is_public`). POST `/api/python-notebooks/[id]/save-as-template` (CRÉE une copie — le notebook source reste utilisable).

_Vérifié le 2026-12-18._

---

## Pointeurs

- Store → [`store.md`](store.md)
- Executor pattern → [`executor-pattern.md`](executor-pattern.md)
- Worker → [`worker.md`](worker.md)
- Architecture transversale → [`architecture.md`](architecture.md)
- Vue fonctionnelle → [`README.md`](README.md)
- Locked zones (utilitaire) → `src/lib/utils/locked-zones.ts` + [`progress/python-locked-zones-progress.md`](../../archive/wip/python-locked-zones-progress.md)
