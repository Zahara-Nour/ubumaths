---
rubrique: outils
couvre:
  - src/lib/shared/python/types.ts
  - src/lib/utils/locked-zones.ts
  - src/lib/typst/notebook-pdf.ts
  - src/lib/typst/generators/notebook-generator.ts
  - 'src/routes/(protected)/python-notebook/**'
verifie: 2026-12-08
---

## En clair

Comment les morceaux du Python de Chiphre tiennent ensemble : le Python tourne à part de la page
pour qu'elle reste réactive, un seul Python est chargé pour le Playground et tous les notebooks
ouverts, chacun avec ses propres variables, et les échanges entre la page et Python sont
vérifiés un à un. On y trouve aussi le partage par lien, l'autocomplétion, les zones de code
verrouillées des exercices « à trous » et les Notebooks. Rien à faire pour David : c'est la carte
pour qui modifie ce code. Vue d'ensemble : [Python](README.md).

# Python : comment c'est bâti

_Revérifiée en entier le 2026-12-08 (`verifie:`)._

Detailed architecture documentation for the Python ecosystem (Playground, Notebook, Debugger).

> **Cette doc couvre l'architecture transversale.** Pour les détails du Playground spécifiquement, voir [components.md](components.md), [store.md](store.md), [worker.md](worker.md). Pour la vue ecosystem, voir [README.md](README.md).

## System Design

### Design Principles

1. **Non-blocking execution**: Python runs in a Web Worker to keep UI responsive
2. **Type safety**: Full TypeScript with Zod validation for worker messages
3. **Reactive state**: Svelte 5 runes for automatic UI updates
4. **Progressive enhancement**: Fallback textarea if CodeMirror fails to load
5. **Offline-capable**: Pyodide (CDN) mis en cache après le premier chargement par le Service Worker `static/service-worker.js`, enregistré par la page `/python`
6. **Single Pyodide, multiple namespaces**: Multi-context worker partage un seul Pyodide entre playground et notebooks
7. **Reusable executor**: Pattern `BasePythonExecutor` permet de réutiliser la logique d'exécution dans différents contextes (playground vs notebook)

_Vérifié le 2026-12-08._

## Executor Pattern

Pour mutualiser la logique entre Playground et Notebook (et pouvoir greffer le Debugger), un pattern d'executor a été extrait :

```
                    ┌─────────────────────────┐
                    │   BasePythonExecutor    │
                    │       (abstract)        │
                    │                         │
                    │ - initPyodide()         │
                    │ - execute(code)         │
                    │ - cancel()              │
                    │ - requestCompletion()   │
                    │ - startDebugSession()   │
                    │ - debugStep()           │
                    │ - destroy()             │
                    │ - onDebugSnapshot()  ◄──┼─ hooks protégés
                    │ - onDebugPaused()    ◄──┼─ pour sous-classes
                    │ - onDebugFinished()  ◄──┘
                    └────────────┬────────────┘
                                 │
                ┌────────────────┴────────────────┐
                │                                 │
    ┌───────────▼───────────┐         ┌───────────▼───────────┐
    │  PlaygroundExecutor   │         │   NotebookExecutor    │
    │                       │         │                       │
    │ contextId: undefined  │         │ contextId:            │
    │ (espace global de     │         │   notebook_${id}      │
    │  Pyodide, partagé)    │         │ (variables persistent)│
    │                       │         │                       │
    │ onDebugSnapshot →     │         │ resetKernel() vide    │
    │ debugStore.pushSnap…  │         │   le namespace        │
    └───────────────────────┘         └───────────────────────┘
```

**Avantages** :

- Le debugger fonctionne **dans le playground** sans dupliquer la logique
- Le notebook a sa propre logique de cellules tout en réutilisant l'init Pyodide / autocomplete
- Les stores (`pythonPlayground.svelte`, `notebookStore.svelte`) wrappent leur executor

→ Voir [executor-pattern.md](executor-pattern.md) (référence à jour) · [progress/python-executor-pattern.md](../../archive/python-progress/python-executor-pattern.md) (refactor d'origine)

_Vérifié le 2026-12-08._

## Multi-Context Worker

Un seul Pyodide est chargé en mémoire. Chaque notebook a son propre **namespace Python isolé** (contexte `notebook_<id>`) ; le playground, lui, n'a **pas** de contexte et s'exécute dans l'espace global de Pyodide (ses variables survivent d'une exécution à la suivante tant que le worker vit) :

```
┌─────────────────────────────────────────────────────────────┐
│                      pyodide.worker.ts                      │
│                                                             │
│   Pyodide instance (~10MB initial, +5-8MB par package)¹     │
│                                                             │
│   contexts: Map<contextId, ExecutionContext>                │
│   ├─ notebook_abc-123   → namespace (dict) du notebook      │
│   └─ notebook_def-456   → namespace (dict) du notebook      │
│   (au plus MAX_CONTEXTS = 10 ; inactif > 30 min → détruit)  │
│                                                             │
│   execute(code, contextId) :                                │
│     ns = getContextNamespace(contextId)  // null si absent  │
│     ns ? exec(code, ns, ns)              // notebook        │
│        : exec(code)                      // global Pyodide  │
└─────────────────────────────────────────────────────────────┘
```

