---
rubrique: outils
couvre:
  - 'src/lib/components/python/**'
  - 'src/lib/components/notebook/**'
  - 'src/lib/shared/python/**'
  - src/lib/workers/pyodide.worker.ts
  - 'src/lib/stores/{notebookStore,pythonPlayground,pythonDebug}.svelte.ts'
  - 'src/lib/utils/{locked-zones,notebook-export,notebook-import,notebook-outline,notebook-foreign-content,output-fold}.ts'
  - 'src/lib/utils/codemirror-*.ts'
  - 'src/lib/utils/notebook-*.example.ts'
  - 'src/lib/types/{python-exercises,python-worker,notebook}.ts'
  - 'src/lib/data/python-examples/**'
  - src/lib/server/notebook-template-gallery.ts
  - 'src/lib/server/python/**'
  - 'src/lib/server/validation/{notebooks,notebook-checkpoints,notebook-templates,python-exercises,python-files,python-settings}.ts'
  - 'src/routes/(public)/python/**'
  - 'src/routes/(public)/python-exercises/**'
  - 'src/routes/(protected)/python-notebook/**'
  - 'src/routes/(protected)/dashboard/teacher/contenu/notebooks/**'
  - 'src/routes/api/python-*/**'
  - 'src/routes/api/profile/python-settings/**'
verifie: 2026-12-08
---

## En clair

### Ce que ça fait

Chiphre fait tourner du **vrai Python** dans le navigateur, sans rien installer et sans serveur :
le code de l'élève s'exécute sur sa machine (Python 3.12, avec NumPy, Matplotlib, SymPy et
Plotly, chargés seulement quand le code les importe). Le premier chargement prend quelques
secondes ; ensuite, le navigateur le garde.

Six parties s'appuient dessus :

- **Le Python Playground**, sous la bannière du Serpentarium (`/python`, ouvert à tous) : un éditeur à gauche, le résultat à
  droite (texte, graphiques, formules). Les erreurs les plus courantes sont **expliquées en
  français**, et la ligne fautive est surlignée. Un lien partage le code tel quel ; le bouton
  « Ouvrir dans l'atelier » envoie les listes du programme dans l'Atelier.
- **Le mode Debug**, dans le Playground : il enregistre toute l'exécution, puis l'élève la
  rejoue pas à pas, en avant et en arrière, et voit ses variables, ses listes et les appels de
  fonctions dessinés en boîtes et en flèches, comme Python Tutor.
- **La bibliothèque d'exemples** : 100 programmes prêts à ouvrir, en 10 catégories (bases,
  fonctions, maths, hasard, algorithmes, graphiques…), du collège au supérieur.
- **Les fichiers en ligne** : un utilisateur connecté enregistre ses programmes (50 au plus).
- **Les Exercices Python** (`/python-exercises`) : le prof écrit un exercice et dit comment le
  vérifier (le résultat affiché, une fonction testée sur des valeurs, des variables, ou la
  présence d'une boucle, d'une fonction…) ; l'élève répond et a son verdict tout de suite. Le
  prof suit les résultats par exercice et par élève ; l'élève a sa page « Ma progression ».
- **Les Notebooks** (`/python-notebook`, avec un compte) : des cellules de code et de texte,
  comme Jupyter, avec des **cellules de vérification** où l'élève clique « Vérifier ». Le prof
  les partage à ses classes, les présente en plein écran, en fait des modèles, les exporte en
  PDF ou au format Jupyter, et voit les résultats de la classe. Un élève qui ouvre un notebook
  assigné travaille dans **sa copie**.

Le même moteur sert aussi aux **cases Python des questions**.

<!-- capture: /python format=ordi -->

