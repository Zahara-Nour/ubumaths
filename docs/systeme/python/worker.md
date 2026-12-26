---
rubrique: outils
couvre:
  - 'src/lib/shared/python/{config,index}.ts'
  - 'src/lib/shared/python/{worker,validation,validation-core,debug}/**'
  - src/lib/workers/pyodide.worker.ts
verifie: 2026-12-08
---

## En clair

Le **moteur qui exécute le Python**, à part de la page : il charge Python, puis NumPy ou
Matplotlib seulement quand le code les importe, exécute le code (arrêt au bout de 30 secondes),
vérifie les réponses des exercices, et enregistre l'exécution pour le mode Debug. Il n'a pas accès
à la page. Rien à faire pour David : c'est le mode d'emploi pour qui modifie ce
moteur. Vue d'ensemble : [Python](README.md).

# Python : le moteur qui exécute le code

Revérifiée en entier le 2026-12-08 (`verifie:`).

Documentation technique de `src/lib/workers/pyodide.worker.ts` (≈ 2 450 lignes), le Web Worker qui exécute tout le Python d'UbuMaths.

> Le worker est utilisé par 4 chemins distincts (playground, notebook, exercices, debugger). Pour la vue d'ensemble, voir [README.md](README.md) ; pour le pattern d'abstraction côté main thread, voir [`BasePythonExecutor`](#executor-pattern-côté-main-thread).

_Vérifié le 2026-12-08._

---

## Localisation et schema commun

```
src/lib/workers/pyodide.worker.ts        # Le worker (entry Vite)
src/lib/shared/python/                   # Code partagé worker ↔ main
  ├── config.ts                          # PYODIDE_CONFIG, LOADING_STAGES, CONTEXT_CONFIG, ERROR_MESSAGES
  ├── types.ts                           # ToWorkerMessage, FromWorkerMessage, etc.
  ├── index.ts                           # Re-exports + Zod schemas
  ├── execution/                         # BasePythonExecutor, PlaygroundExecutor, NotebookExecutor
  ├── validation/                        # output-compare, variable-compare, schemas Zod
  ├── validation-core/                   # Validation d'exercice agnostique du runtime (voir § Validation d'exercices)
  ├── debug/                             # Types DebugSnapshot/DebugStepAction/DebugPauseReason
  └── worker/                            # Schemas Zod des messages
```

Le worker n'importe aucun `$app/...` (les types viennent de `#lib/shared/python/index.ts`, les valeurs module par module, voir l'avertissement ci-dessous), ce qui le rend testable hors navigateur via Vitest avec mocks (`src/lib/workers/__tests__/pyodide.worker.debug.test.ts`).

