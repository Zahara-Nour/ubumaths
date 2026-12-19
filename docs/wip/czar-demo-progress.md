# Chantier `czar-demo` — démonstration de la Bataille contre le Czar sans élèves

## Reprendre ici

- **État** : tout codé et commité sur `feat/czar-demo` (simulateur, son partagé, page
  `/dev/czar-demo`, tests, doc) ; check, lint:fast, cliquet, `czar.spec.ts` et
  `czar-demo.spec.ts` verts. Non poussé. Revue lancée avant un `/clear` : son résultat est perdu.
- **Prochaine action** : relancer la revue `code-reviewer` (Sonnet) sur `origin/main...HEAD`,
  traiter, pousser, ouvrir la PR, `pnpm pr:merger <n>`. Serveur 5176 + `pnpm lien` (port 8446)
  ouverts : les arrêter au merge.
- **En attente de David** : rien.
- **Pièges** : le vrai tableau (`src/routes/(protected)/dashboard/teacher/czar/[id]/+page.svelte`)
  ne doit pas changer de comportement : rejouer `e2e/verifs/czar.spec.ts` par son chemin
  (`pnpm exec playwright test -c playwright.verifs.config.ts e2e/verifs/czar.spec.ts --project=ordi-chrome`) ;
  idem `e2e/verifs/czar-demo.spec.ts`. Un clic Playwright avant l'hydratation se perd (réglage
  « 1 min » ignoré) : le test reclique jusqu'à `aria-pressed`.
- **Worktree** : `../ubumaths-wt-czar-demo`, branche `feat/czar-demo`.

## Phase 0 (validée par David le 2026-12-19)

Question : « comment on peut faire une simulation sans avoir à connecter des élèves ? ». Option A
retenue (option B, un bouton « Simulation » dans le vrai tableau en prod avec des combattants
fictifs côté serveur, écartée pour l'instant : données d'élèves, serveur, revue de sécurité).

- **Où** : `/dev/czar-demo`, dans la mise au point (`/dev`, admin ou prof en mode
  administration), donc aussi en prod (essai sur le vrai projecteur).
- **Quoi** : le vrai tableau (mêmes composants, mêmes sons, bouton « Son »), piloté par la page ;
  **rien en base**, aucun compte d'élève.
- **Réglages** : nombre d'élèves imaginaires (1 à 35, 25 par défaut) ; longueur courte / normale /
  longue (PV = élèves × 3, 5, 8) ; sablier 1, 2 ou 5 min ; issue « victoire » ou « sablier vide ».
- **Déroulé** : attente (les élèves rejoignent un par un en quelques secondes, boucliers et
  « tchink ») → « Lancer la bataille » (3-2-1, « En garde ! », fond) → chaque élève frappe à son
  rythme, avec des pauses (coups, furie, dernière poignée, tic-tac comme en vrai) → fin (victoire :
  chute, fanfare, flocons ; sablier vide : ricanement) → « Rejouer ».
- **Pendant** : « Accélérer ×4 », « Arrêter la bataille ». Pas de retour sur les questions (pas de
  vraies questions).
- **Code** : page neuve ; la logique de son du vrai tableau passe dans un module partagé (démo et
  vraie bataille sonnent pareil, sans copie) ; le vrai tableau ne change pas de comportement.

## Fait

- `src/lib/czar/demo.ts` (simulateur pur, `demo.test.ts`) ; `src/lib/czar/czar-board-sound.ts`
  (son du tableau partagé, `czar-board-sound.test.ts`) ; vrai tableau branché dessus, sans
  changement de comportement (`czar.spec.ts` vert, sons compris).
- `/dev/czar-demo` (+ carte dans `/dev`) ; `CzarEnd` : prop `actions` (« Rejouer »). Code affiché
  `DEMO`, impossible pour une vraie bataille (« O » hors alphabet).
- `e2e/verifs/czar-demo.spec.ts` : victoire accélérée, sablier vide (tic-tac, ricanement), arrêt,
  aucune requête `/api/czar`. Espion des sons sorti dans `e2e/verifs/helpers/sons-czar.ts`.
- Doc : `docs/systeme/bataille-czar.md` § Démonstration sans élèves ; `utilitaires-et-demos.md`.
