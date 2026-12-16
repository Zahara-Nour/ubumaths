# Révision en saisie — journal

## Reprendre ici

- **État** : phase 0 validée (A, A, A, A), code et tests faits, doc à jour ; relecture
  `code-reviewer` en cours ; PR pas encore ouverte.
- **Prochaine action** : corriger les retours de la relecture, ouvrir la PR, `pnpm pr:merger`.
- **En attente de David** : rien.
- **Pièges** : la note FSRS reste déclarée par le navigateur (même limite qu'en série). La capture
  WebKit de `pnpm voir` montre la carte retournée en miroir, en flash-cards aussi : artefact du
  WebKit de Playwright, pas du changement (Chromium montre la bonne face).
- **Worktree** : `../ubumaths-wt-revision-saisie`, branche `feat/revision-saisie`, serveur 5177.

## Origine

Demande de David (2026-12-16, en cours particulier) : depuis « Réveiller » (Chatterie), la séance de
révision n'est qu'en flash-cards. Laisser le choix, avec des noms explicites : « Lancer en
flash-cards » / « Lancer en mode saisie ». Futur chantier du 2026-11-21 (« Révision espacée en
saisie »), [idees-format § Idée 4](../archive/wip/idees-format/idees-format-progress.md).

## Ce que fait le code aujourd'hui

- « Réveiller » → page Programme (`dashboard/revisions/decks/programme`), sections « À remédier » et
  « À renforcer », bouton « Lancer une session » → `decks/[id]/study` → `ReviewSession.svelte`
  (`FlashCard` + `SelfAssessButtons`, note 1 ou 3 envoyée à `/api/srs/review/submit`).
- La page d'un paquet (`decks/[id]`) et les paquets de chapitre lancent la même séance.
- La Saisie des séries : `TypingSeries.svelte` (« Valider » corrige, puis « Suivante »).

## Phase 0 — comportements proposés

Nominal :

- Sur la page Programme, à la place de « Lancer une session », deux boutons : **« Lancer en
  flash-cards »** et **« Lancer en mode saisie »**.
- En mode saisie, l'élève tape sa réponse, « Valider » la corrige : juste → la carte compte
  « Réussi », fausse → « Pas réussi », coup de pouce ouvert → demi-réussite (comme aujourd'hui).
  L'élève ne se note plus lui-même.
- Le bilan de fin, le Palotin et les nouvelles de la Chatterie restent les mêmes.

Limites :

- Carte de cours et carte personnelle (recto/verso libres) : rien à taper → elles restent en
  flash-card (retourner, puis « Pas réussi / Réussi ») au milieu de la séance en saisie.
- Une séance en saisie retire les cartes de la même façon que l'autre : une seule réponse compte
  par carte.

Erreur :

- Envoi de la réponse en échec : message d'erreur, la carte reste affichée, comme aujourd'hui.

## Réponses de David (2026-12-16) : « je te suis » → A, A, A, A

Choix partout (Programme, page d'un paquet, chapitre) ; deux boutons côte à côte ; aucun choix
retenu ; réponse fausse = « Pas réussi », sans rattrapage de faute de frappe.

## Fait

- `ReviewLaunchButtons.svelte` (deux liens), `reviewModeOf` / `studySessionHref({ mode })` /
  `chapterRevisionHref` dans `return-links.ts` (`?mode=saisie`).
- `ReviewSession.svelte` : `answerMode` ; en saisie, `FlashCard` interactive, « Suivante » /
  « Terminer » envoie la note d'après la correction.
- Branché : Programme (deux sections), page d'un paquet, bouton du chapitre, deux pages de séance.
- Tests : 8 neufs (séance en saisie, boutons, adresses), bouton du chapitre réécrit ; 44 tests
  client et 59 serveur verts ; `check:incremental` 0 erreur ; cliquet tenu.
- À l'écran (`pnpm voir`, compte élève) : Programme avec les deux boutons ; séance en saisie
  (question QCM avec « Valider ») ; 0 erreur de console.
- Doc : `systeme/srs.md`, `systeme/cours-et-chapitres.md`, `pratiques/composants-ui.md`.

## Questions à David (posées)

- **Q1. Où donner le choix ?** (A) partout où on lance une révision : Programme, page d'un paquet,
  paquets de chapitre ; (B) seulement sur la page Programme (là où mène « Réveiller »).
  Recommandation : A, un seul comportement partout.
- **Q2. Présentation** : (A) deux boutons côte à côte ; (B) un bouton « Lancer une session » qui
  ouvre une fenêtre de choix. Recommandation : A, comme tu l'as décrit.
- **Q3. Retenir le dernier choix ?** (A) non, deux boutons à chaque fois ; (B) oui, le mode choisi
  la dernière fois est mis en avant. Recommandation : A (plus simple).
- **Q4. Une réponse fausse en saisie** : (A) « Pas réussi », la carte revient vite (comme
  aujourd'hui) ; (B) l'élève peut dire « je me suis trompé de frappe » et se noter « Réussi ».
  Recommandation : A.