⚠️ **Valeurs : module par module, jamais par le barrel.** Le worker est empaqueté sans le plugin Svelte ; or le barrel `#lib/shared/python/index.ts` ré-exporte les exécuteurs `.svelte.ts`, qui tirent le store `pythonDebug.svelte.ts` (runes `$state` non compilées). Depuis Vite 8 (Rolldown), ce store reste dans le paquet du worker, qui meurt au chargement (« $state is not defined »). Les valeurs viennent donc de `config.ts`, `types.ts` et `worker/messages.ts` ; seuls les `import type` passent par le barrel (ils disparaissent à la compilation). Garde : `src/lib/workers/__tests__/workers-sans-runes.test.ts` (aucun import de valeur d'un worker ne mène à un fichier Svelte).

_Vérifié le 2026-12-08._

---

## Configuration (`src/lib/shared/python/config.ts`)

```typescript
export const PYODIDE_CONFIG = {
	CDN_URL: 'https://cdn.jsdelivr.net/pyodide/v0.26.2/full/',
	INITIAL_PACKAGES: [] as const, // Lazy-loading complet, rien au boot
	TIMEOUT_MS: 30000, // 30 s par exécution
	MAX_CODE_LENGTH: 100_000, // 100 000 caractères max (imposé par `codeSchema` sur chaque message)
	MAX_LINES: 5000 // Limite indicative (validate-code seulement)
} as const;

export const LOADING_STAGES = [
	{ percent: 0, stage: 'Initialisation...' },
	{ percent: 50, stage: 'Telechargement de Python...' },
	{ percent: 100, stage: 'Pret !' }
] as const;

export const CONTEXT_CONFIG = {
	MAX_CONTEXTS: 10, // Plafond simultané
	IDLE_TIMEOUT_MS: 30 * 60 * 1000, // 30 min puis cleanup
	DEFAULT_PLAYGROUND_CONTEXT: '__playground__',
	NOTEBOOK_CONTEXT_PREFIX: 'notebook_'
} as const;
```

Les anciennes étapes par-package (NumPy / Matplotlib / SymPy) n'existent plus : depuis le passage au lazy-loading, les packages remontent dynamiquement via les messages `packages-loading` / `packages-loaded`, et l'UI affiche le nom du package en cours.

_Vérifié le 2026-12-08._

---

## Multi-context : un seul Pyodide, N namespaces

Un seul interpréteur Pyodide est chargé en mémoire. Chaque exécution cible un **namespace Python isolé** (un `dict()` Python), enregistré dans `contexts: Map<string, ExecutionContext>` (variable globale du worker).

```typescript
interface ExecutionContext {
	id: string;
	persistent: boolean; // false → un dict éphémère par exécution
	namespace: PyProxy | null; // null pour les contextes éphémères
	lastActivity: number; // Pour le cleanup idle
}
```

| Contexte                           | `persistent` | Usage                                                                                                  |
| ---------------------------------- | ------------ | ------------------------------------------------------------------------------------------------------ |
| aucun (`contextId` absent)         | —            | Playground, exercices : pas de contexte, le code s'exécute dans l'espace **global** de Pyodide         |
| `notebook_<id>` (créé par le main) | `true`       | Notebook : namespace préservé entre cellules ; emprunté par la validation « checkpoint » d'un notebook |

`CONTEXT_CONFIG.DEFAULT_PLAYGROUND_CONTEXT` (`__playground__`) n'est jamais créé : il sert seulement à ne pas balayer ce contexte s'il existait. Un `contextId` inconnu se comporte comme « aucun contexte » à l'exécution et à l'auto-complétion (`getContextNamespace` renvoie `null`).

API interne : `createContext()` (idempotent ; au-delà de `MAX_CONTEXTS`, message `error` d'id `''`), `destroyContext()`, `resetContext()` (erreur si le contexte n'existe pas), `getContextNamespace()`. Cleanup idle : `setInterval` d'une minute (lancé à la fin de l'init) qui détruit les contextes inactifs depuis plus de `IDLE_TIMEOUT_MS`.

_Vérifié le 2026-12-08._

---

## Protocole de messages

Tous les messages traversent la frontière worker ↔ main avec **validation Zod stricte** (`fromWorkerMessageSchema`, `toWorkerMessageSchema`). Un message non conforme est loggé et ignoré.

### Main → Worker (`ToWorkerMessage`, `src/lib/shared/python/types.ts`)

