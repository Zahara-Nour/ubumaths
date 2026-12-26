# Chantier `base-lente` — une base lente ne doit déconnecter personne, nulle part

## Reprendre ici

_Mis à jour le 2026-12-13, après la mise en prod de #3893 et #3899._

- **État** : PR 1 (#3893) et PR 2 (#3899) mergées : une vérification de session par requête,
  journal des requêtes lentes bridé, renouvellement du jeton attendu jusqu'à 25 s, formulaires en
  échec lisible sur un 503. **En prod** depuis le 2026-12-13 (les deux, vérifié dans
  `origin/production`).
- **Prochaine action** : aucune en code. Reste la cause première (point 1) : à la prochaine
  lenteur, lire les journaux Vercel PENDANT l'incident ; puis clore le chantier (versement).
- **En attente de David** : forfait Pro + Micro (25 $/mois),
  reporté le 2026-12-12 ; machine Nano confirmée.
- **Suite** : baisser la charge du Grand Prix → chantier [`grand-prix-requetes`](grand-prix-requetes-progress.md)
  (ouvert le 2026-12-13).
- **Pièges en cours** : journaux de Supabase = adresses réelles d'élèves, jamais ici.
- **Worktree / branche** : aucun.

## Les trois limites à traiter

1. **Cause de la lenteur de la base** du 2026-12-11 vers 16 h 52 (réponses à plus de 10 s,
   `/answer` à 25-54 s, « Slow request » dans `error_logs`, « Profile fetch timeout » dans les
   journaux Vercel), sans déploiement à ce moment. Jamais trouvée : les journaux Vercel n'étaient
   plus lisibles le soir même. Pour une prochaine fois : les lire pendant l'incident.
2. **Les ~100 autres appels `safeGetSession` des pages** : la PR #3881 n'a protégé que le hook
   (`src/hooks.server.ts`), `requireAuth` et le Grand Prix. Ailleurs, une base lente peut encore
   renvoyer vers la page de connexion (redirection, sans `signOut`).
3. **Rafraîchissement du jeton au-delà de 15 s** : si `getUser()` renouvelle le jeton mais répond
   après le délai, le cookie du nouveau jeton est perdu (limite notée dans `docs/systeme/auth.md`).
   Aussi noté : les form actions rendent une page HTML au lieu d'un `ActionResult` sur un 503.

## Incident du 2026-12-11 : ce que disent les journaux de Supabase (lus le 2026-12-12)

Heures en UTC (16 h 52 à Paris = 15 h 52 UTC). Requêtes au moyen de `query_logs` (MCP, lecture seule).

- **La lenteur est du côté de Supabase**, et générale : entre 15 h 51 et 15 h 54, le temps de
  réponse médian de Supabase passe de ~20 ms à **1,1 s** (pire : **23 s**), sur toutes les tables
  à la fois (même une lecture de `school_years` : 5 s), pour PostgREST comme pour le serveur
  d'authentification (`/auth/v1/user` en 504 « context deadline exceeded » à 10 s). Aucune erreur
  5xx de PostgREST. Avant 15 h 51 et après 15 h 54 : normal.
- **Rien dans les journaux de Postgres** : ni verrou, ni connexion refusée, ni requête tuée. Un
  checkpoint (15 h 51 min 44 à 15 h 52 min 18, 34 s d'écriture), mais identique à ceux des
  autres 5 min, qui n'ont rien ralenti. Pas de déploiement.
- **Charge** : ~500 à 760 requêtes / min vers Supabase pour **11 comptes** pendant le Grand Prix ;
  chaque requête de page coûte un `GET /auth/v1/user` **et** un `GET /rest/v1/profiles` (266 et
  281 en 2 min). Pas de pic particulier juste avant (760 / min à 15 h 50, 650 / min à 15 h 38
  sans incident).
- **L'application aggrave la lenteur pendant la lenteur** : chaque requête lente (> 3 s) écrit dans
  `error_logs` (58 écritures en 2 min 30, médiane 2,8 s chacune) et refait une vérification de
  session (`safeGetSession`, `hooks.server.ts` l. 113) et une lecture du contexte de l'utilisateur.
- 15 h 52 min 39 à 44 : les `logout` du hook (8 élèves et le prof), puis les « Session not
  found » : confirme le diagnostic de #3881.
- **Cause première non visible dans les journaux** : une saturation de la machine de Supabase (CPU,
  disque, mémoire) ne s'y voit pas. Il faut le graphique « Database » du tableau de bord de
  Supabase (Reports), que seul David peut ouvrir. `pg_stat_statements` a été remis à zéro depuis.
- Bruit de fond, sans lien établi avec la lenteur (à inscrire au registre des écarts) :
  `duplicate key … uq_srs_cards_deck_template` toutes les quelques secondes, et `invalid column
for filter user_id` (un abonnement Realtime filtré sur une colonne qui n'existe pas).

## Phase 0 — comportements (2026-12-12, à valider)

### Point 2 : plus aucune page ne renvoie vers la connexion parce que la base est lente

Constat : `safeGetSession()` refait à **chaque appel** une vérification auprès du serveur
d'authentification. Le hook l'appelle une fois (et répond 503 si elle échoue), puis 53 fichiers de
pages et de layouts la rappellent ; si ce second appel dépasse 15 s, la page croit le visiteur
déconnecté et l'envoie vers `/auth/login`.

Proposition : **une seule vérification par requête**. La réponse du hook est gardée et rendue telle
quelle à tous les appels suivants de la même requête (pages, layouts, `requireAuth`, journal des
requêtes lentes). Aucun des 53 fichiers ne change.

- **Nominal** : un élève ouvre « Mes séries » ; le hook vérifie sa session (1 appel au serveur
  d'authentification au lieu de 2 ou 3) ; la page s'affiche comme aujourd'hui.
- **Limite** : la base est lente au moment où l'élève ouvre une page. Soit le hook répond déjà 503
  (« Le serveur est lent, réessaie dans un instant. Tu es toujours connecté. ») ; soit le hook est
  passé, et la page réutilise sa réponse : elle ne peut plus conclure « pas connecté » à tort. Elle
  peut encore échouer plus loin sur une requête lente à la base (erreur 500 de la page), mais
  **jamais** renvoyer vers la connexion.
- **Erreur** : un visiteur sans session ou avec un jeton refusé est toujours renvoyé vers la
  connexion, comme aujourd'hui. Une connexion ou déconnexion pendant la requête (`/auth/login`,
  `/auth/logout`) n'utilise pas `safeGetSession` après coup : rien ne change pour elles.
- Bonus : pendant un Grand Prix, environ un appel de moins au serveur d'authentification par
  requête d'API (`requireAuth` réutilise la vérification du hook).

### Point 3 : un jeton renouvelé trop lentement ne fait plus perdre la session

Constat : toutes les heures environ, la vérification de session **renouvelle** le jeton de
l'élève. Si ce renouvellement dure plus de 15 s, le serveur répond 503 sans attendre ; le
renouvellement finit après la réponse, son nouveau cookie ne part jamais, et l'ancien jeton (déjà
consommé) fait perdre la session à la requête suivante.

Proposition : **quand un renouvellement est en cours, attendre qu'il finisse** (jusqu'à 10 s de
plus), puis répondre (page normale si tout est revenu, sinon 503) avec le nouveau cookie.

- **Nominal** : renouvellement en 200 ms : rien ne change.
- **Limite** : renouvellement en 20 s : l'élève attend 20 s au lieu de 15, et reste connecté.
- **Erreur** : renouvellement qui ne finit pas en 25 s : 503, et la session peut encore être perdue
  (cas extrême, panne longue du serveur d'authentification) : écrit comme limite restante.
- Sans renouvellement en cours (jeton encore valide), le délai reste 15 s.

### Point 3 bis : un formulaire envoyé pendant la lenteur affiche un message, pas une page cassée

Constat : un formulaire (form action) envoyé pendant la lenteur reçoit la page HTML « Serveur
lent » au lieu de la réponse qu'attend SvelteKit : selon la page, erreur incompréhensible ou rien.

- **Limite** : un prof envoie un formulaire (par exemple une énigme proposée) pendant la lenteur → message « Le serveur est
  lent, réessaie dans un instant », **ce qu'il a saisi reste dans le formulaire**, il clique à
  nouveau un peu plus tard.
- Un formulaire envoyé sans JavaScript (rare) garde la page « Réessayer » d'aujourd'hui.

### Point 1 : la cause

Ce que les journaux permettent : voir la section « Incident du 2026-12-11 » ci-dessus. Proposé :

- **Ne plus aggraver la lenteur** : le journal des requêtes lentes ne refait plus de vérification
  de session (couvert par le point 2), et n'écrit **au plus qu'une ligne toutes les 10 s par
  serveur** dans `error_logs` ; les autres requêtes lentes sont comptées dans cette ligne
  (« 14 requêtes lentes de plus depuis ») au lieu d'une écriture chacune.
- La cause première attend le graphique de Supabase (David).

### Questions à David

- **Q1** (point 2) : une seule vérification de session par requête, réutilisée par toutes les
  pages, plutôt que de modifier les 53 fichiers un par un ?
- **Q2** (point 3) : quand un renouvellement du jeton est en cours, attendre jusqu'à 25 s en tout
  plutôt que répondre « serveur lent » à 15 s et risquer de perdre la session ?
- **Q3** (point 1) : limiter le journal des requêtes lentes à une écriture toutes les 10 s par
  serveur ?
- **Q4** : tout dans une seule PR (même zone, `hooks.server.ts` et `supabase.ts`), ou une PR par
  point ?

### Décisions de David (2026-12-12)

« Tes recos ? » puis « je te suis » :

- **Q1** : oui, une seule vérification de session par requête (dans `supabase.ts`).
- **Q2** : oui, mais seulement quand un renouvellement est réellement en cours (jeton expiré
  avant la vérification) ; sinon le délai reste 15 s.
- **Q3** : oui, une écriture toutes les 10 s par serveur, les autres comptées.
- **Q4** : deux PR. PR 1 = Q1 + Q3 ; PR 2 = Q2 + formulaires (503 en `ActionResult`).

## PR 1 — une vérification par requête, journal des requêtes lentes bridé

- `safeGetSession` garde la promesse de la première vérification dans la closure de la requête
  (`supabase.ts`) ; tests dans `userProfileHandle.test.ts` (« une seule vérification de session
  par requête ») : 2 rouges sans le correctif (second appel qui redemande ; page qui conclut « pas
  connecté » pendant une lenteur), 1 garde verte (deux requêtes ne partagent rien).
- `slowRequestGate.ts` + `slowRequestGate.test.ts` (4 tests) ; branché dans
  `errorMonitoringHandle`, `context.skipped_since_last`.
- Vérifié : 249 fichiers de tests serveur (`src/lib/server`, routes d'auth, garde des classes)
  verts ; `check:incremental` 0 erreur ; `types:cliquet` tenu. Pas de vérification à l'écran : une
  lenteur de Supabase ne se provoque pas en local, et rien ne change à l'écran hors lenteur.
- Revues (2026-12-12) : `code-reviewer` (Sonnet) et `security-auditor` (Opus), aucun point
  bloquant. Suites appliquées : tests « deux appels simultanés » et « serveur injoignable gardé
  pour toute la requête » ; ligne de `auth.md` « après un changement de session, rediriger ».
  Remarques laissées : la porte ne garde que la première adresse de chaque fenêtre de 10 s (le
  compte des autres suffit, Vercel garde tout) ; sur un `/auth/logout` lent, le journal des
  requêtes lentes voit l'ancien compte (c'est bien l'auteur de la requête).
- Écart inscrit pendant la lecture des journaux : L187 (abonnement Realtime des notifications
  sur une colonne absente). Les `duplicate key … uq_srs_cards_deck_template` sont voulus
  (`programme-deck.ts` traite le 23505 comme « carte déjà là ») : pas un écart.

## PR 2 — renouvellement du jeton attendu, formulaires en échec lisible

Worktree `ubumaths-wt-base-lente-renouvellement`, branche `fix/base-lente-renouvellement`.

- **Q2** (`supabase.ts`) : le client reçoit un `global.fetch` qui note le départ de
  `/auth/v1/token?grant_type=refresh_token` (auth-js n'annonce rien avant d'avoir fini) ; à 15 s,
  si ce renouvellement est parti et que son cookie n'est pas encore posé (`setAll`), on attend
  jusqu'à 25 s en tout. Renouvellement fini mais `/user` lent : 503 à 15 s, le cookie part déjà.
- **Formulaires** (`userProfileHandle.ts`) : POST avec `x-sveltekit-action: true`, ou `accept`
  sans `text/html` (SvelteKit choisit alors le JSON) → `{ type: 'failure', status: 503, data }`,
  `data` = `{ error, message }` en devalue écrit à la main. Sans JavaScript : page « Réessayer ».
- Tests (`userProfileHandle.test.ts`) : 4 du renouvellement (2 rouges sans l'attente : réponse à
  15 s ; 2 gardes vertes : sans renouvellement, renouvellement déjà fini) ; 3 des formulaires
  (2 rouges sans le correctif : page HTML), décodés par le vrai `deserialize` de SvelteKit
  (`init_transport({})` posé dans le test).
- Vérifié : 229 fichiers de tests serveur verts ; `check:incremental` 0 erreur ; `types:cliquet`
  tenu. **À l'écran** (Chrome, serveur 5177, réponse du formulaire remplacée par le corps exact
  du 503) : « Nouveau template » affiche le toast « Le serveur est lent, réessaie dans un
  instant », titre et description restent saisis.
- Revues (2026-12-12) : `code-reviewer` (Sonnet) et `security-auditor` (Opus), aucun point
  bloquant. Suites : renouvellement reconnu par chemin et paramètre exacts (une requête PostgREST
  au filtre piégé ne rallonge plus l'attente, test ajouté) ; condition `accept` alignée sur
  SvelteKit (`*/*` ou JSON, jamais `text/html`) ; test « fetch sans accept » complété. Laissé :
  la détection suppose l'URL d'auth-js 2.119 (changement → retour silencieux à 15 s ; le
  `logger.warn` « Token refresh still running » est le signal en prod).
- Limite écrite dans `auth.md` : une page qui n'affiche ni `form.error` ni `form.message` (ni
  `result.data` dans son `enhance`) reçoit l'échec sans le montrer ; la saisie reste.

## Graphiques de Supabase du 2026-12-11, 16 h 30 – 17 h 15 (heure de Paris, captures de David)

Heure vérifiée : le pic réseau (~700 Ko/s sortants) tombe vers 16 h 51, comme 15 h 51 UTC dans
les journaux ; puis réseau à 0 pendant ~2 min (plus rien ne sort).

- **Écartés** : disque (~6 IOPS sur 3 000), connexions (27 au plus sur 60), espace disque
  (0,44 Go sur 1,9 Go). Processeur faible hors incident ; **aucune mesure pendant la lenteur**
  (trou vers 16 h 51).
- **Mémoire pleine** : machine d'environ **0,45 Go** (pointillé « Total RAM » ; 60 connexions au
  plus : taille Nano probable). Utilisé + cache ≈ 400 Mo, et **150 à 250 Mo de swap en
  permanence**. L'attente du disque (IOwait) est la plus grosse part du processeur.
- **Cause la plus probable (non prouvée)** : pression mémoire et swap sur une machine trop petite ;
  un service dont la mémoire est sur le disque fait attendre tout le monde, sans erreur aux journaux.
- Proposé à David : vérifier la taille (Settings → Compute and Disk) ; si Nano, passer à Micro
  (1 Go) ou Small (2 Go). Décision de coût : David.

**Suite (2026-12-12)** : machine **Nano confirmée** (capture de David : CPU 3 %, RAM 49 % au
repos, 6/60 connexions). La moitié de la mémoire au repos est normale : `shared_buffers` = 224 Mo
réservés en permanence (`effective_cache_size` 384 Mo, `work_mem` ~2 Mo, `max_connections` 60),
plus le système, PostgREST, l'auth et la surveillance sur la même machine. Base : 130 Mo.

- Forfait gratuit = Nano imposée. Micro passe par Pro (25 $/mois, crédit de 10 $ qui paie une
  Micro) ; Small ≈ +5 $/mois. Changement de taille : < 2 min de coupure, jamais automatique.
- Pro apporte aussi : sauvegardes quotidiennes (7 j), pas de mise en pause après une semaine sans
  activité, limites plus hautes, journaux gardés plus longtemps.
- **Décision de David (2026-12-12)** : « on verra plus tard pour le forfait pro ». La PR 2 se fait
  quand même.
