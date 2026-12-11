# Chantier `connexion-perdue`

## Reprendre ici

_Mis à jour le 2026-12-11, ouverture du chantier._

- **État** : phase 0 écrite, rien de codé · **Prochaine action** : coder selon les réponses de David · **En attente de David** : questions Q1 à Q3 ci-dessous · **Pièges en cours** : le message du navigateur diffère selon le navigateur (Chrome « Failed to fetch », Safari « Load failed », Firefox « NetworkError when attempting to fetch resource ») · **Worktree / branche** : `../ubumaths-wt-connexion-perdue`, `fix/connexion-perdue`

## Origine

2026-12-11 : David crée un modèle de chapitre pendant une coupure d'internet et
tombe sur une page « 500 — Failed to fetch ». Journaux Vercel et Supabase : la
requête n'est jamais arrivée au serveur, rien n'a été créé, réessayer a marché.

Le 500 est un code par défaut de SvelteKit côté navigateur : `use:enhance`
attrape l'échec de `fetch`, le range en résultat `error` sans code HTTP, et
`update()` affiche la page d'erreur avec 500. Le même chemin vaut pour un clic
sur un lien pendant la coupure (chargement de `__data.json`).

État mesuré : 103 `use:enhance` dans 47 fichiers, aucun outil commun, aucune
gestion de la coupure réseau ; une seule page d'erreur, `src/routes/+error.svelte`.

## Phase 0 — comportements

### Nominal

- Le prof envoie un formulaire, la connexion est coupée : il **reste sur la
  page**, ce qu'il a tapé est **gardé**, le bouton redevient cliquable, et un
  message dit : « Connexion perdue : rien n'a été envoyé. Vérifie ta connexion
  et réessaie. »
- Il clique sur un lien pendant la coupure : au lieu de « 500 », la page dit
  « Connexion perdue » avec un bouton « Réessayer » (qui recharge la page visée).

### Limite

- La coupure arrive **après** que le serveur a reçu la demande (réponse perdue
  en route) : le navigateur ne peut pas faire la différence. → Q3.
- Les trois navigateurs écrivent l'erreur différemment : les trois sont reconnus.

### Erreur

- Une vraie erreur du serveur (500 renvoyé par le serveur) garde son affichage
  actuel : seule l'absence de réponse devient « connexion perdue ».

### Questions à David

- **Q1 — Jusqu'où ?** (a) la page d'erreur seule : elle dit « connexion perdue »
  au lieu de « 500 », pour les liens comme pour les formulaires, mais la saisie
  du formulaire est perdue ; (b) en plus, les formulaires restent sur place
  avec la saisie gardée — ça demande de faire passer les 103 formulaires par un
  outil commun. Recommandation : (b), car (a) seul fait encore perdre la saisie.
- **Q2 — Quels formulaires en (b) ?** Tous les 103 d'un coup, ou d'abord ceux où
  on tape du texte (création de modèle, de classe, de chapitre…) ?
- **Q3 — Le message dit-il « rien n'a été envoyé » ?** C'est vrai dans le cas
  d'aujourd'hui, mais si la coupure tombe pendant la réponse, la création a pu
  avoir lieu, et réessayer ferait un doublon. Autre texte possible : « Connexion
  perdue : l'enregistrement n'a peut-être pas eu lieu. Vérifie avant de
  réessayer. »
