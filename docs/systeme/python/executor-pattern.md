---
rubrique: outils
couvre:
  - 'src/lib/shared/python/execution/**'
verifie: 2026-12-08
---

## En clair

Une pièce interne, sans écran : la partie qui **lance le Python et lui parle** a été écrite une
seule fois, puis déclinée pour le Playground (les variables repartent de zéro à chaque
exécution) et pour les Notebooks (elles restent d'une cellule à l'autre). C'est ce qui a permis
d'ajouter les Notebooks et le mode Debug sans tout recopier (décembre 2025). Rien à faire pour
David. Vue d'ensemble : [Python](README.md).

# Python : la pièce qui lance le code

Documentation du pattern d'abstraction qui sépare la **gestion du worker Pyodide** des **concerns UI/persistance** dans l'écosystème Python d'UbuMaths.

_Revérifiée en entier le 2026-12-08 (`verifie:`)._

> Vue d'ensemble fonctionnelle → [`README.md`](README.md) · Worker → [`worker.md`](worker.md) · Store playground → [`store.md`](store.md)

---

## Pourquoi un pattern

Avant le refactor de décembre 2025, toute la logique worker + state vivait dans `PythonPlaygroundStore`. Pour ajouter le notebook (cellules avec namespace persistant) et le debugger (snapshots + step), il aurait fallu dupliquer le bootstrap Pyodide, le routage des messages et la gestion du timeout.

Le pattern résout ce problème en extrayant ce socle dans `BasePythonExecutor` (abstrait), avec deux concrétisations actuelles :

| Sous-classe          | `contextId`                | `persistent` | Consommateur                                                                                               |
| -------------------- | -------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------- |
| `PlaygroundExecutor` | `undefined`                | `false`      | `pythonStore`, `ExerciseForm`, page exercice, `python-case-runtime.svelte.ts` (cases Python des questions) |
| `NotebookExecutor`   | `'notebook_' + notebookId` | `true`       | `notebookStore` (une instance à la fois, recréée à l'ouverture d'un autre carnet)                          |

_Vérifié le 2026-12-08._

---

## Architecture

```
                ┌──────────────────────────────┐
                │     BasePythonExecutor       │  (abstract, ~970 lignes)
                │                              │
                │  • Worker lifecycle          │
                │  • Message routing (Zod)     │
                │  • Reactive state ($state)   │
                │  • Autocomplete (debounce)   │
                │  • Exercise validation       │
                │  • Debug session protocol    │
                └──────────────┬───────────────┘
                               │
              ┌────────────────┴────────────────┐
              │                                 │
   ┌──────────▼──────────┐           ┌──────────▼──────────┐
   │ PlaygroundExecutor  │           │   NotebookExecutor  │
   │                     │           │                     │
   │ getContextId()      │           │ getContextId()      │
   │   → undefined       │           │   → "notebook_<id>" │
   │                     │           │                     │
   │ Hooks debug         │           │ resetKernel(): clear│
   │   → debugStore      │           │   namespace via     │
   │ recordDebugSession  │           │   reset-context msg │
   └──────────┬──────────┘           └──────────┬──────────┘
              │                                 │
   ┌──────────▼──────────┐           ┌──────────▼──────────┐
   │ PythonPlaygroundStore│          │    notebookStore    │
   │                     │           │                     │
   │  + code / fontSize  │           │  + cells / outputs  │
   │  + localStorage     │           │  + execution queue  │
   │  + cloud files      │           │  + DB sync          │
   │  + URL sharing      │           │  + cell management  │
   │  + 12 thèmes        │           │  + autosave         │
   └─────────────────────┘           └─────────────────────┘
```

`PythonEditor.svelte` reçoit un `executor: CompletionProvider | null` (interface minimaliste : `requestCompletion`). Le playground passe `pythonStore`, le notebook passe `notebookStore` : chacun forwarde `requestCompletion` à son executor → autocomplétion **contexte-aware** (les variables du notebook A ne polluent pas le notebook B).

_Vérifié le 2026-12-08._

---

## API de `BasePythonExecutor`

**Localisation** : `src/lib/shared/python/execution/base-executor.svelte.ts`

### État réactif (Svelte 5 runes)

