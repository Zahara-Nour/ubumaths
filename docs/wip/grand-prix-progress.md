# Chantier `grand-prix` — déconnexions en pleine course, signalement d'une question

## Reprendre ici

_Mis à jour le 2026-12-12 (matin), R1-R4 corrigés, PR A ouverte._

- **État** : PR A (503 sans déconnexion) prête : R1-R4 corrigés, relue (code-reviewer + security-auditor, aucun bloquant). Merge par `pnpm pr:merger`.
- **Prochaine action** : après le merge de la PR A → PR B (bouton « Signaler », décisions B1 et B2 ci-dessous ; B3 à reproduire dans le navigateur, serveur local + Claude dans Chrome).
- **En attente de David** : rien (la mise en prod de la PR A se fait sur sa demande).
- **Pièges en cours** : B3 n'est PAS la correction serveur (rejouée, saine). Limite connue de la PR A : un rafraîchissement du jeton qui dépasse 15 s perd son cookie (auth.md).
- **Worktree / branche** : `../ubumaths-wt-grand-prix` · `fix/grand-prix-deconnexion` (PR B : nouveau worktree depuis `origin/main`).

## Relectures de la PR A (2026-12-11)

**Suites (2026-12-12)** : R1 → le 503 est toujours rendu par le hook et recopie les cookies
posés par `setAll` (`pendingAuthCookieHeaders`, test rouge sans la recopie) ; R2 → `requireAuth`
rend 503 sur `unavailable` et sur panne du profil (le raccourci par `locals.profile` cassait 30
tests à file de réponses : écarté) ; R3 → page HTML « Réessayer » sans script, JSON pour
`__data.json` ; R4 → commentaires, gardes d'auth-js, vraies classes dans les tests. 2e relecture :
aucun bloquant ; limite (rafraîchissement > 15 s) et form actions (HTML au lieu d'`ActionResult`)
notées dans auth.md. Hors PR : les ~100 autres `safeGetSession` des pages.

- **R1 — BLOQUANT (code-reviewer)** : le 503 rendu sans `resolve()` (JSON) ou levé (`error(503)`)
  **perd les `Set-Cookie`** posés par le `setAll` de `supabase.ts` si `getUser()` a rafraîchi le
  jeton. Le navigateur garde l'ancien refresh token, déjà consommé → « Already Used » → session
  révoquée. SvelteKit 3.2 n'ajoute les cookies qu'au `then` de `resolve` (`respond.js:513-521`).
  Correction : faire passer le 503 par `resolve` (drapeau dans `locals`, réponse en aval) ou
  recopier les `Set-Cookie` ; test avec un `setAll` appelé avant le délai.
- **R2** : `requireAuth` (`src/lib/server/middleware/auth.ts:136-140`) rappelle `safeGetSession()`
  (2e `getUser()`) et rend **401** si indisponible → l'élève lirait « déconnecté ». Lire
  `locals.user` (déjà vérifié par le hook) ou 503 sur `unavailable`. Les ~100 autres appels
  `safeGetSession` (pages : redirection sans `signOut`) → hors PR, à noter.
- **R3** : hors `/api`, `error(503)` dans un handle rend la page statique par défaut (pas de
  `src/error.html`) ; `__data.json` est correct. Créer `src/error.html` en français
  (« Réessayer ») ou corriger le commentaire et `auth.md`.
- **R4 (mineur)** : commentaires périmés `getUserProfile` (`src/routes/+layout.server.ts:15`,
  `src/lib/server/auth.ts` `@param profile`) ; test « trop lente (API) » sans `resolved === false` ;
  `isAuthServerUnavailable` : préférer les gardes d'auth-js (`isAuthRetryableFetchError`,
  `isAuthApiError`) et instancier les vraies classes dans les tests (audit).
- Audit sécurité : aucun accès gagné ; pendant une panne, 503 aussi sur `/auth/login` et
  `/auth/logout` (disponibilité, pas sécurité).

## Diagnostic (2026-12-11, course `ad7417aa…`, 10 élèves)

- 16 h 52 : la base a mis plus de 10 s à répondre ; `/answer` a pris 25 à 54 s
  (table `error_logs`, « Slow request »), et « Profile fetch timeout » apparaît pour au moins 8 comptes (journaux Vercel).
- `getUserProfile` (`src/lib/server/auth.ts`) rend `null` sur un délai dépassé comme sur un
  profil absent ; le hook (`src/hooks.server.ts`, `userProfileHandle`) prend ce `null` pour
  « profil inexistant » : `signOut()` puis redirection vers la connexion.
