---
title: Lot d'écarts signalements-export
date: 2026-12-23
status: en cours
---

# ecarts-signalements-export — T58, T59, T60, E124

## Reprendre ici

_Mis à jour le 2026-12-23, avant la PR._

- **État** : T58, T59, T60 corrigés, relus par les deux revues, 151 tests unitaires verts. E124 : Czar
  vu à l'écran et vert une fois ; **Grand Prix jamais vert**, pas encore vu
- **Prochaine action** : rejouer les deux tests « Un souci ? » **l'un après l'autre**, regarder les images
  du Grand Prix, `check:incremental` et `types:cliquet`, puis PR unique du lot
- **Commande** : `VERIFS_PORT=5190 pnpm test:verifs e2e/verifs/grand-prix.spec -g 'Un souci'
--project=ordi-chrome --workers=1` (serveur à relancer sur 5190 ; idem `czar.spec`)
- **En attente de David** : rien
- **Pièges** : `session_context` d'un vieux signalement peut porter une copie des erreurs du journal,
  réservées à l'admin (2026-10-13) : jamais dans l'export de l'élève
- **Worktree / branche** : `../ubumaths-wt-ecarts-signalements-export`, `fix/ecarts-signalements-export`

## Journal

### 2026-12-23 — vérification des écarts

- **T58** vrai : `api/account/export` ne lit pas `bug_reports`. L'élève lit déjà ses signalements sur
  « Mes signalements » : l'export ne donne aucun accès neuf.
- **T59** vrai : message, type, fichier et pile recopiés tels quels. La commande `grep` protégeait
  l'apostrophe par `\'`, qui ferme la chaîne en shell au lieu de la protéger.
- **T60** vrai : `slowRequests[].url` recopiée en entier.

### 2026-12-23 — corrections et revues

- Tests d'abord : 23 rouges, puis verts. La commande `grep` de l'export est jouée par un vrai shell
  dans le test.
- `code-reviewer` : l'adresse de la page d'un signalement ancien sortait avec ses paramètres → elle
  repasse par `reportPageUrl`.
- `security-auditor`, rien de bloquant : un `file_path` du navigateur pouvait proposer un fichier hors
  du dépôt → `src/` seulement, jamais `..` ; image distante dans un message → texte. Laissé : une
  signature par image sans borne dans l'export RGPD, qui ne gêne que l'auteur des signalements.

### 2026-12-23 — E124 à l'écran

- **À finir.** Un test par jeu (`czar.spec.ts`, `grand-prix.spec.ts`, « Un souci ? » en jeu), téléphone simulé :
  question en cours (ni modèle, ni graine, ni bonne réponse, image comprise), puis sous la correction,
  puis l'admin (graine retrouvée, « Rejouer cette question »).
- Vu en passant et corrigé : la fenêtre d'un signalement, côté admin, débordait en largeur à cause de
  l'adresse et du navigateur. Le test mesure maintenant sa largeur
  (mesure pas encore jouée jusqu'au bout).
- Essais : Czar vert en 2,3 min. Les deux en parallèle, machine chargée : rouges tous les deux au même
  endroit, clic sur « Lancer » sans fenêtre ouverte. Cause supposée : clic avant l'hydratation, pas
  prouvée. Course : deux cavaliers au moins pour donner le départ (`MIN_RIDERS`), test corrigé.

### 2026-12-23 — clic perdu sur « Lancer » : cause prouvée

- Trace Playwright du Grand Prix joué seul : hydratation de « Mes séries » de 37,4 s à 40,9 s, clic à
  37,45 s, donc perdu. `networkidle` ne l'attend pas, et la base locale a environ 500 séries.
- `helpers/lancer-serie.ts` (`openSeriesLaunch`) reprend le clic tant que la fenêtre n'est pas
  ouverte ; il sert aux quatre lancements de `czar.spec.ts` et `grand-prix.spec.ts`.
- « Un souci ? » en course : **vert en 38 s**, images regardées. Question en cours : pas de bonne
  réponse, ni en base ni sur l'image. Correction : attendu et verdict. Admin : graine retrouvée,
  fenêtre sans débordement, question rejouée.
