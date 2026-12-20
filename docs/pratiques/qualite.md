---
rubrique: claude
verifie: 2026-12-08
---

# Les relecteurs automatiques du code

Référence synthétique pour Claude : **linting/checks**, **validation Zod**, **tests**. Détail : [docs/pratiques/tests.md](tests.md) · règles condensées dans [CLAUDE.md](../../CLAUDE.md).

## En clair

### Ce que ça fait

Avant d'atteindre le site, chaque changement de code passe par une série de relecteurs
automatiques. Certains vérifient la forme (mise en page du code, erreurs grossières), d'autres le
sens (les types : une fonction qui attend un nombre ne reçoit pas un texte). Les plus rapides
tournent à chaque commit, en deux secondes ; les plus lents tournent dans la CI, et une PR rouge ne
se merge pas.

L'autre pilier est la **validation des entrées**. Le serveur ne croit rien de ce que lui envoie
un navigateur : chaque demande est d'abord comparée à une description stricte de ce qui est permis
(un « schéma Zod »), avec des bornes. Ce qui n'y correspond pas est refusé, avant tout traitement.

Exemple : supposons qu'une page envoie au serveur la réponse d'un élève. Le serveur vérifie que l'identifiant de la
question a la bonne forme, que la réponse n'est pas un texte de plusieurs mégaoctets et que la
liste des réponses n'en compte pas dix mille. Une demande trafiquée reçoit un refus poli, au lieu
de faire tomber le serveur ou d'écrire n'importe quoi en base.

### Comment s'en servir

**Claude** : valider toute entrée d'une route avec un schéma borné, rangé par domaine dans
`src/lib/server/validation/` ; lancer `pnpm check:incremental` (0 erreur) et `pnpm lint:fast`
avant de pousser ; laisser les hooks faire le reste, sans jamais les contourner.

**David** : rien à faire. Une CI rouge sur une PR n'est pas à lui de la réparer ; elle bloque le
merge jusqu'à correction.

### Les décisions et pourquoi

- **Zod sur toute entrée, imposé par le lint** : une règle maison fait échouer la CI sur toute
  route de `src/routes/api/` qui lit une entrée sans la valider. Une règle écrite seulement dans
  `CLAUDE.md` s'oublie ; une règle vérifiée ne s'oublie pas.
- **Toujours des bornes** (longueur, taille des listes, forme des identifiants) : un champ sans
  limite permet d'envoyer un texte énorme et d'occuper le serveur. Le site est public et sert des
  mineurs.
- **Refuser proprement plutôt que planter** : un refus « 400 » avec un message en français, jamais
  une erreur brute qui ferait croire à une panne.
- **Des relecteurs rapides au commit, les lents en CI** : le lint complet prend environ 9 minutes
  sur le Mac ; le lancer à chaque commit ralentirait tout le monde. Le lint rapide (2,5 s) rejoue
  les mêmes règles bloquantes, ce qui suffit à éviter presque toutes les surprises en CI.

### Ce qu'on pourrait améliorer

- **72 exceptions d'accessibilité** sont tues dans les composants Svelte (au 2026-12-08) : une
  dette connue, suivie dans [warning-svelte.md](warning-svelte.md).
- **La règle Zod ne surveille que `src/routes/api/`** : une action de formulaire ou un chargement
  de page qui lit une entrée échappe à la vérification automatique.

---

## Linting & checks

> ⚠️ **Un seul gros process à la fois** (cf. `CLAUDE.md §Gros process`) : `pnpm check`, `pnpm build`, `pnpm lint` sont autorisés en local, sous le verrou de `scripts/gros-process.sh` (le même que `check:incremental`) (plus gros process 4 à 6 Go, mesuré le 2026-09-29 sur Mac mini M6 24 Go, swap +0). `svelte-check` sans `--incremental` et `tsc --noEmit` meurent sur le tas par défaut de Node (~4 Go) : limite de Node, pas de la RAM.