- Ensuite : 401 sur toutes les requêtes de ces comptes (dont 3 × `/stop` du prof).
- La page prof affiche « Le Grand Prix est indisponible » parce qu'elle ne lit pas le corps d'un 401 de SvelteKit (`message`, pas `error`).
- Cause du ralentissement de la base : pas trouvée (aucun déploiement à ce moment). À regarder.

## Phase 0 — comportements

### A. Une lenteur de la base ne déconnecte plus personne (PR 1)

- **Nominal** : profil lu → rien ne change.
- **Limite** : lecture du profil trop lente ou en erreur (délai, réseau, 500) → la requête
  échoue avec un **503 « Service momentanément lent, réessaie »**, **sans déconnexion** ; la
  requête suivante, si la base répond, passe normalement.
- **Erreur** : profil réellement absent (la base répond « aucune ligne ») → comportement actuel :
  déconnexion et page de connexion.
- Grand Prix : un 401 affiche « Tu as été déconnecté : reconnecte-toi » ; un 503 affiche
  « Le serveur est lent, réessaie dans un instant » (au lieu de « indisponible » pour tout).

### B. Signaler une question qui bloque (PR 2)

- **Nominal** : sous la question, un petit bouton « Signaler cette question ». Un clic envoie un
  rapport de bug **sans texte à écrire** ; un toast confirme « Question signalée, merci ».
- Le **serveur** compose le rapport à partir de la course et du rang de la question (le client n'envoie que ces deux valeurs) : modèle (id + titre),
  graine, variation, variables tirées, énoncé, réponse attendue, réponse de l'élève si elle existe, course,
  rang. La graine ne part jamais vers le navigateur (règle D18 du Grand Prix) : c'est pour ça
  que le serveur, et non la page, remplit le rapport.
- Le rapport arrive dans la page admin des rapports de bug existante (`bug_reports`,
  catégorie « Erreur de contenu »), avec un lien pour ouvrir le modèle et rejouer la graine.
- **Limite** : plusieurs élèves signalent la même question → un seul rapport par
  (course, rang), avec le nombre d'élèves qui l'ont signalée.
- **Erreur** : un élève qui n'est pas dans la course, ou un rang qu'il n'a pas atteint → refus (403/400).

Questions :

- **B1** : après le signalement, l'élève **passe à la question suivante** sans perdre de foulée ?
  (Sinon il reste bloqué, ce qui est le problème de départ.) Recommandation : oui, la question est
  sautée, ni juste ni fausse.
- **B2** : le prof voit-il les signalements pendant la course (petit compteur sur l'écran de la
  course) ? Recommandation : oui, un compteur discret, et le détail dans la page des rapports.
- **B3** : « bloqués », c'est quoi exactement : la question **ne s'affiche pas**, le **clavier ne
  répond plus**, ou la réponse est **refusée alors qu'elle est juste** ? (Le rapport capte les trois
  cas, mais la cause ne sera pas la même.)

### Décisions de David (2026-12-11)

- A et B validés. **B1 : oui** (la question signalée est sautée, ni juste ni fausse). **B2 : oui**
  (compteur discret sur l'écran prof).
- **B3** : « l'élève validait, puis sa réponse disparaissait » (la question restait).

### Piste B3 (à reproduire en local, PR 2)

- Côté élève (`src/routes/(protected)/grand-prix/[id]/+page.svelte`, `submit`), un refus **409**
  vide la réponse (`attempt += 1`) **sans aucun message** : c'est exactement « la réponse disparaît ».
  Un 401/500 la vide aussi, avec un toast.
- Suspect n° 1 : « Dresser le tableau de signes d'une fonction lu sur sa courbe » (`5397c20f…`,
  7 à 10 cases) : course `294d2dc6…`, **4 cavaliers arrêtés au rang 7, une seule réponse
  enregistrée** sur ce rang. Autres arrêts groupés : « Signe d'une fonction lu sur sa courbe »
  (`33dffa7a…`, 3), « Seuil … logarithme » (`f1963ef2…`, 2 + 2).
- Journaux Vercel de l'après-midi illisibles le soir même (la CLI ne rend plus rien au-delà d'environ 1 h) :
  pour une prochaine fois, les lire pendant la course.
- **Correction serveur innocentée pour le suspect n° 1** (2026-12-11) : l'instance exacte
  (course `294d2dc6…`, rang 7) rejouée par `toOriginalChoiceValues` + `gradeQuestion` +
  `detailOfCorrected` avec 7 réponses (juste, « 0 » pour les marques, fausses, vides, partielles) :
  bons verdicts, aucune exception, < 5 ms. Le blocage est donc en amont : refus 409/400 du
  serveur, ou réponse mal formée / jamais envoyée par le navigateur → **reproduire dans le
  navigateur** (serveur local, course avec ce modèle, Claude dans Chrome).
