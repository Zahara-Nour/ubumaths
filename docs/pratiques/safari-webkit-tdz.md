---
rubrique: claude
couvre:
  - src/routes/+layout.ts
  - src/hooks.client.ts
verifie: 2026-12-08
---

# L'erreur 500 sur iPhone et iPad, et sa correction

## En clair

### Ce que ça fait

Sur iPad et iPhone, Chiphre a longtemps affiché de temps en temps une page « erreur 500 » au
chargement, avec le message « Cannot access 'universal' before initialization ». Le serveur n'y
était pour rien : l'erreur naissait dans le navigateur, si bien qu'aucun journal de Vercel ne la
montrait.

La cause est un défaut connu du moteur de Safari (WebKit), que partagent tous les navigateurs
d'iPhone et d'iPad, Chrome compris. Quand le tout premier fichier de code du site est très gros,
Safari peut en lancer une partie avant qu'une autre soit prête. Chrome ne le fait jamais ; Safari,
seulement parfois, selon le réseau et l'appareil, d'où une panne intermittente.

Le remède : garder ce premier fichier petit. La grosse bibliothèque de connexion à la base
(Supabase) n'y est plus incluse d'emblée ; elle est chargée juste après, au moment où on en a
besoin. Le fichier est passé de 231 Ko à 49 Ko, trop peu pour que Safari
s'emmêle.

### Comment s'en servir

**Claude** : dans le fichier de chargement racine du site (`src/routes/+layout.ts`), n'ajouter
que de petits imports, ceux de la liste plus bas ; toute bibliothèque lourde se charge à la
demande (`await import(…)`). Après un changement de ce fichier, faire un build et vérifier la
taille du fichier produit (sous 100 Ko).

**David** : rien à faire. S'il revoit cette erreur sur un iPad, la page d'erreur en garde le
détail sous « Détails techniques » : une capture suffit à la diagnostiquer.

### Les décisions et pourquoi

- **Contourner plutôt qu'attendre Apple** : le défaut est signalé chez WebKit, sans date de
  correction, et il touche tout visiteur sur iPhone ou iPad.
- **Une liste fermée d'imports permis**, chacun avec ce qu'il entraîne : un import qui a l'air
  petit peut en tirer cent autres derrière lui.
- **L'erreur affichée sur la page, pas seulement dans la console** : sur un iPad, ouvrir la
  console demande un Mac et un câble. Une capture d'écran de l'élève ou de David suffit.

### Ce qu'on pourrait améliorer

- **Rien ne surveille la taille du fichier** : la vérification se fait à la main, après un build.
  Un import lourd ajouté par mégarde ne serait vu qu'au retour de la panne.
- **Le défaut ne se reproduit pas à volonté** : aucun test ne peut prouver qu'il est parti pour de
  bon.
- **Cette doc est restée en anglais**, contrairement au reste.

## The Problem

On iPad/Safari (all iOS browsers use WebKit), users get an intermittent **500 error** with:

```
Cannot access 'universal' before initialization
```

This error does NOT appear in Vercel server logs because it's a **client-side** error during hydration.

## Root Cause