| `type`              | Champs                                                         | Usage                                                                                                                                  |
| ------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `init`              | —                                                              | Boot Pyodide (Pyodide CDN → matplotlib setup différé)                                                                                  |
| `execute`           | `code`, `id`, `contextId?`                                     | Exécute du code dans le contexte demandé                                                                                               |
| `cancel`            | `id`                                                           | Annule (best-effort : Pyodide n'a pas d'interrupt fiable)                                                                              |
| `autocomplete`      | `code`, `cursor`, `id`, `contextId?`                           | Complétions Python (`dir()` + `getattr()` + builtins + keywords)                                                                       |
| `create-context`    | `contextId`, `persistent`                                      | Crée un namespace (notebook)                                                                                                           |
| `destroy-context`   | `contextId`                                                    | Détruit un namespace + `PyProxy.destroy()`                                                                                             |
| `reset-context`     | `contextId`                                                    | Vide le namespace sans détruire le contexte                                                                                            |
| `validate`          | `code`, `config`, `id`                                         | Validation Python statique (syntaxe + règles `ValidationConfig`)                                                                       |
| `validate-exercise` | `code`, `config: ExerciseValidationConfig`, `id`, `contextId?` | Validation exercice (AST + behavior) ; avec `contextId` : mode « checkpoint » de notebook — voir [§ Exercices](#validation-dexercices) |
| `debug-start`       | `code`, `id`, `breakpoints: WorkerBreakpoint[]`                | Démarre une session debug                                                                                                              |
| `debug-step`        | `id`, `action: DebugStepAction`                                | `step` / `step-over` / `step-out` / `continue` / `run-to-end` (ignoré par le worker)                                                   |
| `debug-stop`        | `id`                                                           | Stoppe la session                                                                                                                      |

### Worker → Main (`FromWorkerMessage`)

| `type`                       | Champs                                   | Usage                                                                                                       |
| ---------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `loading-progress`           | `percent`, `stage`                       | Avance le bandeau de chargement                                                                             |
| `pyodide-ready`              | —                                        | Pyodide bootstrappé                                                                                         |
| `packages-loading`           | `packages`, `id`                         | Lazy-load en cours (ex : `['numpy']`)                                                                       |
| `packages-loaded`            | `packages`, `id`                         | Lazy-load fini                                                                                              |
| `stdout` / `stderr`          | `data`, `id`                             | Sortie incrémentale                                                                                         |
| `plot`                       | `imageData` (base64 PNG), `id`           | Figure matplotlib                                                                                           |
| `plotly`                     | `jsonSpec`, `id`                         | Figure Plotly (JSON spec → rendu CDN côté main)                                                             |
| `latex`                      | `latex`, `id`                            | Expression SymPy en LaTeX                                                                                   |
| `atelier-lists`              | `lists`, `id`                            | Listes affectées par le programme, pour « Ouvrir dans l'atelier » (playground seulement, exécution réussie) |
| `error`                      | `message`, `line?`, `id`                 | Erreur d'exécution (id `''` = erreur init)                                                                  |
| `complete`                   | `id`, `duration`                         | Exécution terminée                                                                                          |
| `timeout`                    | `id`                                     | Watchdog atteint (30 s pour `execute`, 5 min pour une session debug)                                        |
| `autocomplete-result`        | `completions`, `id`                      | Réponse à `autocomplete`                                                                                    |
| `context-created`            | `contextId`                              | ack `create-context`                                                                                        |
| `context-destroyed`          | `contextId`                              | ack `destroy-context`                                                                                       |
| `context-reset`              | `contextId`                              | ack `reset-context`                                                                                         |
| `validation-result`          | `result`, `id`                           | Résultat `validate`                                                                                         |
| `validation-exercise-result` | `result: ExerciseValidationResult`, `id` | Résultat `validate-exercise`                                                                                |
| `debug-snapshot`             | `id`, `snapshot: DebugSnapshot`          | État runtime (frames, heap, locals)                                                                         |
| `debug-paused`               | `id`, `reason: DebugPauseReason`         | Cause de la pause (`breakpoint`, `step`, `exception`, `start`)                                              |
| `debug-finished`             | `id`, `duration`                         | Session debug terminée                                                                                      |

_Vérifié le 2026-12-08._

---

## Lazy package loading

Aucun package tiers n'est préchargé. Avant chaque `execute`, le worker :

1. Parse le code via `pyodide.code.find_imports()` (côté Python, analyse statique : un import dynamique n'est pas vu).
2. Écarte les modules de `STDLIB_MODULES` (91 modules listés : `sys`, `os`, `math`, `re`, `json`, `datetime`, `random`, `collections`, `itertools`, `functools`, `typing`, `abc`, `copy`, `base64`, `gc`, `warnings`, `ast`, `decimal`, `fractions`, `unittest`, `cmath`, `asyncio`, …).
3. Filtre les packages déjà présents dans le `Set<string>` global `loadedPackages` du worker.
4. Envoie `packages-loading` au main thread, appelle `pyodide.loadPackagesFromImports(code)` (Pyodide gère les dépendances transitives), puis envoie `packages-loaded`.
5. Pour les packages avec setup spécifique, appelle un hook après chargement :
   - `matplotlib` → `setupMatplotlib()` (backend AGG, helpers `_chiphre_get_plot_base64`, suppression warning)
   - `plotly` → `setupPlotly()` (helpers `_chiphre_get_plotly_json`, `_chiphre_check_plotly_result`)

`loadedPackages` est cumulatif sur la durée de vie du worker : un 2e `execute` qui importe NumPy ne recharge rien. Ce chargement a lieu avant `execute`, `debug-start` et `validate-exercise` (code de l'élève, puis `reference_code` d'un `reference_solution` ; V261). Pendant une validation, le main thread suspend le délai de l'exercice le temps du chargement (`packages-loading` → délai de 60 s, `PACKAGE_LOAD_TIMEOUT_MS`), puis le réarme en entier à `packages-loaded` (`armValidationTimeout`, `base-executor.svelte.ts`).

_Vérifié le 2026-12-08._

---

## Helpers Python injectés

Tous préfixés `_chiphre_` pour ne pas polluer le namespace de l'utilisateur.

| Helper                                            | Rôle                                                                      |
| ------------------------------------------------- | ------------------------------------------------------------------------- |
| `_chiphre_reformat_exception()`                   | Réduit le traceback à `File "<exec>", line N\n<ExceptionType>: <msg>`     |
| `_chiphre_get_completions(code, pos, namespace?)` | Auto-complétion via `dir()` + `getattr()` + `builtins` + `keyword.kwlist` |
| `_chiphre_get_plot_base64()`                      | Sérialise la figure matplotlib courante en base64 PNG (DPI 100, AGG)      |
| `_chiphre_cleanup_matplotlib()`                   | `plt.close('all')` après chaque exécution                                 |
| `_chiphre_get_plotly_json()`                      | Sérialise `_chiphre_plotly_fig` en JSON spec et reset                     |
| `_chiphre_check_plotly_result(result)`            | Détecte une `plotly.graph_objs.Figure` et la stocke pour export           |
| `_chiphre_check_sympy_result(result)`             | Détecte une expression SymPy et renvoie `sympy.latex(result)`             |
| `_chiphre_atelier_lists(code, ns, …)`             | Les listes affectées au niveau du module par `code` (voir ci-dessous)     |

### Les listes pour l'atelier (`_chiphre_atelier_lists`)

« Ouvrir dans l'atelier » (phase 0 [python-vers-atelier-phase0.md](../../archive/wip/python-vers-atelier-phase0.md)) :
après une exécution **isolée** réussie, le worker relit l'AST de `code` et retient les noms affectés
**au niveau du module** (`=`, `+=`, cible de `for`, `with … as`, corps de `if`/`while`/`try`), jamais
dans une `def` ou une `class`, ni en `_`. Seuls ces noms comptent : l'espace global garde les
variables des exécutions précédentes (voir plus bas), qui ne doivent pas réapparaître.

Pour chaque nom dont la valeur est une `list` (au plus `MAX_ATELIER_LISTS`, 50) : `name`, `length`,
`distinct`, puis **soit** `problem` (`bool`, `big-int` au-delà de 2⁵³, `not-finite`, `other` + nom du type, `long-text` pour un texte de plus de `MAX_CATEGORY_LENGTH` caractères, `too-long` au-delà de `MAX_PYTHON_LIST_LENGTH` éléments, jamais parcourus), **soit** `items` (au plus `MAX_LIST_VALUES`, 200), **soit** `counts` (valeur, effectif, dans
l'ordre de première apparition, au plus `MAX_CATEGORIES`, 20 valeurs différentes), soit rien de plus.
Le main thread valide le message par Zod (`atelierListsMessageSchema`, mêmes bornes) ; les règles de
l'atelier s'appliquent ensuite côté page (`#lib/atelier/from-python.ts`, `offerOf`).

Limites assumées (revue de la PR) : `match` et `except*` sont parcourus, mais ni l'opérateur morse
(`(L := […])`) ni `global L` dans une fonction ; une affectation dans une branche **non exécutée**
propose la valeur restée d'une exécution précédente.

### Détection de l'expression finale (SymPy / Plotly)

Le worker parse `code` avec `ast.parse()`, puis :

- si le dernier nœud est une `ast.Expr`, il `exec()` tout sauf le dernier et `eval()` le dernier → `_chiphre_last_result`
- sinon `exec()` tout le code

Ce mécanisme sert à lire la valeur d'une expression finale style REPL (sortie LaTeX SymPy et figure Plotly, dans tous les modes).

_Vérifié le 2026-12-08._

---

## Exécution complète d'un `execute`

`executeCode(code, id, contextId?)` suit ces étapes :

1. Vérifie l'ID et arme le timeout 30 s (worker-side : il envoie `timeout` mais n'interrompt pas Python).
2. **Lazy-load** des packages requis (`loadRequiredPackages`).
3. Récupère le namespace cible via `getContextNamespace(contextId)` : `null` sans `contextId` ou avec un contexte inconnu (playground) — le code s'exécute alors dans l'espace **global** de Pyodide ; le dict persistant du contexte si notebook.
4. Redirige `sys.stdout` / `sys.stderr` vers des `StringIO` capturables.
5. Exécute le code (split AST trailing expression, voir au-dessus).
6. Pousse `stdout` / `stderr` accumulés vers le main thread (seulement s'ils ne sont pas blancs).
7. Détecte LaTeX SymPy (`_chiphre_check_sympy_result`) → `latex`.
8. Si Plotly est chargé : détecte une figure (`_chiphre_check_plotly_result`) → `plotly`.
9. Si matplotlib est chargé : `_chiphre_get_plot_base64()` (renvoie `None` sans figure) → `plot`, puis `_chiphre_cleanup_matplotlib()`.
10. Exécution isolée : `_chiphre_atelier_lists` → `atelier-lists` s'il y a au moins une liste.
11. `gc.collect()`, puis envoie `complete` avec la durée.
12. En cas d'erreur Python : `_chiphre_reformat_exception` + `extractLineNumber(...)` regex sur `File "<exec>"|"<expr>"|"<unknown>", line N` → `error`.

⚠️ Il n'y a **pas** de namespace éphémère en playground (doc corrigée le 2026-10-25, d'après `getContextNamespace`) : les variables d'une exécution restent dans l'espace global de Pyodide et sont visibles à la suivante, tant que le worker vit.

_Vérifié le 2026-12-08._

---

## Validation d'exercices

> ℹ️ La logique de validation est **extraite du worker** dans un
> module agnostique du runtime `src/lib/shared/python/validation-core/` (`index.ts` orchestration +
> `runners.ts` les 5 runners + `ast.ts`), afin de pouvoir aussi tourner **headless en Node**. Dans le
> worker, `validateExercise(code, config, id, contextId?)` n'est plus qu'un **mince wrapper de
> transport** (check `pyodide`, résolution du namespace via `getContextNamespace`, `postMessage`) qui
> délègue à **`runExerciseValidation(pyodide, code, config, { namespace?, skipCodeExec? })`**. Les noms
> de fonctions ci-dessous vivent désormais dans `validation-core/`, pas dans `pyodide.worker.ts`.

Le pipeline (`runExerciseValidation`) prend un `ExerciseValidationConfig` avec **deux axes orthogonaux** :

```typescript
interface ExerciseValidationConfig {
	ast_requirements?: ASTRequirement[]; // Pré-checks structurels (sans exécution)
	behavior?: BehaviorCheck; // Vérif runtime (5 kinds discriminés)
	timeout_ms?: number;
}
```

Au moins l'un des deux doit être présent. `timeout_ms` vaut 5 000 ms par défaut (borné à 60 000) ; un dépassement renvoie un résultat `valid: false` avec `error`, jamais une exception. Une erreur de syntaxe du code est signalée comme échec de la couche `ast` quand des `ast_requirements` sont présents.

### Couche 1 — AST (`runASTChecks`)

Parse le code avec `ast.parse()` et vérifie 8 prédicats : `uses_loop`, `uses_recursion`, `defines_function`, `defines_class`, `uses_list_comprehension`, `no_global_variables`, `no_print`, `uses_import`. Si un check échoue → `failed_layer: 'ast'`, on s'arrête.

### Couche 2 — Behavior (`runBehavior`)

Discriminée sur `kind` (5 valeurs) :

| `kind`               | Runner                         | Notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `output`             | `runOutputBehavior`            | Compare `stdout` à `expected_output`. Stratégies `exact`/`text`/`numeric`/`custom`. Le `custom` lance un script Python tiers (`compareWithCustomScript`) dans un namespace isolé, vidé dans tous les cas ; une erreur de `compare` est attrapée en Python, sinon la trace gardée par l'interpréteur donnerait la sortie attendue au test suivant (L231).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `unit_test`          | `runUnitTestBehavior`          | Appelle `function_name(*args)` et compare au `expected` via une fonction Python `_chiphre_compare` (tuple↔list, dict↔dict, tolérance `eps_abs`+`eps_rel`). Appel dans un `dict()` jetable, vidé après chaque test, d'où le résultat sort en JSON (`UNIT_TEST_CALL_PY`) ; comparaison en JS (`validation/unit-test-compare.ts`, mêmes règles que l'ancienne `_chiphre_compare`) : la valeur attendue n'entre jamais dans Python, où l'élève pourrait avoir remplacé `json`, `isinstance` ou écrit un `__eq__` espion (L209). Valeur non sérialisable ou clé de dictionnaire non chaîne : test échoué, avec un message.                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `assert`             | `runAssertBehavior`            | Exécute le code élève (sauf en checkpoint), puis le code d'assertions du professeur (`behavior.code`) dans le même namespace : valide si rien n'est levé.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `variable_check`     | `runVariableCheckBehavior`     | Exécute le code dans un namespace neuf et lit les variables nommées, comparaison via `validation/variable-compare.ts` (récursif, type-strict pour scalaires).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `reference_solution` | `runReferenceSolutionBehavior` | Test différentiel : compare l'élève contre une solution de référence cachée sur des cas fixes (`runOneFixedRefCase`) + cas générés aléatoirement (`runOneGeneratorRefCase`, seed reproductible, refixée juste avant l'appel de la référence et avant celui de l'élève : un programme qui tire au hasard voit les mêmes nombres des deux côtés). La solution répond à tous les cas générés **avant** que le programme de l'élève soit chargé (`prepareGeneratedCases`), puis sa portée est vidée (`forgetScope`) : l'élève ne peut ni l'appeler, ni lire une valeur attendue (L230). Résultats sortis en JSON et comparés en JS : cas fixes comme `unit_test`, cas générés codés par `CODER_PY` et comparés par `validation/coded-value-compare.ts` (tuples, ensembles, clés entières, grands entiers). Le générateur voit `random`, `math` et les imports de la solution, jamais ce qu'elle définit (constantes, fonctions, classes) ni les noms de l'élève : un argument qui les cite donne une erreur « Solution de référence ou générateur ». |

**Tests cachés** (`hidden: true`) : la fonction `redactIfHidden` efface `input` / `expected` / `actual` / `diff` avant `postMessage` et remplace l'éventuel `error` par « Erreur pendant un test caché. » : la valeur attendue vit dans l'espace où tourne le code de l'élève, qui pouvait la renvoyer dans son message d'erreur (L173). Les fields ne traversent jamais la frontière worker → main.

**Isolation** : en mode exercice, chaque validation tourne dans un `dict()` Python neuf, détruit à la fin. Exception, le mode **checkpoint de notebook** (`contextId` présent) : la validation emprunte le namespace persistant du contexte (sans le détruire), sans ré-exécuter le code, et refuse les modes `output`, `reference_solution` et les `ast_requirements` (résultat `valid: false` avec `error`).

_Vérifié le 2026-12-08._

---

## Debugger

Documenté plus en détail dans [`README.md § 3. Debugger`](README.md#3-debugger). Côté worker :

- `_chiphre_record_trace(code, budget)` enregistre **toute** l'exécution via **`sys.settrace`** : il entre dans les fonctions user (vraies frames, récursion, events `call`/`return`) et ignore les libs (filtre `co_filename`). Le générateur `_chiphre_debug_generator` rejoue ensuite les snapshots un par un (budget de 1 000 pas ; l'ancien interpréteur AST maison n'existe plus).
- Chaque snapshot (`DebugSnapshot` : frames + locals + heap + `event`) passe par `processSnapshot()` → message `debug-snapshot` au main thread.
- Modèle **enregistrer-puis-rejouer** : `debugStep(id, action)` fait juste avancer le rejeu (l'`action` est ignorée) ; toute la navigation (avant/arrière, scrubber, step-over, saut aux points d'arrêt) est gérée **côté store** sur la trace immuable.
- La heap est segmentée : containers (`list`, `dict`, `set`, `tuple`, `frozenset`) + instances de classes utilisateur (cycles gérés via placeholder pré-inséré). Primitives en inline.

_Vérifié le 2026-12-08._

---

## Executor pattern (côté main thread)

Le main thread ne parle **pas** directement au worker. Une classe abstraite `BasePythonExecutor` (≈ 970 lignes, `src/lib/shared/python/execution/base-executor.svelte.ts`) gère la lifecycle du worker, l'état réactif Svelte 5, le routage des messages, l'auto-complétion (debounce 150 ms), la validation d'exercice et le protocole debug.

Deux concrétisations :

| Classe               | `getContextId()`           | Consommateur                                                        |
| -------------------- | -------------------------- | ------------------------------------------------------------------- |
| `PlaygroundExecutor` | `undefined`                | `pythonStore`, `ExerciseForm`, page exercice, `python-case-runtime` |
| `NotebookExecutor`   | `'notebook_' + notebookId` | Une instance par notebook ouvert                                    |

→ **Détails complets (API, hooks, état réactif, décisions de design)** : [`executor-pattern.md`](executor-pattern.md).

_Vérifié le 2026-12-08._

---

## Sécurité

- **Sandboxing** : le worker est isolé thread + pas de DOM + pas d'accès réseau Python (Pyodide bloque `urllib`, `requests`, `socket`) (non vérifié le 2026-12-08).
- **Watchdog 30 s** : `executionTimeout` worker-side + watchdog main-side `TIMEOUT_MS + TIMEOUT_BUFFER_MS`. Au délai (message `timeout`, watchdog main-side, ou délai d'une validation), le main thread **arrête le worker et en lance un neuf** (`restartWorker`, `base-executor.svelte.ts` ; V262) : l'élève lit « Ton programme tourne depuis plus de 30 secondes : il a été arrêté (boucle infinie ?). Python a redémarré : les variables précédentes sont effacées. » ; variables perdues, Python rechargé, contexte du carnet recréé par `onPyodideReady`. Une exécution ordinaire coupée par la relance due à une validation bloquée reçoit « Python a redémarré (une vérification ne répondait plus) : relance ton programme. ». Le carnet abandonne sa file (« Tout exécuter ») quand Python n'est plus prêt (`notebookStore.executeCell`).
- **Zod strict** : tout message non conforme est ignoré (loggé en warn).
- **Redaction** : tests cachés expurgés au niveau du worker avant `postMessage`.
- **Isolation namespace** : validation d'exercice = dict Python neuf à chaque validation (anti-contamination par effet de bord global), sauf en mode checkpoint de notebook.

_Vérifié le 2026-12-08._

---

## Limites connues

- **Cancellation imparfaite** : Pyodide ne propose pas d'interrupt fiable sans `SharedArrayBuffer` (en-têtes COOP/COEP sur tout le site, écartés le 2026-12-18). `cancel` cesse de traiter les messages liés à l'`id` annulé mais le code Python continue de tourner jusqu'au prochain await ; une boucle sans fin n'est arrêtée qu'au délai, en relançant le worker (V262).
- **Lazy-load synchrone à l'exécution** : si l'élève importe un gros package pour la première fois, la 1re exécution paye le coût (~1-3 s pour NumPy, ~2-3 s pour Matplotlib ; non vérifié le 2026-12-08).
- **Pas de FS persistant** : `pyodide.FS` est en mémoire, vidé à la fin de la session (comportement de Pyodide, non vérifié le 2026-12-08).
- **Stdin** : aucun support `input()` côté playground (les exercices passent par `args` ou variables, jamais stdin interactif ; non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

---

## Tests

```bash
pnpm test:server src/lib/shared/python/worker/__tests__/messages.debug.test.ts     # 70 tests, protocole debug
pnpm test:server src/lib/shared/python/debug/__tests__/types.test.ts               # 43 tests, types debug
pnpm test:server src/lib/shared/python/validation/__tests__/output-compare.test.ts # 50 tests, stratégies output
pnpm test:server src/lib/shared/python/validation/__tests__/variable-compare.test.ts # 42 tests, comparateur récursif
pnpm test:client src/lib/shared/python/execution/__tests__/base-executor.svelte.test.ts # 14 tests, lifecycle executor
pnpm test:client src/lib/shared/python/execution/__tests__/exercise-validation-real.svelte.test.ts # 58 tests, Pyodide réel
```

Les tests Pyodide réels (`*-real.svelte.test.ts`, dont `exercise-validation-real`) sont **lents** (~30 s/run, non re-mesuré) car ils chargent réellement Pyodide via le worker. À garder hors du watch loop ; la CI les exclut, la tâche `nightly-pyodide.yml` les rejoue (`RUN_PYODIDE_REAL=1`).

_Vérifié le 2026-12-08._

---

## Pointeurs

- Executor pattern (côté main thread) → [`executor-pattern.md`](executor-pattern.md)
- Architecture transversale → [`architecture.md`](architecture.md)
- Store playground → [`store.md`](store.md)
- Composants UI → [`components.md`](components.md)
- Vue d'ensemble fonctionnelle → [`README.md`](README.md)
- Progress / décisions historiques → [`progress/python-worker-multicontext.md`](../../archive/python-progress/python-worker-multicontext.md), [`progress/python-executor-pattern.md`](../../archive/python-progress/python-executor-pattern.md), [`progress/python-lazy-loading-plan.md`](../../archive/python-progress/python-lazy-loading-plan.md)

_Vérifié le 2026-12-08._
