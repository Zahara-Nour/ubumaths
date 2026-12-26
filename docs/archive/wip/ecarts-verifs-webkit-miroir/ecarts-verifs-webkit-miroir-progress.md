# Lot d'écarts `verifs-webkit-miroir` (E108, E112)

## Reprendre ici

- **État** : lot fini le 2026-12-20, sans code. E108 et E112 sont clos : le miroir vient de la
  capture Playwright WebKit ; sur un vrai iPhone, David voit les deux cartes à l'endroit. Piège
  noté dans `docs/pratiques/voir-une-page.md`.

## Journal

### 2026-12-19

- E108 reproduit : `pnpm voir /dashboard/admin/questions/008c9e6d-…/preview --compte admin` montre
  « Verso » en miroir dès le chargement.
- Page HTML minimale (perspective + `preserve-3d` + deux faces `backface-visibility: hidden`, l'une
  en `rotateY(180deg)`), rendue par Playwright (headless) : WebKit montre le verso en miroir sur les
  cartes non retournées, que le recto ait `rotateY(0)` ou aucun transform ; Chromium montre le recto.
  Le motif est le standard du web, connu pour marcher dans Safari : le défaut suit Playwright WebKit.
- Lien envoyé à David pour trancher sur un vrai iPhone.

### 2026-12-20

- Cette nuit vers 2 h 21, OrbStack s'est arrêté et Supabase local est tombé avec lui. Le serveur
  répondait alors « Le serveur est lent » (503, `AuthRetryableFetchError: fetch failed`). OrbStack
  relancé avec `open -a OrbStack`, puis `pnpm db:start` : les données sont là.
- E112 reproduit dans WebKit (carte « Réponse » en miroir) avec le lien complet. Sans le paramètre
  `modeles`, la page ne montre qu'une erreur :
  `/automaths/test?modeles=%255B%257B%2522templateId%2522%253A%2522d9a627e4-4dbe-44aa-b668-ad70194d6d8e%2522%252C%2522quantity%2522%253A1%252C%2522delay%2522%253A0%257D%255D&mode=typing`
- David, sur iPhone : les deux cartes sont à l'endroit. E108 et E112 clos, piège noté dans
  `voir-une-page.md`, lot fini.