¹ Ordres de grandeur, non vérifiés le 2026-12-08.

**Avantages** :

- 1 seule init Pyodide, peu importe le nombre de notebooks ouverts
- Variables persistent entre cellules d'un même notebook
- Cancel/timeout par execution, pas par contexte
- `resetKernel()` (côté `NotebookExecutor`, message `reset-context`) recrée juste le namespace, pas Pyodide

→ Voir [progress/python-worker-multicontext.md](../../archive/python-progress/python-worker-multicontext.md)

### Technology Choices

> Les listes « Why … » ci-dessous sont des justifications de conception, non confrontables au code (non vérifié le 2026-12-08).

#### Why Pyodide?

- **Full CPython**: Real Python 3.12 (Pyodide 0.26.2, `PYODIDE_CONFIG.CDN_URL`), not a subset
- **Scientific stack**: NumPy, Matplotlib, SymPy work out of the box
- **No server**: Everything runs client-side
- **WebAssembly**: Near-native performance for computation

#### Why Web Worker?

- **Non-blocking**: Python execution doesn't freeze the UI
- **Timeout handling**: l'interface reprend la main au bout du délai (30 s ; le worker n'est pas tué, une boucle infinie y continue jusqu'à la fermeture de la page)
- **Memory isolation**: Python memory separate from main thread
- **Clean messaging**: Structured postMessage communication

#### Why CodeMirror 6?

- **Modern architecture**: Modular, tree-shakeable
- **Excellent Python support**: Syntax highlighting, indentation
- **Extensible**: Custom autocompletion integration
- **Performance**: Virtual rendering for large files

_Vérifié le 2026-12-08._

## Data Flow

### Bidirectional Communication

```
┌─────────────────────────────────────────────────────────────────┐
│                        MAIN THREAD                              │
│                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────────┐  │
│  │   Editor    │◄──►│   Store     │◄──►│      Output         │  │
│  │ (CodeMirror)│    │ (pythonStore)│    │   (Results)         │  │
│  └─────────────┘    └──────┬──────┘    └─────────────────────┘  │
│                            │                                    │
│                            │ postMessage                        │
└────────────────────────────┼────────────────────────────────────┘
                             │
                     ┌───────▼───────┐
                     │  MessagePort  │
                     └───────┬───────┘
                             │
┌────────────────────────────┼────────────────────────────────────┐
│                            │                                    │
│                     WEB WORKER                                  │
│                                                                 │
│  ┌─────────────────────────▼─────────────────────────────────┐  │
│  │                   Message Handler                          │  │
│  │   toWorkerMessageSchema.safeParse(event.data)              │  │
│  │   switch(message.type) {                                   │  │
│  │     case 'init': initializePyodide()                       │  │
│  │     case 'execute': executeCode()                          │  │
│  │     case 'cancel': cancelExecution()                       │  │
│  │     case 'autocomplete': handleAutocomplete()              │  │
│  │     ... contextes, validation, debugger                    │  │
│  │   }                                                        │  │
│  └─────────────────────────┬─────────────────────────────────┘  │
│                            │                                    │
│  ┌─────────────────────────▼─────────────────────────────────┐  │
│  │                      Pyodide                               │  │
│  │   ┌─────────┐ ┌─────────────┐ ┌─────────────┐             │  │
│  │   │  NumPy  │ │ Matplotlib  │ │   SymPy     │             │  │
│  │   └─────────┘ └─────────────┘ └─────────────┘             │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Message Types

> Définitions complètes dans `src/lib/shared/python/types.ts` (schémas Zod dans `src/lib/shared/python/worker/messages.ts`). Tableau récapitulatif et détails dans [`worker.md § Protocole de messages`](worker.md#protocole-de-messages).

#### Main Thread → Worker

```typescript
type ToWorkerMessage =
	// Initialisation et exécution
	| { type: 'init' }
	| { type: 'execute'; code: string; id: string; contextId?: string }
	| { type: 'cancel'; id: string }
	| { type: 'autocomplete'; code: string; cursor: number; id: string; contextId?: string }
	// Multi-context (notebook)
	| { type: 'create-context'; contextId: string; persistent: boolean }
	| { type: 'destroy-context'; contextId: string }
	| { type: 'reset-context'; contextId: string }
	// Validation
	| { type: 'validate'; code: string; config: ValidationConfig; id: string }
	| { type: 'validate-exercise'; code: string; config: ExerciseValidationConfig; id: string }
	// Debugger
	| { type: 'debug-start'; code: string; id: string; breakpoints: WorkerBreakpoint[] }
	| { type: 'debug-step'; id: string; action: DebugStepAction }
	| { type: 'debug-stop'; id: string };
