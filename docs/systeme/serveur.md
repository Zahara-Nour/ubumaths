---
rubrique: sous-le-capot
couvre:
  - src/hooks.server.ts
  - 'src/lib/server/{serviceRoleClient,rateLimiter,csp,csrfHandle,sanitization,validateRedirectUrl,env,supabase,confirmAction,anonymous-supabase,slowRequestGate,rate-limit-subject}.ts'
  - 'src/lib/server/middleware/**'
  - 'src/lib/server/utils/**'
  - 'src/lib/server/validation/{index,common,params,response-utils,cron}.ts'
  - 'src/lib/utils/{form-action,logger}.ts'
  - scripts/cliquet-console-serveur.ts
  - src/lib/zod-locale.ts
  - src/lib/config/cron-jobs.ts
  - 'src/routes/(protected)/dashboard/admin/cron/**'
  - 'src/routes/api/admin/cron/**'
verifie: 2026-12-09
---

# Le serveur

> Ce que fait le code serveur (endpoints `+server.ts`, actions de formulaire, `src/lib/server/`) et où le trouver.
> Les sujets déjà documentés ne sont **pas** recopiés ici, seulement cités : [auth.md](auth.md) (identité, rôles, élévation, service role), [base-de-donnees.md](base-de-donnees.md) (modèle d'accès RLS), [rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md), [qualite.md](../pratiques/qualite.md) (Zod), [observabilite-erreurs-prod.md](../pratiques/observabilite-erreurs-prod.md).
>
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Le **serveur**, c'est la partie de Chiphre qui tourne chez Vercel et pas dans le navigateur : il
reçoit chaque demande (ouvrir une page, enregistrer une réponse, acheter un avatar), vérifie
qu'elle est permise, va chercher ou écrire dans la base, et répond. Il compte environ **360
guichets** (une adresse sous `/api/` chacun) et une soixantaine de pages qui reçoivent des
formulaires. Tout ce que ces guichets ont en commun vit au même endroit, pour que chacun suive les
mêmes règles.

**Avant même le guichet, chaque demande passe une série de contrôles**, dans cet ordre :

- si le site est **en maintenance**, tout le monde reçoit une page d'attente (la spirale de π), sauf
  David qui a la clé de passage ;
- on **reconnaît la personne connectée** ; si la base ou le serveur des comptes ne répond pas, on
  affiche « Le serveur est lent » au lieu de la déconnecter ;
- les **anciennes adresses** sont redirigées vers les nouvelles ;
- un compte **pas encore approuvé** n'a accès à aucun guichet et ne peut rien envoyer (il garde
  la déconnexion, l'export et la suppression de son compte) ; un compte qui a un **mot de passe
  provisoire** (celui que le prof donne à un élève qui a oublié le sien) est envoyé le changer
  avant toute autre chose ;
- la **première visite du jour** d'un élève est notée (pour le « tu m'as manqué » de son Palotin) ;
- le **mode administration** du prof est vérifié, et les espaces réservés (`/dev` pour l'admin,
  l'aide à l'écriture pour le prof) sont fermés aux autres ;
- une écriture qui **ne vient pas du site lui-même** (un formulaire posé sur un autre site) est
  refusée ;