![Le Python Playground sous la bannière du Serpentarium : la barre de boutons (exécuter, Debug, partager, ouvrir, enregistrer…), le code d'exemple qui trace un sinus à gauche, la zone « Sortie » à droite](../images/python-playground.webp)

### Comment s'en servir

**L'élève** : il ouvre le Playground pour essayer, ou l'exercice et le notebook que son prof lui
a donnés. Il écrit, exécute, lit le message d'erreur en français, passe en Debug pour voir ce
que fait son programme pas à pas. Dans un notebook assigné, « Vérifier » lui dit si sa cellule
est juste.

**Le prof** :

- crée un exercice depuis « Exercices Python », choisit comment il est vérifié, le donne à une
  classe, puis suit qui a réussi ;
- crée un notebook (ou part d'un modèle), ajoute des cellules de vérification, le partage à une
  classe (modifiable par l'élève ou en lecture seule), le projette en mode présentation, puis
  ouvre ses résultats. Le mode « vue élève » lui permet d'essayer sans fausser les résultats.

**David** : rien à faire au quotidien.

### Les décisions et pourquoi

- **Python dans le navigateur** (Pyodide) : rien à installer dans les salles, pas de serveur
  qui exécuterait du code d'élève, et ça marche sur un iPad. Le code tourne à part de la page,
  ce qui la garde réactive, et s'arrête au bout de 30 secondes.
- **Pas de seconde vérification par le serveur** (ADR 0010, 2026-08-27) : le verdict d'un
  exercice vient du navigateur de l'élève. Un élève habile pourrait le fausser ; c'est accepté :
  le verdict est un outil pour l'élève, pas une note, et le prof voit son code. Exécuter le
  Python sur le serveur aurait été lourd pour une menace étroite.
- **Un seul Python chargé pour tout** : le Playground et chaque notebook ouvert ont leurs
  variables à eux, mais partagent le même chargement.
- **Les paquets chargés à la demande** : charger NumPy, Matplotlib et le reste d'office prenait
  5 à 10 secondes ; aujourd'hui seul ce que le code importe est chargé.
- **Une copie par élève d'un notebook assigné** (2026-12-18) : avant, l'élève restait en
  lecture seule dans le notebook du prof, sans pouvoir exécuter ni vérifier. La copie est figée :
  une cellule que le prof ajoute ensuite n'y apparaît pas.

### Ce qu'on pourrait améliorer

- **Les tests cachés d'un exercice ne sont pas secrets** : un élève curieux peut les lire en
  interrogeant le site directement (registre des écarts, L209 ; Python côté serveur jugé trop coûteux
  le 2026-08-27).
- **Une limite de tentatives** fixée par le prof peut être contournée quand l'exercice est fait
  hors d'une distribution (aucune limite utilisée en prod au 2026-12-09).
- **Le mode Debug** n'est pas lisible au clavier ni par un lecteur d'écran.
- **Les modèles de notebook** : aucun modèle fourni par Chiphre, pas d'aperçu, pas de recherche ;
  **le PDF** : pas d'export par élève ni de la classe entière.
- **Pas d'écran pour donner un fichier du Playground à une classe** (les fichiers déjà donnés
  restent lisibles par les élèves).

# Python dans le navigateur

Documentation technique de l'écosystème Python d'UbuMaths : playground, notebook, debugger, exercices et bibliothèque d'exemples.

L'ensemble fonctionne **100% client-side** via Pyodide (CPython 3.12 compilé en WebAssembly), s'exécute dans un Web Worker isolé et partage une infrastructure commune (executor pattern + multi-context worker).

---

## Vue d'ensemble — 6 sous-systèmes

| Sous-système                            | Route               | Description                                                        | Statut |
| --------------------------------------- | ------------------- | ------------------------------------------------------------------ | ------ |
| [Playground](#1-playground)             | `/python`           | Éditeur + REPL Python type "Le Serpentarium"                       | ✅     |
| [Notebook](#2-notebook)                 | `/python-notebook`  | Cellules code/markdown façon Jupyter/Colab                         | ✅     |
| [Debugger](#3-debugger)                 | _(dans Playground)_ | Step-by-step + heap visualization style Python Tutor               | ✅     |
| [Exercises](#4-exercises)               | `/python-exercises` | API + UI exercices avec validation V2 (AST + behavior orthogonaux) | ✅     |
| [Examples Library](#5-examples-library) | _(dans Playground)_ | 100 exemples curés en 10 catégories                                | ✅     |
| [Cloud Files](#6-cloud-files)           | _(dans Playground)_ | Sauvegarde DB + assignation enseignant→classe                      | ✅     |

_Vérifié le 2026-12-08._

---

## Stack commune

| Brique         | Version  | Rôle                                |
| -------------- | -------- | ----------------------------------- |
| Pyodide        | v0.26.2  | Python 3.12 en WebAssembly          |
| CodeMirror     | v6.x     | Éditeur de code (12 thèmes)         |
| MathLive       | ^0.111.4 | Rendu LaTeX (SymPy)                 |
| Plotly.js      | v2.27.0  | Graphes interactifs (CDN, lazy)     |
| LZ-String      | v1.5.0   | Compression URL pour partage        |
| Web Worker     | natif    | Isolation thread d'exécution        |
| Service Worker | natif    | Cache CDN Pyodide                   |
| Supabase       | -        | Cloud storage (fichiers, notebooks) |

### Packages Python (lazy-loaded)

- **Standard library** Python 3.12 (chargée d'office)
- **NumPy** — calcul numérique (à l'import)
- **Matplotlib** — visualisation, backend AGG (à l'import)
- **SymPy** — calcul symbolique + LaTeX (à l'import)
- **Plotly** — paquet Python chargé à l'import ; Plotly.js (CDN `cdn.plot.ly`, v2.27.0) chargé à l'affichage par `PythonOutput`

Le chargement passe par `loadPackagesFromImports` dans `pyodide.worker.ts` (aucun paquet préchargé : `INITIAL_PACKAGES` est vide).

_Vérifié le 2026-12-08._

---

## Architecture transversale

### Executor pattern (refactor 2025-12-06)

```
BasePythonExecutor (abstrait)
├── PlaygroundExecutor   → context: undefined (reset entre exécutions)
└── NotebookExecutor     → context: notebook_${id} (variables persistantes)
```

→ Voir [executor-pattern.md](executor-pattern.md) (API, hooks, décisions de design) · refactor d'origine : [progress/python-executor-pattern.md](../../archive/python-progress/python-executor-pattern.md)

### Multi-context Pyodide worker

Un seul Pyodide chargé, **namespaces isolés par `contextId`**. Le playground et chaque notebook ouvert ont leur propre namespace.

→ Voir [progress/python-worker-multicontext.md](../../archive/python-progress/python-worker-multicontext.md)

### Sécurité commune

- Web Worker isolé (pas de FS ni de réseau côté Python : propriété de Pyodide, non vérifiée le 2026-12-08)
- Timeout 30 secondes par exécution
- 100% Zod validation sur les messages worker ↔ main
- 100% Zod validation sur les API REST
- RLS Supabase avec helpers `SECURITY DEFINER`
- CSP headers (Pyodide CDN, Plotly CDN, Google profile images)
- Étudiants ne voient jamais `solution_code` des exercices

### Bug critique résolu — Safari/WebKit TDZ

L'import statique de `@supabase/ssr` dans `+layout.ts` cassait sur iPad. Solution : import dynamique dans le `load()`. → Voir `docs/pratiques/safari-webkit-tdz.md`.

_Vérifié le 2026-12-08._

---

## 1. Playground

**Route** : `/python` (publique, "Le Serpentarium")

REPL Python complet en navigateur avec éditeur CodeMirror, sortie multi-format, autocomplétion intelligente.

| Fonctionnalité         | Détails                                                                                                                                                        |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Éditeur                | CodeMirror 6, 12 thèmes, taille de police ajustable                                                                                                            |
| Autocomplétion         | Introspection Python (`dir()`, `getattr()`), debounce 150ms                                                                                                    |
| Sorties                | stdout / stderr / plots PNG / Plotly / LaTeX SymPy                                                                                                             |
| Erreurs pédagogiques   | 13 patterns traduits en français                                                                                                                               |
| Highlight ligne erreur | StateField CodeMirror (rouge + gutter marker)                                                                                                                  |
| Partage                | URL avec code compressé LZ-String (~2000 chars)                                                                                                                |
| Code reçu              | `?code=` aussi utilisé par « Ouvrir dans Python » de l'atelier ; si l'éditeur contient du code de l'élève, « Remplacer ton code ? » avant de charger           |
| Vers l'atelier         | « Ouvrir dans l'atelier » : les listes affectées par le programme, copiées dans un atelier éphémère (`PythonToAtelier.svelte`, [components.md](components.md)) |
| Modes                  | Plein écran, splitter redimensionnable (20-80%)                                                                                                                |
| Persistance            | localStorage (anonyme ; le code tapé y est rangé à la frappe, en brouillon) + DB JSONB (`profiles.python_settings`)                                            |
| Service Worker         | Cache Pyodide CDN après 1er chargement                                                                                                                         |

### Documentation détaillée

- [architecture.md](architecture.md) — design système, data flow, message types
- [executor-pattern.md](executor-pattern.md) — `BasePythonExecutor` + `PlaygroundExecutor` + `NotebookExecutor`
- [worker.md](worker.md) — Web Worker Pyodide, multi-context, validation V2, debugger
- [store.md](store.md) — store réactif (`pythonPlayground.svelte.ts`)
- [components.md](components.md) — composants Svelte 5 documentés

### Progression

- [progress/python-playground-progress.md](../../archive/python-progress/python-playground-progress.md) — MVP (Phase 1-7)
- [progress/python-playground-improvements.md](../../archive/python-progress/python-playground-improvements.md) — 10 améliorations (toolbar, partage, fullscreen, splitter, LaTeX, autocomplétion, erreurs, font size)
- [progress/python-playground-phase1-progress.md](../../archive/python-progress/python-playground-phase1-progress.md) → [phase2](../../archive/python-progress/python-playground-phase2-progress.md) → [phase4](../../archive/python-progress/python-playground-phase4-progress.md)
- [progress/python-phase3-url-sharing.md](../../archive/python-progress/python-phase3-url-sharing.md)
- [progress/python-autocomplete-progress.md](../../archive/python-progress/python-autocomplete-progress.md)
- [progress/python-lazy-loading-plan.md](../../archive/python-progress/python-lazy-loading-plan.md)

_Vérifié le 2026-12-08._

---

## 2. Notebook

**Route** : `/python-notebook` (protégée), `/python-notebook/[id]` (notebook unique), `/python-notebook/[id]/present` (mode présentation), `/python-notebook/[id]/results` (dashboard prof)

Interface Jupyter/Colab-like avec cellules code+markdown+checkpoint, exécution séquentielle, partage classe, export PDF, templates clonables, mode présentation plein écran.

| Fonctionnalité                 | Détails                                                                                                                 |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| Cellules                       | Code (CodeMirror) + Markdown (`MarkdownEditor` split-view) + Checkpoint                                                 |
| Exécution                      | File d'attente séquentielle, contexte persistant (`notebook_${id}`)                                                     |
| Raccourcis                     | Maj+Entrée, Ctrl/Cmd+Entrée, Alt+Entrée, Ctrl/Cmd+S ; Échap quitte l'édition d'une cellule markdown                     |
| Statuts                        | `In [ ]`, `In [*]`, `In [N]` style Jupyter                                                                              |
| Outputs                        | stream / error+traceback / display_data / execute_result + PNG matplotlib                                               |
| Reset kernel                   | Vide le namespace Python (bouton « Réinitialiser », sans confirmation)                                                  |
| Autosave                       | Debounce 5s, defer pendant exécution, undo toast sur delete (8s) ; rien à l'ouverture (V316)                            |
| Partage                        | `ShareNotebookDialog` enseignant→classes, toggle readonly                                                               |
| Mode readonly                  | Seul l'auteur édite ; tout lecteur non auteur est en lecture seule (cellules, « Tout exécuter », « Vérifier » inactifs) |
| Copie de l'élève               | Carnet assigné non verrouillé : l'élève est redirigé vers SA copie (créée à la 1re ouverture, retrouvée ensuite ; V265) |
| Carnet d'élève lu par un autre | Rendu restreint, exécution et export PDF refusés (`isForeignStudentNotebook`, `notebook-foreign-content.ts`)            |
| Import/Export                  | Format `.ipynb` Jupyter natif (tests d'import et d'export)                                                              |
| **PDF export**                 | Pipeline Typst (LaTeX + custom math + outputs + checkpoints), 4 options                                                 |
| **Mode présentation**          | Plein écran cellule-par-cellule via UbuSlides (`scaleContent:false`)                                                    |
| **Templates**                  | Gallery + clone + save-as (notebooks marqués `is_template`)                                                             |
| **Vue élève prof**             | Toggle `previewMode` — le prof teste sans polluer les résultats                                                         |
| **Sommaire**                   | Outline auto à partir des headings markdown, navigation rapide                                                          |
| **Drag-and-drop**              | Réordonnance des cellules par glisser-déposer (`svelte-dnd-action`)                                                     |
| **Dirty indicator**            | Point bleu dans la gouttière à côté de `[In N]` après édition post-exécution                                            |
| **Timer**                      | Badge "Exécution… Ns" pour les cellules de plus de 2s                                                                   |
| **Output fold**                | Sorties >20 lignes pliées (head+tail), bouton "Afficher N lignes masquées"                                              |
| Limites                        | 200 cellules/notebook, 100 outputs/cellule, 50 notebooks/user (templates inclus)                                        |

**Copie de l'élève (V265, décisions de David du 2026-12-18).** Un élève qui ouvre un carnet assigné dont l'assignation n'est pas en lecture seule travaille dans sa copie (`src/lib/server/python/notebook-student-copy.ts`). Le `load` de `/python-notebook/[id]` ne fait que lire, car il tourne aussi au survol d'un lien (`data-sveltekit-preload-data="hover"`) : copie trouvée par `source_notebook_id` → redirection ; sinon `needsStudentCopy`, et la page demande la copie par `POST /api/python-notebooks/[id]/student-copy` (`findOrCreateStudentCopy`, client de l'élève, RLS d'insertion inchangée), puis s'y rend. Mêmes identifiants de cellules, dates du carnet remises à maintenant (le schéma de `PUT` les exige). La copie compte dans la limite de 50 carnets : à 50 (refus de la policy ou du trigger compris), le carnet du prof reste en lecture seule avec un bandeau. Plusieurs assignations du même carnet : lecture seule dès qu'une l'est (`readAssignmentAccess`). Dans la copie ouverte par son élève, les vérifications sont lues et enregistrées sous le carnet d'origine (`checkpointNotebookId` → `NotebookStore.checkpointTargetId`) : suivi du prof dans `/python-notebook/[id]/results`. `/present` du carnet d'origine renvoie vers celui de la copie. Le carnet d'origine supprimé, la copie reste à l'élève, déliée (`ON DELETE SET NULL`).

Limites connues, voulues avec la décision : la copie est figée (une cellule ajoutée ensuite par le prof n'y apparaît pas) ; elle reste à l'élève et modifiable même si l'assignation passe en lecture seule, est retirée ou si l'élève quitte la classe (ses vérifications sont alors refusées par la RLS, sans message) ; l'élève peut réécrire la consigne d'une vérification dans sa copie, donc un « Réussi » n'est pas une preuve ; supprimée puis rouverte, une copie neuve repart de zéro mais ses anciens « Réussi » restent sous le carnet d'origine.

_Vérifié le 2026-12-18._

### V2 — Checkpoint cells (2026-06)

Cellules de vérification d'exercice intégrées au flux notebook. Le prof crée un checkpoint, l'élève clique « Vérifier » et obtient un verdict immédiat sans quitter la page.

| Mode             | Vérification                                                                      |
| ---------------- | --------------------------------------------------------------------------------- |
| `assert`         | Exécute un bloc Python d'assertions contre le namespace de l'élève                |
| `unit_test`      | Appelle `function_name(*args)` sur N cas de test, compare avec `_chiphre_compare` |
| `variable_check` | Vérifie la valeur de variables du namespace (`expected_vars: { x: 6 }`)           |

Le worker réutilise `validateExercise(code, config, contextId)` côté NotebookExecutor (la même brique que les exercices Python). Persistance des verdicts dans `python_notebook_checkpoint_runs` (PK `(notebook_id, user_id, cell_id)`, latest only, UPSERT via `ON CONFLICT DO UPDATE`).

**Hint feature** : optional `hint?: string` sur la cellule, révélé après **2 échecs** de Vérifier (compteur `checkpointFailedAttempts` en mémoire, reset au reload). Le prof écrit l'indice dans un textarea dédié de `CheckpointEditor`. Côté élève, bouton Lightbulb + panneau ambré. Défense en profondeur : le PDF locked pour les étudiants (cf. PDF export).

**Sécurité du verdict** : compteur in-memory volontairement (un reload = nouvelle chance — matche le framing « gagner l'indice »). Les essais persistés (passed/failed) n'incluent pas le compteur.

_Vérifié le 2026-12-08._

### V2 — Export PDF via Typst (2026-06)

Bouton **PDF** dans la toolbar → modal d'options → téléchargement.

| Bloc rendu               | Stratégie                                                                                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cellule markdown         | Délégation à `parseMarkdown` + `generateTypst` de UbuMark — **rend les 4 syntaxes math : `$..$`, `$$..$$`, `~..~`, `~~..~~`** (LaTeX + custom UbuMaths) |
| Cellule code             | `#raw(block: true, lang: "python", "...")` — Typst raw, pas de fence breakout                                                                           |
| Output stream            | Bloc gris `Out:` (stdout) ou rouge clair `Stderr:` (stderr)                                                                                             |
| Output error             | Bloc rouge avec `ename: evalue` + traceback (ANSI stripped)                                                                                             |
| Output PNG inline        | `service.mapShadowBatch(map)` pré-mapping vers `/notebook/cell-X/output-Y.png` puis `#image(...)`                                                       |
| Output text/html         | Fallback `text/plain` si présent, sinon mention « (sortie HTML non rendue) »                                                                            |
| Cellule checkpoint       | Encadré ambré + titre + spec selon le mode + indice optionnel                                                                                           |
| Troncature longs outputs | 50 lignes max (30 head + 15 tail), pattern matche `foldOutput` à l'écran                                                                                |

**4 options dialog** : `includeOutputs`, `includeCheckpoints`, `includeHints`, `includeCoverPage`.

**Sécurité hints** : la checkbox `includeHints` n'existe que si `canRevealHints` (prof, hors `previewMode`), ET `NotebookPdfDialog` force `includeHints && canRevealHints` à l'export (defense in depth — un étudiant ne peut pas extraire l'indice via DevTools).

**Carnet d'élève lu par un autre** : `generateNotebookPdf` refuse avant toute préparation (`foreignStudentNotebook`, message `FOREIGN_NOTEBOOK_PDF_ERROR`).

**Sécurité injection Typst** : `escapeTypstBrackets` sur toute valeur interpolée dans un bloc `[...]` (titre, hint, error name/value, label code) → bloque le breakout via `]`.

**Filename** : `{title_sanitized}_{YYYY-MM-DD}.pdf` avec NFD + strip diacritiques.

_Vérifié le 2026-12-08._

### V2 — Mode présentation via UbuSlides (2026-06)

Route `/python-notebook/[id]/present` → plein écran cellule-par-cellule via `Deck` du module `#lib/slides/index.ts`. Bouton **Présentation** dans la toolbar.

| Type cellule | Slide                                                                                   |
| ------------ | --------------------------------------------------------------------------------------- |
| markdown     | `UbuMarkSlide` (rend LaTeX + custom math + variation tables + tables + fragments `->` ) |
| code         | `NotebookCodeSlide` (PythonEditor read-only + bouton ▶ pour exécution live)             |
| checkpoint   | `NotebookCheckpointSlide` (wrapper léger autour de `CheckpointCell`)                    |

**`scaleContent: false`** (Option A) — slide remplit le container avec scroll natif, pas de scaling CSS 1920×1080. Choix justifié par : live coding avec outputs imprévisibles + cellules code potentiellement longues + cohérence avec l'éditeur.

**Pyodide isolé** : nouvelle `NotebookStore` au mount de la présentation → contexte Pyodide neuf (l'onglet éditeur, s'il est ouvert, n'est pas perturbé). `previewMode = true` → pas de POST des essais checkpoint (RLS refuserait de toute façon pour le prof sur son propre notebook).

**Navigation** : ←/→ ou swipe pour cellules, Espace = suivant (raccourcis du Deck), Esc pour quitter (avec guard `e.defaultPrevented` pour ne pas conflicter avec le Deck overview), `o` pour overview, `f` pour fullscreen, URL hash `#/N` deep-linkable (1-indexed via `hashOneBasedIndex: true`). L'exécution d'une cellule code se fait par le bouton ▶.

_Vérifié le 2026-12-08._

### V2 — Tentatives élève sur dashboard Résultats (2026-06)

Le dashboard `/python-notebook/[id]/results` distingue maintenant « réussi du 1er coup » de « 12 essais avec indice révélé ».

| Colonne ajoutée à `python_notebook_checkpoint_runs` | Sticky | Description                                         |
| --------------------------------------------------- | ------ | --------------------------------------------------- |
| `attempt_count INTEGER NOT NULL DEFAULT 1`          | ✓      | Compteur total cross-session, jamais décrémenté     |
| `first_attempted_at TIMESTAMPTZ`                    | ✓      | Premier clic Vérifier, jamais modifié ensuite       |
| `succeeded_at TIMESTAMPTZ`                          | ✓      | Premier passing run, jamais effacé (sticky-success) |
| `hint_revealed BOOLEAN NOT NULL DEFAULT FALSE`      | ✓      | Transition unique false → true via PATCH dédié      |

**Compteur hybride** : `attempt_count` DB pour stats prof (cross-session), `checkpointFailedAttempts` in-memory inchangé pour le seuil indice (préserve la sémantique « gagner l'indice après 2 échecs en session »).

**2 fonctions SQL atomiques** (SECURITY INVOKER → RLS continue de s'appliquer) :

- `upsert_checkpoint_run(notebook_id, cell_id, status, error_message)` — INSERT initial avec timestamps OU UPDATE avec `attempt_count + 1` et COALESCE pour préserver les timestamps stickys. PostgREST `.upsert()` ne peut pas exprimer `attempt_count = attempt_count + 1` dans la conflict clause — d'où la RPC.
- `mark_checkpoint_hint_revealed(notebook_id, cell_id)` — idempotent false → true. Si la row n'existe pas encore (cas limite UI), insère un placeholder `attempt_count = 0, status = 'failed'` → le dashboard le détecte et affiche « Indice révélé sans essai » plutôt qu'un faux échec.

**API** :

- `POST /api/python-notebooks/[id]/checkpoint-runs` (modifié) — délègue à la RPC, incrémente atomiquement
- `PATCH /api/python-notebooks/[id]/checkpoint-runs/[cell_id]/hint-revealed` (nouveau) — best-effort depuis `CheckpointCell.handleRevealHint`, skip en `previewMode`

**Dashboard UI** :

- 6 stat cards (+ « Essais moyens sur checkpoints réussis » + « % Indices révélés »)
- Filtre **« Voir uniquement ceux qui ont galéré »** (> 5 essais)
- Par cellule : `N essais` inline + 💡 Lightbulb si `hint_revealed` + tooltip timing
- Placeholder `attempt_count === 0` → `CircleDashed` + « Indice révélé sans essai »

→ Voir `docs/archive/wip/notebook-attempts-dashboard-progress.md` (archivé).

_Vérifié le 2026-12-08._

### V2 — Templates (2026-06)

Notebooks marqués `is_template = true` — réutilisables via clonage.

| Action           | Endpoint                                                            |
| ---------------- | ------------------------------------------------------------------- |
| Liste templates  | `GET /api/python-notebook-templates` (own + public, teacher only)   |
| Clone            | `POST /api/python-notebooks/from-template/[templateId]`             |
| Save as template | `POST /api/python-notebooks/[id]/save-as-template` (création copie) |

**Gallery** : `/dashboard/teacher/contenu/notebooks/templates` avec 2 sections affichées quand elles ne sont pas vides (Mes templates / Templates partagés) ; une 3e « système » est réservée dans un commentaire, jamais rendue. `TemplateCard` avec bouton « Utiliser » → POST + redirect vers l'éditeur du clone.

**Schema** : ajout `is_template boolean NOT NULL DEFAULT false` + `template_category text` + index partiel sur `is_template = true`. RLS existante (own + public+teacher) couvre les accès templates sans nouvelle policy.

**Cell IDs régénérés** au clone via `cell-${Date.now()}-${rand}` ; outputs/execution_count/state wipés ; metadata `last_executed_source` strippé (évite faux « modified » dot).

**Défense en profondeur** :

- Étudiants → 403 sur tous les endpoints templates
- Gallery query narrower than RLS (`.or(own | public)`) et `filterGalleryTemplates` : un template partagé n'y figure que si son auteur est prof ou admin (`notebook-template-gallery.ts`) ; la route de clonage applique la même règle (un modèle refusé répond 404, L210)
- Clone défaut `is_public = false` (sharing opt-in)
- `/share` refuse d'assigner un template à une classe (cloner d'abord)
- « Save as template » = COPIE, pas conversion (le notebook source reste utilisable)

_Vérifié le 2026-12-08._

### V2 — MarkdownEditor upgrade (2026-06)

Édition des cellules markdown via `#lib/components/markdown/MarkdownEditor`.

- **Toolbar markdown** (bold, italic, headings, lists, tables, math)
- **Live preview** dans un split-view (raw à gauche, rendu à droite)
- **MathLive** : rendu LaTeX `$..$` ET custom `~..~` en preview
- View mode (non-édition) reste sur `MarkdownRenderer` léger
- Double-clic pour entrer en édition, Escape pour sortir
- V1 sans upload image bucket — les `![alt](url)` avec URL hébergées fonctionnent natively via le transpiler

_Vérifié le 2026-12-08._

### Composants (`src/lib/components/notebook/`)

**Base** : `NotebookView`, `NotebookToolbar`, `NotebookStatusBar`, `NotebookCell`, `CodeCell`, `MarkdownCell`, `CellGutter`, `CellOutputs`, `KeyboardShortcutsHelp`, `NotebookOutline`, `ShareNotebookDialog`, `NotebookPdfDialog`.

**Checkpoints** : `CheckpointCell` (vue élève + bouton Vérifier + reveal indice), `CheckpointEditor` (édition prof avec 3 modes + textarea indice).

**Présentation** (`presentation/`) : `NotebookPresentation` (le `Deck`), `NotebookCodeSlide`, `NotebookCheckpointSlide`.

**Templates** (`templates/`) : `TemplateGallery`, `TemplateCard`, `SaveAsTemplateDialog`.

_Vérifié le 2026-12-08._

### Progression

**Base** :

- [progress/python-notebook-complete.md](../../archive/python-progress/python-notebook-complete.md) — récap Sprint 2-4
- [progress/notebook-implementation.md](../../archive/python-progress/notebook-implementation.md) — types, store, executor
- [progress/notebook-ui-complete.md](../../archive/python-progress/notebook-ui-complete.md) — 8 composants
- [progress/notebook-ui-progress.md](../../archive/python-progress/notebook-ui-progress.md)
- [progress/python-notebooks-migration.md](../../archive/python-progress/python-notebooks-migration.md) — schéma DB initial
- [progress/python-notebooks-routes-progress.md](../../archive/python-progress/python-notebooks-routes-progress.md) — API REST initiale
- [progress/notebook-import-implementation.md](../../archive/python-progress/notebook-import-implementation.md) — import .ipynb
- [progress/notebook-export-implementation.md](../../archive/python-progress/notebook-export-implementation.md) — export .ipynb
- [progress/notebook-sharing-implementation.md](../../archive/python-progress/notebook-sharing-implementation.md) — partage classes
- [progress/notebook-readonly-mode-progress.md](../../archive/python-progress/notebook-readonly-mode-progress.md) — mode étudiant
- [progress/notebook-test-enhancement-summary.md](../../archive/python-progress/notebook-test-enhancement-summary.md)

**V2 (2026-06)** :

- [../../wip/notebook-checkpoints-progress.md](../../archive/wip/notebook-checkpoints-progress.md) — checkpoints V1 (3 modes) + hint feature
- [../../wip/notebook-pdf-export-progress.md](../../archive/wip/notebook-pdf-export-progress.md) — pipeline Typst
- [../../wip/notebook-presentation-progress.md](../../archive/wip/notebook-presentation-progress.md) — mode présentation UbuSlides
- [../../wip/notebook-templates-progress.md](../../archive/wip/notebook-templates-progress.md) — templates V1
- [../../wip/notebook-ui-references.md](../../wip/notebook-ui-references.md) — benchmark Colab/Deepnote/Marimo + backlog UX
- [../../wip/checkform-unified-progress.md](../../archive/wip/checkform-unified-progress.md) — cosmetic AST transformers (réutilisé par les checkpoints)

_Vérifié le 2026-12-08._

---

## 3. Debugger

**Intégré dans le Playground** (mode Debug via le toggle Execute/Debug).

Outil de **visualisation d'exécution style Python Tutor**, en **enregistrer-puis-rejouer** : en mode
Debug l'exécution est enregistrée automatiquement (mode live), puis l'élève **navigue** librement
dans la trace (avant/arrière) via un scrubber.

| Fonctionnalité     | Détails                                                                                                                                                                                                                                  |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Moteur             | Tracer **`sys.settrace`** (`_chiphre_record_trace`) — **entre dans les fonctions** user (vraies frames, récursion, events `call`/`return`), ignore les libs (filtre `co_filename`)                                                       |
| Modèle             | **Enregistrer-puis-rejouer** : record de toute la trace, puis navigation. Plus de step live                                                                                                                                              |
| Mode live          | Auto-record à l'entrée en Debug + ré-enregistrement débouncé (600 ms) à chaque modif du code                                                                                                                                             |
| Trace              | Immuable, complète (budget `STEP_BUDGET = 1000` pas ; au-delà = tronquée)                                                                                                                                                                |
| Scrubber           | Slider sur toute la trace + play/pause (autoplay) + compteur « pas i/N »                                                                                                                                                                 |
| Marqueurs          | Verts (appel) / bleus (retour) / rouges (exception) sur la timeline, dérivés de la profondeur de pile                                                                                                                                    |
| Navigation         | ◄ ► pas précédent/suivant (**entre** dans les fonctions) · ►► **enjamber** (step-over) · saut au point d'arrêt précédent/suivant                                                                                                         |
| Points d'arrêt     | **Gouttière cliquable** dans l'éditeur (point rouge) → saut au prochain/précédent dans la trace                                                                                                                                          |
| Variables / Frames | Locals/globals par frame, badges type, indicateurs new/modified ; panneau _Frames_ réel                                                                                                                                                  |
| Heap Visualization | Layout **elkjs** (layered, arêtes orthogonales, croisements minimisés) — cartes positionnées + flèches SVG, **animées** (`animate:flip` + fondu, `reduced-motion`) ; couleur stable par `id()` ; fallback 2 colonnes si ELK indisponible |
| Highlight ligne    | Fond jaune de la ligne courante ; **ne déplace pas le curseur** ; scroll seulement si l'éditeur n'a pas le focus                                                                                                                         |
| Raccourcis         | F5 (forcer un ré-enregistrement) · F10 / F11 (pas suivant / précédent dans la trace)                                                                                                                                                     |

### Périmètre Heap

- **Sur la heap** : containers (list, dict, set, tuple, frozenset) + instances de classes utilisateur
- **Inline** : primitives (int, float, str, bool, None, complex, bytes)
- Cycles gérés via pré-insertion placeholder avant récursion

### Composants (`src/lib/components/python/debug/`)

`DebugToolbar`, `DebugPanel`, `VariablesPanel`, `VariablesHistory`, `CallStackPanel`, `MemoryDiagramView` (rendu **elkjs** : `diagram-graph.ts` + `diagram-layout.ts`, cartes `FrameCard`/`HeapCard`), `FramesPanel`/`HeapPanel` (désormais le fallback 2 colonnes), `RecursionTreeView` (onglet « Arbre d'appels » : `call-tree.ts` + `call-tree-layout.ts` elkjs mrtree, `f(args)→retour`, construction progressive au scrub, sous-problèmes dupliqués teintés).

### Progression

- [progress/python-debugger-progress.md](../../archive/python-progress/python-debugger-progress.md) — Phases 1-6 (heap viz incluse)
- [../../wip/python-debugger-scrubber-progress.md](../../archive/wip/python-debugger-scrubber-progress.md) — scrubber + moteur settrace + mode live
- [../../wip/python-debugger-improvements-roadmap.md](../../archive/wip/python-debugger-improvements-roadmap.md) — **roadmap des améliorations** (#1→#7)

### Dette / suites (settrace V1)

- **Indicateur de boucle** : retiré (M72) ; le champ `loops` des instantanés reste dans le protocole, toujours vide depuis le passage à `sys.settrace` — à réimplémenter si besoin.
- **Perf** : record-then-replay pilote ~1000 aller-retours `postMessage` (un `debug-step` par pas, `PlaygroundExecutor.recordDebugSession`) — optimisable en un message `debug-record`.

_Vérifié le 2026-12-08._

---

## 4. Exercises

**Routes** : `/python-exercises` (landing public), `/python-exercises/new` (création teacher), `/python-exercises/mine` (mes exos teacher avec liens éditer/copier/supprimer), `/python-exercises/[id]` (consultation publique avec soumission élève), `/python-exercises/[id]/edit` (édition teacher author-only), `/python-exercises/[id]/results` (suivi élèves teacher : auteur OU prof ayant assigné), `/python-exercises/[id]/results/[student_id]` (drill-down sur les soumissions d'un élève précis : code + verdict détaillé), `/python-exercises/students/[student_id]` (vue cross-exos pour un élève donné : tous les exos pertinents pour ce prof), `/python-exercises/my-progress` (dashboard élève : tous les exos sur lesquels j'ai une trace — submission, mastery, ou assignment).

Système d'exercices Python complet : création teacher, soumission élève (assignée + libre), validation côté client via Pyodide isolé, persistance des tentatives, mastery sticky, dashboards prof (résultats par exo, drill-down soumissions, vue par élève cross-exos) et dashboard élève ("Ma progression").

> **État** : module pédagogiquement complet. Les éléments du backlog ci-dessous sont low-priority, à reprendre après feedback prof réel.

### Validation V2 — couches orthogonales (refactor 2026-05-10)

`ValidationConfig` combine **deux axes indépendants**. Au moins l'un des deux doit être présent.

1. **`ast_requirements?`** — pré-check structurel sans exécution (`uses_loop`, `uses_recursion`, `defines_function`, `defines_class`, `uses_list_comprehension`, `no_global_variables`, `no_print`, `uses_import`).
2. **`behavior?`** — comportement runtime, discriminated union sur `kind` :
   - **`'output'`** — comparer `stdout` à une référence avec une stratégie expressive (`comparison`) :
     - `exact` : octet-pour-octet
     - `text` : whitespace souple, casse optionnelle
     - `numeric` : tolérance abs+rel, shapes flat/lines/grid, support virgule décimale
     - `custom` : _special judge_ — fonction Python `compare(expected, actual, stdin)` exécutée en namespace isolé pour chaque test case
     - 8 presets nommés + panneau "Personnaliser"
   - **`'unit_test'`** — appel positionnel d'une fonction nommée, comparé via une fonction Python récursive `_chiphre_compare` :
     - tuple ↔ list (la fonction peut retourner un tuple, l'attendu est une liste JSON — comparaison structurelle)
     - dict ↔ dict (clés + valeurs récursives)
     - numérique : tolérance configurable via le champ optionnel `tolerance: { eps_abs, eps_rel }` (compare avec `|a-b| ≤ max(eps_abs, eps_rel * max(|a|, |b|))`). Indispensable pour les algorithmes utilisant des transcendantales (`math.exp`, `math.log`) qui ne sont **pas** mandatées correctly-rounded par IEEE 754 — Pyodide et l'environnement de référence peuvent diverger de quelques ULP.
     - sinon `==` strict (string, bool, None)
   - **`'variable_check'`** — vérifie la valeur de variables du namespace après exécution du code de l'élève, sans imposer `print(...)`. Le teacher déclare `expected_vars: { x: 6, y: 7 }`, l'élève écrit `x = 2 * 3; y = x + 1` et c'est tout. Comparateur JS pur récursif (`validation/variable-compare.ts`) avec tolérance numérique, types stricts pour scalaires (`True ≠ 1`), tuple ≡ list au niveau JSON. Surface volontairement minimaliste : pas de stdin, pas de `setup_vars`, pas de `test_cases` multiples (utiliser `unit_test` pour ça). 42 tests unitaires + 14 tests Pyodide réels.
   - **`'reference_solution'`** — test différentiel : le teacher fournit une solution de référence cachée (`reference_code`), et le worker compare la fonction de l'élève contre elle sur un mix de **cas fixes** (sentinelles teacher-curated, `expected` hardcodé) et de **cas générés aléatoirement** (couverture large, reproductible via `seed`). Au moins un des deux doit être présent. Cas fixes : toutes les erreurs remontées. Cas générés : stop au 1er échec (focus contre-exemple style Hypothesis). Args deep-copiés via `copy.deepcopy` pour ne pas que reference et student se contaminent mutuellement. La référence répond à tous les cas avant que le code de l'élève soit chargé, puis elle est effacée de Python ; la comparaison se fait en JS (L230). Pour chaque cas généré, la graine (`seed + i`) est refixée juste avant l'appel de la référence et juste avant celui de l'élève : une fonction qui tire au hasard (`randint`) voit les mêmes nombres des deux côtés (même ordre de tirage exigé). Les cas fixes ne refixent pas la graine. Tests Pyodide réels : `exercise-validation-real.svelte.test.ts`.

**Pipeline** : si AST échoue → on s'arrête (`failed_layer: 'ast'`) ; sinon on exécute le behavior (`failed_layer: 'behavior'` ou `null` si tout passe). `ValidationResult.behavior_kind` indique quel kind a tourné (`'output' | 'unit_test' | 'variable_check' | 'reference_solution'`).

**Avant V2** (jusqu'au 2026-05-09) : 3 stratégies mutuellement exclusives (`output` | `unit_test` | `ast`), avec `ast + output_tests` comme seule combinaison possible. Le V2 supprime cette asymétrie : `ast + unit_test` est maintenant possible (cas typique : exo Bac avec fonction + défense `uses_loop`).

**Évolutions V2.1-V2.2** (2026-05-12 → 2026-05-13) : ajout de `variable_check` (4ème stratégie, anti-`print` boilerplate) puis `reference_solution` (5ème stratégie, test différentiel avec generator reproductible). Les deux suivent le même pattern orthogonal : combinables avec `ast_requirements`, types Zod + tests serveur + tests Pyodide réels.

### Locked zones — mode d'édition (orthogonal aux 5 stratégies)

**Ajouté 2026-05-13**. Mode d'édition où le teacher déclare des marqueurs `{{id | "default"}}` dans `starter_code` ; l'éditeur élève (`LockedPythonEditor.svelte` basé sur CodeMirror 6) rend ces zones surlignées + éditables, et **verrouille tout le reste** via `EditorState.transactionFilter`. Anti-triche paresseuse type `return 7` sur les exos `seuil()` parameterless.

| Élément                          | Description                                                                                                                                                             |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Parser (`utils/locked-zones.ts`) | `parseTemplate`, `reconstructCode`, `renderDefaults` — utilitaires purs, 38 tests                                                                                       |
| Composant élève                  | `LockedPythonEditor.svelte` — read-only outside zones, undo/redo passthrough, toast sur paste rejeté, bouton ↺ par zone                                                 |
| Composant teacher                | Preview live dans `ExerciseForm.svelte` (debounce 500ms), aide à la syntaxe, banner rouge si marqueurs malformés                                                        |
| Server gate                      | `superRefine` sur `createExerciseSchema` + `updateExerciseSchema` — refuse les marqueurs malformés au save                                                              |
| Stockage                         | Marqueurs inline dans `starter_code` (TEXT) — aucun schéma DB additionnel                                                                                               |
| Single-line uniquement (V1)      | Le `transactionFilter` rejette les inserts contenant `\n`. Couvre 100% des `# à compléter` actuels du corpus Bac.                                                       |
| Anti-bypass                      | UI uniquement (free-tier Vercel : pas de validation serveur). Acceptable car aucun résultat n'a de poids académique (« free-tier Vercel » : non vérifié le 2026-12-08). |
| Compatibilité                    | Orthogonal aux 5 stratégies. Exo sans marqueurs = `PythonEditor` classique (rétro-compat).                                                                              |

→ Voir [../../wip/python-locked-zones-progress.md](../../archive/wip/python-locked-zones-progress.md)

→ Voir ../../wip/python-validation-refactor-spec.md et [../../wip/python-validation-refactor-progress.md](../../archive/wip/python-validation-refactor-progress.md)

### Tests cachés

Chaque test case (`output` ou `unit_test`) supporte un flag `hidden?: boolean`. Quand `true`, le worker redacte `input`/`expected`/`actual`/`diff` avant de renvoyer le résultat — l'élève voit le verdict mais pas l'oracle. Anti-hardcoding et anti-reverse-engineering. Le résultat caché ne garde que `passed`, `hidden` et, en cas de plantage, un message neutre « Erreur pendant un test caché. » (`redactIfHidden`, `validation-core/runners.ts`) : le message d'origine pouvait porter ce que le code de l'élève y mettait, la valeur attendue comprise (L173). Limite connue : la config de validation, tests cachés compris, part dans la page de l'élève (seul `solution_code` est retiré par `GET /api/python-exercises/[id]`) ; des tests vraiment secrets demandent une correction côté serveur. Pour `unit_test`, la valeur attendue n'entre jamais dans l'espace de noms de l'élève : l'appel se fait dans un dictionnaire jetable vidé après chaque test, le résultat en sort en JSON et la comparaison se fait en JS (L209) : la valeur attendue n'entre jamais dans Python, si bien que, côté Python, ni une globale, ni la pile d'appel, ni un `__eq__` espion, ni `json`/`isinstance` remplacés, ni `gc.get_objects()` ne la donnent à l'élève. Les arguments d'un test caché, eux, passent forcément par sa fonction. Même chemin pour les cas fixes de `reference_solution` (L230). Limites connues (L274, registre) : le code de l'élève partage l'interpréteur et peut importer `js` ; en remplaçant `isinstance` ou `JSON.stringify`, il peut encore observer un comparateur personnalisé ou une valeur attendue, dans une seule validation. Un programme joué avant peut de même observer la solution de référence. Zod refuse une config dont tous les test_cases sont cachés (au moins 1 visible obligatoire ; vaut aussi pour les cas fixes de `reference_solution`).

### Soumissions

- **Mode assigné** : un teacher assigne un exo à une classe ou un élève via `POST /[id]/assign` (`due_date`, `max_attempts`). L'élève soumet via le bouton "Soumettre" qui consomme une tentative.
- **Mode libre** : tout élève authentifié peut soumettre sur un exo `is_public: true` sans assignment (`assignment_id: null`). Trace persistée mais pas de `max_attempts` ni `due_date`.
- **Aucun écran n'appelle `POST /[id]/assign`** (relevé le 2026-12-14). Le travail de la classe passe par le cahier de texte : le prof cite l'exercice dans une ligne, ou clique « Ajouter au cahier de texte » sur `/python-exercises/[id]` (bouton pour tout prof : il ne lit que ses exercices et les publics). « Fait » dans « Mon travail » = un essai réussi (mon-travail PR 9, cf. [cours-et-chapitres.md](../cours-et-chapitres.md)).
- **Anonyme** : bouton "Soumettre" grisé avec tooltip _"Connecte-toi pour suivre tes progrès"_. Bouton "Vérifier" reste actif (Pyodide local, pas de trace).
- **Teacher** : bouton "Soumettre" caché ; testing via "Vérifier".

Le verdict est calculé **côté navigateur** (Pyodide) : il n'est pas re-vérifié côté serveur (la re-vérification, phase 1b, a été abandonnée et ses objets SQL supprimés par `20261016103000_python_recheck_supprime.sql`).

Sur la page consultation, un panneau historique repliable affiche les 10 dernières tentatives de la personne connectée (jamais celles de ses élèves pour un prof) (icône succès/échec + numéro + date relative + badge "Libre" si applicable + bouton "Charger ce code", absent en mode zones verrouillées).

### Mastery automatique (Bloc B)

Statut sticky `mastered` (au moins 1 soumission correcte) ou `needs_review` (a essayé sans réussir), absence de row = `not_worked`. Auto-dérivé via le trigger `update_python_mastery_on_submission` sur INSERT dans `python_exercise_submissions` (UPSERT `ON CONFLICT DO UPDATE WHERE status != 'mastered'` — sticky-mastered : une fois acquis, jamais reverti). Le trigger est SECURITY DEFINER (migration `20261209224228`, garde : `NEW.student_id = auth.uid()` pour un élève) et la table n'a **aucune policy d'écriture** : un élève ne se déclare pas « maîtrisé » sans rendre une soumission (l'exactitude de la soumission reste celle que calcule le client, sans revérification serveur : [ADR 0010](../../adr/0010-pas-de-reverification-serveur-python.md)). Jusque-là (trigger INVOKER), toute soumission échouait en 42501. Endpoints `GET /mastery` (global) et `GET /[id]/mastery` (par exo). Badge "Maîtrisé" / "À retravailler" sur la page consultation.

### Page résultats prof (Bloc C)

Route `/python-exercises/[id]/results` accessible aux profs auteur **OU** ayant assigné cet exo (pour un non-auteur, le `eq('assigned_by', user.id)` est le seul gate authz côté load). Compose 4 sources DB en `StudentRow[]` : assignments + class_members + submissions + mastery. UI : 4 cards stats (élèves concernés / mastered / needs_review / not_started + % maîtrise), filtre par classe (MySelect, visible si >1 classe), table sortable par nom / tentatives / dernière activité, badges colorés.

Mapping mastery à 3 valeurs alignées sur la DB : `mastered` (sticky DB) / `needs_review` ("À retravailler", DB row OR submissions sans row) / `not_started` (rien). Mêmes mots et mêmes couleurs côté élève (page consultation) que côté prof. Bouton "Voir les résultats" sur la page consultation, visible uniquement aux profs avec accès (`canViewResults` calculé au load).

### Tags

Les tags d'un exercice Python vivent dans la jonction unifiée `resource_tags` (`src/lib/server/resource-tags.ts`) et le catalogue commun `tags` (`/api/tags`) ; `python_tags`, `exercise_tags` et `python_exercise_tags` ont été supprimées (`20260908180000_drop_legacy_tag_shapes.sql`). Le contrat API reste `tags: string[]` (résolution serveur).

### Endpoints

| Endpoint                                        | Action                                                                                                                                       |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `POST /api/python-exercises`                    | Créer (teacher)                                                                                                                              |
| `GET /api/python-exercises`                     | Lister (filtres : level, tags, is_public, author_id, pagination)                                                                             |
| `GET/PUT/DELETE /api/python-exercises/[id]`     | Auteur full ; autres : sans `solution_code` (RLS + strip API)                                                                                |
| `POST /api/python-exercises/[id]/assign`        | Assigner classe ou élève (due_date, max_attempts)                                                                                            |
| `POST /api/python-exercises/[id]/submit`        | Soumettre solution (mode assigné OU libre si `is_public: true`)                                                                              |
| `GET /api/python-exercises/[id]/my-submissions` | Soumissions de la personne connectée seulement (`student_id = user.id`, prof compris : la RLS du prof rend aussi celles de ses élèves, V286) |
| `GET /api/python-exercises/[id]/results`        | Résultats agrégés (teacher)                                                                                                                  |
| `GET /api/python-exercises/mastery`             | Mastery globale de l'élève sur tous les exos                                                                                                 |
| `GET /api/python-exercises/[id]/mastery`        | Mastery de l'élève sur un exo                                                                                                                |

### Sécurité

- Triggers DB : `auto_submission_attempt_number`, `enforce_max_attempts`, `submission_rate_limit`
- Submissions immutables (no UPDATE)
- Étudiants ne voient jamais `solution_code` (RLS + strip API)
- Validation 100% Zod (UUID, output comparison discriminated union, hidden refine "au moins 1 visible")
- Isolation namespace Pyodide : chaque validation tourne dans un dict Python neuf
- Tests cachés : redaction côté worker avant `postMessage` (les fields ne traversent pas la frontière)

### Composants UI

- `ExerciseForm.svelte` — formulaire réutilisable création + édition (props `initialForm`, `mode: 'create' | 'edit'`, `cancelHref?`, `onSubmit`). Possède son propre executor Pyodide pour le bouton "Vérifier" et clone `initialForm` au mount pour éviter l'aliasing parent. Exporte `ExerciseFormState` + `emptyExerciseForm()` depuis son `<script module>`. Inclut un champ `source` libre (200 chars) pour indiquer l'origine de l'exercice (ex : "Bac Polynésie 09/2024 Q2.b").
- `ExerciseStrategyEditor.svelte` — éditeur teacher unifié pour la config V2 (deux sections orthogonales : AST requirements + Behavior). Pour `output` : sélecteur preset + panneau personnalisé. Pour `unit_test` : JSON drafts pour args/expected.
- `ExerciseValidationResult.svelte` — affichage du résultat (banner + AST issues + détails `<details>` par test case, mode opaque pour les tests cachés). Adapté V2 : surface `failed_layer` (`'ast'` / `'behavior'` / `null`) et `behavior_kind`.
- **Bouton "Appeler" dans la toolbar de l'éditeur** (page consultation `/python-exercises/[id]`, exos `behavior?.kind === 'unit_test'`) — l'élève appelle la fonction avec des args personnalisés sans écrire de `print()`. Le formulaire vit au-dessus de l'éditeur Python : `funcname(` + input + `)` + ▶ icône, mais le `funcname(...)` n'est rendu **que si au moins un test case déclare des args positionnels** (`callTakesArgs`). Pour les fonctions parameterless, seule l'icône ▶ est affichée — le `title` du bouton porte « Appeler funcname ». Args parsés en JSON après wrap `[...]` (donc `4` ou `1, 2` ou `[1,2,3]` marchent). Implémenté en réutilisant `executor.validateExercise()` avec un test case unique à `expected: null` pour lire `actual` (zéro changement worker).
- **Panneau "Tester ma fonction"** (sous l'éditeur) — n'apparaît que lorsque l'élève a déjà appelé la fonction au moins une fois (résultat, erreur, ou historique non vide). Affiche le retour courant, l'éventuelle erreur runtime, et un `<details>` "Historique" listant les 5 derniers appels.
- **Bouton "Copier le lien"** sur la page consultation, visible aux teachers : copie l'URL publique de l'exo.
- Composants Pyodide partagés : `PythonEditor`, `PythonOutput`, `PlaygroundExecutor`

### Module `form-mapping.ts`

`src/lib/components/python/exercises/form-mapping.ts` centralise les transformations DB row ↔ ExerciseFormState ↔ PUT body (`buildInitialForm`, `buildSubmitBody`, `emptyExerciseForm`). Les pages create/edit et le script de round-trip importent les **mêmes fonctions** — pas de duplication, pas de drift silencieux possible.

Sémantique trim (vue par le test de round-trip) :

- `title`, `source` : single-line, `.trim()` (espaces accidentels coupés)
- `description`, `instructions`, `starter_code` : multi-line, **préservés byte-for-byte** (les newlines finaux des codes Python sont conservés). Seul le check vide → `null` utilise `.trim() === ''`.
- `solution_code` : préservé byte-for-byte, jamais touché.

### Test de round-trip — `scripts/test-exercise-round-trip.ts`

Script lecture-seule qui :

1. Lit chaque exercice (admin Supabase) + tags du junction
2. Sauvegarde la row dans `/tmp/exo-<UUID>-backup-<timestamp>.json`
3. Simule la chaîne `buildInitialForm → buildSubmitBody`
4. Diff la row originale vs ce qui serait sauvegardé champ par champ

```bash
pnpm tsx scripts/test-exercise-round-trip.ts          # tous les exos
pnpm tsx scripts/test-exercise-round-trip.ts <UUID>   # un seul
```

Une diff vide garantit qu'éditer-puis-sauvegarder-sans-changement ne mute pas la DB. Cas surface attrapé par cette protection : un `.trim() || null` qui grignotait les `\n` finaux du `starter_code`.

### Corpus seedé

Des exercices Bac (2021-2025, académies françaises) ont été seedés en base par des migrations de données, aujourd'hui repliées dans la baseline (`20260616220000_baseline_schema.sql` ne contient aucun seed) : leur nombre et leur contenu en prod ne se vérifient pas dans le dépôt (non vérifié le 2026-12-08). Leurs stratégies ont été converties vers `variable_check`, `reference_solution` et des marqueurs de zones verrouillées.

**Scripts d'audit conservés** :

- `scripts/audit-bac-exercises-for-reference-solution.ts` — classifie chaque Bac en STRONG/WEAK/NO candidate pour `reference_solution`.
- `scripts/audit-bac-locked-zones-candidates.ts` — détecte les exos avec `# à compléter` dans leur starter (candidats locked-zones).
- `scripts/generate-bac-reference-solution-migration.ts` + `scripts/generate-bac-locked-zones-migration.ts` — émettent leurs migrations à partir de la DB live.

### Progression

- [progress/python-exercises-api-progress.md](../../archive/python-progress/python-exercises-api-progress.md) — endpoints initiaux + sécurité
- [progress/python-validation-implementation.md](../../archive/python-progress/python-validation-implementation.md) — runner client
- [progress/python-shared-types.md](../../archive/python-progress/python-shared-types.md) — types partagés
- [../../wip/python-exercises-executor-progress.md](../../archive/wip/python-exercises-executor-progress.md) — exposition `validateExercise`
- [../../wip/python-exercises-namespace-isolation-progress.md](../../archive/wip/python-exercises-namespace-isolation-progress.md) — fix isolation
- [../../wip/output-comparison-v2-progress.md](../../archive/wip/output-comparison-v2-progress.md) — refonte API output (presets + tolérance numérique)
- [../../wip/hidden-tests-progress.md](../../archive/wip/hidden-tests-progress.md) — tests cachés
- [../../wip/free-practice-submissions-progress.md](../../archive/wip/free-practice-submissions-progress.md) — bouton Soumettre + soumissions libres + historique
- [../../wip/custom-comparator-progress.md](../../archive/wip/custom-comparator-progress.md) — comparateur Python custom (special-judge)
- [../../wip/tags-normalization-progress.md](../../archive/wip/tags-normalization-progress.md) — colonnes `tags TEXT[]` → tables de jonction (math + Python)
- [../../wip/python-exercises-results-page-progress.md](../../archive/wip/python-exercises-results-page-progress.md) — page résultats prof (Bloc C)
- [../../wip/python-exercises-drill-down-progress.md](../../archive/wip/python-exercises-drill-down-progress.md) — drill-down soumissions par élève
- [../../wip/python-exercises-per-student-progress.md](../../archive/wip/python-exercises-per-student-progress.md) — vue par élève cross-exos

### Backlog (low priority — attendre feedback prof)

- [ ] **Export CSV** des résultats — utile en réunion parents, ratio valeur/effort moyen
- [ ] **Realtime** sur `python_exercise_submissions` — gadget UX, F5 fait l'affaire
- [ ] **Tests API filtres GET list** (`tags`/`is_public`/`author_id`/`level`) — qualité technique pure, à traiter si bug remonte
- [ ] **Custom comparator V2** — étendre `custom` à `unit_test`, server-side validation pour tests vraiment cachés. Niche : profs Python avancés avec besoin custom (logique non-equality)

_Vérifié le 2026-12-08._

---

### Usage hors des exercices — case « programme Python » des modèles de questions (outil 49, 2026-11-28)

Le même pipeline de validation sert une case de modèle de question (bloc ```python-a-ecrire,
[ubumark.md](../ubumark.md), [questions.md](../questions.md) § Affichage et saisie) :
`judgePythonCase` (`src/lib/questions/python/judge-python-case.ts`) appelle `validateExercise` d'un
`PlaygroundExecutor` partagé par la page (`components/question-inputs/python-case-runtime.svelte.ts`,
chargé à la demande), **un appel par essai** : comportement `reference_solution` (solution de
l'auteur en `reference_code`), `generator` réduit au tuple des arguments de l'essai
(`seuil(2)` → `code: '(2,)'`, `count: 1`, `seed: 0`) ; exigences (`defines_function` de la fonction
demandée, `uses_loop` pour `boucle`, `no_print` pour `sans print`) et syntaxe au premier appel
seulement ; arrêt au premier essai raté. Aucun changement du worker ni de ses comparaisons. Le
message cite l'essai tel que l'auteur l'a écrit (`seuil(2) : ta fonction rend 0, on attendait 1.`) ;
erreurs de syntaxe courantes traduites. Boucle sans fin : au délai du fil principal
(`timeout_ms` 5 s + 5 s de marge), l'exécuteur relance lui-même son worker (V262) ; le runtime
garde le même exécuteur. Pas d'autocomplétion dans l'éditeur de la case.
Jamais côté serveur : la case n'entre dans aucun contrôle noté. Test avec le vrai Pyodide :
`src/lib/questions/python/__tests__/judge-python-case-real.svelte.test.ts` (motif `*-real`, hors CI
ordinaire).

_Vérifié le 2026-12-08._

## 5. Examples Library

**Intégrée dans le Playground** via l'onglet "Bibliothèque" du dialog "Ouvrir un fichier".

100 exemples curés en 10 catégories, stockage statique (fichiers `.py` importés via Vite `?raw`).

### Catalogue

| Catégorie              | v1     | Extension v2 | Total   |
| ---------------------- | ------ | ------------ | ------- |
| Bases                  | 8      | +9           | **17**  |
| Fonctions              | 4      | +7           | **11**  |
| OOP                    | 3      | +5           | **8**   |
| Strings                | 2      | +5           | **7**   |
| Exceptions             | 2      | +3           | **5**   |
| I/O                    | 2      | +3           | **5**   |
| Maths                  | 4      | +9           | **13**  |
| Visualisation          | 3      | +6           | **9**   |
| Algorithmes            | 2      | +12          | **14**  |
| **Hasard** _(nouveau)_ | 0      | +11          | **11**  |
| **Total**              | **30** | **+70**      | **100** |

### Niveaux (tags)

`college`, `lycee`, `nsi`, `superieur`.

### UI

- Onglet "Bibliothèque" dans `PythonFileManager`
- Layout split : liste filtrée + aperçu lecture seule
- Recherche full-text (titre, description, **tags**)
- Chips taggables (active/inactive)
- Modal de confirmation si éditeur modifié non sauvegardé

### Progression

- [progress/python-examples-library-progress.md](../../archive/python-progress/python-examples-library-progress.md) — 7 commits, 25 tests

_Vérifié le 2026-12-08._

---

## 6. Cloud Files

**Intégrée dans le Playground** via la toolbar (Nouveau / Ouvrir / Sauvegarder).

Stockage Supabase des fichiers Python avec assignation enseignant→classe.

### Tables

- `python_files` — fichiers utilisateur (50 max par user, trigger d'enforcement)
- `python_file_assignments` — assignations classe (RLS via helpers `SECURITY DEFINER`)

### Endpoints

| Endpoint                 | Action                           |
| ------------------------ | -------------------------------- |
| `POST /api/python-files` | Créer fichier                    |
| `GET /api/python-files`  | Lister (mes fichiers + assignés) |
| `GET/PUT/DELETE /[id]`   | CRUD                             |

Les routes `/[id]/assign` et `/students`, que rien n'appelait, ont été supprimées (L173, décision de David du 2026-12-18) : aucun écran ne permet d'assigner un fichier ; l'onglet élève des fichiers assignés (`PythonFileManager`) lit les assignations existantes par `GET /api/python-files?includeAssigned=true`.

### UI

- `PythonFileManager` — dialog avec onglets Mes fichiers / Fichiers assignés (élèves seulement) / Bibliothèque
- `PythonSaveDialog` — sauvegarde/mise à jour
- `PythonMigrationPrompt` — migration localStorage → cloud (au login)

### Progression

- [progress/python-files-progress.md](../../archive/python-progress/python-files-progress.md) — DB + API + UI

_Vérifié le 2026-12-08._

---

## Schémas DB

Les migrations antérieures au 2026-06-16 sont repliées dans `supabase/migrations/20260616220000_baseline_schema.sql` (tables, triggers, RPC, policies de ce chapitre comprises). Schéma de référence : [base-de-donnees.md](../base-de-donnees.md).

| Table / objet                                     | Rôle                                                                                                                                                                               |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `python_files`, `python_file_assignments`         | Fichiers du playground (limite 50 par utilisateur, trigger `python_files_limit_trigger`) et assignations                                                                           |
| `profiles.python_settings` (JSONB)                | Réglages du playground                                                                                                                                                             |
| `python_exercises`, `python_exercise_assignments` | Exercices (`level` : college/lycee/nsi/etudiant, `source` ≤ 200 car., `validation_config` V2 `{ast_requirements, behavior}`)                                                       |
| `python_exercise_submissions`                     | Soumissions immuables ; triggers `auto_submission_attempt_number`, `enforce_max_attempts`, `submission_rate_limit`                                                                 |
| `python_exercise_mastery`                         | Maîtrise sticky `mastered` / `needs_review`, alimentée par `update_python_mastery_on_submission`                                                                                   |
| `python_notebooks`, `python_notebook_assignments` | Carnets (`is_template`, `template_category`, index partiel `idx_python_notebooks_is_template` ; `source_notebook_id` : copie d'élève, unique par élève et origine) et assignations |
| `python_notebook_checkpoint_runs`                 | Verdicts des checkpoints (PK `notebook_id, user_id, cell_id`, 4 policies) ; RPC `upsert_checkpoint_run`, `mark_checkpoint_hint_revealed` (SECURITY INVOKER)                        |

Migrations postérieures à la baseline qui touchent ces tables : tags unifiés (`20260908130000`, `20260908160000`, `20260908180000`), retrait de l'accès des membres archivés (`20260912170000_archived_members_lose_python_access.sql`), suppression de la re-vérification serveur (`20261016103000_python_recheck_supprime.sql`), copie de l'élève d'un carnet assigné (`20261218113209_carnet_copie_eleve.sql`).

Helpers `SECURITY DEFINER` partagés : `is_teacher_of_student`, `is_student_in_class`, `is_teacher_of_class`, `is_admin`, `is_file_assigned_to_student`, `is_notebook_assigned_to_student`, `count_user_python_files`, `count_user_notebooks`.

_Vérifié le 2026-12-18._

---

## Index chronologique

→ Voir [progress/INDEX.md](../../archive/python-progress/INDEX.md) pour le récap chronologique de tous les jalons (~100+ commits, 2025-12-04 → 2026-05-09).

_Vérifié le 2026-12-08._

---

## Tests

```bash
# Store playground, composant de sortie
pnpm test:client src/lib/stores/__tests__/pythonPlayground.svelte.test.ts
pnpm test:client src/lib/components/python/__tests__/PythonOutput.svelte.test.ts

# Debugger
pnpm test:server src/lib/shared/python/debug/__tests__/types.test.ts
pnpm test:server src/lib/shared/python/worker/__tests__/messages.debug.test.ts
pnpm test:client src/lib/components/python/debug/__tests__/heap-utils.test.ts

# Bibliothèque d'exemples
pnpm test:server src/lib/data/python-examples/

# Notebook : import/export .ipynb, checkpoints, PDF
pnpm test:server src/lib/utils/__tests__/notebook-import.test.ts
pnpm test:server src/lib/utils/__tests__/notebook-export.test.ts
pnpm test:client src/lib/components/notebook/__tests__/CheckpointCell.svelte.test.ts
pnpm test:server src/lib/server/validation/__tests__/notebooks.test.ts
pnpm test:server src/lib/typst/generators/__tests__/notebook-generator.test.ts
pnpm test:server src/lib/typst/__tests__/notebook-pdf.test.ts
pnpm test:server src/lib/mathAST/__tests__/cosmetic-transforms.test.ts

# Executor + validation
pnpm test:client src/lib/shared/python/execution/__tests__/base-executor.svelte.test.ts
pnpm test:client src/lib/shared/python/execution/__tests__/exercise-validation-real.svelte.test.ts
pnpm test:server src/lib/shared/python/validation/__tests__/output-compare.test.ts
pnpm test:server src/lib/shared/python/validation/__tests__/variable-compare.test.ts
pnpm test:server src/lib/utils/__tests__/locked-zones.test.ts
```

_Vérifié le 2026-12-08._

---

## Performance

_(Mesures non vérifiées le 2026-12-08.)_

| Scénario             | Initial (MB) | Temps | Notes                       |
| -------------------- | ------------ | ----- | --------------------------- |
| **Initial load**     | ~10          | 2-4s  | Pyodide + stdlib uniquement |
| **First NumPy**      | +5           | +1-2s | Lazy à l'import             |
| **First Matplotlib** | +8           | +2-3s | Lazy à l'import             |
| **First Plotly**     | +3           | +1s   | CDN, cache navigateur       |

**Avant lazy loading** : ~26MB / 5-10s (tous packages préchargés).

Service Worker active : 0 réseau au 2e chargement (cache-first sur `cdn.jsdelivr.net` et `cdn.plot.ly`, `static/service-worker.js`).

_Vérifié le 2026-12-08 (mesures de taille et de durée exceptées)._

---

## Lacunes connues / TODO

- [ ] Exercices : export CSV, realtime, custom comparator V2
- [ ] a11y des SVG du debugger : seul un `aria-label` sur le diagramme mémoire (`MemoryDiagramView`), pas de navigation clavier ni lecteur d'écran dans les cartes et les flèches — voir `docs/pratiques/warning-svelte.md`
- [ ] Tests composants notebook (`CheckpointCell`, carnet d'élève lu par autrui, sorties MIME restreintes, glisser-déposer ✅ ; les autres `.svelte` non testés, manuels)
- [ ] Variable inspector sidebar dans notebook
- [ ] Notebook search (find in cells)
- [ ] Soumission par requête directe à la base (sans passer par l'API, relevé le 2026-12-09, #3823) : `is_correct` vient du client (ADR 0010, assumé), et le **consentement parental** n'est pas vérifié par la base — aucune policy du projet ne le lit (sujet transversal, futur chantier)
- [ ] `max_attempts` contournable : la soumission sans distribution (`assignment_id` nul) échappe à `check_max_attempts` ; à corriger quand un prof utilisera la limite (aucune distribution en prod au 2026-12-09)

### Backlog Notebook V2 (post-V1 features 2026-06)

**Checkpoint cells / présentation** :

- [ ] « Run all above » sur les slides checkpoint (équivalent Jupyter)
- [ ] Reset kernel button dans le header présentation
- [ ] Refactor type union discriminée propre sur `NotebookCell` (élimine le cast `as CheckpointCell`)
- [x] **Affichage tentatives élève sur le dashboard Résultats** (livré — compteur hybride DB + in-memory)

**Templates V2** :

- [ ] Aperçu inline des 3-4 premières cellules dans `TemplateCard`
- [ ] Catégories prédéfinies via `MySelect` (dropdown + fallback texte libre)
- [ ] Templates système UbuMaths seedés par migration (TP intro Python, Stats descriptives, Tracé matplotlib)
- [ ] Compteur d'usages (`clone_count`) + tri "Plus utilisés"
- [ ] Édition d'un template depuis la gallery (sans rouvrir l'éditeur)
- [ ] Filtres/recherche dans la gallery

**PDF** :

- [ ] Page de garde personnalisable via templates Typst
- [ ] Export PDF par élève depuis dashboard résultats (avec statuts checkpoints)
- [ ] Batch zip "PDFs de toute la classe"
- [ ] Parser HTML pour les `text/html` DataFrames (au lieu du fallback text/plain)

**MarkdownCell V2** :

- [ ] Upload image vers bucket `notebook-images` (bucket dédié + RLS + service)
- [ ] Système de variables (paramétrisation par élève, comme exos)

_Vérifié le 2026-12-08._