```

#### Worker → Main Thread

```typescript
type FromWorkerMessage =
	// Loading
	| { type: 'loading-progress'; percent: number; stage: string }
	| { type: 'pyodide-ready' }
	| { type: 'packages-loading'; packages: string[]; id: string }
	| { type: 'packages-loaded'; packages: string[]; id: string }
	// Output
	| { type: 'stdout'; data: string; id: string }
	| { type: 'stderr'; data: string; id: string }
	| { type: 'plot'; imageData: string; id: string } // Matplotlib PNG base64
	| { type: 'plotly'; jsonSpec: string; id: string } // Plotly JSON spec
	| { type: 'atelier-lists'; lists: PythonListReport[]; id: string } // « Ouvrir dans l'atelier »
	| { type: 'latex'; latex: string; id: string } // SymPy LaTeX
	// Exécution
	| { type: 'error'; message: string; line?: number; id: string }
	| { type: 'complete'; id: string; duration: number }
	| { type: 'timeout'; id: string }
	| { type: 'autocomplete-result'; completions: CompletionItem[]; id: string }
	// Multi-context acks
	| { type: 'context-created'; contextId: string }
	| { type: 'context-destroyed'; contextId: string }
	| { type: 'context-reset'; contextId: string }
	// Validation
	| { type: 'validation-result'; result: ValidationResult; id: string }
	| { type: 'validation-exercise-result'; result: ExerciseValidationResult; id: string }
	// Debugger
	| { type: 'debug-snapshot'; id: string; snapshot: DebugSnapshot }
	| { type: 'debug-paused'; id: string; reason: DebugPauseReason }
	| { type: 'debug-finished'; id: string; duration: number };