This is a **known WebKit bug** ([webkit.org #242740](https://bugs.webkit.org/show_bug.cgi?id=242740)) related to ES module initialization order.

### How SvelteKit compiles route modules

SvelteKit generates a route entry module for each layout/page:

```js
// .svelte-kit/generated/client/nodes/0.js (root layout)
import * as universal from '../../../../src/routes/+layout.ts';
export { universal };
export { default as component } from '../../../../src/routes/+layout.svelte';
```

The `universal` variable holds the load function namespace. In production, Vite bundles this entry module + all static dependencies into a **single chunk**.

### Why it fails on WebKit

When `+layout.ts` statically imports heavy libraries like `@supabase/ssr` (which pulls in the entire Supabase client, realtime, auth, etc.), the resulting chunk becomes massive (231KB). Within this chunk:

1. The `universal` export is a `const` declared mid-chunk (after all dependencies)
2. The component code is also in the same chunk
3. WebKit/JavaScriptCore may initialize module bindings in a different order than V8 (Chrome)
4. If the component's initialization runs before `universal` is assigned, **TDZ error**

V8 (Chrome, Edge) handles this correctly. JavaScriptCore (Safari, all iOS browsers) does not.

### Why it's intermittent

The error depends on module initialization timing, which varies with:

- Network speed (slower = different chunk loading order)
- Device performance (iPad vs desktop)
- Browser cache state

## The Fix

**Dynamic import of heavy dependencies** in `src/routes/+layout.ts`:

```typescript
// BEFORE (broken on Safari):
import { createBrowserClient, createServerClient, isBrowser } from '@supabase/ssr';

// AFTER (works everywhere):
const { createBrowserClient, createServerClient, isBrowser } = await import('@supabase/ssr');
```

This reduced the root layout chunk from **231KB to 49KB** (sizes measured when the fix was made, not re-measured on 2026-12-08) because `@supabase/ssr` and its dependency tree are no longer statically linked into the route entry module.

### Why it works

- The `universal` export object (`Object.freeze({ load: fn })`) is created immediately
- The load **function reference** exists right away (it's just a function definition)
- The heavy dependencies are only loaded when the function is **called** (via `await import()`)
- No complex static dependency chain = no TDZ race condition

## Related Fixes in This Codebase

| File                        | Fix                                   | Why                                                                                               |
| --------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `src/routes/+layout.ts`     | `await import('@supabase/ssr')`       | Main fix: removes heavy static dependency                                                         |
| `src/routes/+layout.ts`     | `await import('$app/navigation')`     | Prevents `invalidate` from creating circular chunk references                                     |
| `src/routes/+layout.ts`     | Static imports kept tiny              | Only `$app/env`, `$app/env/public`, and small `#lib/utils/` modules (list below) — no heavy chain |
| `src/routes/+layout.svelte` | Dynamic import of `@vercel/analytics` | Brave blocks these; also reduces static dependency chain                                          |
| `src/hooks.client.ts`       | `handleError` with detailed message   | Error detail shown on the error page, under « Détails techniques »                                |

## Rules for Future Development

### DO NOT add static imports of heavy libraries in `+layout.ts`

Any static import in the root `+layout.ts` becomes part of the route entry module's dependency chain. If the dependency tree is large enough, WebKit will fail.

**Safe static imports** (small, no transitive deps):

- `$app/env/public` (compile-time constants; SvelteKit 3 adds only `client/payload.js`, which imports nothing)
- `$app/env` (a constant, does not go through `client.js`)
- `#lib/utils/work-data.ts` (imports only `freezeDetection.ts`, `stores/pomodoro/logic.ts` — itself only `zod` — and through `freezeDetection.ts` the small `bugReportsConfig` store; work data owner check, see `docs/systeme/conformite/rgpd.md`)
- `#lib/utils/session-cookies.ts` (imports nothing) and `#lib/utils/supabase-address.ts` (imports only `$app/env`, `$app/env/public` and `#lib/dev/supabase-relay.ts`, which imports nothing)
- `#lib/utils/app-version.ts` (imports nothing; skips the hourly refresh after a deploy, see `docs/systeme/coquille-et-caches.md`)
- Type imports (`import type { ... }`)

**Must be dynamic imports** (heavy, large dep trees):

- `@supabase/ssr`, `@supabase/supabase-js`
- Any library that transitively imports many modules
- `$app/navigation` (can create circular chunk references) — in `+layout.ts` only; the root
  `+layout.svelte` imports `beforeNavigate` statically, like `$app/state`

### How to verify

After changing imports in `+layout.ts`, build and check the chunk size:

```bash
pnpm build
wc -c .svelte-kit/output/client/_app/immutable/nodes/0.*.js
# Should be <100KB. If it's >150KB, investigate static imports.
```

## Debugging Tips

- The error only appears on **Safari/iOS** (all iOS browsers use WebKit, including Chrome and Brave on iOS)
- It does NOT appear in Vercel server logs (it's client-side)
- To see the error: `src/hooks.client.ts` `handleError` puts it in `App.Error.detail`, shown folded under « Détails techniques » on the error page ([page-erreur.md](../systeme/page-erreur.md))
- To see the console on iPad: Settings > Safari > Advanced > Web Inspector, then connect via Mac Safari DevTools

Revérifiée en entier le 2026-12-08 (`verifie:`) : imports de `+layout.ts`, `+layout.svelte` et `handleError` confrontés au code ; le bug WebKit lui-même et les tailles de chunk ne se rejouent pas ici.
