# Révision en saisie — journal

## Reprendre ici

- **État** : phase 0 écrite, **en attente des réponses de David** (Q1 à Q4). Rien codé.
- **Prochaine action** : reporter les réponses ci-dessous, puis tests rouges.
- **En attente de David** : Q1 à Q4.
- **Pièges** : la note FSRS reste déclarée par le navigateur (même limite qu'en série) ; les cartes
  personnelles (recto/verso libres) n'ont pas de réponse à taper.
- **Worktree** : `../ubumaths-wt-revision-saisie`, branche `feat/revision-saisie`.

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

## Questions à David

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