- la réponse repart avec ses **protections** (pas de mise en cache d'une page personnelle, pas de
  script venu d'ailleurs), et une **erreur imprévue** ou une **demande de plus de 3 secondes** est
  notée pour l'admin.

**Puis chaque guichet fait la même chose, toujours dans le même ordre** : qui es-tu ? → ta demande
est-elle bien formée (un nombre là où on attend un nombre, un texte pas trop long) ? → en as-tu le
droit (ce prof est-il celui de cette classe, les parents de cet élève ont-ils donné leur accord) ?
→ lire ou écrire dans la base avec **les droits de la personne**, pas plus → répondre, ou expliquer
le refus **en français**.

**Les droits de la personne d'abord.** Le serveur lit et écrit avec le compte de celui qui demande ;
la base ne lui laisse voir que ce qu'il a le droit de voir
([base-de-donnees.md](base-de-donnees.md)). Quand il faut vraiment passer outre (corriger une
évaluation notée, ouvrir un lien de partage du cours), le serveur utilise une clé spéciale, et
chaque endroit qui s'en sert est inscrit sur une liste, avec sa raison.

**Des plafonds contre les abus.** Certains guichets limitent le nombre de demandes :

| Quoi                                                  | Plafond                                                       |
| ----------------------------------------------------- | ------------------------------------------------------------- |
| se connecter, depuis un même réseau                   | 100 essais en 15 minutes (une classe entière, au lycée)       |
| se connecter, avec une même adresse e-mail            | 3 échecs de suite en 15 minutes (une réussite remet à zéro)   |
| créer un compte, depuis un même réseau                | 100 par heure (35 élèves qui s'inscrivent, erreurs comprises) |
| créer un compte, avec une même adresse                | 3 par heure                                                   |
| « mot de passe oublié », un même prénom d'identifiant | 10 par jour, tous chiffres confondus                          |
| un parent qui inscrit ses enfants                     | 5 comptes en 24 heures                                        |
| lancer une tâche à la main (admin)                    | une fois par minute et par tâche                              |

D'autres plafonds protègent la suppression et l'export d'un compte, les signalements, la
recherche, le tuteur IA, les évaluations. Ils sont comptés **dans la base**, pas dans la mémoire
d'un serveur : Vercel fait tourner plusieurs serveurs à la fois, et chacun aurait son propre
compte.

**Des erreurs lisibles, et rien de technique qui s'échappe.** Un refus dit en français ce qui ne va
pas (« Entrée invalide : … » par défaut, un message écrit exprès quand il y en a un). Une panne ne
montre jamais le message brut de la base ou de Google : l'élève lit « Une erreur est survenue »,
le détail part dans le journal du serveur et dans la page des erreurs de l'admin.

**Des journaux qui ne gardent pas les élèves.** Le journal du serveur (lu par Vercel) masque
automatiquement les adresses e-mail où qu'elles soient, les adresses IP, les mots de passe, les
codes reçus par e-mail et les jetons des liens ; les noms des personnes sont masqués quand ils sont
rangés dans un champ « nom », « prénom », « pseudo »… (pas un nom écrit dans une phrase) ; un
identifiant n'y apparaît que par ses 8 premiers caractères.

**Des tâches qui tournent toutes seules.** Certaines choses se font sans que personne ne clique
(heures de Paris en hiver, une heure de plus en été) :

| Quand                                 | Quoi                                                                                                       |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| chaque nuit, 1 h 05                   | choisir l'énigme du jour, si le prof n'en a pas programmé                                                  |
| chaque nuit, 3 h                      | grand ménage : données périmées, courses du Grand Prix et batailles contre le Czar finies                  |
| chaque nuit, 4 h 30                   | effacer les invitations de cours particulier finies depuis 30 jours                                        |
| chaque jour, 17 h                     | carnet de liaison : liens manquants, courriels aux parents, message du trimestre                           |
| chaque jour, 18 h (heure de l'école)  | résumé de la veille, envoyé aux élèves des classes qui avaient cours ce jour-là                            |
| le jour des récompenses, l'après-midi | 1 gidouille aux élèves sans avertissement de la semaine ; bonus des meilleurs scores de jeux de la semaine |
| le dimanche, 2 h 30                   | recalculer les temps de référence du Démineur                                                              |
| le dimanche, 4 h                      | effacer les données personnelles arrivées au bout de leur durée de conservation (RGPD)                     |
| le dimanche, 5 h et 5 h 15            | retirer les fichiers des comptes supprimés ; effacer les vieux signalements de bug                         |
| toutes les 10 minutes                 | marché : annuler les échanges restés bloqués                                                               |

Chaque passage est noté (réussi, échoué, partiel, durée) et se lit sur la page des tâches
planifiées de l'administration (« Tâches planifiées » dans la barre et en titre ; chaque tâche y
porte un nom français, table `cronJobLabel` de `src/lib/config/cron-jobs.ts`, le nom technique
pour une tâche inconnue).

<!-- capture: /dashboard/admin/cron compte=admin -->

![La page des tâches planifiées de l'admin : quatre compteurs (passages des 7 derniers jours, réussis, échoués, durée moyenne), les filtres Job, Statut et Période, puis la liste des passages, chacun avec « Details » et un bouton pour le relancer](images/serveur-taches-planifiees.webp)

### Comment s'en servir

**L'élève et le prof** ne voient le serveur qu'à travers ses refus : un message en français qui
dit quoi corriger (« Trop de tentatives. Réessayer dans quelques minutes. », « Entrée invalide »),
ou, en cas de panne, un message neutre.

**L'admin** suit les tâches sur la page « Tâches planifiées » de sa barre :
filtrer par tâche, statut et période puis « Appliquer » ; « Détails » ouvre un passage ; le bouton
▷ relance une tâche tout de suite, après avoir tapé le mot `LANCER`. Les erreurs imprévues et les
demandes lentes sont sur la page « Monitoring des Erreurs » (`/dashboard/admin/errors`), qui n'a
pas d'entrée dans la barre.

**David** met le site en maintenance par `pnpm maintenance:on` (et l'en sort par
`pnpm maintenance:off`) ; il garde l'accès au site par sa clé de passage. Il ne règle rien d'autre.

**Claude**, pour un nouveau guichet, reprend les briques communes (contrôle d'identité, schéma de
vérification de la demande, message d'erreur assaini, plafond) au lieu de les réécrire, et
n'utilise la clé spéciale qu'en l'inscrivant sur la liste avec sa raison.

### Les décisions et pourquoi

- **Les règles d'accès dans la base, le serveur en plus** : le serveur vérifie, mais la base refuse
  aussi d'elle-même ; un guichet mal écrit ne peut pas montrer à un élève ce que la base lui
  refuse.
- **La clé spéciale sur liste, avec sa raison** : chaque usage est un trou volontaire dans la
  protection de la base ; la liste dit lequel et pourquoi (évaluation notée corrigée par le serveur,
  ADR 0015 ; lien de partage du cours, ADR 0025 ; carnet de liaison, ADR 0040 ; Grand Prix,
  ADR 0052 ; Bataille contre le Czar, ADR 0056…).
- **Plafonds comptés dans la base, plus en mémoire** (2026-11-03) : un compteur en mémoire se
  remettait à zéro à chaque nouveau serveur lancé par Vercel.
- **Plafonds de connexion larges par réseau, serrés par adresse e-mail** : une classe entière se
  connecte depuis le même réseau du lycée ; c'est l'adresse attaquée qui doit être protégée.
- **Une adresse IPv6 comptée par bloc** (2026-12-19, en attente de mise en production) : un abonné
  IPv6 peut changer d'adresse à volonté dans son bloc et contournait le plafond.
- **Quelques plafonds fermés en cas de panne, les autres ouverts** : si la base des compteurs ne
  répond pas, on laisse passer une connexion ou une recherche, mais pas une élévation admin, une
  inscription par le parent ou par le lien d'une classe, ni une invitation de cours particulier.
- **Aucun message technique vers l'utilisateur** : il ne l'aiderait pas, et il peut nommer des
  tables ou des colonnes.
- **Journaux masqués** (données de mineurs) : le masquage marche par liste, chaque forme masquée a
  son test ; plus aucun `console.log` dans le code serveur, une garde le vérifie.
- **Tâches planifiées déclenchées par un secret seul** : avant, un en-tête que n'importe qui pouvait
  envoyer suffisait à lancer une tâche.
- **Messages de vérification en français** (Zod) : sans réglage, ils sortaient en anglais.

### Ce qu'on pourrait améliorer

- **Les plafonds par adresse IPv6** : un attaquant qui dispose d'un très grand bloc d'adresses
  (offert par certains tunnels gratuits) tourne encore sur des milliers de compteurs ; un second
  compteur, plus large, est proposé (L224).
- **La liste de la clé spéciale** n'est contrôlée qu'en développement : en production, un oubli ne
  se voit pas.
- **Les messages de vérification restent en anglais dans le navigateur** : seul le serveur est
  réglé en français.
- **Une partie du travail planifié (pg_cron) est programmée hors du dépôt** : la liste ci-dessus a
  été lue en production, pas dans le code.

## À quoi ça sert

`src/routes/api/` compte **359 endpoints** (`+server.ts` ; 365 sous `src/routes/`, plan du site compris) et `src/routes/` **56 fichiers `+page.server.ts` avec des actions** (recompté le 2026-12-08). La logique qu'ils partagent vit dans `src/lib/server/` : **161 entrées** à plat (31 dossiers, 130 fichiers ; recompté le 2026-12-08). Ce fichier donne (1) les conventions qu'un endpoint suit, avec le fichier qui les implémente, (2) l'index des modules, (3) les tâches planifiées, (4) les écarts connus.

Vocabulaire du domaine : [CONTEXT.md](../../CONTEXT.md). Vue d'ensemble des routes : [architecture-generale.md](architecture-generale.md).

_Vérifié le 2026-12-08._

---

## 1. Conventions d'un endpoint et d'une action

Avant tout handler, `src/hooks.server.ts` a déjà tourné : `handle = sequence(requestIdHandle, maintenanceHandle, supabaseHandle, redirectHandle, userProfileHandle, accountStatusHandle, passwordChangeHandle, studentPresenceHandle, adminElevationHandle, reservedAreasHandle, csrfHandle, securityHeadersHandle, errorMonitoringHandle)`. Le détail de la chaîne est dans [auth.md § La chaîne de handles](auth.md#la-chaîne-de-handles) (dont le **503 « Le serveur est lent »** sans déconnexion quand la base ou le serveur d'auth ne répond pas, `userProfileHandle`) ; un endpoint reçoit `locals.user`, `locals.profile`, `locals.supabase` (et `locals.adminSupabase` si élévation).

Ordre d'un handler, tel que le code le pratique (exemple réel : `src/routes/api/admin/cron/trigger/+server.ts`) :

1. **garde d'identité** → 2. **validation Zod** (paramètres, query, corps) → 3. **contrôle métier** (le prof possède-t-il la classe ? consentement ?) → 4. **requête** avec le client de l'appelant → 5. **erreur assainie** ou `Response.json(...)`.

_Vérifié le 2026-12-08._

### 1.1 Authentification et rôle

| Besoin                                                  | Fonction                                                                             | Fichier                                       |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------ | --------------------------------------------- |
| API : connecté / un rôle / plusieurs rôles / admin      | `requireAuth(locals)`, `requireRole`, `requireRoles`, `requireAdmin`, `adminContext` | `src/lib/server/middleware/auth.ts`           |
| Page (`load`, action) : redirige au lieu de 401         | `requireUserOrRedirect(user)`, `requireRole(profile, …)`, `hasRole`                  | `src/lib/server/auth.ts`                      |
| Le prof est-il celui de cet élève ?                     | `verifyTeacherStudent`, `verifyTeacherStudentWithRole`                               | `src/lib/server/middleware/student-access.ts` |
| Le prof est-il celui de cette classe ? (analytique)     | `requireTeacherOfClass`                                                              | `src/lib/server/stats/teacher-class-auth.ts`  |
| Action d'élève soumise au consentement parental         | `requireConsent(profile, action)`                                                    | `src/lib/server/middleware/consent.ts`        |
| Action admin destructrice : mot tapé (`LANCER`, un nom) | `assertTypedConfirmation`                                                            | `src/lib/server/confirmAction.ts`             |

Mesure (2026-12-08, sur les 365 `+server.ts`) : **332** appellent une fonction de `middleware/auth.ts` ; les **33** autres sont des routes publiques ou protégées autrement (`api/dictionnaire`, `api/achievements`, `api/documents/[id]` sous RLS ; `api/web-vitals/releve` et `api/webhooks/brevo` par jeton ou secret), passent par `requireTeacherOfClass` ou une garde cron, ou lisent la session en option (`auth/logout`, `api/errors/log`). `api/admin/elevate` et `api/admin/elevate/revoke` lisent `locals.user`/`locals.profile` pour le parcours d'élévation. **Pour un nouvel endpoint : `middleware/auth.ts`, pas la garde à la main.** Les invariants (identité par `getUser()`, rôle lu dans `profiles`) : [auth.md § Invariants de sécurité](auth.md#invariants-de-sécurité). `requireConsent` est appelé par 23 routes élèves (chat, jeux, marché, messages, énigmes, Python, SRS, cartes VIP dont l'échange depuis le 2026-12-18, exercices, boutique d'avatars, décorations des Mathoux).

_Vérifié le 2026-12-08._

### 1.2 Validation Zod

Règle et exemple : [qualite.md § Input Validation with Zod](../pratiques/qualite.md#input-validation-with-zod). Les schémas vivent dans `src/lib/server/validation/` (80 fichiers par domaine, réexportés par `src/lib/server/validation/index.ts`). Outils communs :

- `src/lib/server/validation/common.ts` — `uuidSchema`, `paginationSchema`, `roleSchema`, `validateRequest`, `validateFormData`, `formDataTransforms` (actions).
- `src/lib/server/validation/params.ts` — paramètres d'URL : `validateUuidParam`, `validateUuidParams`, `validateSlugParam`, `validateIntParam`, `validateEnumParam` (45 endpoints).
- `src/lib/server/validation/response-utils.ts` — valider aussi ce qu'on **renvoie** : `validateResponse`, `createPaginatedResponseSchema`. ⚠️ un schéma de réponse nomme les colonnes : il casse si une colonne est supprimée (cf. CLAUDE.md § Migrations). Une réponse refusée ne journalise que les champs fautifs (chemin, code, message), jamais son contenu.

`safeParse` apparaît dans 275 endpoints sur 365. Le marché garde ses propres schémas dans `src/lib/server/marketplace/validation.ts`.

_Vérifié le 2026-12-08._

### 1.3 Quel client Supabase

- **Par défaut : `locals.supabase`**, client de l'appelant ; la RLS fait le travail ([base-de-donnees.md § 1](base-de-donnees.md#1-le-modèle-daccès)). Une écriture refusée rend **zéro ligne, pas d'erreur** : `.select()` après `update`/`delete` et vérifier ([rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md)).
- **Admin élevé : `locals.adminSupabase`** ([auth.md § Élévation admin](auth.md#élévation-admin)).
  Une route ouverte à tous qui en fait plus pour l'admin (signalements : tous les rapports) lit
  `adminContext(locals)` : même règle que `requireAdmin` (mode administration, puis vrai compte
  admin), mais `null` au lieu d'un 403 ; jamais `profile.role === 'admin'`, qui ignore le mode
  administration (L178, 2026-12-19).
- **Service role : `createServiceRoleClient()`** (`src/lib/server/serviceRoleClient.ts`), qui contourne la RLS. Seulement quand la base refuse légitimement l'écriture à l'utilisateur, **après** la garde d'identité, et en ajoutant le chemin à `ALLOWED_SERVICE_ROLE_PATHS` dans ce même fichier. Le contrôle de la liste est un avertissement du logger **en dev seulement**. Appelants (recomptés le 2026-12-08) : 38 endpoints (36 sous `api/`, plus `auth/callback` et `cours/[token]/document/[id]`), 11 pages, 28 fichiers de `src/lib/server/` ; depuis, `worksheets/line-contents.ts` (contenu et correction des lignes d'une fiche : ses propres appelants sont comptés par un test) et `admin/backup-access.ts` (sauvegarde des exercices, après `requireAdmin`), et `api/admin/users/[id]/delete` (suppression définitive d'un élève par l'admin, après `requireAdmin`, le rôle élève de la cible et le nom retapé ; [comptes-classes-ecoles.md](comptes-classes-ecoles.md#admin--comptes-et-élèves)), et `busy-calendars.ts` (lien secret de l'agenda du professeur, après `requireRoles`). La raison de chaque entrée de `ALLOWED_SERVICE_ROLE_PATHS` est en commentaire dans la liste ; les ADR concernés : 0015 (évaluation notée), 0025 (lien du cours), 0029 (modèles de chapitre), 0040 (carnet de liaison), 0052 (Grand Prix), 0056 (Bataille contre le Czar).
- **Client anonyme : `createAnonymousSupabase()`** (`src/lib/server/anonymous-supabase.ts`) voit exactement ce que voit un visiteur non connecté (rôle `anon`, RLS appliquée), quelle que soit la session de la requête ; aucune session gardée, aucun cookie écrit. Pour les sorties publiques destinées aux robots : lire avec la session du visiteur y mêlerait ses lignes privées, et le service role contournerait la RLS. Appelants : `src/routes/sitemap.xml/+server.ts` ([univers-chiphre.md](univers-chiphre.md)), `api/questions/templates/all` (réponse publique mise en cache), et `verifyCurrentPassword` de `child-password.ts` (client jetable pour vérifier l'ancien mot de passe).
- `src/lib/server/class-notes/` (notes de cours) lit avec lui le dossier Drive d'une classe, après la vérification de l'inscription active. La clé du compte robot Google, `GOOGLE_NOTES_SERVICE_ACCOUNT_KEY`, est facultative : absente ou illisible, les notes sont indisponibles et le site démarre.
- `src/lib/server/rateLimiter.ts` crée **son propre** client service role (`createClient`) au lieu de passer par `serviceRoleClient.ts` (table `rate_limits` réservée à `service_role`).

_Vérifié le 2026-12-08._

### 1.4 Erreurs

- **Lever** : `throw error(status, message)` de `@sveltejs/kit` — 400 (Zod), 401, 403, 404. Message en français pour l'utilisateur, jamais le message Postgres brut : les pages l'affichent tel quel dans une notification. Les dossiers d'API déjà traduits sont vérifiés par `src/lib/__tests__/messages-erreur-en-francais.test.ts` (`TRANSLATED_API_DIRS`, tous statuts confondus).
- **Messages Zod par défaut en français** : `src/lib/zod-locale.ts` (`z.config(z.locales.fr())`), importé en tête de `src/hooks.server.ts` et par `vitest-setup-server.ts` (les tests voient les mêmes textes que la prod). Un schéma sans message explicite rend donc « Entrée invalide : … » ; un message écrit dans le schéma reste prioritaire et vaut mieux (le texte de Zod est raide). Côté navigateur, Zod reste en anglais (`zod-locale.ts` ne règle que le serveur) : un schéma affiché dans le navigateur porte donc ses messages.
- **Relancer depuis un `catch`** : l'`HttpError` levée par `error()` n'est ni une `Error` ni une `Response` ; un `catch` qui l'enveloppe doit la relancer avec `if (isHttpError(err)) throw err`, sinon elle finit en 500 générique (cas de `api/admin/cron/trigger`).
- **Assainir une erreur Postgres / RPC** : `sanitizePostgresError(err, context)` et `sanitizeRPCError(err, fn)` dans `src/lib/server/utils/error-handler.ts` — loguent le détail côté serveur, traduisent le code (`23505`, `PGRST116`…) en message neutre, lèvent l'`HttpError` (25 endpoints). `src/lib/server/curriculum.ts` fait la même chose pour le programme.
- **Erreur 500** : jamais le message technique (base, Google, compilateur) dans la réponse. `throwServerError(context, err, message)`, `serverErrorResponse(…)` (JSON `{ error }`) et `logServerError(…)` (avant un `fail(500, …)`) du même fichier journalisent le détail et ne renvoient que le message français. Garde : `src/lib/server/utils/__tests__/erreurs-500.test.ts` (écart L42).
- **Actions de formulaire** : `return fail(400, { … })` (53 fichiers d'actions). ⚠️ `fail()` répond HTTP **200** au `fetch` : côté client, passer par `submitAction` (`src/lib/utils/form-action.ts`).
- **Erreurs non rattrapées** : `errorMonitoringHandle` (dans `src/hooks.server.ts`) les enregistre via `logError` de `src/lib/server/errorMonitoring.ts` (table d'erreurs, page `/dashboard/admin/errors`). Les requêtes lentes (> 3 s) y vont aussi, au plus une ligne toutes les 10 s par serveur (`src/lib/server/slowRequestGate.ts`) ; `context.skipped_since_last` compte celles qui n'ont pas été écrites. Lecture des erreurs de prod : [observabilite-erreurs-prod.md](../pratiques/observabilite-erreurs-prod.md).

_Vérifié le 2026-12-08._

### 1.5 Limites de débit

Deux mécanismes coexistent :

| Mécanisme                                                                                                                                                                                                                                                                                                                                    | Fichier                                                                                                                                       | Portée                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **En base** (RPC `check_and_increment_rate_limit`, table `rate_limits`), échoue **ouvert**, sauf l'élévation admin, l'inscription par le parent (par adresse du parent), le plafond de classe, le lien d'inscription d'une classe, « mot de passe oublié » par prénom d'identifiant et les invitations de cours particulier, **fermés** (B8) | `src/lib/server/rateLimiter.ts` ; garde des endpoints `rateLimit(key, max, windowMs)` (`src/lib/server/middleware/rateLimit.ts`, lève le 429) | Login (100 / 15 min par IP : une classe se connecte depuis le réseau de l'établissement ; 3 échecs de suite / 15 min par adresse, remis à zéro par une connexion réussie), inscription (100 / h par IP : une classe de 35 élèves s'inscrit depuis le réseau de l'établissement, essais ratés compris ; 3 / h par adresse ; dont l'inscription par le parent : 5 comptes / 24 h par adresse du parent ; lecture du lien d'inscription d'une classe `/auth/register?code=…` : 200 / h par IP, `checkClassSignupLinkRateLimitByIP`), reset, OAuth, élévation (IP + email), chatbot (`checkChatbotRateLimit`), notifications, kanban ; par `rateLimit()` : `api/account/delete`, `api/account/export`, `api/bug-reports`, `api/errors/log`, `api/web-vitals` (clé = empreinte de l'adresse), `api/evaluations/…/start` et `…/submit`, `api/search`, décorations des Mathoux, achat et port d'un avatar ; `api/admin/cron/trigger` (1 lancement / min / tâche, `checkEndpointRateLimit`). Tient entre instances Vercel. |
| Quota du tuteur IA                                                                                                                                                                                                                                                                                                                           | `src/lib/server/tutor/tutor-rate-limiter.ts`                                                                                                  | `api/chat`, `api/tutor/remaining` (limites : `src/lib/config/tutor-limits.ts`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

Plus de compteur en mémoire (T8, 2026-11-03) : une nouvelle limite passe par `rateLimit()` ou une fonction de `rateLimiter.ts`. Une action en échec qui ne doit pas compter rend son quota par `releaseRateLimit(key)`, à côté d'un plafond d'essais (export RGPD : 1 réussi et 5 essais par heure, écart L256, 2026-12-24). **Une limite par adresse compte par `rateLimitSubject(adresse)`** (`src/lib/server/rate-limit-subject.ts`, écart L152, 2026-12-19) : IPv4 entière, IPv6 par son préfixe /64 (un abonné change d'adresse à volonté dans ce bloc), `::ffff:a.b.c.d` comme l'IPv4. Le font les six fonctions `…ByIP` de `rateLimiter.ts` (par `checkAddressRateLimit`, qui y ajoute en IPv6 un **second compteur par /48**, clé `<préfixe>/48:<a:b:c>`, au seuil dix fois plus large : un tunnel gratuit donne 65 536 blocs /64 ; écart L224, 2026-12-19) et les clés par adresse passées à `rateLimit()` (carnet, `api/errors/log`, « Vérifier » de Blockly sans compte, web-vitals). Une adresse gardée comme preuve (consentement parental, suppression de compte) reste exacte. Un test unitaire d'une route limitée simule `#lib/server/rateLimiter.ts` (sinon il écrit dans `rate_limits` de la base locale, ou échoue en CI sans clé).

_Vérifié le 2026-12-08._

### 1.6 Journalisation

- `createServerLogger(fichier)` de `src/lib/utils/logger.ts` ; `redactPII` masque les données personnelles. Tout le code serveur y passe (écart L8) ; la référence du cliquet est vide (`{}`) : aucun `console.*` serveur. `createLogger`, du même fichier, est **muet hors dev** : réservé au navigateur ; côté serveur, il rendrait les erreurs invisibles en prod. Garde : `src/lib/__tests__/console-serveur-cliquet.test.ts` refuse `createLogger` dans le périmètre du cliquet. Une erreur journalisée garde ses champs propres (`code`, `details`, `hint` d'une `PostgrestError`), masqués comme le reste (test `src/lib/utils/__tests__/logger-serveur-erreurs.test.ts`). Effet du masquage sur les journaux : un UUID n'y paraît que par ses 8 premiers caractères, et un champ dont le nom évoque l'authentification (`auth`, `session`, `token`, `mdp`, `pwd`, `otp`…) y vaut `[REDACTED]`, sauf s'il porte un booléen (`hasOtpHash: true` reste lisible). Sont aussi masqués (L35) : les noms des personnes (`full_name`, `firstname`, `lastname`, `given_name`, `pseudo`…, et en entier les métadonnées d'un compte, `user_metadata` et l'`identity_data` d'un compte Google : le `name` seul reste lisible ailleurs), les paramètres `code`, `token_hash`… d'une URL, un code à 6 chiffres annoncé par « otp » ou « code », et un e-mail sous toutes ses formes (domaine sans point, numérique comme `163.com`, lettres accentuées). La clé `code` ne garde que les codes d'erreur (`23505`, `PGRST116`, `otp_expired`, `ECONNRESET`, `UND_ERR_CONNECT_TIMEOUT`, un statut HTTP) ; un chemin de pile (`postgrest-js@1.21.4`, et les pairs pnpm `kit@2.8.0_@sveltejs+…`) n'est pas pris pour un e-mail. Les e-mails sont cherchés par un balayage linéaire à partir de chaque `@` (`redactEmails`) : un motif `[^\s@/]+@` mettait 5 à 10 s sur 100 Ko. Le masquage marche par liste : une forme absente passe en clair ; chaque forme a son test (`src/lib/utils/__tests__/logger-serveur-masquage.test.ts`). Hors dev, `createServerLogger` écrit du texte nu (horodatage + `[fichier]`) : pas de codes ANSI, que les journaux Vercel affichent en clair ; en dev, couleurs gardées (test `src/lib/utils/__tests__/logger-serveur-sans-ansi.test.ts`).
- **Cliquet des `console.*` serveur** : `scripts/cliquet-console-serveur.ts` compte, fichier par fichier, les `console.(log|info|warn|error|debug|trace)(…)` de `src/lib/server/**` et des fichiers serveur de `src/routes/**` (`+server`, `*.server`, dossier `server/`), plus `src/hooks.server.ts`, tests exclus, sur l'arbre syntaxique (commentaires et chaînes ignorés). Référence : `tests/fixtures/cliquet-console-serveur.json` ; garde : `src/lib/__tests__/console-serveur-cliquet.test.ts`. Un compte qui monte, ou un fichier neuf avec `console.*` → échec (« utilise createServerLogger ») ; un compte qui baisse → échec aussi, `pnpm logs:cliquet --maj` abaisse la référence (il refuse une hausse, sauf `--accepter-hausse`). Angle mort : `console['error'](…)`, un alias ou une déstructuration de `console` ne comptent pas.
- Erreur à garder et à trier : `logError` (`src/lib/server/errorMonitoring.ts`).
- Jobs : RPC `start_job_run` / `complete_job_run` (table `background_job_runs`, page `/dashboard/admin/cron`). La page charge 50 passages au plus, **filtrés en base** par tâche, statut et période (filtres de l'adresse, posés par « Appliquer ») : une tâche fréquente (`cleanup_stale_trades`) ne repousse plus hors de la liste le passage nocturne de `cleanup_all`. Le menu « Job » liste toujours les tâches connues (`src/lib/config/cron-jobs.ts`, qui porte aussi leur chemin de déclenchement manuel), plus celles vues dans les passages.

_Vérifié le 2026-12-08._

### 1.7 Ce que les hooks font pour tous

| Garde                                      | Fichier                                                                                                                                              |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Variables d'environnement validées (Zod)   | `src/lib/server/env.ts` (`initEnv`, `getEnv`)                                                                                                        |
| Mode maintenance (503 avant Supabase)      | `src/lib/server/maintenance.ts` (`maintenanceHandle`)                                                                                                |
| Session Supabase SSR                       | `src/lib/server/supabase.ts` (`handle`)                                                                                                              |
| CSRF : `Origin` ≠ `Host` → 403 (mutations) | `csrfHandle` (`src/lib/server/csrfHandle.ts`, branché dans `src/hooks.server.ts`) + `csrf` de SvelteKit (options de `sveltekit()`, `vite.config.ts`) |
| CSP dépendant de la config                 | `src/lib/server/csp.ts`                                                                                                                              |
| Pas de cache partagé pour un connecté      | `src/lib/server/private-response.ts` (`mustStayPrivate`)                                                                                             |
| Élévation admin                            | `src/lib/server/adminElevation.ts`                                                                                                                   |

_Vérifié le 2026-12-08._

---

## 2. Index de `src/lib/server/`

Mesure : `git grep` des imports `#lib/server/<module>` (et relatifs dans `src/lib/server/`), tests exclus ; colonnes « Routes `api/` » et comptages recomptés le 2026-12-08. « Routes `api/` » = premiers segments sous `src/routes/api/`. « Ailleurs » = pages (`src/routes` hors `api`), hooks, autres modules : des exemples, pas la liste complète. Les sous-dossiers `__tests__/` ne sont pas listés.

Cet index cite chaque module sans le décrire : il ne le couvre pas pour la garde `docs:check-a-jour`. Seul le `couvre:` des en-têtes dit qui décrit un module ; la colonne « Voir aussi » renvoie à la doc du domaine sans le garantir. Les modules qu'aucune doc ne décrit s'inscrivent dans `trous` (`scripts/doc-a-jour.config.ts`, vide aujourd'hui), et une PR qui les modifie écrit d'abord leur doc ([docs/README.md](../README.md)).

_Vérifié le 2026-12-08._

### Transverse (auth, sécurité, plomberie)

| Module                     | Rôle                                                                                                                                                                                                                               | Routes `api/`                                                                                                                     | Ailleurs                                                                                                                                                                     | Voir aussi                                                  |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `middleware/`              | Gardes d'API : auth/rôles, accès prof→élève, consentement, débit en base (`rateLimit`)                                                                                                                                             | **334 endpoints**, presque toutes les familles                                                                                    | 111 fichiers de pages                                                                                                                                                        | [auth.md](auth.md)                                          |
| `validation/`              | Schémas Zod par domaine + utilitaires (§ 1.2)                                                                                                                                                                                      | **246 endpoints**                                                                                                                 | 74 fichiers de pages, des modules de `src/lib`                                                                                                                               | [qualite.md](../pratiques/qualite.md)                       |
| `auth.ts`                  | Gardes de **pages** (`getUserProfile`, `requireUserOrRedirect(user)`, `requireRole`)                                                                                                                                               | —                                                                                                                                 | `(protected)` layout, `/auth/update-password`, hooks                                                                                                                         | [auth.md](auth.md)                                          |
| `auth/`                    | `auth-error-fr.ts` (messages Supabase Auth en français), `cron.ts` (`verifyCronAuth`)                                                                                                                                              | `cron/*`                                                                                                                          | `/auth/update-password`                                                                                                                                                      | [auth.md](auth.md)                                          |
| `adminElevation.ts`        | Élévation prof → admin (cookie, `locals.adminSupabase`)                                                                                                                                                                            | `admin/elevate`                                                                                                                   | hooks                                                                                                                                                                        | [auth.md](auth.md)                                          |
| `supabase.ts`              | Handle de session Supabase SSR                                                                                                                                                                                                     | —                                                                                                                                 | hooks, `/auth/login`, `/auth/logout`                                                                                                                                         | [auth.md](auth.md)                                          |
| `serviceRoleClient.ts`     | Client qui contourne la RLS + liste blanche (§ 1.3)                                                                                                                                                                                | 36 endpoints (`account`, `admin`, `cron`, `evaluations`, `games`, `marketplace`, `messages`, `moderation`, `student`…)            | 13 fichiers de `src/routes` hors `api` (`/auth/*`, `/consent/[token]`, `/cours/[token]/document/[id]`, énigmes, cours particuliers, carnet), 28 modules de `src/lib/server/` | [auth.md](auth.md)                                          |
| `rateLimiter.ts`           | Limites de débit en base (§ 1.5)                                                                                                                                                                                                   | `admin/elevate`, `admin/cron/trigger`, `chat`, `notifications`, `organisation/kanban`, et toute route qui passe par `rateLimit()` | `/auth/login`, `/auth/register`, `/auth/register/parent`, `/auth/reset-password`                                                                                             | [auth.md](auth.md)                                          |
| `passwordPolicy.ts`        | Politique de mot de passe (NIST 800-63B)                                                                                                                                                                                           | —                                                                                                                                 | `validation/auth.ts`                                                                                                                                                         | [auth.md](auth.md)                                          |
| `validateRedirectUrl.ts`   | Anti open-redirect (`next`, `redirect`) ; refuse aussi les caractères interdits dans `Location` ; page de repli donnée par l'appelant                                                                                              | —                                                                                                                                 | `/auth/login`, `/auth/callback`, `/auth/confirm`                                                                                                                             | [auth.md](auth.md)                                          |
| `private-response.ts`      | `enforcePrivacy` : `private, no-store`, consignes de CDN retirées, pour les connectés et les cookies                                                                                                                               | —                                                                                                                                 | hooks                                                                                                                                                                        | [auth.md](auth.md)                                          |
| `csp.ts`                   | Sources CSP dépendant de la config : origine Supabase exacte (`img-src`) ; API + temps réel de notre projet (`connect-src`, seul effet réel en dev sur la base locale)                                                             | —                                                                                                                                 | hooks                                                                                                                                                                        | —                                                           |
| `csrfHandle.ts`            | Handle CSRF : `Origin` doit correspondre à `Host` pour les écritures (403 sinon) ; seule exception, un webhook de serveur à serveur sans `Origin`, chemin exact (`SERVER_WEBHOOK_PATHS` : `/api/webhooks/brevo`, secret d'en-tête) | —                                                                                                                                 | hooks                                                                                                                                                                        | [auth.md](auth.md)                                          |
| `slowRequestGate.ts`       | Journal des requêtes lentes : au plus une ligne toutes les 10 s par serveur, les autres comptées (`skipped_since_last`)                                                                                                            | —                                                                                                                                 | hooks                                                                                                                                                                        | [auth.md](auth.md)                                          |
| `env.ts`                   | Schéma Zod des variables d'environnement                                                                                                                                                                                           | `admin/cron`, `chat`, `web-vitals`, `webhooks/brevo`                                                                              | hooks, `google/`, `rag/`, `auth/cron.ts`                                                                                                                                     | —                                                           |
| `maintenance.ts`           | Page 503 de maintenance (spirale de π, HTML autonome), contournement par cookie                                                                                                                                                    | —                                                                                                                                 | hooks                                                                                                                                                                        | —                                                           |
| `confirmAction.ts`         | Confirmation tapée des actions admin destructrices                                                                                                                                                                                 | `admin/cron`, `admin/exercises`, `admin/vip-cards`                                                                                | `/dashboard/admin/schools`                                                                                                                                                   | § 1.1                                                       |
| `errorMonitoring.ts`       | Enregistrer, lister, résoudre, purger les erreurs applicatives                                                                                                                                                                     | `errors/*`                                                                                                                        | hooks, `/dashboard/admin/errors`                                                                                                                                             | [observabilite](../pratiques/observabilite-erreurs-prod.md) |
| `healthStats.ts`           | Statistiques coûteuses du tableau de bord admin, mises en cache                                                                                                                                                                    | `admin/health-stats`                                                                                                              | —                                                                                                                                                                            | —                                                           |
| `utils/`                   | `error-handler.ts` (§ 1.4), `chunked-in.ts` (`fetchInChunks` : `.in()` par lots de 100)                                                                                                                                            | 58 endpoints (`error-handler.ts`)                                                                                                 | `srs/`, `stats/` (`chunked-in.ts`)                                                                                                                                           | —                                                           |
| `sanitization.ts`          | DOMPurify du HTML des notifications (XSS stocké)                                                                                                                                                                                   | —                                                                                                                                 | `notifications.ts`, scripts                                                                                                                                                  | —                                                           |
| `openapi/`                 | Génère la spec OpenAPI                                                                                                                                                                                                             | `openapi.json`                                                                                                                    | —                                                                                                                                                                            | —                                                           |
| `docs-scanner.ts`          | Docs publiées de `docs/` pour l'admin                                                                                                                                                                                              | —                                                                                                                                 | `/dashboard/admin/docs`                                                                                                                                                      | —                                                           |
| `markdown-parser.ts`       | Rendu marked des docs admin                                                                                                                                                                                                        | —                                                                                                                                 | `/dashboard/admin/docs`, `docs-scanner.ts`                                                                                                                                   | —                                                           |
| `doc-index.ts`             | Docs publiées (`verifie:`, ADR, doc générée) ; en-tête YAML                                                                                                                                                                        | —                                                                                                                                 | `docs-scanner.ts`, `markdown-parser.ts`, `doc-search.ts`, `scripts/docs-index/plugin.ts`, `scripts/docs-a-reverifier.ts`                                                     | —                                                           |
| `doc-search.ts`            | Recherche dans le texte des docs publiées (sans accents ni majuscules)                                                                                                                                                             | —                                                                                                                                 | `docs-scanner.ts`                                                                                                                                                            | —                                                           |
| `admin/`                   | Sauvegarde / restauration de la banque d'exercices (JSON, SQL)                                                                                                                                                                     | `admin/exercises`                                                                                                                 | `/dashboard/admin/backup`                                                                                                                                                    | —                                                           |
| `test-mode.ts`             | Mode test du prof (élèves fictifs inclus ou non)                                                                                                                                                                                   | `classes/[classId]`, `series`, `test-mode`                                                                                        | 5 pages prof, `students.ts`                                                                                                                                                  | —                                                           |
| `accountStatusHandle.ts`   | 403 sur toute API et toute écriture pour un compte non approuvé                                                                                                                                                                    | —                                                                                                                                 | `hooks.server.ts`                                                                                                                                                            | [auth.md](auth.md)                                          |
| `passwordChangeHandle.ts`  | Mot de passe provisoire à changer : pages → `/auth/update-password`, API et écritures → 403                                                                                                                                        | —                                                                                                                                 | `hooks.server.ts`                                                                                                                                                            | [auth.md](auth.md)                                          |
| `studentPresenceHandle.ts` | Présence de l'élève (toute page hors `/api/*`, une fois par jour) pour le « tu m'as manqué » du Palotin                                                                                                                            | —                                                                                                                                 | `hooks.server.ts`                                                                                                                                                            | [buddy-palotins.md](buddy-palotins.md)                      |
| `child-registration.ts`    | Inscription par le parent : compte de l'enfant (clé service), demande au parent                                                                                                                                                    | —                                                                                                                                 | `/auth/register/parent`, `private-lessons/redeem.ts`                                                                                                                         | [auth.md](auth.md)                                          |
| `child-password.ts`        | Mots de passe des élèves : lien du parent sans session, mot de passe provisoire, ancien mot de passe                                                                                                                               | —                                                                                                                                 | `/auth/reset-password`, `/auth/reset-password/parent`, `/auth/update-password`, `api/admin/users/[id]/password`, `passwordChangeHandle`                                      | [auth.md](auth.md)                                          |
| `redirectHandle.ts`        | Anciennes adresses → nouvelles, en 308 (`/login`, `/cas`, réorganisation du tableau de bord)                                                                                                                                       | —                                                                                                                                 | `hooks.server.ts`                                                                                                                                                            | [auth.md](auth.md)                                          |
| `anonymous-supabase.ts`    | Client anonyme (rôle `anon`) des sorties publiques pour les robots                                                                                                                                                                 | `questions/templates/all`                                                                                                         | `sitemap.xml`, `child-password.ts`                                                                                                                                           | § 1.3                                                       |

_Vérifié le 2026-12-08._

### Personnes, classes, communication

| Module                      | Rôle                                                                   | Routes `api/`                                                                                  | Ailleurs                                        | Voir aussi                               |
| --------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------- | ---------------------------------------- |
| `students.ts`               | Lecture des élèves d'une classe, filtre du mode test                   | `teacher/*`                                                                                    | 10 pages prof                                   | [base-de-donnees.md](base-de-donnees.md) |
| `staff-directory.ts`        | Annuaire du personnel (nom, avatar) lisible par un élève               | —                                                                                              | 3 pages élève, `kanban.ts`, `notifications.ts`  | —                                        |
| `notifications.ts`          | Écrire les notifications système, lire, marquer                        | `notifications/*`, `admin/users`, `bug-reports`                                                | `/auth/callback`, 5 modules                     | [base-de-donnees.md](base-de-donnees.md) |
| `auto-notifications.ts`     | Notifications système déclenchées par un événement (fiche assignée…)   | `worksheets/[id]`                                                                              | `/dashboard/teacher/assessments/[id]/assign`    | —                                        |
| `warnings.ts`               | Avertissements de comportement par période                             | `warnings/*`, `classes/[classId]`, `student/warnings`, `teacher/periods`                       | 2 pages prof, stores, composants                | —                                        |
| `email/`                    | Envoi d'emails (Brevo) : consentement, bienvenue                       | `consent/send-email`, `teacher/send-welcome-email`                                             | `/dashboard/teacher/consent`, `…/welcome-email` | [conformite/rgpd.md](conformite/rgpd.md) |
| `google/`                   | Google Classroom / Drive / Gmail : OAuth, chiffrement des jetons, sync | `google/*`, `whiteboard/drive`, `whiteboard/export-to-classroom`, `teacher/send-welcome-email` | —                                               | [auth.md](auth.md)                       |
| `kanban.ts`                 | Tableaux kanban (organisation), autorisation par RLS                   | `organisation/kanban`                                                                          | `/organisation/kanban`                          | —                                        |
| `bug-report-export.ts`      | Export Markdown d'un signalement de bug                                | `bug-reports/[reportId]`                                                                       | —                                               | —                                        |
| `bug-report-screenshots.ts` | URLs signées des captures (bucket privé)                               | `bug-reports/[reportId]`                                                                       | pages bug-reports                               | —                                        |

_Vérifié le 2026-12-08._

### Cours, cahier de texte, programme

| Module                         | Rôle                                                                  | Routes `api/`                                             | Ailleurs                                              | Voir aussi                                     |
| ------------------------------ | --------------------------------------------------------------------- | --------------------------------------------------------- | ----------------------------------------------------- | ---------------------------------------------- |
| `chapters.ts`                  | Chapitres de classe : documents, checklist, exercices                 | `teacher/chapters`, `teacher/chapter-templates`           | pages `cours`                                         | [base-de-donnees.md](base-de-donnees.md)       |
| `chapter-sections.ts`          | Sections d'un chapitre (rangement par moment du cours)                | `teacher/chapters`                                        | `/dashboard/teacher/cours/[classId]/[chapterId]`      | —                                              |
| `chapter-series.ts`            | Lien chapitre → série de questions de cours                           | —                                                         | pages `cours` (prof, élève)                           | —                                              |
| `chapter-templates.ts`         | Modèles de chapitre : modèle, chapitre lié, détacher, faire un modèle | —                                                         | `/dashboard/teacher/contenu/templates`, `cours`       | —                                              |
| `chapters-publication.ts`      | Publier / dépublier les contenus d'un chapitre                        | —                                                         | `/dashboard/teacher/cours/[classId]/[chapterId]`      | —                                              |
| `chapter-plan.ts`              | Plan d'un chapitre vu par l'élève                                     | —                                                         | `/dashboard/student/cours/[chapterId]`                | —                                              |
| `journal.ts`                   | Cahier de texte : entrées de séance                                   | —                                                         | pages `cahier-texte`                                  | [base-de-donnees.md](base-de-donnees.md)       |
| `journal-homework.ts`          | Plusieurs travaux par séance, chacun son échéance                     | —                                                         | idem                                                  | —                                              |
| `journal-share-tokens.ts`      | Lien public de lecture du cahier de texte                             | —                                                         | `/cahier/[token]`, cahier prof                        | —                                              |
| `course-share-tokens.ts`       | Lien public de lecture du cours d'une classe (ADR 0025)               | —                                                         | `/cours/[token]` (page, fiche, document), cours prof  | [cours-et-chapitres.md](cours-et-chapitres.md) |
| `class-sessions.ts`            | Dates de cours réelles d'une classe (emploi du temps)                 | —                                                         | cahier de texte, `journal-homework.ts`                | —                                              |
| `curriculum.ts`                | Suivi du programme : erreurs Postgres → HTTP, arbre ancienne génér.   | `teacher/curriculum`                                      | `avancement`, cahier de texte…                        | [programmes/](programmes/)                     |
| `programme-tree.ts`            | Arbre branche > notion > points neufs d'un niveau (ADR 0020)          | `teacher/curriculum/points`                               | `/dashboard/teacher/programme`                        | [cours-et-chapitres.md](cours-et-chapitres.md) |
| `curriculum-coverage.ts`       | Couverture AUTO du programme par une entrée de cahier                 | `teacher/curriculum`                                      | cahier de texte                                       | [base-de-donnees.md](base-de-donnees.md)       |
| `curriculum-grade.ts`          | Cartes rattachées à des points de plusieurs niveaux                   | —                                                         | `/dashboard/revisions/decks/programme`, `stats/`      | [srs.md](srs.md)                               |
| `curriculum-point-status.ts`   | État d'un point avant de le cocher ou de le taguer (archivé ?)        | `teacher/curriculum`                                      | `curriculum-coverage.ts`, édition d'un modèle (admin) | [cours-et-chapitres.md](cours-et-chapitres.md) |
| `competences/`                 | Export CSV des compétences (mapping socle)                            | `teacher/competences`                                     | `/dashboard/teacher/competences/export`               | [export-competences.md](export-competences.md) |
| `progression/`                 | Progression élève par objectifs et compétences                        | —                                                         | `/dashboard`, `/dashboard/student/progression`        | —                                              |
| `stats/`                       | Analytique de classe (connaissances, compétences) + garde prof-classe | `teacher/classes`, `teacher/competences`                  | `/dashboard/teacher/classes/[classId]/analytics`      | [analytique-prof.md](analytique-prof.md)       |
| `resource-tags.ts`             | Table unique d'étiquettes `resource_tags`                             | `tags`, `worksheets`, `constructions`, `python-exercises` | presques-évaluations, `exercises.ts`                  | —                                              |
| `search.ts`                    | Recherche globale (RPC `search_resources`)                            | `search`                                                  | `/dashboard/teacher/recherche`, `rag/`                | —                                              |
| `dictionary/`                  | Dictionnaire mathématique (chargement mémoïsé)                        | `dictionnaire`, `teacher/dictionnaire`                    | `/glossaire`, `/games/mathemo`                        | [base-de-donnees.md](base-de-donnees.md)       |
| `shtam/`                       | Gazette du Shtam : articles Markdown et présentation                  | —                                                         | `/shtam`, accueil public, `sitemap.xml`               | —                                              |
| `notebook-template-gallery.ts` | Qui figure dans la galerie de modèles de carnets Python               | —                                                         | `/dashboard/teacher/contenu/notebooks/templates`      | [python/](python/README.md)                    |

_Vérifié le 2026-12-09._

### Exercices, séries, évaluations, révisions

| Module                         | Rôle                                                                                                                                     | Routes `api/`                                            | Ailleurs                                                                | Voir aussi                               |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ----------------------------------------------------------------------- | ---------------------------------------- |
| `blockly-exercises.ts`         | Exercices Blocs : schémas, part publique de la configuration, solution (`blockly_exercise_solutions`) lue ou écrite par le client fourni | `blockly-exercises`, `[id]`, `[id]/verifier`             | —                                                                       | [blockly.md](blockly.md#exercices-blocs) |
| `exercises.ts`                 | Banque d'exercices : liste, filtres, CRUD                                                                                                | `exercises/*`, `teacher/exercises`                       | `/dashboard/teacher/contenu/exercices`, `/exercice/[slug]`              | [questions.md](questions.md)             |
| `exercise-assignments.ts`      | Assignation d'exercices (mode entraînement, non noté)                                                                                    | `exercises/[id]`, `exercises/assignments`                | `…/exercices/[id]/assign`                                               | —                                        |
| `exercise-import-export.ts`    | Import / export JSON et Markdown d'exercices                                                                                             | `exercises/[id]`, `exercises/export`, `exercises/import` | —                                                                       | —                                        |
| `exercise-share-tokens.ts`     | Liens publics vers un exercice privé                                                                                                     | `exercises/[id]`                                         | `/exercice/[slug]`                                                      | —                                        |
| `exercise-search-indexed.ts`   | « Afficher sur Google » : jamais sur un exercice privé                                                                                   | `exercises`                                              | `exercises.ts`, `admin/exercise-backup.ts`, `validation/exercises.ts`   | [questions.md](questions.md)             |
| `sitemap-exercises.ts`         | Exercices listés dans `sitemap.xml`, lus par le client anonyme                                                                           | —                                                        | `sitemap.xml`                                                           | [univers-chiphre.md](univers-chiphre.md) |
| `questions-bulk-status.ts`     | Publication par lot des modèles de questions (`checkTemplate`)                                                                           | `questions/templates`                                    | —                                                                       | [questions.md](questions.md)             |
| `classification-nodes.ts`      | Lecture de l'arbre des notions (nœuds non archivés) pour l'éditeur et les filtres                                                        | —                                                        | pages admin `questions`, série et fiche du prof                         | [questions.md](questions.md)             |
| `classification-node-error.ts` | Refus de la base sur le nœud de rangement d'un modèle → 400 en français                                                                  | `questions/templates`                                    | —                                                                       | [questions.md](questions.md)             |
| `template-publication.ts`      | Point de contrôle unique de la publication d'un modèle de question                                                                       | `questions/templates`                                    | `questions-bulk-status.ts`                                              | [questions.md](questions.md)             |
| `series.ts`                    | Séries : CRUD, verrou tenu par la base                                                                                                   | `series`                                                 | `/dashboard/teacher/series`, `assessments/new`                          | —                                        |
| `evaluations.ts`               | Évaluations : forme, réglages, destinataires, résultats                                                                                  | `evaluations/assignments`, `evaluations/attempts`        | 7 pages `assessments`                                                   | —                                        |
| `evaluation-attempts.ts`       | Tentatives de contrôle corrigées par le serveur (ADR 0015)                                                                               | `evaluations/assignments`, `evaluations/attempts`        | —                                                                       | [questions.md](questions.md)             |
| `corrected-detail.ts`          | Statut case par case d'une copie corrigée                                                                                                | —                                                        | `evaluation-attempts.ts`                                                | —                                        |
| `grading-budget.ts`            | Budget de temps total de la correction d'un envoi                                                                                        | —                                                        | `evaluation-attempts.ts`, `corrected-detail.ts`                         | —                                        |
| `course-card-attempts.ts`      | Tentative de carte de cours : réponse validée ou auto-évaluation                                                                         | `api/tests/save`                                         | `series-mastery.ts`, `skill-attempts/record-attempt.ts`                 | [srs.md](srs.md)                         |
| `srs/`                         | Révisions : FSRS, paquets (chapitre, programme), copie, badge                                                                            | `srs/*`                                                  | `/dashboard/revisions`, pages cours, `skill-attempts/record-attempt.ts` | [srs.md](srs.md)                         |
| `anti-fraud/`                  | Détecteurs anti-triche et leur exécution                                                                                                 | `admin/anti-fraud`                                       | —                                                                       | [srs.md](srs.md)                         |
| `worksheets/`                  | Fiches : accès aux assignations, instances, publication du corrigé                                                                       | `worksheets/*`, `student/worksheets`                     | pages `contenu/worksheets`                                              | [fiches-et-pdf.md](fiches-et-pdf.md)     |
| `student-inbox.ts`             | Boîte « travail à faire » de l'élève (4 systèmes d'assignation)                                                                          | —                                                        | `/dashboard`, `/dashboard/student/work`                                 | [base-de-donnees.md](base-de-donnees.md) |
| `tutor/`                       | Tuteur IA : quota, détection de triche, escalade d'aide                                                                                  | `chat`, `tutor/remaining`                                | `src/lib/config/tutor-limits.ts`                                        | [base-de-donnees.md](base-de-donnees.md) |
| `rag/`                         | Documents du tuteur : découpe, embeddings, recherche hybride                                                                             | `chat`, `documents`, `documents/upload`                  | —                                                                       | [base-de-donnees.md](base-de-donnees.md) |
| `documents/`                   | Extraction de texte (PDF, Markdown, texte) à l'upload                                                                                    | `documents/upload`                                       | —                                                                       | —                                        |

_Vérifié le 2026-12-08._

### Jeux, récompenses, économie

| Module                      | Rôle                                                                                      | Routes `api/`                                             | Ailleurs                               | Voir aussi                                 |
| --------------------------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------- | -------------------------------------- | ------------------------------------------ |
| `achievements/`             | Succès : attribution, crédit de gidouilles                                                | `achievements/*`, `games/2048`, `games/mathemo`           | store realtime des succès              | [jeux-et-economie.md](jeux-et-economie.md) |
| `games/`                    | Récompenses des jeux 2048 et Mathémo                                                      | `games/2048`, `games/mathemo`                             | —                                      | [jeux-et-economie.md](jeux-et-economie.md) |
| `marketplace/`              | Marché : acceptation, auto-acceptation, verrous de cartes, notifications                  | `marketplace/*`                                           | `/dashboard/student/marketplace`       | [jeux-et-economie.md](jeux-et-economie.md) |
| `vip-card-queries.ts`       | Lecture des modèles de cartes VIP                                                         | `vip-cards/activate-add-gidouilles`, `choose`, `exchange` | `/dashboard`, `…/gamification/rewards` | [jeux-et-economie.md](jeux-et-economie.md) |
| `vip-card-grants.ts`        | Écritures de cartes VIP réservées au serveur                                              | `vip-cards/choose`, `vip-cards/exchange`                  | —                                      | [jeux-et-economie.md](jeux-et-economie.md) |
| `vip-card-context.ts`       | Une carte est-elle auto-activable dans ce contexte ?                                      | `vip-cards/activate-add-gidouilles`, `choose`, `exchange` | —                                      | [jeux-et-economie.md](jeux-et-economie.md) |
| `reward-journal-balance.ts` | Solde de gidouilles après chaque événement du journal                                     | `rewards/journal`                                         | —                                      | [jeux-et-economie.md](jeux-et-economie.md) |
| `riddle-auto-select.ts`     | Choix automatique de l'énigme du jour                                                     | `cron/riddle-of-the-day`                                  | —                                      | [jeux-et-economie.md](jeux-et-economie.md) |
| `riddle-messages.ts`        | Message au prof pour valider une réponse d'énigme                                         | `riddles/[id]`                                            | `…/enigmes/validations/[id]`           | —                                          |
| `riddle-solutions.ts`       | Solutions des énigmes (`riddle_solutions`) : côté élève, lues au client service seulement | `riddles/[id]/submit`                                     | pages énigmes élève et prof            | [jeux-et-economie.md](jeux-et-economie.md) |
| `buddy-queries.ts`          | Requêtes du compagnon (Palotin)                                                           | `student/buddy`                                           | `buddy-xp-service.ts`                  | [buddy-palotins.md](buddy-palotins.md)     |
| `buddy-xp-service.ts`       | Orchestration des gains d'XP du compagnon                                                 | `riddles/[id]`, `api/tests/save`, `srs/review/submit`     | `evaluation-attempts.ts`               | [buddy-palotins.md](buddy-palotins.md)     |
| `buddy-xp.ts`               | Réexport de `src/lib/utils/buddy-xp.ts` côté serveur                                      | —                                                         | `buddy-xp-service.ts`                  | [buddy-palotins.md](buddy-palotins.md)     |

**Total** : l'index ci-dessus date d'octobre ; les modules ajoutés depuis sont dans le tableau suivant (recompté le 2026-12-08 : 161 entrées à plat). Le dossier `migration/` n'existe plus ; `csrfProtection.ts` et `profanity-filter.ts` ont été supprimés (2026-10-13).

_Vérifié le 2026-12-08._

### Modules ajoutés depuis l'index (liste complète des entrées de `src/lib/server/` non listées ci-dessus, 2026-12-08)

| Entrée                                                                                                                                      | Rôle                                                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `admin-user-classes.ts`                                                                                                                     | Classes d'un élève vues depuis l'admin ; retirer un élève d'une classe archive son inscription                                                                                                                          |
| `after-response.ts`                                                                                                                         | Travail fait après la réponse, pour que sa durée ne trahisse rien                                                                                                                                                       |
| `avatars/shop.ts`                                                                                                                           | Boutique d'avatars                                                                                                                                                                                                      |
| `buddy-class.ts`, `buddy-presence.ts`, `buddy-struggle.ts`, `buddy-themes.ts`, `buddy-weeks.ts`                                             | Palotin : ceux d'une classe vus par le prof, lecture de présence après l'affichage, question longtemps ratée enfin réussie, thème du programme d'une réponse, semaines actives ([buddy-palotins.md](buddy-palotins.md)) |
| `bug-report-errors.ts`                                                                                                                      | Erreurs récentes jointes à un signalement quand l'admin le lit                                                                                                                                                          |
| `carnet/` (`carnet`, `courriels`, `envois`, `rejets`)                                                                                       | Carnet de liaison ([carnet-de-liaison.md](carnet-de-liaison.md))                                                                                                                                                        |
| `chapter-check-block.ts`, `chapter-check-table.ts`, `series-mastery.ts`                                                                     | Bloc « Je vérifie que j'ai compris » d'un chapitre, tableau du prof, maîtrise des séries                                                                                                                                |
| `chapter-template-copy.ts`, `content-owner.ts`, `template-content.ts`, `template-guard.ts`, `template-preview.ts`, `template-fact-sheet.ts` | Modèles de chapitre (ADR 0029) : copie, propriétaire du contenu, opérations, garde des routes, aperçu, fiche                                                                                                            |
| `class-signup-link.ts`, `confirmation-welcome.ts`, `parental-consent-requests.ts`                                                           | Lien d'inscription d'une classe, bienvenue après confirmation de l'adresse, demandes de consentement parental                                                                                                           |
| `constructions-access.ts`, `geometry-figures.ts`                                                                                            | Droits sur les constructions (prof seul), figures géométriques stockées (ADR 0027)                                                                                                                                      |
| `deleted-account-files.ts`                                                                                                                  | Retrait du storage des fichiers des comptes supprimés                                                                                                                                                                   |
| `descente/` (`combat`, `combat-http`, `program`, `spawn`)                                                                                   | La Descente ([descente.md](descente.md))                                                                                                                                                                                |
| `grand-prix/` (`race`, `announce`, `http`)                                                                                                  | Le Grand Prix de Phynances : lancer, rejoindre, départ, réponses corrigées, annonces (ADR 0051, 0052)                                                                                                                   |
| `elevation-redirect.ts`, `reservedAreasHandle.ts`                                                                                           | Retour après l'élévation admin ; garde des espaces `/dev` (admin) et `/aide-ecriture` (prof)                                                                                                                            |
| `evaluation-breakdown.ts`, `evaluation-question-errors.ts`, `evaluation-trace.ts`                                                           | Bilan d'un contrôle par question et notion, erreurs de la classe, trace d'une question                                                                                                                                  |
| `exercise-notions.ts`, `exercise-versions.ts`, `exercise-versions-access.ts`                                                                | Rangement d'un exercice sur ses notions ; versions d'un exercice (ADR 0044) et leur garde                                                                                                                               |
| `google-photo.ts`, `local-login-rate-limit.ts`, `response-floor.ts`, `referrer-policy.ts`                                                   | Photo du compte Google, limiteur de connexion du serveur local, durée plancher d'une réponse neutre, en-tête Referrer-Policy                                                                                            |
| `mathoux/` (`collection`, `decoration-errors`, `decorations`, `gidouilles`, `memory`, `teacher`)                                            | Mathoux ([mathoux.md](mathoux.md))                                                                                                                                                                                      |
| `message-attachments.ts`, `moderation-attachments.ts`                                                                                       | Pièces jointes de la messagerie (liens d'envoi et de lecture) et lues par le modérateur                                                                                                                                 |
| `point-bounds.ts`, `programme-tags.ts`, `programmes/`                                                                                       | Bornes et tags des points du programme, transcriptions du BO                                                                                                                                                            |
| `private-lessons/` (`invitations`, `orphans`, `redeem`)                                                                                     | Cours particuliers : invitations, comptes orphelins, utilisation                                                                                                                                                        |
| `question-template-columns.ts`, `template-review.ts`                                                                                        | Colonnes d'un modèle lues hors de l'éditeur ; revue des modèles (`/dev/modeles`)                                                                                                                                        |
| `read-all-rows.ts`                                                                                                                          | Lecture de toutes les lignes d'une requête, page par page (plafond de 1000 lignes de PostgREST)                                                                                                                         |
| `school-year.ts`, `school-year-errors.ts`                                                                                                   | Année scolaire : une règle pour tout le site, messages des refus de la base                                                                                                                                             |
| `seen-in-class.ts`                                                                                                                          | « Vu en classe » du travail libre                                                                                                                                                                                       |
| `series-lines.ts`, `series-python-cases.ts`                                                                                                 | Composition enregistrée d'une série ; modèles d'une série à case « programme Python »                                                                                                                                   |
| `short-links.ts`                                                                                                                            | Liens courts des QR codes ([qr-codes.md](qr-codes.md))                                                                                                                                                                  |
| `sitemap-glossary.ts`                                                                                                                       | Pages du glossaire listées dans `sitemap.xml`                                                                                                                                                                           |
| `skill-attempts/record-attempt.ts`                                                                                                          | Enregistrement d'une tentative de compétence                                                                                                                                                                            |
| `web-vitals/` (`reception`, `releve`)                                                                                                       | Réception et relevé des mesures de performance                                                                                                                                                                          |

_Vérifié le 2026-12-08._

---

## 3. Tâches planifiées

**Six tâches planifiées côté Vercel** (`vercel.json`) : `/api/cron/riddle-of-the-day`, chaque jour
à 00:05 UTC, qui choisit l'énigme du jour si le prof n'en a pas programmé (`src/lib/server/riddle-auto-select.ts`,
client service) ; et `/api/cron/deleted-account-files`,
le dimanche à 04:00 UTC (`vercel.json`), qui retire du storage les fichiers des comptes supprimés
(`src/lib/server/deleted-account-files.ts`) et les pièces jointes de la messagerie restées sans ligne en base (`sweepOrphanMessageAttachments`) ; le SQL ne peut pas toucher au storage
(`protect_objects_delete`, pas de `pg_net`). `/api/cron/carnet-de-liaison`,
chaque jour à 16:00 UTC, passage quotidien du carnet de liaison (liens manquants, courriels
d'exception, message trimestriel, effacement des adresses ; `src/lib/server/carnet/courriels.ts`,
[carnet-de-liaison.md](carnet-de-liaison.md#le-passage-quotidien)). `/api/cron/invitations-cours-particulier`, chaque jour à 03:30 UTC, efface les invitations de cours
particulier finies depuis 30 jours et supprime les comptes orphelins d'une création interrompue ([comptes-classes-ecoles.md](comptes-classes-ecoles.md#admin--cours-particuliers)).
`/api/cron/bug-reports-retention`, le dimanche à 04:15 UTC, efface les signalements traités depuis
90 jours ou envoyés il y a plus d'un an, tous les fichiers de leur dossier d'abord
(`src/lib/server/bug-reports-retention.ts`, écart D48) ; un fichier qui résiste garde le
signalement, et le passage est noté `partial`. `/api/cron/vacances-cours-particuliers`, le dimanche à
04:45 UTC, reprend les vacances officielles de l'année suivante pour les classes de cours
particuliers réglées sur une académie (`src/lib/server/class-holidays.ts`).
Les six s'authentifient par `Bearer CRON_SECRET` seul
(`verifyCronAuth`, `src/lib/server/auth/cron.ts`) : Vercel envoie ce jeton à ses crons, et
l'en-tête `x-vercel-cron`, que n'importe qui peut envoyer, n'ouvre plus rien. Le reste du
travail périodique vit dans **pg_cron**, programmé **hors migrations** (le baseline crée l'extension et la vue `admin_pg_cron_jobs`, pas les jobs). État en production, lu le 2026-12-08 (`cron.job`, MCP Supabase en lecture seule) :

| Job pg_cron                         | Planning (UTC) | Fonction                                                                                                                                                                                                          |
| ----------------------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cleanup-all`                       | `0 2 * * *`    | `run_cleanup_all()` (dont courses du Grand Prix, [grand-prix.md](grand-prix.md#effacement-nocturne), batailles contre le Czar, [bataille-czar.md](bataille-czar.md#effacement-nocturne), et duels de Cache-cache) |
| `rgpd-retention-cleanup`            | `0 3 * * 0`    | `run_cleanup_expired_data()` (rétention RGPD)                                                                                                                                                                     |
| `cleanup-stale-trades`              | `*/10 * * * *` | `cleanup_stale_trades()` (marché)                                                                                                                                                                                 |
| `cleanup-stuck-job-runs`            | `30 * * * *`   | `cleanup_stuck_job_runs()`                                                                                                                                                                                        |
| `daily-summaries`                   | `0 * * * *`    | `run_daily_summaries()`                                                                                                                                                                                           |
| `weekly-rewards`                    | `0 0,12 * * *` | `run_weekly_rewards()`                                                                                                                                                                                            |
| `weekly-best-bonuses`               | `0 0,12 * * *` | `run_weekly_best_bonuses()`                                                                                                                                                                                       |
| `recalculate-minesweeper-ref-times` | `30 1 * * 0`   | `run_recalculate_minesweeper_ref_times()`                                                                                                                                                                         |

Déclenchement manuel : page `/dashboard/admin/cron` → `api/admin/cron/trigger` (`requireAdmin`, mot `LANCER`, liste blanche `ALLOWED_JOB_PATHS` dans `src/lib/server/validation/cron.ts`) ; l'appel d'une tâche HTTP porte `Origin` (sans elle, le contrôle CSRF de `hooks.server.ts` refuserait le POST en prod) ; historique : `api/admin/cron/jobs`.

Côté GitHub Actions (planifiés, hors application) : `.github/workflows/production-health.yml` (06:00 UTC, pages publiques de prod), `.github/workflows/nightly-integration.yml`, `.github/workflows/nightly-pyodide.yml`, `.github/workflows/codeql.yml`, `.github/workflows/lint-nocturne.yml` (03:41 UTC, et à chaque merge qui change `pnpm-lock.yaml` ou `eslint.config.*`), `.github/workflows/web-vitals.yml` (le 1er du mois).

_Vérifié le 2026-12-08._

---

## 4. Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._
