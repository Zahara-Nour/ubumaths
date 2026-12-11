# Chantier `connexion-perdue`

## Reprendre ici

_Mis à jour le 2026-12-11, après #3860._

- **État** : chantier CLOS, #3860 mergée (pas encore en prod : `deploy:prod` sur demande de David) · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : retirés
- Le durable est versé dans `docs/systeme/page-erreur.md` § Connexion perdue et `docs/pratiques/svelte-typescript.md`.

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

### Réponses de David (2026-12-11)

- **Q1** : (b), « je te suis » à la recommandation : garder la page et la saisie, et la page d'erreur dit « Connexion perdue ».
- **Q2** : les 103 usages d'un coup, par un `enhance` commun (seul l'import change) et une garde de lint (« oui »).
- **Q3** : le texte prudent, « Connexion perdue : ta demande n'a peut-être pas abouti. Vérifie ta connexion, puis réessaie. » (« oui »).

## Historique

- **#3860** (mergée le 2026-12-11) : `isNetworkError` + marque `connexionPerdue` dans `handleError` (journalisée en avertissement) ; `enhance` et `applyAction` du projet (`#lib/utils/enhance.ts`), 45 fichiers passés dessus, `no-restricted-imports` sur ceux de `$app/forms` ; page d'erreur « Connexion perdue » ; démo `/dev/erreurs/page/plantage?coupure`. La relecture (Sonnet) a trouvé quatre callbacks qui contournaient `update()`, tous corrigés, dont « Faire un modèle » d'un chapitre (`applyAction` direct).
- Vu à l'écran : un **lien** cliqué hors ligne ne montre pas la page d'erreur. SvelteKit laisse le navigateur charger la page, qui affiche sa page « Aucune connexion Internet ». La page « Connexion perdue » sert aux `load` du navigateur.
- Hors champ : les `fetch` écrits à la main (`form-action.ts`, `fetch('?/…')` de `navadra/combat/[combatId]`) gardent leur propre gestion d'erreur.