```typescript
state: ExecutorState           // 'initial'|'loading-pyodide'|'loading-packages'|'ready'|'executing'|'error'
loadingProgress: number        // 0-100
loadingStage: string
stdout, stderr: string
plotData, latexOutput, plotlyData: string | null
atelierLists: PythonListReport[] // « Ouvrir dans l'atelier » : message `atelier-lists` (worker.md)
errorLine: number | null
executionTime: number          // ms
packagesLoading, loadedPackages: string[]

// Derived
isReady, isExecuting, isLoading, hasError, hasOutput, isLoadingPackages: boolean
```

### Méthodes publiques

| Méthode                                      | Retour                              | Rôle                                                                                                                                                 |
| -------------------------------------------- | ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `initPyodide()`                              | `void`                              | Crée le worker via Vite URL, envoie `init`                                                                                                           |
| `execute(code)`                              | `void`                              | Sans effet si pas `ready` ou code vide ; génère un `id`, arme le watchdog `PYODIDE_CONFIG.TIMEOUT_MS` (30 s) + `TIMEOUT_BUFFER_MS`, envoie `execute` |
| `cancel()`                                   | `void`                              | Si une exécution est en cours : envoie `cancel` au worker, repasse `ready`, oublie l'`id` courant                                                    |
| `clearOutput()`                              | `void`                              | Vide stdout/stderr/plot/latex/plotly, `atelierLists`, `executionTime` et `errorLine`                                                                 |
| `requestCompletion(code, cursor)`            | `Promise<CompletionItem[]>`         | Debounce 150 ms, timeout 500 ms, cancel des requêtes en cours                                                                                        |
| `validateExercise(code, config, contextId?)` | `Promise<ExerciseValidationResult>` | N'altère **pas** l'état réactif ; runs en parallèle d'un `execute`                                                                                   |
| `startDebugSession(code, breakpoints)`       | `void`                              | Démarre une session debug (sans effet si pas `ready` ou code vide)                                                                                   |
| `debugStep(action)`                          | `void`                              | Step Into / Over / Out / Continue / Stop                                                                                                             |
| `stopDebugSession()`                         | `void`                              | Termine la session debug                                                                                                                             |
| `isDebugSessionActive()`                     | `boolean`                           |                                                                                                                                                      |
| `getDebugExecutionId()`                      | `string \| null`                    |                                                                                                                                                      |
| `destroy()`                                  | `void`                              | Termine le worker, reject toutes les promesses pending                                                                                               |

### Méthodes abstraites (sous-classe DOIT implémenter)

| Méthode                                       | Rôle                                                                   |
| --------------------------------------------- | ---------------------------------------------------------------------- |
| `getContextId(): string \| undefined`         | `undefined` → namespace éphémère ; string → namespace persistant nommé |
| `onExecutionComplete(duration: number): void` | Hook fin OK                                                            |
| `onExecutionError(message, line?): void`      | Hook erreur d'exécution                                                |

### Hooks (sous-classe PEUT overrider)

| Hook                        | Quand                                                                 | Default |
| --------------------------- | --------------------------------------------------------------------- | ------- |
| `onPyodideReady()`          | Message `pyodide-ready` reçu (`NotebookExecutor` y crée son contexte) | no-op   |
| `onDebugSnapshot(snapshot)` | Snapshot reçu du worker                                               | no-op   |
| `onDebugPaused(reason)`     | Pause atteinte (`breakpoint`, `step`, `exception`, `start`)           | no-op   |
| `onDebugFinished(duration)` | Session debug terminée                                                | no-op   |

### Constantes internes

```typescript
TIMEOUT_BUFFER_MS = 5000; // Watchdog main = PYODIDE_CONFIG.TIMEOUT_MS + buffer
DEFAULT_EXERCISE_TIMEOUT_MS = 5000; // Si config.timeout_ms omis
AUTOCOMPLETE_TIMEOUT_MS = 500;
AUTOCOMPLETE_DEBOUNCE_MS = 150;
```

_Vérifié le 2026-12-08._

---

## `PlaygroundExecutor`

**Localisation** : `src/lib/shared/python/execution/playground-executor.svelte.ts`

