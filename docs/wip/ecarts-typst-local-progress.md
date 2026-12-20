# Lot d'écarts `typst-local` : journal

## Reprendre ici

- **État** : phase 0 posée à David (2026-12-20), rien codé.
- **Prochaine action** : selon la réponse, copier à la construction (depuis `node_modules`) le bundle
  typst.ts et les deux wasm (compilateur, rendu) sous une adresse versionnée de Chiphre, et
  pointer `typst-compiler.ts` (et `/dev/pdf-typst`) dessus.
- **En attente de David** : la question de phase 0 ci-dessous (polices par défaut de Typst).
- **Pièges** : `@myriaddreamin/typst-ts-renderer` n'est pas dans `package.json` (le wasm de rendu
  vient seulement du CDN) ; le bundle charge aussi ses polices par défaut depuis jsDelivr
  (`typst-assets` sur GitHub, absent de `node_modules`) ; les paquets `@preview` viennent de
  packages.typst.org (D61, hors lot).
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