```

Total : **12 types entrants**, **22 types sortants** — discriminés par `type`, validés Zod aux deux extrémités (`toWorkerMessageSchema` dans le worker, `fromWorkerMessageSchema` dans `BasePythonExecutor`). Un message invalide est ignoré (`console.error` / `console.warn`).

### Execution ID System

Every execution has a unique ID (généré par `BasePythonExecutor.execute`) to prevent race conditions:

```typescript
const executionId = `exec-${Date.now()}-${Math.random().toString(36).slice(2)}`;
```

This ensures:

- Messages from old executions are ignored (`message.id === currentExecutionId`)
- Cancellation targets the correct execution
- Timeout handling is precise

_Vérifié le 2026-12-08._

## Component Architecture

### Hierarchy

```
src/routes/(public)/python/+page.svelte
│
└── PythonPlayground.svelte (container)
    │
    ├── PythonToolbar.svelte
    │   └── Action buttons with event handlers
    │
    ├── DebugToolbar + DebugPanel (components/python/debug/, en mode debug)
    │
    ├── PythonEditor.svelte
    │   ├── CodeMirror 6 instance (textarea de repli si le chargement échoue)
    │   ├── Error line highlighting
    │   └── Autocompletion integration
    │
    ├── PythonSplitter.svelte (desktop only)
    │   └── Draggable resize handle
    │
    ├── PythonOutput.svelte
    │   ├── stdout display
    │   ├── stderr display (with pedagogic messages)
    │   ├── Plot display (matplotlib PNG, with download) + Plotly
    │   └── LaTeX display (MathLive)
    │
    ├── PythonToAtelier.svelte (« Ouvrir dans l'atelier »)
    └── dialogues : PythonSaveDialog, PythonFileManager, PythonMigrationPrompt, PythonSettings
```

### Props Flow

```
                    pythonStore (singleton)
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌──────────────┐ ┌──────────┐ ┌────────────┐
    │ Toolbar      │ │ Editor   │ │ Output     │
    │              │ │          │ │            │
    │ canExecute   │ │ value    │ │ stdout     │
    │ isExecuting  │ │ errorLine│ │ stderr     │
    │ isModified   │ │ fontSize │ │ plotData   │
    │ fontSize     │ │ theme    │ │ latexOutput│
    └──────────────┘ └──────────┘ └────────────┘
    (extrait : chaque composant reçoit aussi d'autres props)
```

_Vérifié le 2026-12-08._

## State Management

### Store Class (Svelte 5 Runes)

`PythonPlaygroundStore` (`src/lib/stores/pythonPlayground.svelte.ts`) **enveloppe** un `PlaygroundExecutor` : l'état d'exécution (`state`, `stdout`, `stderr`, `plotData`, `latexOutput`, `errorLine`, `isReady`, `isExecuting`, `isLoading`, `hasOutput`…) est porté par `BasePythonExecutor` (runes) et relayé par des getters ; le store ajoute `code`, `fontSize`, `editorTheme`, la sauvegarde locale / cloud et le partage par URL (détail dans [store.md](store.md)).

```typescript
class PythonPlaygroundStore {
	private _executor = new PlaygroundExecutor();

	// État d'exécution relayé par getters (state, stdout, stderr, plotData, errorLine…)
	get state() {
		return this._executor.state;
	}

	// État propre au playground
	code = $state(DEFAULT_CODE);
	fontSize = $state(DEFAULT_FONT_SIZE);
	editorTheme = $state<EditorTheme>(DEFAULT_THEME);
	isModified = $derived(this.code !== this._lastSavedCode);
}

export const pythonStore = new PythonPlaygroundStore();
```

### State Transitions

```
initial ──initPyodide()──► loading-pyodide
                               │
                               ▼
                         loading-packages
                               │
                               ▼
ready ◄─────complete/error/timeout/cancel── executing
  │                                        ▲
  └────────────execute()───────────────────┘
```

Les six états (`ExecutorState`) : `initial | loading-pyodide | loading-packages | ready | executing | error`. `error` vient d'un échec de chargement ou d'une erreur du worker (`onerror`) ; `loading-packages` est posé par `loading-progress` entre 20 % et 100 %.

_Vérifié le 2026-12-08._

## Error Handling

### Layer 1: Worker Errors

```typescript
// BasePythonExecutor.initPyodide()
this.worker.onerror = (event: ErrorEvent) => {
	this.state = 'error';
	this.stderr = `Erreur du worker: ${event.message}`;
	// + nettoyage du timeout et de l'exécution courante
};
```

### Layer 2: Python Errors

```python
def _chiphre_reformat_exception():
    """Extract concise error message from Python traceback."""
    # Returns: File "<exec>", line 5 (retour à la ligne) NameError: name 'x' is not defined
```

Le worker en tire aussi le numéro de ligne (`extractLineNumber`) envoyé dans le message `error`.

### Layer 3: Timeout Protection

```typescript
// Main thread timeout (backup), BasePythonExecutor.execute()
this.executionTimeout = setTimeout(() => {
	this.stderr = "Delai d'execution depasse (30 secondes)";
	this.state = 'ready';
	this.postToWorker({ type: 'cancel', id: executionId });
}, PYODIDE_CONFIG.TIMEOUT_MS + TIMEOUT_BUFFER_MS); // 30 s + 5 s

// Worker timeout (primary), executeCode()
executionTimeout = setTimeout(() => {
	postMessage({ type: 'timeout', id });
}, PYODIDE_CONFIG.TIMEOUT_MS);
```

Le `setTimeout` du worker ne peut pas se déclencher tant que le Python exécuté bloque le worker (boucle infinie) : c'est alors le délai de repli du thread principal qui rend la main à l'interface. Aucun des deux ne tue le worker.

### Layer 4: Pedagogic Messages

Dans `PythonOutput.svelte` (affichés si `showPedagogicErrors`) :

```typescript
const ERROR_TRANSLATIONS = {
	syntaxError: {
		pattern: /SyntaxError:\s*(.+)/i,
		message: 'Erreur de syntaxe : vérifiez la ponctuation...'
	},
	nameError: {
		pattern: /NameError:\s*name\s+'([^']+)'\s+is not defined/i,
		message: "Variable non définie : '$1' n'existe pas..."
	}
	// ... 11 more error types
};
```

_Vérifié le 2026-12-08._

## URL Sharing System

### Compression

Uses LZ-String for efficient URL-safe compression (`PythonPlaygroundStore`) :

```typescript
import LZString from 'lz-string';

generateShareUrl(): string {
  const compressed = LZString.compressToEncodedURIComponent(this.code);
  if (compressed.length > 2000) {
    throw new Error('Le code est trop long pour être partagé via URL');
  }
  const url = new URL(window.location.href);
  url.searchParams.set('code', compressed);
  return url.toString();
}

loadFromUrl(url: URL): boolean {
  const codeParam = url.searchParams.get('code');
  const decompressed = LZString.decompressFromEncodedURIComponent(codeParam);
  // refuse (return false) un résultat vide ; sinon fixe `code` et `_lastSavedCode`
  this.code = decompressed;
  return true;
}
```

La page `/python` lit `?code=` (et `?file=` pour un fichier du cloud) au montage ; si l'élève a déjà du code à lui (`hasOwnCode()`), elle lui demande avant de le remplacer.

### URL Structure

```
https://chiph.re/python?code=NobwRAxg9gJgpmAXGA9CgBAFQBYEsDO...
                          └─────────────────────────────────────┘
                               LZ-String compressed Python code
```

_Vérifié le 2026-12-08._

## Autocompletion System

### Flow

```
1. User types in editor
       │
