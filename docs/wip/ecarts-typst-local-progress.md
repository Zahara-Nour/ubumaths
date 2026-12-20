# Lot d'écarts `typst-local` : journal

## Reprendre ici

- **État** : D59 codé et vérifié en local (2026-12-20) ; PR à ouvrir après la revue `code-reviewer`.
- **Prochaine action** : revue, PR, `pnpm pr:merger <n>` ; puis clore le lot (D59 reste ouvert au
  registre jusqu'au `deploy:prod` : « clos = disparu pour les utilisateurs »).
- **En attente de David** : rien (phase 0 validée : polices commitées, wasm copiés au build).
- **Pièges** : `preloadFontAssets` retire l'accès aux paquets `@preview` que typst.ts ajoute seul à
  `$typst` → `fetchPackageRegistry()` redonné explicitement ; `assetUrlPrefix` en objet `{ text }`,
  une chaîne ne remplace pas l'adresse des polices ; `pnpm build` avec un `pnpm dev` ouvert dans le
  même worktree → mémoire épuisée du serveur de dev.
- **Worktree** : `../ubumaths-wt-ecarts-typst-local`, branche `fix/ecarts-typst-local`.

## Écarts du lot

- **D59** : le compilateur Typst (22 Mo de wasm) est chargé depuis jsDelivr par le navigateur des
  élèves et des profs ; le servir depuis Chiphre.

## Phase 0 (2026-12-20)

Ce que le navigateur charge depuis jsDelivr pour faire un PDF aujourd'hui (relevé dans le code et
dans le bundle 0.6.1-rc5) :

1. le programme typst.ts (`all-in-one-lite.bundle.js`, 211 ko) ;
2. le compilateur (`typst_ts_web_compiler_bg.wasm`, 23 Mo) ;
3. le moteur de rendu de l'aperçu (`typst_ts_renderer_bg.wasm`) ;
4. les polices par défaut de Typst (Libertinus, New Computer Modern et sa police de maths, DejaVu
   Sans Mono…), depuis le dépôt GitHub `typst/typst-assets` via jsDelivr.

Comportements proposés :

- **Nominal** : un prof ouvre l'aperçu d'une fiche ; 1 à 3 viennent de chiph.re, plus rien de
  jsDelivr pour Typst si 4 est aussi rapatrié. Le PDF est identique au pixel près.
- **Limite** : deuxième PDF dans la même page : rien n'est retéléchargé (cache du navigateur,
  fichiers rangés sous une adresse qui porte la version, donc cachés « pour toujours »).
- **Erreur** : fichier introuvable (construction ratée) → le message d'échec actuel (« Failed to
  load Typst library »), comme quand jsDelivr est injoignable aujourd'hui.

Question : rapatrier aussi les polices (4) ?

**Réponse de David (2026-12-20)** : « je valide » les recommandations : polices rapatriées et
commitées (`static/typst/fonts/v0.13.1/`, 8,4 Mo, licences `NOTICE`/`LICENSE` jointes), bundle et
wasm copiés depuis `node_modules` au build, pas de repli vers jsDelivr.

## Fait (2026-12-20)

- `src/lib/typst/compiler/typst-assets.ts` : adresses et `TYPST_VERSION` ; plugin Vite
  `scripts/typst-assets/plugin.ts` (dev : middleware ; build : `emitFile` côté client ; garde des
  versions) ; `@myriaddreamin/typst-ts-renderer` ajouté.
- `defaultFontsProvider()` sur `$typst` et sur les compilateurs à polices (Corrigé, Luciole).
- `/dev/pdf-typst` passe par `getTypstCompiler()` ; service worker : `/typst/` en cache-first comme
  l'était jsDelivr ; `vercel.json` : `/typst/` gardé un an, `immutable`.
- Vérifié (Playwright, compte admin local) : aperçu `/dev/pdf-typst`, cetz via `$typst`, PDF
  « Chiphre Math » de `/dev/polices` ; hôtes contactés : localhost, va.vercel-scripts.com,
  packages.typst.org ; **zéro requête jsDelivr**, zéro erreur console. `pnpm build` : fichiers
  dans `.vercel/output/static/typst/`.