| Outil                        | Où                    | Détail                                                                                                                                                                          |
| ---------------------------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **oxlint** (Rust, rapide)    | pre-commit local      | `.lintstagedrc.js` : `oxlint --fix` sur `.{js,ts}` staged + `prettier`. Bloque sur **erreurs** seulement (warnings non bloquants).                                              |
| **prettier**                 | pre-commit + CI       | `prettier --check . --cache` en CI (job _Lint_) ; `pnpm format:check` (fichiers suivis) au pre-push ; `--write` au commit.                                                      |
| **eslint** (complet)         | CI + local en fond    | 530 s en local (mesuré le 2026-09-29) → en arrière-plan. Couvre `eslint-plugin-svelte` + la règle custom Zod. `lint:fast` (~2,5 s) au quotidien.                                |
| **`pnpm check:incremental`** | local, **avant push** | TS + Svelte, ~18 s (moteur `--tsgo` depuis le 2026-10-10 ; heap 4096, `svelte-kit sync` conditionnel ; `FRESH=1` pour forcer après suppression/renommage). **0 erreur exigée**. |

- Le hook pre-commit est **léger** → `--no-verify` **n'est plus nécessaire**.
- eslint complet en local : `pnpm lint` en arrière-plan (530 s) ; en ciblé : `npx eslint <fichiers>`.
- `pnpm format <ses fichiers>` = `prettier --write` (jamais de glob ni `format:all` : il reformaterait le travail des autres sessions).

---

## Input Validation with Zod

**Règle n°1 (non négociable)** : toute entrée externe d'une route API est validée par **Zod** — `request.json()`, query params, params dynamiques. Toujours borner : `.min()`/`.max()`, tailles de tableaux, `.uuid()`.

**Application automatique** : la règle eslint custom **`custom/require-zod-validation`** est en **`error`** sur `src/routes/api/**/*.ts` (`eslint.config.js`). Une route API sans validation **casse la CI** (et `eslint-rules/require-zod-validation.js` a ses propres tests : `pnpm test:lint-rules`).

**Lib** : `src/lib/server/validation/` — ~80 fichiers **par domaine** (`worksheets.ts`, `classes.ts`, `auth.ts`, …) + `common.ts` (schémas partagés : `uuidSchema`, `paginationSchema`, `roleSchema`…) + `response-utils.ts` + `__tests__/`. **Messages d'erreur en français.**

**Pattern canonique** (`safeParse` → `error(400)`, jamais `.parse()` qui throw brut) :

```ts
import { z } from 'zod';
import { error } from '@sveltejs/kit';
import { createWorksheetSchema } from '#lib/server/validation/worksheets.ts';

const v = createWorksheetSchema.safeParse(await request.json());
if (!v.success) throw error(400, v.error.issues[0].message);
const data = v.data; // typé, sûr
```

Query params — construire un objet depuis `url.searchParams` puis valider :

```ts
const q = listWorksheetsQuerySchema.safeParse({ page: url.searchParams.get('page') ?? '1' });
if (!q.success) throw error(400, q.error.issues[0].message);
```

**Anti-patterns** :

- ❌ `await request.json()` consommé sans `safeParse`.
- ❌ Validation manuelle ad-hoc (`if (typeof x !== 'string')`) au lieu d'un schéma.
- ❌ Schéma sans bornes (`z.number()` nu, `z.array()` sans `.max()`) → risque DoS.
- ❌ `z.any()` / `z.unknown()` pour contourner la validation.

---

## Tests

Tout le système de tests (où ranger un test, projets vitest, ce qui tourne en local / PR / nuit, tests d'intégration) : **[tests.md](tests.md)**.
Rappel non négociable : RLS / `SECURITY DEFINER` / triggers / policies → tests d'intégration avec un client **authentifié**, jamais un smoke-test `auth.uid()` NULL.

---

## État qualité (repères)

- `pnpm check` (CI, scope `tsconfig.check.json`) : **0 erreur** exigée.
- Svelte : 0 erreur ; 72 `svelte-ignore a11y_*` dans `src/` au 2026-12-08 (dette connue → [docs/pratiques/warning-svelte.md](warning-svelte.md)).

---

> Voir aussi : [svelte-typescript.md](svelte-typescript.md) · [base-de-donnees.md](base-de-donnees.md) · [git-workflow.md](git-workflow.md).

Revérifiée en entier le 2026-12-08 (`verifie:`).