Implémentation pour exécution isolée (pas de contexte nommé : `contextId` absent, le worker exécute alors le code dans l'espace global de Pyodide — cf. [`worker.md`](worker.md)).

```typescript
export class PlaygroundExecutor extends BasePythonExecutor {
	getContextId(): string | undefined {
		return undefined;
	}

	protected onExecutionComplete(_duration: number): void {}
	protected onExecutionError(_message: string, _line?: number): void {}

	// Debug snapshots routés vers debugStore (consommé par le DebugPanel UI)
	protected onDebugSnapshot(snapshot: DebugSnapshot): void {
		debugStore.pushSnapshot(snapshot);
	}
	protected onDebugPaused(reason: DebugPauseReason): void {
		/* enregistrement : pas d'arrêt, `debugStep('step')` ; sinon debugStore.pauseSession(reason, ligne) */
	}
	protected onDebugFinished(_duration: number): void {
		/* debugStore.finishSession() (ou fin d'enregistrement) */
	}

	/** « Exécuter & enregistrer » : trace complète, sans point d'arrêt, rejouable ensuite */
	recordDebugSession(code: string): void {
		/* … */
	}
}
```

`recordDebugSession` réutilise le protocole debug : il enchaîne `debugStep('step')` à chaque pause jusqu'à `debug-finished` ou jusqu'à ce que `debugStore.isTraceFull` (budget de pas) soit atteint, puis place le curseur sur le pas 0.

Consommateurs :

- **`PythonPlaygroundStore`** (singleton) — wrappe l'executor pour le playground
- **`python-case-runtime.svelte.ts`** — un seul `PlaygroundExecutor` pour toutes les cases Python des questions
- **`ExerciseForm.svelte`** — instancie son propre `PlaygroundExecutor` pour le bouton "Vérifier" sans interférer avec le store global
- **Page exercice élève** (`/python-exercises/[id]/+page.svelte`) — idem

_Vérifié le 2026-12-08._

---

## `NotebookExecutor`

**Localisation** : `src/lib/shared/python/execution/notebook-executor.svelte.ts`

Implémentation pour exécution persistante. Une instance par notebook ouvert (cycle de vie aligné sur le composant `NotebookView`).

```typescript
export class NotebookExecutor extends BasePythonExecutor {
	private notebookContextId: string;
	private notebookId: string;

	constructor(notebookId: string) {
		super();
		this.notebookId = notebookId;
		this.notebookContextId = `notebook_${notebookId}`;
	}

	getContextId(): string {
		return this.notebookContextId;
	}

	/** Sans effet si pas `ready` ; envoie `reset-context` (namespace vidé sans détruire le contexte) et vide les sorties */
	resetKernel(): void {
		/* postMessage reset-context + clearOutput() */
	}

	/** Dès `pyodide-ready` (hook `onPyodideReady`) : `create-context` (idempotent) ; à rappeler par le store après le balayage des contextes inactifs (`CONTEXT_CONFIG.IDLE_TIMEOUT_MS`) */
	ensureContext(): void {
		/* postMessage create-context, persistent: true */
	}

	/** Envoie `destroy-context` avant d'appeler `super.destroy()` */
	override destroy(): void {
		/* … */
	}

	getNotebookId(): string {
		return this.notebookId;
	}
	getFullContextId(): string {
		return this.notebookContextId;
	}

	protected onExecutionComplete(_duration: number): void {
		/* notebookStore update */
	}
	protected onExecutionError(_message: string, _line?: number): void {
		/* notebookStore update */
	}
}
```

Le notebook a sa propre file d'attente de cellules (gérée par `notebookStore`) : un `execute` par cellule, séquentiel, dans le **même contexte**. Les variables d'une cellule restent visibles pour les suivantes.

_Vérifié le 2026-12-08._

---

## Composition côté store (pas d'héritage)

`PythonPlaygroundStore` **wrappe** son executor au lieu d'en hériter :

```typescript
class PythonPlaygroundStore {
	private _executor = new PlaygroundExecutor();

	// Forward state via getters (préserve la réactivité Svelte)
	get state() {
		return this._executor.state;
	}
	get stdout() {
		return this._executor.stdout;
	}
	get isReady() {
		return this._executor.isReady;
	}
	// … 16 autres getters (loadingProgress, executionTime, isReady, hasOutput, …)

	// Forward methods avec un peu de logique métier
	execute(): void {
		this._executor.execute(this.code);
	}
	cancel(): void {
		this._executor.cancel();
	}

	// Couche playground-specific (pas dans l'executor)
	code = $state(DEFAULT_CODE);
	editorTheme = $state<EditorTheme>('default');
	currentFile = $state<PythonFile | null>(null);
	saveToCloud() {
		/* … */
	}
	generateShareUrl() {
		/* LZ-String → URL */
	}
}
```

`notebookStore` suit le même pattern avec son `NotebookExecutor`.

### Pourquoi composition et pas héritage ?

1. **Séparation des concerns** — l'executor sait exécuter du Python ; le store gère UI, localStorage, cloud, URL. Mélanger les deux interdit de tester l'executor en isolation.
2. **Multiples executors par store** — théoriquement possible (par ex. `ExerciseForm` instancie un `PlaygroundExecutor` dédié, indépendant du singleton `pythonStore`).
3. **Pas de conflit Svelte 5 runes** — un seul `class` avec runes, pas de méta-classe ambiguë.

_Vérifié le 2026-12-08._

---

## `CompletionProvider` : interface mince pour découpler l'éditeur

`PythonEditor.svelte` ne veut surtout pas dépendre du singleton `pythonStore` (le notebook a besoin de **son** executor pour l'auto-complétion contexte-aware). On a donc extrait une interface minimaliste :

```typescript
// src/lib/shared/python/types.ts
export interface CompletionProvider {
	requestCompletion(code: string, cursor: number): Promise<CompletionItem[]>;
}
```

`BasePythonExecutor` l'implémente naturellement. `PythonPlaygroundStore` et `notebookStore` aussi (ils forwardent à leur executor). `PythonEditor` accepte un prop `executor?: CompletionProvider | null` et fait un fallback sur `pythonStore` :

```typescript
const provider = executor ?? pythonStore;
const completions = await provider.requestCompletion(code, pos);
```

Côté playground :

```svelte
<PythonEditor bind:value={pythonStore.editorCode} executor={pythonStore} … />
```

Côté notebook (par cellule) :

```svelte
<PythonEditor bind:value={cell.source} executor={notebook} … />
<!-- dans CodeCell.svelte ; `notebook` = notebookStore -->
```

→ Chaque notebook autocomplete contre son propre namespace, sans pollution croisée. Les cases Python des questions passent un `NO_COMPLETION` (pas d'autocomplétion).

_Vérifié le 2026-12-08._

---

## Flux d'exécution end-to-end

```
1. composant Svelte appelle    pythonStore.execute()
2. store forwarde              this._executor.execute(this.code)
3. executor génère un id, état → 'executing', arme le watchdog (30 s + 5 s de marge ; le worker a le sien à 30 s)
4. executor postMessage        { type: 'execute', code, id, contextId: undefined }
5. worker reçoit, route au handler 'execute'
6. worker lazy-loads imports   → postMessage { type: 'packages-loading', … }
7. executor reçoit             → packagesLoading = […], loadingStage updated
8. worker exécute le code dans l'espace global de Pyodide (pas de contexte nommé)
9. worker postMessage          stdout / latex / plot / plotly au fur et à mesure
10. executor accumule          this.stdout += …, plotData = …, etc.
11. worker postMessage         { type: 'complete', duration }
12. executor état → 'ready', appelle onExecutionComplete(duration)
13. PlaygroundExecutor.onExecutionComplete = no-op
14. composant Svelte voit pythonStore.state === 'ready' (réactivité)
```

Les messages `error` / `timeout` suivent le même cycle avec `onExecutionError` (un `error` sans `id` pendant le chargement met l'état en `error` et n'appelle pas le hook). Un `timeout` (ou le watchdog main-side) arrête en plus le worker et en relance un neuf (`stopRunawayExecution` → `restartWorker`, V262) : l'état repasse par `loading-pyodide`, `stderr` garde le message d'arrêt.

_Vérifié le 2026-12-08._

---

## Validation d'exercice : un cas particulier

`validateExercise(code, config)` est délibérément **isolée du flux réactif** :

```typescript
const result = await executor.validateExercise(code, {   // executor = instance de PlaygroundExecutor
  ast_requirements: [{ type: 'uses_loop', message: 'Use a loop' }],
  behavior: { kind: 'unit_test', function_name: 'sum_n', test_cases: [...] }
});
```

- N'altère pas `stdout` / `stderr` / `state` du store (l'élève peut continuer à voir sa dernière exécution `Run`).
- Tourne **en parallèle** d'un `execute` actif si besoin (ids distincts, worker mono-thread).
- Sans `contextId`, le namespace de validation est éphémère, créé pour la durée du `validateExercise` puis détruit (anti-contamination). Avec `contextId` (checkpoint de notebook, `notebookStore`), la validation emprunte le namespace persistant du contexte (non détruit, code non ré-exécuté) ; contexte introuvable → résultat `valid: false`.
- La promesse rejette seulement si Pyodide n'est pas prêt, en cas de timeout (`timeout_ms` + `TIMEOUT_BUFFER_MS`, suspendu pendant un chargement de paquets) ou worker détruit ou relancé ; un test échoué résout avec `valid: false`. Au timeout, le worker est relancé (`restartWorker`, V262).

Utilisée par `ExerciseForm` (bouton "Vérifier"), par la page exercice (`/python-exercises/[id]`, "Vérifier" + "Soumettre") et par `notebookStore` (cellules checkpoint).

### Imports : jamais de valeur depuis le barrel

`base-executor.svelte.ts` importe ses **valeurs** (`PYODIDE_CONFIG`, `fromWorkerMessageSchema`) de
leurs fichiers (`../config`, `../worker/messages`), jamais du barrel `#lib/shared/python/index.ts` : le
barrel ré-exporte `PlaygroundExecutor` et `NotebookExecutor`, qui étendent `BasePythonExecutor`.
Quand un module chargeait l'exécuteur par son fichier (cas de Blockly à l'origine, cf.
[blockly.md](../blockly.md)), le cycle évaluait `extends BasePythonExecutor` avant la classe. Les
imports `type` restent libres. Test : `execution/__tests__/import-direct.test.ts`.

_Vérifié le 2026-12-08._

---

## Tests

```bash
# Lifecycle de l'executor (init, execute, cancel, destroy, autocomplete)
pnpm test:client src/lib/shared/python/execution/__tests__/base-executor.svelte.test.ts             # 14 tests

# Validation d'exercice avec Pyodide réel (lent ; durée non vérifiée le 2026-12-08)
pnpm test:client src/lib/shared/python/execution/__tests__/exercise-validation-real.svelte.test.ts  # 58 tests

# Autres : atelier-lists-real, checkpoint-validation-real, debug-record-real, import-direct (même dossier)
```

L'executor abstrait est testé via une `TestExecutor` minimal qui implémente les 4 méthodes abstraites et enregistre les durées et erreurs reçues par les hooks.

_Vérifié le 2026-12-08._

---

## Décisions de design (historique)

### Abstract class plutôt qu'interface

- **Implémentation partagée** — la logique worker/timeout/messages est identique entre playground et notebook.
- **Runes Svelte 5** — `$state` et `$derived` doivent vivre dans une **classe** pour rester réactifs ; une interface ne suffirait pas.
- **Type safety** — `abstract` impose au TypeScript de vérifier que les sous-classes implémentent.

### Getters pour le forwarding d'état (store → executor)

- **Réactivité préservée** — un getter `get stdout() { return this._executor.stdout; }` reste réactif côté consommateur Svelte.
- **Protection en lecture seule** — les consommateurs du store ne peuvent pas accidentellement muter l'état de l'executor.
- **API stable** — la surface publique de `pythonStore` est inchangée par rapport à avant le refactor (non vérifié le 2026-12-08).

### Pas de système d'événements

On aurait pu utiliser `EventEmitter` ou pub/sub pour les hooks. On a préféré les méthodes virtuelles classiques :

- moins de boilerplate (pas de subscribe/unsubscribe à gérer dans `destroy()`)
- typage natif des hooks (signatures dans la classe abstraite)
- ordre d'exécution déterministe (overrides synchrones)

_Vérifié le 2026-12-08._

---

## Pointeurs

- Worker (l'autre côté du fil) → [`worker.md`](worker.md)
- Store playground (consommateur principal) → [`store.md`](store.md)
- Composants Svelte → [`components.md`](components.md)
- Vue d'ensemble fonctionnelle → [`README.md`](README.md)
- Refactor d'origine (Dec 2025) → [`progress/python-executor-pattern.md`](../../archive/python-progress/python-executor-pattern.md)
- Worker multi-context → [`progress/python-worker-multicontext.md`](../../archive/python-progress/python-worker-multicontext.md)