2. CodeMirror calls pythonCompletions() (aucune complétion après un « # » de la ligne)
       │
3. Match word before cursor: /[\w.]+/
       │
4. Debounce 150ms (BasePythonExecutor.requestCompletion)
       │
5. Send to worker: { type: 'autocomplete', code, cursor, id, contextId? }
   (sans réponse sous 500 ms : liste vide)
       │
6. Worker: Python introspection (_chiphre_get_completions)
   - For "np.": dir(np) + getattr() for types
   - For "pri": namespace (contexte du notebook, sinon globals()) + builtins + keywords
       │
7. Return completions with types (50 au plus, noms en « _ » exclus)
       │
8. Map to CodeMirror format
```

### Python Introspection

```python
def _chiphre_get_completions(code, cursor_pos):
    """Get completions at cursor position."""

    # For "np.lin" → complete np attributes starting with "lin"
    # (navigation par getattr depuis le namespace : jamais d'eval)
    if '.' in word:
        obj = ns.get(parts[0])
        for part in parts[1:-1]:
            obj = getattr(obj, part)
        return [
            {'label': attr, 'type': get_type(getattr(obj, attr))}
            for attr in dir(obj)
            if attr.startswith(prefix) and not attr.startswith('_')
        ][:MAX_COMPLETIONS]

    # For "prin" → complete from namespace + builtins + keywords
    else:
        return [
            {'label': name, 'type': get_type(ns.get(name))}
            for name in all_names
            if name.startswith(prefix) and not name.startswith('_')
        ][:MAX_COMPLETIONS]  # + mots-clés
```

_Vérifié le 2026-12-08._

## Responsive Design

### Breakpoints

```css
/* Mobile (< lg) */
flex-direction: column;
/* Editor on top, Output below */

/* Desktop (>= lg) */
flex-direction: row;
/* Editor left, Splitter, Output right */
```

### Splitter Constraints

```typescript
const MIN_WIDTH = 20; // Left panel minimum 20%
const MAX_WIDTH = 80; // Left panel maximum 80%
const DEFAULT_WIDTH = 50;
```

_Vérifié le 2026-12-08._

## Memory Management

### Worker Cleanup

```python
def _chiphre_cleanup_matplotlib():
    """Clean up matplotlib figures."""
    plt.close('all')  # Close matplotlib figures

# puis, dans executeCode (succès comme erreur) : gc.collect()  # Force garbage collection
```

Le `_chiphre_cleanup_matplotlib()` n'est appelé que si matplotlib a été chargé.

### Main Thread Cleanup

```typescript
// BasePythonExecutor
destroy(): void {
  this.worker?.terminate();
  this.clearExecutionTimeout();
  // Reject pending autocomplete requests (idem pour les validations d'exercice)
  for (const [, pending] of this.pendingCompletions) {
    pending.reject(new Error('Worker destroyed'));
  }
  // + état remis à 'initial', session de debug oubliée
}
```

_Vérifié le 2026-12-08._

## Loading Stages

### Initial Pyodide Load

```typescript
// src/lib/shared/python/config.ts
const LOADING_STAGES = [
	{ percent: 0, stage: 'Initialisation...' },
	{ percent: 50, stage: 'Telechargement de Python...' },
	{ percent: 100, stage: 'Pret !' }
];
```

### Lazy Package Loading

When code imports numpy, matplotlib, or sympy:

```typescript
// Sent to main thread (avec l'id de l'exécution)
{ type: 'packages-loading', packages: ['numpy'], id }
// After loading
{ type: 'packages-loaded', packages: ['numpy'], id }
```

Le worker détecte les imports (`find_imports`), écarte la bibliothèque standard et les paquets déjà chargés (`loadedPackages`), puis `loadPackagesFromImports`. Packages are cached after first load (no re-download on subsequent executions).

### Plotly Loading

Plotly.js is loaded from CDN on-demand when a `plotly` message sets `plotlyData` (`PythonOutput.svelte`, et `CellOutputs.svelte` pour le notebook) :

```typescript
const PLOTLY_CDN = 'https://cdn.plot.ly/plotly-2.27.0.min.js'; // URL en dur dans le composant

// Loaded and cached in browser
// No additional messages - renders directly in component
```

_Vérifié le 2026-12-08._

## Zod Validation

All messages are validated with Zod schemas:

```typescript
// Worker → Main validation (src/lib/shared/python/worker/messages.ts)
const fromWorkerMessageSchema = z.discriminatedUnion('type', [
	loadingProgressMessageSchema,
	pyodideReadyMessageSchema,
	stdoutMessageSchema
	// ... more message types
]);

// In message handler (BasePythonExecutor)
const validation = fromWorkerMessageSchema.safeParse(event.data);
if (!validation.success) {
	console.warn('[BasePythonExecutor] Invalid worker message:', event.data, validation.error.issues);
	return;
}
```

_Vérifié le 2026-12-08._

## Locked Zones (exercices "fill-in-the-blanks")

Mode d'édition d'exercice où le teacher déclare des marqueurs `{{id | "default"}}` dans `starter_code`. L'éditeur élève rend ces zones surlignées + éditables, et **verrouille tout le reste**. Orthogonal aux 5 stratégies de validation (cumulable avec n'importe laquelle).

### Pipeline

```
       teacher écrit                      élève voit
   ┌────────────────────────┐        ┌─────────────────────────┐
   │ # à compléter          │        │ # à compléter           │
   │ x = {{val | "0"}}      │ ────► │ x = ▓0▓                 │   ← zone éditable surlignée
   │ print(x)               │        │ print(x)  ░░░░░░░░░░░░░ │   ← reste read-only
   └────────────────────────┘        └─────────────────────────┘
       template stocké en DB              reconstructCode()
                                          envoyé au worker
```

### Composants

| Pièce                                                                                     | Rôle                                                                                                             |
| ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `src/lib/utils/locked-zones.ts`                                                           | `parseTemplate`, `reconstructCode`, `renderDefaults` — utilitaires purs (38 tests)                               |
| `LockedPythonEditor.svelte`                                                               | CodeMirror 6 + `EditorState.transactionFilter` qui rejette tout insert hors zones (et tout `\n`), sauf undo/redo |
| `ExerciseForm.svelte` (preview)                                                           | Rendu live côté teacher (debounce 500 ms) + banner rouge si marqueurs malformés                                  |
| `createExerciseSchema` / `updateExerciseSchema` (`server/validation/python-exercises.ts`) | Server gate qui refuse les marqueurs malformés au save                                                           |

### Contraintes V1

- **Single-line uniquement** : `\n` rejeté par le filter (couvre 100 % des `# à compléter` actuels du corpus Bac : non vérifié le 2026-12-08).
- **Anti-bypass UI-only** : pas de validation serveur de la zone modifiée (le verdict d'un exercice Python n'est de toute façon pas re-vérifié côté serveur, [ADR 0010](../../adr/0010-pas-de-reverification-serveur-python.md)).
- **Stockage inline** : marqueurs dans `starter_code` (TEXT), aucun schéma DB additionnel.
- **Compatibilité** : exo sans marqueurs = `PythonEditor` classique (rétro-compat) ; marqueurs mal formés = édition libre côté élève (`python-exercises/[id]/+page.svelte`, mode dégradé).

### Hooks dans le worker

Le worker n'a **rien à savoir** des locked zones : il reçoit le code reconstruit (`reconstructCode(template, currentZones)`) exactement comme un code normal. Toute la logique est côté main thread.

_Vérifié le 2026-12-08._

---

## Notebook V2

Cinq ajouts ont été greffés sur le notebook (export PDF, présentation, modèles, checkpoints, tentatives) ; seuls les checkpoints passent par le worker Pyodide (`validate-exercise` avec `contextId`), aucun ne change l'executor pattern.

### Pipeline export PDF (Typst)

```
notebook.content.cells[]
       │
       ▼
generateNotebookPdf() refuse d'emblée un carnet d'ÉLÈVE ouvert par autrui (foreignStudentNotebook)
       │
       ▼
NotebookGenerator (src/lib/typst/generators/notebook-generator.ts)
       │   ├─ markdown cell → parseMarkdown(source) + generateTypst(ast, { includeSetup: false })  (UbuMark)
       │   ├─ code cell     → #ubu-code(raw(block:true, lang:"python", "<escaped>"))
       │   ├─ output stream → #raw block coloré (gray/red)
       │   ├─ output PNG    → #image("/notebook/cell-X/output-Y.png")
       │   └─ checkpoint    → #block ambré + spec mode + hint si includeHints
       │
       ▼
extractInlineImages(notebook) → Map<virtualPath, Uint8Array>
       │
       ▼
service.mapShadowBatch(map)
       │
       ▼
generatePdfFromTypst(() => typstContent)
       │   ├─ images externes du markdown téléchargées puis mappées
       │   ├─ service.compileWithPriority(typst, { format: 'pdf' })  (file du service Typst WASM)
       │   └─ resetShadow() au cleanup
       ▼
Uint8Array PDF → Blob + download
```

**Carnet d'élève lu par autrui** : l'export est refusé (`FOREIGN_NOTEBOOK_PDF_ERROR`) — son markdown passerait par Typst et ses images externes seraient téléchargées par le navigateur du lecteur.

**Sécurité d'injection** : `escapeTypstBrackets` sur tout contenu utilisateur interpolé dans un bloc `[...]` (titres, hints, error names). Code source dans `#raw(...)` plutôt qu'un fence markdown → pas de breakout via ` ``` `. `escapeRawTypst` escape `\` et `"` pour les string literals Typst.

**Ligne trop large** : `ubu-code` (`CODE_TYPST_DEFINITIONS`, partagé avec les fiches) replie la ligne d'une cellule de code ou d'un test en retrait, après une flèche grise « ↪ » ; les sorties gardent le repli de Typst → [ubumark.md](../ubumark.md) § « Ligne de code trop large ».

**Math** : le markdown passe par `parseMarkdown` + `generateTypst` d'UbuMark, qui gèrent les 4 syntaxes (`$..$`, `$$..$$`, `~..~`, `~~..~~` ; branche `node.syntax === 'custom'` du générateur Typst, sinon LaTeX via `convertLatexToTypstMath`) — partagé avec le pipeline worksheet, **0 duplication**.

→ Voir `src/lib/typst/notebook-pdf.ts` (wrapper) + `src/lib/typst/generators/notebook-generator.ts` (générateur) + [notebook-pdf-export-progress.md](../../archive/wip/notebook-pdf-export-progress.md).

_Vérifié le 2026-12-08._

### Mode présentation (UbuSlides)

Route `/python-notebook/[id]/present` (composant `NotebookPresentation.svelte`, sous `{#key notebookId}`) → mount d'une nouvelle `NotebookStore` (Pyodide isolé) + boucle sur cells qui mappe chaque type vers une slide.

```
<Deck config={{ scaleContent: false, ... }}>
  {#each cells as cell (cell.id)}
    {#if cell.type === 'markdown'} <UbuMarkSlide content={cell.source} />
    {:else if cell.type === 'code'} <Slide><NotebookCodeSlide ... /></Slide>
    {:else if cell.type === 'checkpoint'} <Slide><NotebookCheckpointSlide ... /></Slide>
    {/if}
  {/each}
</Deck>
```

`scaleContent: false` désactive le scaling 1920×1080 par défaut d'UbuSlides — la slide remplit le container avec scroll natif. Choix justifié par : live coding outputs imprévisibles, cellules code potentiellement longues, cohérence avec l'éditeur.

`notebook.previewMode = true` → skip du POST `/checkpoint-runs` (sinon RLS refuse pour le prof sur son propre notebook + on ne veut pas polluer le dashboard avec des essais de démo en classe).

Carnet d'ÉLÈVE ouvert par un autre (`foreignStudentNotebook`) : rendu restreint du markdown et des sorties, et `notebook.lockExecution()` avant le chargement — aucune exécution, aucun worker.

Navigation : `Deck` route ←/→ via `actions/keyboard.ts`, hash URL `#/N` via `navigation/hash.ts` (avec `replaceState` depuis `$app/navigation` pour ne pas faire warner SvelteKit), Esc remonté au `<svelte:window>` de la page (avec `e.defaultPrevented` guard pour ne pas conflicter avec le Deck overview).

→ Voir [notebook-presentation-progress.md](../../archive/wip/notebook-presentation-progress.md).

_Vérifié le 2026-12-08._

### Templates (clone + save-as)

Schéma : `python_notebooks += is_template boolean NOT NULL DEFAULT false + template_category text` (≤ 50 caractères) + index partiel `WHERE is_template = true`. Les policies RLS de lecture existantes couvrent tout, sans policy de lecture nouvelle ; seule une policy RESTRICTIVE `python_notebooks_public_par_le_prof_*` (migration `20261004213000_carnets_srs_acces.sql`) interdit à un élève de poser `is_template` (ou `is_public`) à `true`.

3 endpoints :

| Endpoint                                                | Action                                             |
| ------------------------------------------------------- | -------------------------------------------------- |
| `GET /api/python-notebook-templates`                    | Liste les modèles visibles (RLS), 403 students     |
| `POST /api/python-notebooks/from-template/[templateId]` | Clone, régénère cell IDs, défaut `is_public=false` |
| `POST /api/python-notebooks/[id]/save-as-template`      | CRÉE une copie marquée template (source intact)    |

Régénération des cell IDs au clone (et au save-as-template) via le même pattern `cell-${Date.now()}-${rand}` que le store. Outputs/execution_count/state wipés ; metadata `last_executed_source` strippé (sinon faux « modified » dot dans la gouttière). Le clone et le save-as-template sont limités à 50 carnets par auteur.

Défense en profondeur :

- La liste des modèles filtre `is_template = true` et laisse la RLS décider de la visibilité (le commentaire de l'endpoint parle d'un `.or(own | public)` qui n'existe pas dans la requête)
- `/api/python-notebooks/[id]/share` refuse `is_template = true` (cloner d'abord)
- `GET /api/python-notebooks` filtre `is_template = false` (templates n'apparaissent pas dans la liste classique)
- Le clone n'est possible que pour un modèle (`is_template`), jamais pour un carnet ordinaire (400)

→ Voir [notebook-templates-progress.md](../../archive/wip/notebook-templates-progress.md).

_Vérifié le 2026-12-08._

### Checkpoint cells

Cellules de vérification d'exercice intégrées au flux notebook. `NotebookStore.runCheckpoint` appelle `validateExercise('', config, contextId)` de `BasePythonExecutor` (la même brique que les exercices Python). 3 modes : `assert`, `unit_test`, `variable_check` — `CheckpointConfig` est un discriminated union.

Persistance via `python_notebook_checkpoint_runs` (PK `(notebook_id, user_id, cell_id)`, latest only, UPSERT `ON CONFLICT DO UPDATE`) ; un élève n'y écrit que sur un carnet qui lui est ASSIGNÉ (policies RESTRICTIVE `checkpoint_runs_carnet_assigne_*`). Dans sa copie d'un carnet assigné (V265), les verdicts vont au carnet d'origine : la page passe `checkpointNotebookId` (seulement à l'auteur de la copie), le store vise `checkpointTargetId` pour la lecture, l'enregistrement et l'indice révélé.

**Hint feature** : champ optionnel `hint?: string` sur la cellule (pas dans `checkpoint`, pour ne pas alourdir le payload de validation). Le compteur d'échecs `notebook.checkpointFailedAttempts: Record<cellId, number>` est volontairement **in-memory** — un reload remet à 0 (une réussite aussi), matche le framing « gagner l'indice ». L'indice apparaît à partir de 2 échecs (`HINT_THRESHOLD` de `CheckpointCell.svelte`).

**Bug postMessage important** : `cell.checkpoint.test_cases` / `expected_vars` sont des proxies `$state` Svelte 5. Le structured clone du Worker refuse les Proxy → `$state.snapshot(...)` est appliqué dans `checkpointConfigToValidationConfig` (`notebookStore.svelte.ts`) avant le post au worker. Sans ce fix : `[object Array] could not be cloned`.

→ Voir [notebook-checkpoints-progress.md](../../archive/wip/notebook-checkpoints-progress.md).

_Vérifié le 2026-12-18._

### Pipeline tentatives élève dashboard

Une fois les checkpoints utilisés en classe, le prof a besoin de distinguer « réussi du 1er coup » vs « 12 essais avec indice révélé ». Le pipeline ajoute 4 colonnes sticky à `python_notebook_checkpoint_runs` (`attempt_count`, `first_attempted_at`, `succeeded_at`, `hint_revealed`) + 2 fonctions SQL.

```
runCheckpoint()                               handleRevealHint()
       │                                              │
       ▼                                              ▼
POST /api/python-notebooks/[id]/                PATCH /api/python-notebooks/[id]/
     checkpoint-runs                                 checkpoint-runs/[cell_id]/hint-revealed
       │                                              │
       ▼                                              ▼
RPC upsert_checkpoint_run                       RPC mark_checkpoint_hint_revealed
  (SECURITY INVOKER → RLS s'applique)             (SECURITY INVOKER, idempotent)
       │
       ▼
INSERT INTO ... ON CONFLICT DO UPDATE SET
  status        = EXCLUDED.status,
  attempt_count = r.attempt_count + 1,
  succeeded_at  = COALESCE(r.succeeded_at, CASE WHEN passed THEN now() END),
  first_attempted_at = COALESCE(r.first_attempted_at, EXCLUDED.first_attempted_at)
```

**Pourquoi RPC plutôt que `.upsert()`** : PostgREST `.upsert()` ne peut pas exprimer `attempt_count = attempt_count + 1` dans la clause de résolution de conflit (l'arithmétique n'a de sens que côté SQL). Les fonctions sont `SECURITY INVOKER` → la session du caller reste utilisée, les policies RLS (`Students can upsert own checkpoint runs`, plus les `checkpoint_runs_carnet_assigne_*`) couvrent l'INSERT atomique.

**Compteur hybride** :

- DB-backed `attempt_count` → vrai total cross-session, affiché au prof
- In-memory `checkpointFailedAttempts` inchangé → seuil indice (reset au reload pour préserver « gagner l'indice »)

**Edge case `attempt_count = 0`** : si l'élève clique « Voir l'indice » avant tout `Vérifier` (l'UI normalement le bloque — il faut 2 échecs), la fonction `mark_checkpoint_hint_revealed` insère un placeholder `status = 'failed', attempt_count = 0`. Le dashboard détecte via `isPlaceholder(detail) === (attemptCount === 0)` et rend « Indice révélé sans essai » plutôt qu'un faux échec.

**Stats dashboard** :

- Élèves concernés / Ont commencé / Ont tout réussi / Taux de réussite (existants)
- **Essais moyens** sur checkpoints réussis (failing students never closed the loop, so they'd skew the average)
- **% Indices révélés** sur l'ensemble des runs
- Filtre **« Voir uniquement ceux qui ont galéré » > 5 essais**

→ Voir [notebook-attempts-dashboard-progress.md](../../archive/wip/notebook-attempts-dashboard-progress.md) ; le tableau de bord est `src/routes/(protected)/python-notebook/[id]/results/+page.svelte`.

_Vérifié le 2026-12-08._

---

## Pointeurs

- Vue d'ensemble fonctionnelle → [`README.md`](README.md)
- Worker (protocole + multi-context + validation) → [`worker.md`](worker.md)
- Executor pattern → [`executor-pattern.md`](executor-pattern.md)
- Store playground → [`store.md`](store.md)
- Composants Svelte → [`components.md`](components.md)
