---
rubrique: sous-le-capot
couvre:
  - 'src/routes/api/{errors,bug-reports,search,openapi.json,web-vitals}/**'
  - 'src/routes/(protected)/dashboard/admin/{errors,bug-reports,docs,debug,integrite-donnees}/**'
  - 'src/routes/(protected)/dev/{session,rls,avatar,roue,champ-math,apercu-question,correction-generee,pdf-typst,pdf-latex,latex-vers-ubumark}/**'
  - 'src/routes/(protected)/dev/erreurs/surveillance/**'
  - 'src/routes/(protected)/dashboard/bug-reports/**'
  - 'src/lib/components/bug-reports/**'
  - src/lib/server/report-page-url.ts
  - 'src/lib/utils/{errorMonitoring,freezeDetection,describe-action-target,errors,version,web-vitals-visibilite,web-vitals-mesures,inp-tracker,analytics-redact}.ts'
  - 'src/lib/server/web-vitals/**'
  - src/lib/stores/bugReportsConfig.svelte.ts
  - src/lib/types/bug-reports.ts
  - src/lib/utils/bug-report-work.ts
  - 'src/lib/server/{errorMonitoring,healthStats,bug-report-errors,bug-report-export,bug-report-screenshots,bug-report-work,docs-scanner,doc-index,doc-search,markdown-parser,search}.ts'
  - 'scripts/docs-index/**'
  - src/virtual-docs-index.d.ts
  - 'src/lib/server/validation/{errors,bug-reports,health,search}.ts'
  - 'src/lib/server/openapi/**'
  - 'src/routes/(protected)/dev/api/**'
  - 'src/routes/api/latex/**'
  - src/lib/server/validation/latex.ts
verifie: 2026-12-08
---

# La surveillance des erreurs et des signalements

> Ce que fait le code qui **remonte les erreurs** (navigateur et serveur) vers la table
> `error_logs`, qui **détecte les gels** de l'interface, qui recueille les **signalements**
> (« bug reports ») des utilisateurs, et les pages admin qui les lisent. Aussi : le ping de
> santé, la recherche globale, la doc lue depuis l'admin, la spécification OpenAPI.
> Docs voisines, citées sans recopie : [observabilite-erreurs-prod.md](../pratiques/observabilite-erreurs-prod.md)
> (lire les logs Vercel), [page-erreur.md](page-erreur.md) (ce que voit l'utilisateur),
> [serveur.md](serveur.md) (conventions d'endpoint, limites de débit, tâches planifiées),
> [conformite/rgpd.md](conformite/rgpd.md) (durées de conservation).
>
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette partie de Chiphre sert à **savoir quand quelque chose ne va pas**, sans attendre qu'on vienne
le dire. Elle a trois boucles, et quelques outils de l'admin autour.

**1. Les erreurs, relevées toutes seules.** Quand une page plante, chez un élève comme sur le
serveur, Chiphre note l'erreur dans un journal, sans rien demander à personne. Les erreurs
identiques sont regroupées et comptées (« ×129 ») : une erreur qui touche toute une classe fait une
seule ligne, pas trente. Les pages trop lentes y sont notées aussi. Une erreur **critique**
prévient l'admin tout de suite, par une notification. Le journal garde les erreurs **30 jours**,
puis les efface.

<!-- capture: /dashboard/admin/errors compte=admin -->

![« Suivi des erreurs » : les chiffres du jour, les filtres, et les erreurs regroupées, la plus fréquente d'abord](images/surveillance-erreurs-admin.webp)

**2. Les signalements, envoyés par les utilisateurs.** Le bouton « Un souci ? », dans la barre du haut
de toutes les pages, ouvre un petit panneau : une phrase si on veut, et trois choix (« Ça ne marche
pas », « Erreur dans l'exercice », « Autre »). **Le choix envoie aussitôt** ; le titre se compose tout
seul (« Ça ne marche pas : Révisions »). Partent sans rien demander : l'adresse de la page, le
navigateur, la taille de l'écran, la version du site et les dernières actions (sur quel bouton on a
cliqué, jamais ce qu'on a tapé, ni un nom). **Dans un exercice**, partent aussi la question ou
l'exercice affiché et la réponse commencée : le panneau l'annonce. **Sur une correction**, partent la
réponse validée, la réponse attendue et le verdict ; en fin de série ou de contrôle, chaque correction
a son lien « Un souci avec cette correction ? », qui vise celle-là. **Une image de la page** est jointe
aussi : on la voit en petit, et une case la retire. Ce qu'on a écrit dans la page y reste
lisible, sauf un mot de passe, remplacé par des points ; dans la messagerie, le chat et la modération, il n'y a jamais d'image, et une conversation avec le
tuteur n'y paraît pas. L'admin reçoit une notification à chaque signalement neuf.

<!-- capture: /dashboard/bug-reports compte=eleve zone="[data-slot=card]:has([data-slot=card-content] button)" -->

![« Mes Signalements » : l'élève suit les siens, en attente ou résolus, avec la réponse de l'admin](images/surveillance-mes-signalements.webp)

**3. Les blocages.** Chiphre surveille, dans le navigateur, une page qui ne répond plus. Après 15
secondes de blocage, il propose d'envoyer un signalement tout prêt ; après 30 secondes, il peut
l'envoyer seul. Il écarte les fausses alertes : onglet laissé en arrière-plan, ordinateur en
veille, mode économie d'énergie.

**Les mesures de vitesse.** Chiphre mesure aussi, chez les visiteurs, le temps d'affichage et de
réaction de chaque page, de façon anonyme (ni compte, ni adresse de la page, ni heure précise). Un
relevé mensuel en sort, qui dit quelles pages sont lentes. Gardées 90 jours.

**Autour, pour l'admin** : la page **Documentation** (celle-ci), qu'on peut fouiller par mots ;
la page **Intégrité des données** (comptes par rôle, élèves importés qui n'ont pas encore activé
leur compte, profils sans nom, sans école ou sans classe) ; et les pages d'essai de `/dev` (la liste s'ouvre à cette adresse).
La recherche du prof (« Recherche », dans son menu) trouve un exercice, une fiche, une question,
une évaluation, une série, un chapitre ou un document par son titre ou ses tags.

### Comment s'en servir

**L'élève, le prof** (et tout compte connecté) :

- **Signaler un problème** : « Un souci ? », dans la barre du haut, puis un des trois choix. Pendant
  une séance, où cette barre est couverte, le bouton est à côté de « Quitter » ; il est aussi sur la
  page d'erreur, et sous chaque correction de fin de série. Si l'envoi échoue, la phrase reste : il suffit de réessayer.
- **Suivre ses signalements** : « Mes Signalements » (menu de l'élève ; le prof n'a pas ce lien,
  mais la page s'ouvre pour lui aussi). Chacun montre son état (en attente, pris en compte, en
  cours, résolu, non corrigé, doublon) et la réponse de l'admin.

**L'admin** :

- **Comprendre un signalement fait dans une question** : sa fiche montre le modèle, le tirage, et pour
  chaque case la réponse de l'élève, l'attendu et le verdict. « Rejouer cette question » rouvre le même
  tirage avec sa réponse, corrigée de nouveau, puis la question à refaire. En contrôle, en Grand Prix
  et contre le Czar, l'élève ne connaît pas le modèle : l'admin seul le voit.
- **Lire les erreurs** : « Suivi des erreurs ». En haut, les chiffres des dernières 24 h ;
  puis des filtres (type, gravité, résolue ou non, recherche dans le message) ; puis les erreurs,
  regroupées, la plus fréquente d'abord. « Voir détails » ouvre une erreur ; on la marque
  **résolue**, avec une note. « Marquer tous comme résolus » résout toutes les erreurs non
  résolues qui répondent aux filtres ; « Supprimer les erreurs résolues » efface **toutes** les
  erreurs résolues, quels que soient les filtres.
- **Traiter les signalements** : « Rapports de bugs » (menu « Signalements de bugs »). Un clic sur un
  rapport l'ouvre : phrase, capture, informations techniques, et **les erreurs que son auteur
  a eues dans les 5 minutes d'avant**, retrouvées dans le journal. On y change le statut et on
  écrit une réponse, que l'auteur lit dans « Mes signalements ». On peut aussi en traiter plusieurs
  à la fois (cases à cocher), ou en supprimer.
- **Passer un signalement à Claude** : « Export Claude Code » prépare un texte avec tout le
  contexte (rôle de l'auteur sans son nom, page, erreurs, fichiers du code probablement en cause, lien vers la capture
  valable 1 jour), à copier ou à télécharger. Un signalement est effacé, capture comprise,
  90 jours après son traitement et au plus tard 1 an après son envoi (tâche du dimanche
  `/api/cron/bug-reports-retention`, voir [conformite/rgpd.md](conformite/rgpd.md)).
- **Régler les signalements** : la carte « Configuration », en haut de « Rapports de bugs » (et
  dans les réglages) : afficher ou non le bouton de signalement, la détection des blocages, la
  proposition après 15 secondes, l'envoi seul après 30 secondes. Tout est allumé par défaut.

<!-- capture: /dashboard/admin/bug-reports compte=admin -->

![« Rapports de bugs » : les chiffres, puis la configuration des signalements ; la liste des rapports suit, plus bas](images/surveillance-rapports-admin.webp)

Le prof passé en mode administration a les mêmes pages.

### Les décisions et pourquoi

- **Seul l'admin lit le journal des erreurs et les signalements des autres** (ADR 0002, un prof et
  un admin) : une erreur peut porter le nom de la page d'un élève, un signalement une capture de
  l'écran d'un camarade. Les captures sont rangées dans un espace privé et ne s'ouvrent que par un
  lien temporaire (une heure pour la page, un jour pour l'export).
- **Les erreurs jointes à un signalement ne sont pas copiées dedans** (David, 2026-10-13) : elles
  sont retrouvées dans le journal à la lecture. L'auteur peut relire son signalement ; il ne doit
  pas y lire des erreurs réservées à l'admin. Revers : un signalement de plus de 30 jours n'a plus
  d'erreurs jointes.
- **Rien de secret dans le journal** : mots de passe, jetons, adresses mail et liens secrets
  (carnet de liaison, invitations, consentement parental, cours et cahier partagés) sont masqués
  avant d'être écrits, dans l'adresse comme dans la pile de l'erreur. Une erreur garde seulement qui
  l'a eue (le compte) et son rôle.
- **Journal gardé 30 jours** (décision du 2026-10-11) ; mesures de vitesse 90 jours. Les
  signalements : 90 jours après leur traitement, 1 an au plus.
- **Des plafonds** : un navigateur n'envoie pas plus de 10 erreurs par minute (le serveur en
  reçoit 20 au plus par minute et par adresse), un compte pas plus de 10 signalements par heure. Une page qui plante en boucle ne noie pas le journal.
- **Les mesures de vitesse sont gardées chez nous** (novembre 2026) : Vercel a rendu payant le
  détail de ses mesures. Elles ne portent que le modèle de la page (« un cours »), jamais son
  adresse réelle, qui peut contenir un jeton.
- **Les temps de chargement lents ne vont plus au journal** (David, 2026-12-20, écart L213) :
  quand la base ralentissait, toutes les pages devenaient lentes et chaque élève écrivait ses
  mesures lentes dans le journal, ce qui la chargeait encore. Elles restent toutes dans les
  mesures de vitesse. Un clic lent (INP) ou une page qui saute (CLS) y va encore, avec le bouton
  cliqué : c'est le seul endroit qui le dit.
- **Signaler en deux gestes** (David, 2026-12-23, avant l'ouverture à tous les élèves) : l'ancien
  formulaire (type, importance, titre, description de 20 caractères) n'avait reçu que 6 signalements
  en un an. La phrase est devenue facultative, le bouton visible partout et jamais flottant.
- **Plus de page publique « le site est-il en vie ? »** (David, 2026-10-13) : Vercel surveille le
  site.

### Ce qu'on pourrait améliorer

- **La carte « Configuration »** parle encore de « freezes ». Les gravités, les
  types d'erreur côté navigateur (« Navigateur (JS) ») et les titres sont en français depuis le lot
  `libelles-prof` (V321, V303).
- L'auteur d'un signalement n'est pas prévenu quand l'admin y répond : il doit aller voir « Mes
  Signalements ».
- Tant qu'un signalement est en attente, son auteur aurait le droit d'en corriger le titre et la
  description, mais aucun écran ne le lui propose.
- Rien ne teste la détection des blocages elle-même, ni les pages de l'admin.

## À quoi ça sert

Trois boucles distinctes :

1. **Erreurs automatiques.** Le navigateur et le serveur écrivent dans `error_logs`
   sans rien demander à l'utilisateur. Un déclencheur regroupe les erreurs identiques
   dans `error_occurrences`. L'admin les lit sur `/dashboard/admin/errors`.
2. **Signalements.** Un utilisateur connecté signale un problème (bouton « Un souci ? »). Le signalement va dans `bug_reports`, avec le contexte technique
   et une capture d'écran facultative. L'admin les traite sur `/dashboard/admin/bug-reports`
   et peut les exporter en Markdown pour Claude Code.
3. **Gels.** Une détection côté navigateur repère une interface bloquée. Elle envoie
   une erreur, et selon la configuration propose (ou envoie seule) un signalement.

_Vérifié le 2026-12-08._

## Carte du code

### Erreurs côté navigateur et leur remontée

- `src/hooks.client.ts` appelle `initErrorMonitoring()`, `initWebVitals()` et
  `initFreezeDetection()` au chargement. Son `handleError` envoie lui-même un `fetch`
  vers `/api/errors/log` pour les erreurs que SvelteKit intercepte (rendu, `$effect`,
  `load`). SvelteKit 3 lui passe toutes les erreurs avec un `kind` : une 404 de
  navigation (`framework`, statut 404) part en `warning`, une autre erreur de SvelteKit
  (`framework` hors 404) ou une exception (`unknown`) en `error`, une
  erreur voulue (`app`, levée par `error(...)`) n'est pas journalisée. Une coupure
  réseau (`fetch` sans réponse, `isNetworkError` de `src/lib/utils/connexion-perdue.ts`)
  part en `warning` (vraie coupure : l'envoi échoue sans bruit ; `fetch` bloqué par CORS
  ou un bloqueur sous le même message : le journal le garde). Elle est marquée
  `connexionPerdue` ([page-erreur.md](page-erreur.md#connexion-perdue)).
- `src/lib/utils/errorMonitoring.ts` :
  - écoute `error` et `unhandledrejection` sur `window` ;
  - API manuelle : `captureError`, `captureValidationError`, `capturePerformance`,
    `flushErrors` ;
  - `initWebVitals` : observe LCP, CLS, INP, etc. ; une valeur de FID, CLS ou INP au-dessus
    du seuil part en `performance` (rien n'est envoyé si la sévérité vaut `info`) ; TTFB,
    FCP et LCP ne partent plus au journal (L213 : base lente → un envoi par élève), seulement
    à la table des mesures ; l'URL passe par
    `sanitizeUrl` (paramètres `token`, `key`, `secret`, `password`, `auth`, `session`,
    `code` remplacés par `[REDACTED]`) ; un FCP ou un LCP mesuré après le premier passage
    de la page en arrière-plan est écarté (`web-vitals-visibilite.ts`, même règle que
    `web-vitals` : un onglet ouvert en arrière-plan donnait des « LCP » de plusieurs heures) ;
    INP et CLS partent au passage en arrière-plan, mais seulement s'ils ont grandi depuis
    le dernier envoi (avant, un onglet ouvert des jours renvoyait le même INP dès la fin
    de la fenêtre anti-doublon de 5 minutes : jusqu'à 28 fois la même valeur) ;
  - **mesures gardées chez nous** (depuis novembre 2026, cf. ci-dessous) : `initWebVitals`
    remet aussi **toutes** les mesures, bonnes comprises, à `createSampleCollector`
    (`web-vitals-mesures.ts`), qui les envoie à `/api/web-vitals` au passage en arrière-plan ;
  - INP (`inp-tracker.ts`) : seuls les événements d'une interaction comptent
    (`interactionId` non nul ; survol, défilement exclus) ; une interaction vaut son
    événement le plus lent ; la plus lente par tranche de 50 interactions est écartée
    (`performance.interactionCount`, à défaut les interactions observées). L'URL envoyée est
    celle de la page où l'interaction a commencé (relevée au `pointerdown` / `keydown`), pas
    celle du passage en arrière-plan. `context` reçoit `event_name` (`pointerup`, `keydown`…)
    et `target` : balise, `id`, `role` — **jamais d'`aria-label`** (certains portent le nom
    d'un élève) ni de texte saisi ;
  - garde-fous (objet `CONFIG`) : 10 erreurs par minute au plus, file envoyée toutes
    les 10 s ou dès 5 erreurs. « Lot » ne veut dire que regroupement dans le temps :
    chaque erreur part dans son propre `POST` ;
  - dédoublonnage : clé `type:message:fichier:ligne`, oubliée 5 min après un envoi réussi
    (test : `src/lib/utils/__tests__/errorMonitoring-dedup.svelte.test.ts`).
- Autres émetteurs directs de `/api/errors/log` : `src/lib/stores/minesweeper.svelte.ts`.
- `src/lib/utils/errors.ts` sert à **afficher** une erreur, pas à la remonter :
  - `readApiErrorMessage(response)` lit le message d'une réponse d'API en échec :
    `{ message }` (erreur SvelteKit) ou `{ error }` (`Response.json({ error })`), sinon
    « Erreur <statut> ». Jamais le corps brut. Sans appelant depuis le
    retrait de `VariantPreview.svelte` (testée seule) ;
  - `formatUserError(error)` : message lisible d'une exception (champ `details` de
    Supabase s'il existe) ;
  - `logNonCriticalError(contexte, error)` : un `console.warn`, rien d'envoyé.

_Vérifié le 2026-12-08._

### Erreurs côté serveur

- **Mesures de performance gardées chez nous** (`web_vital_samples`, chantier `amelioration`,
  novembre 2026 : Vercel a rendu payant le détail de Speed Insights). Le journal des erreurs ne
  reçoit que les mauvais FID, CLS et INP, donc pas de quoi calculer un p75 ; cette table reçoit tout.
  - **Navigateur** (`web-vitals-mesures.ts`, branché dans `initWebVitals`) : TTFB, FCP et LCP
    sont rattachés à la page d'arrivée (le dernier LCP observé), le CLS (pire rafale de
    décalages, définition de Google) à la page courante, l'INP à la page où l'interaction a
    commencé. **Tout part une seule fois, au premier passage de la page
    en arrière-plan** : une ligne par visite et par indicateur (la table est anonyme, rien ne
    relierait deux envois d'une même visite) ; ce qui se passe après le retour sur l'onglet
    n'est pas mesuré ici. Le TTFB envoyé ici
    est compté depuis le début de la navigation (définition de Google), pas depuis l'envoi de
    la requête comme celui du journal des erreurs. Sans prise en charge de `layout-shift`
    (Safari), aucun CLS ne part. Rien n'est envoyé en développement. Limites à connaître pour
    lire le relevé : un FCP ou un LCP arrivé après l'envoi est perdu ; le CLS est celui
    de toute la visite, rattaché à la page affichée au moment de l'envoi, pas à celle où le
    décalage a eu lieu ; une arrivée sur une page sans route (404) n'envoie pas son chargement.
  - **Changements de page (`NAV`, indicateur à nous, chantier `web-vitals-nav`, 2026-12-20)** :
    TTFB, FCP et LCP ne voient que la page d'arrivée. Le layout racine chronomètre chaque
    changement de page dans le site : `beforeNavigate` → `noteNavigationStart`, `afterNavigate`
    → `noteNavigationEnd`, puis le rendu suivant (une frame) ; durée rattachée à la page
    affichée. Rien si la page est quittée (`willUnload`) ou si seule l'adresse change, pas le
    chemin (`?onglet=…`, `#ancre`) ; une redirection compte (l'élève attend la page finale) ;
    deux clics rapides : le dernier. Ce que la page charge ensuite elle-même n'est pas compté.
    **Une seule mesure `NAV` par visite, tirée au hasard** (le i-ième changement remplace le
    tiré avec une chance sur i, `recordNavigation`) : plusieurs, écrites ensemble, laisseraient
    lire le parcours d'une visite. Le serveur ne garde qu'une mesure par indicateur et par
    envoi (`keepValidSamples`). Un départ ignoré efface le chronomètre (`clear`). Les chemins ne servent qu'à la comparaison et ne partent
    jamais.
  - **Page = identifiant de route SvelteKit** (`/(public)/cours/[token]`), noté par le layout
    racine (`afterNavigate` → `noteWebVitalsRoute`). Jamais `url.pathname` : l'adresse réelle
    peut porter un jeton.
  - **Pages comptées** (`isMeasuredRoute`) : toutes, sauf l'admin et `/dev`.
  - **Serveur** (`POST /api/web-vitals`, `src/lib/server/web-vitals/reception.ts`) : route
    ouverte, sans compte, qui **ne se sert pas de la session** (les hooks la lisent comme pour
    toute requête). Elle n'écrit qu'en prod (`VERCEL_ENV=production`), limite à 30 envois par
    minute et par adresse (préfixe /64 en IPv6 ; la clé du compteur est une empreinte de
    l'adresse, un pseudonyme gardé dans `rate_limits` jusqu'à la purge quotidienne) et à 2 000
    envois par heure pour tout le site (clé `web-vitals:global`), valide l'enveloppe (400 sinon),
    puis écarte une à une les mesures hors bornes (durée > 10 min, CLS > 100) ou dont la route
    n'est pas une **page du site** (`KNOWN_ROUTES`, tirée des fichiers `+page.svelte`). C'est
    cette liste, pas la contrainte de la table, qui garantit qu'aucun jeton n'est écrit. Le
    serveur n'insère que `route`, `metric`, `value`, `device_type` : la base fixe la date
    (arrondie à l'heure) et l'identifiant.
  - **Risque résiduel** : l'heure est arrondie, mais qui lit la base (admin, serveur) peut
    retrouver l'ordre d'écriture des lignes (ordre physique, numéro de transaction) et les
    situer entre deux lignes horodatées d'une autre table. Les deux limites de débit échouent
    ouvertes (panne du compteur = pas de limite).
  - Lecture des lignes : admin seul ; purge à 90 jours.
  - **Relevé** (`GET /api/web-vitals/releve?days=28`, `src/lib/server/web-vitals/releve.ts`) :
    pour le relevé mensuel de GitHub. Jeton dédié `WEB_VITALS_RELEVE_TOKEN` en
    `Authorization: Bearer` (comparé en temps constant ; variable absente ou de moins de 32 caractères = 503), 10 appels par
    minute et par adresse comptés avant le jeton, `days` de 1 à 90 (400 sinon). La route ne se
    sert pas de la session et ne rend que des résultats calculés : nombre de mesures par
    indicateur, pour tout le site et par page, et p75 à partir de 5 mesures ; ni ligne, ni date,
    ni type d'appareil. Période en jours entiers (UTC), journée en cours exclue : interroger la
    route en boucle ne défait pas l'arrondi à l'heure de `created_at`. Elle lit la table avec le
    client service, par pages de 1 000 dans l'ordre des identifiants (tirés au hasard, jamais
    l'ordre d'arrivée), 100 000 lignes au plus (`truncated` au-delà). Usage :
    [core-web-vitals.md](../pratiques/core-web-vitals.md).
- `src/lib/server/errorMonitoring.ts` est le seul écrivain de `error_logs` :
  - `logError` nettoie (`sanitizeErrorData`), tronque (message 1 000, pile 5 000, URL
    500 caractères), puis insère avec le **client service** (la RLS n'autorise
    l'insertion qu'à l'admin). Une erreur `critical` déclenche `notifyCriticalError` :
    notification urgente à tous les admins (`createSystemNotification`, événement
    `error_critical`), message et URL échappés (`escapeHtml`) : ils s'affichent comme du texte ;
  - `getUserContext` ajoute `user_id` et `user_role` (relit `profiles`) : utilisé par
    `hooks.server.ts` ; `POST /api/errors/log` prend plutôt le rôle de `locals.profile`,
    déjà lu par le hook, pour ne pas ajouter un appel à la base par erreur reçue (L213) ;
  - lecture : `getErrorStats` (RPC `get_error_stats`),
    `getErrorOccurrences`, `getErrorLog` ;
  - résolution et purge : `resolveError` (RPC `resolve_error`),
    `resolveErrorBySignature`,
    `deleteAllResolvedErrors` (RPC `delete_all_resolved_errors`).
- Appelants dans le serveur : `src/hooks.server.ts` (`errorMonitoringHandle` : exceptions
  non rattrapées, et requêtes de plus de 3 s en `performance` ; aussi profil absent ou
  illisible), `src/routes/(protected)/+layout.server.ts` (profil absent).
- En base (baseline `supabase/migrations/20260616220000_baseline_schema.sql`) :
  déclencheurs `trigger_set_error_signature` (empreinte SHA-256 via
  `generate_error_signature`) et `trigger_update_error_occurrence` (compteur dans
  `error_occurrences` via `upsert_error_occurrence`).

_Vérifié le 2026-12-08._

### Routes `api/errors`

| Route                              | Qui                             | Rôle                                                                                                                          |
| ---------------------------------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `POST /api/errors/log`             | tout le monde, même sans compte | écrit une erreur ; 20 par minute et par IP ; sans compte approuvé, `critical` devient `error` ; `context` ≤ 10 000 caractères |
| `POST /api/errors/bulk-resolve`    | admin (ou prof élevé)           | résout par empreinte tout ce qui correspond aux filtres                                                                       |
| `POST /api/errors/delete-resolved` | admin (ou prof élevé)           | supprime toutes les erreurs résolues (client service)                                                                         |

Les deux routes admin se gardent par `requireAdmin` (vrai compte admin, ou prof en mode
administration : [auth.md](auth.md) § Élévation admin) ; `bulk-resolve` écrit avec le client rendu.

Pages admin : `/dashboard/admin/errors` (statistiques 24 h et occurrences, filtres
`type`, `severity`, `resolved`, `search` dans l'adresse, validés par `adminErrorsFiltersSchema` :
vide = pas de filtre, valeur inconnue ou recherche de plus de 200 caractères = 400),
`/dashboard/admin/errors/[id]` (détail, action `resolve`, note de 2 000 caractères au plus,
`resolveErrorFormSchema`), `/dev/erreurs/surveillance` (ex-`/dashboard/admin/errors/test`,
admin seul, textes en français : boutons qui provoquent des erreurs de test).

_Vérifié le 2026-12-08._

### Détection de gel

`src/lib/utils/freezeDetection.ts`, lancé par `initFreezeDetection()` :

- **Long Task Observer** : tâche de plus de 100 ms notée, de plus de 500 ms envoyée par
  `capturePerformance` ;
- rien n'est envoyé à la surveillance (ni tâche longue, ni gel) quand « Détection des freezes »
  est coupée dans la configuration (`bugReportsConfigStore.freezeDetectionEnabled`) ; avant
  le chargement de la configuration, la valeur par défaut (activée) s'applique ;
- **battement** toutes les 2 s : un retard de plus de 15 s est un gel seulement s'il est
  corroboré par une longue tâche de plus d'1 s dans les 30 s qui précèdent, onglet visible, et
  sans retard de plus de 5 s après 5 minutes sans interaction (le commentaire d'en-tête liste
  les faux positifs écartés : onglet en arrière-plan, veille, mode économie…) ;
- un gel appelle le rappel de proposition (plus de 15 s) ou d'envoi automatique (plus de
  30 s), puis part dans `captureError` (`critical` au-delà de 30 s, sinon `error`) ;
- **activité** : les 20 dernières actions (`click`, `input`, `navigation`, `scroll`),
  réduites au sélecteur de l'élément (id, première classe ou balise). Jamais la valeur
  saisie. État gardé dans `sessionStorage` (clé `chiphre_freeze_data`), gels gardés 15 min.
  Les adresses (navigations, gels) sont retenues **sans paramètres ni fragment** (`pageAddress`) :
  un lien de réinitialisation ne finit pas dans un rapport. `clearFreezeDetectionData()` vide
  tout, appelée par `clearWorkData` (déconnexion, suppression du compte, autre compte sur
  l'appareil) et par un onglet qui voit le compte changer ailleurs, avant de se recharger
  (voir [RGPD](conformite/rgpd.md)) ;
- `getFreezeDetectionContext()` rend gels et actions pour un signalement (les mesures de
  performance n'y figurent pas : elles vont à la table des mesures, M47).

Les rappels sont branchés dans `src/routes/(protected)/dashboard/+layout.svelte`
(`setFreezePromptCallback`, `setAutoReportCallback`). Ils consultent la configuration
(ci-dessous) avant d'ouvrir `FreezeReportPrompt` ou d'envoyer seuls un signalement.

_Vérifié le 2026-12-08._

### Signalements et captures d'écran

- **Saisie** : `ReportProblemButton` (affiché à tout compte connecté si `fab_enabled`) et
  `ReportProblemPanel`, unique, posé par le layout racine et chargé d'avance pour un compte connecté.
  `place="header"` : dans `Header.svelte` et l'en-tête du tableau de bord ; `place="page"` : lignes
  « Quitter » des séances, fenêtre d'un exercice de fiche, Navadra, page d'erreur. Tant qu'un bouton est dans la
  page, celui de la barre s'efface (`problem-report.svelte.ts`) ; aucun n'est en position fixe (E123).
  Le contexte est lu **au moment de l'envoi** (un `$derived` sur `location.href` ne se recalcule
  jamais : le deuxième signalement portait la page du premier). `FreezeReportPrompt` s'ouvre après un gel.
- **Image de la page** (`page-capture.ts`, `@zumer/snapdom` chargé à la demande) : prise à l'ouverture,
  sans retarder le panneau, limitée à l'écran visible, en JPEG. Choisi après essai sur de vraies pages à
  formules (2026-12-23) : 0,1 à 0,35 s, contre 0,3 à 7 s pour `modern-screenshot` et `html-to-image` ;
  moteurs de Chrome et de Safari. Envoyée **après** le signalement (`/screenshot`), et seulement
  si elle a été montrée : ratée ou en retard, le signalement part sans elle. ⚠️ `PRIVATE_SEGMENTS` : pages sans image, à
  compléter pour toute nouvelle page de conversation ; un composant de conversation posé ailleurs
  porte `data-capture="exclude"` (`TutorChat`, `ChatBot`, messages
  d'une proposition d'échange, mot de passe provisoire d'un élève). ⚠️ `maskSecrets` ne masque que
  les mots de passe, affichés compris (`data-secret`, posé par `MyPasswordInput`), et les liens d'agenda du professeur (même attribut) : tous les textes tapés
  masqués, on ne comprenait plus le problème (David, 2026-12-23).
- **Correction** (`WorkInProgress.correction`, `values`, `source`) : `CorrectionCard` ne joint la réponse
  que si `own` (la copie d'un élève lue par le prof n'est jamais jointe) ; `FlashCard`, une fois validée,
  ou par `ownAnswer` (question ratée d'un jeu). `values` est la réponse brute, pour rejouer.
- **Modèle caché** (`bug-report-work.ts`) : contrôle, Grand Prix et Czar ne joignent qu'un repère
  (`source` : partie et rang). ⚠️ L'auteur relit son signalement : le modèle retrouvé ne s'y écrit
  **pas** (corrigée, la question a déjà donné son modèle à l'élève, jamais sa graine), `attachReportWork` le joint à la lecture, après `requireAdmin`, et seulement si l'auteur
  était dans la partie. `/dashboard/admin/bug-reports/[reportId]/rejouer` : question gardée telle
  quelle si elle existe, sinon tirage refait (modèle modifié depuis : la page le dit).
- **Cartes à deux faces sur l'image** : l'image ignore `backface-visibility` et dessinait le verso, donc
  la réponse. Toute carte qui se retourne pose `data-capture-flip` et `data-capture-face` (un test le
  vérifie).
- **Travail en cours** (`work-in-progress.svelte.ts`, `session_context.work`) : `QuestionCard`,
  `FlashCard`, `ExerciseDisplay`, la fenêtre d'un exercice de fiche et la page d'un exercice Python se
  déclarent par `provideWorkInProgress`. ⚠️ Ce fichier est chargé par **toutes** les pages (bouton de la
  barre du haut) : ce qui lit une question vit dans `question-work.ts`, importé par ses cartes seulement
  (sinon 542 Ko de moteur de maths partout ; garde : `socle-sans-moteur-de-maths.test.ts`). Relevé **à l'ouverture** du panneau (`openProblemReport`),
  pas à l'envoi : un chrono peut faire passer à la question suivante. Plusieurs questions à l'écran :
  celle que l'élève a touchée en dernier, sinon les plus centrées (4 au plus). Identifiant, titre, graine et
  variation redonnent le tirage ; réponse case par case (texte des choix cochés), 10 000 caractères par question, absente si rien
  n'est commencé. ⚠️ Un nouvel écran de question qui n'emploie aucun de ces composants doit se
  déclarer lui-même. Contrôle, Grand Prix, Czar : le modèle est caché au navigateur, c'est le début de
  l'énoncé qui part (ne jamais ajouter `templateId` à `PublicQuestion`). L'export **relit** `work` par
  `workListSchema` : la RLS laisse un compte insérer un signalement sans passer par la route. Non déclarées : cartes de révision personnelles (contenu écrit par l'élève), jeux.
- **Dernières actions** (`describe-action-target.ts`) : « bouton « Valider » », « lien /automaths »,
  « champ ». ⚠️ Le texte d'un bouton n'est repris que s'il est dans une **liste fermée** : un bouton
  peut porter le nom d'un camarade.
- **Qui est admin pour ces routes** (L178, 2026-12-19) : le vrai compte admin **et le prof en mode
  administration**. `GET` et `PATCH`, ouverts aussi à l'auteur, lisent `adminContext(locals)` ;
  `DELETE`, l'export et le lot passent par `requireAdmin` (`src/lib/server/middleware/auth.ts`).
  En mode administration, lectures et écritures passent par le client admin (`locals.adminSupabase`) :
  la RLS de `bug_reports` réserve à `is_admin()` la lecture de tous les rapports, leur mise à jour
  et leur suppression, et le client du prof rendrait zéro ligne sans erreur. Le résolveur noté est
  le compte admin. Un corps qui n'est pas du JSON rend 400 (`POST`, `PATCH`, et `api/errors/log`),
  jamais 500 (L177).
- **`/api/bug-reports`** : `GET` (les siens ; tout pour l'admin), `POST` (crée, 10 par heure
  et par compte, notifie les admins par `notifyAdminsOfNewBugReport`, notification effacée si le compte de l'auteur est supprimé). Titre absent : composé
  (choix et titre de la page). Adresse : `reportPageUrl` ne garde la valeur que des
  réglages d'affichage connus (**liste blanche**, à compléter si un paramètre utile manque), masque
  le reste et les jetons des liens personnels, puis coupe à 500 caractères. Titre de la page : jamais
  celui d'une page à paramètre, qui peut nommer un élève (`report-page-title.ts`). Un contexte technique mal formé est écarté, le signalement part. Le contexte envoyé
  par le client ne peut pas porter d'erreurs (`recentErrors`, `slowRequests` absents du
  schéma).
- **Erreurs jointes à la lecture** : `attachReportErrors` (`src/lib/server/bug-report-errors.ts`)
  lit dans `error_logs`, avec le client de l'admin, les erreurs de l'auteur des 5 minutes qui
  précèdent le signalement et des 15 secondes qui le suivent (le navigateur garde une erreur jusqu'à
  10 s avant de l'envoyer), et les range dans `session_context.recentErrors` et `slowRequests`
  (requêtes lentes, `error_type = 'performance'`). Appelée par la page
  `/dashboard/admin/bug-reports` (une seule lecture pour la liste) et par l'export. Rien n'est
  enregistré : un signalement de plus de 30 jours n'a plus d'erreurs (purge du journal).
- **`/api/bug-reports/[reportId]`** : `GET` ; `PATCH` (l'auteur modifie titre et
  description tant que le statut vaut `pending` ; l'admin change statut et notes) ; un statut
  résolu (`resolved`, `wont_fix`, `duplicate`) note l'admin et la date (`resolved_by`,
  `resolved_at`), tout autre statut les remet à vide : un rapport rouvert ne garde pas le nom de
  son ancien résolveur (même règle dans le lot) ;
  `DELETE` (admin).
- **`/api/bug-reports/batch`** : `PATCH` et `DELETE` en lot, admin, 100 rapports au plus.
  Chaque écriture vérifie ses lignes : un rapport intact (inconnu, refus de la RLS) va dans
  `failed`, et `success` ne vaut `true` que si tout le lot a été traité.
- **`/api/bug-reports/[reportId]/screenshot`** : `POST`, l'auteur seul, 20 par heure. Taille plafonnée
  par `MAX_IMAGE_SIZE_BYTES`, signature binaire vérifiée (`validateFileSignature`).
  Chemin `<id utilisateur>/<id du rapport>/<horodatage>.<ext>` dans le bucket
  `bug-report-screenshots` ; l'extension vient du type vérifié (`jpg`, `png`, `gif`, `webp`),
  jamais du nom du fichier. L'ancienne capture n'est retirée qu'une fois la nouvelle rattachée
  au rapport ; un effacement en erreur ou qui ne rend aucun fichier (refus silencieux du
  stockage) laisse un avertissement au journal du serveur. Si la mise à jour du rapport ne touche aucune ligne (rapport plus `pending`, refus
  de la RLS), le fichier envoyé est retiré, l'ancienne capture reste, et la route rend 403.
- **Suppression d'un rapport** (`DELETE` seul ou en lot, admin) : `deleteBugReportWithScreenshot`
  retire d'abord la capture du bucket, puis la ligne. Capture impossible à effacer → la ligne
  est gardée (500 « Suppression impossible : la capture n'a pas pu être effacée », ou une
  ligne `failed` dans le lot). Un chemin de capture qui n'est pas
  `<auteur>/<rapport>/<fichier>` (`isOwnScreenshotPath`, en plus de la garde de la base sur cette colonne)
  n'est jamais effacé : la ligne part seule.
- **`src/lib/server/bug-report-screenshots.ts`** : le bucket est privé ; `bug_reports.screenshot_url`
  est recalculé à chaque lecture depuis `screenshot_path` en URL signée
  (`DISPLAY_SIGNED_URL_TTL` = 1 h ; `EXPORT_SIGNED_URL_TTL` = 1 jour, écart D48). Échec de signature
  → `null`, jamais une URL cassée.
- **Export** : `/api/bug-reports/[reportId]/export` (admin) → `generateClaudeCodeExport`
  (`src/lib/server/bug-report-export.ts`) : Markdown avec le rôle de l'auteur (ni nom ni
  e-mail, pas même lus par la route), contexte, travail en cours, erreurs,
  fichiers déduits des piles et de l'URL, capture. Bouton : `ExportClaudeCodeButton`. Message, type,
  fichier et pile des erreurs viennent du navigateur : ils ne peuvent ni ouvrir une section, ni
  fermer leur bloc de code, ni sortir des apostrophes des commandes `grep` et `code` proposées
  (écart T59). D'une requête lente, seul le chemin sort (écart T60) ; l'adresse de la
  page repasse par la liste blanche de `reportPageUrl`, pour les signalements plus anciens qu'elle.

_Vérifié le 2026-12-19._

- **Pages** : `/dashboard/bug-reports` (« Mes Signalements », dans le menu élève) et
  `/dashboard/admin/bug-reports` ; les deux montrent `BugReportList` (qui range des
  `BugReportCard`) et `BugReportStatusBadge` ;
  ses filtres `status`, `category`, `severity` dans l'adresse sont validés par
  `adminBugReportsFiltersSchema` (vide = pas de filtre, valeur inconnue = 400).
- **Types et libellés** : `src/lib/types/bug-reports.ts` ; schémas Zod :
  `src/lib/server/validation/bug-reports.ts`.

_Vérifié le 2026-12-08._

### Configuration des signalements

Table singleton `bug_reports_config` (`singleton_key = 'global'`), quatre drapeaux :
`fab_enabled`, `freeze_detection_enabled`, `freeze_prompt_enabled`, `auto_report_enabled`.
`/api/bug-reports/config` : `GET` pour tout compte connecté, `PATCH` admin (`requireAdmin` : le prof en
mode administration passe aussi, [auth.md](auth.md)). Côté client,
`bugReportsConfigStore` (`src/lib/stores/bugReportsConfig.svelte.ts`), valeurs par
défaut `DEFAULT_BUG_REPORTS_CONFIG` (tout à `true`). Réglage : `BugReportsConfigCard`, sur
`/dashboard/admin/bug-reports` et `/dashboard/admin/settings`.

_Vérifié le 2026-12-08._

### Santé

- Pas de route publique « le site est-il en vie ? » : `GET /api/health`, sans appelant, a été
  supprimée le 2026-10-13 (décision de David ; Vercel surveille le site).
- `src/lib/server/healthStats.ts` : statistiques du tableau de bord admin (erreurs,
  utilisateurs, performances, contenu, tâches ; un passage `partial` compte avec les échecs,
  `isCronJobFailure` de `src/lib/config/cron-jobs.ts`), en cache 5 min dans `server_cache`. Lu
  par `/api/admin/health-stats` (hors de cette zone ; voir
  [tableaux-de-bord-et-navigation.md](tableaux-de-bord-et-navigation.md)). Schémas :
  `src/lib/server/validation/health.ts`.

_Vérifié le 2026-12-08._

### Recherche, doc admin, pages de débogage

- `GET /api/search` (prof et admin, 30 par minute) → `searchResources`
  (`src/lib/server/search.ts`, RPC `search_resources` sur la vue `resources`). Zod :
  `searchQuerySchema` (`q` de 100 caractères au plus ; 2 caractères ou un tag ; 50 résultats
  au plus). La route est appelée par `src/lib/extensions/resource-link-extension.ts` ; la page
  `/dashboard/teacher/recherche` (prof seul) appelle `searchResources` sans passer par elle.
- `/dashboard/admin/docs` (accueil, chantier accueil-doc du 2026-12-20 : recherche, liens vers
  « À revérifier (n) » et « Ce qu'on pourrait améliorer », puis les rubriques dans l'ordre de
  `DOC_RUBRIQUES`, chaque doc avec son titre et une ligne de résumé ; en bas, « Carte pour Claude »
  mène à la carte `docs/README.md`) et `/dashboard/admin/docs/[...path]`
  (une doc, le README d'un dossier, ou la liste d'un dossier qui n'en a pas : `resolveDocPath`) ;
  la navigation (champ de recherche et rubriques, `DocsNav.svelte`) est dans le `+layout` commun :
  à gauche sur grand écran ; en dessous de `lg`, le texte vient d'abord et un bouton « Sommaire »
  (collé en haut) ouvre la navigation dans un panneau par-dessus, fermé avant toute navigation
  (sinon il rendrait, en se fermant, la position de défilement d'avant). Seule la rubrique de la doc
  ouverte est dépliée. Le texte est dans `DocArticle.svelte`. Sur grand écran, l'accueil n'a pas
  son propre champ de recherche (celui du menu suffit). _Vérifié le 2026-12-20._
- `/dashboard/admin/docs/ameliorations` : la section « Ce qu'on pourrait améliorer » de chaque doc
  publiée qui en a une (`docImprovements`, jusqu'au titre suivant de même niveau), par rubrique puis
  par doc, rendue par `parseMarkdown` (`publishedImprovements`). _Vérifié le 2026-12-20._
- `/dashboard/admin/docs/a-reverifier` : les docs dont le code a changé depuis leur `verifie:`, la
  plus touchée d'abord, avec le nombre de fichiers changés (`docsToReverify`, titres de l'index).
  La liste vient de `DOC_A_REVERIFIER` (`scripts/docs-index/a-reverifier.ts`) : le build de Vercel
  n'a que 10 commits d'historique (clone superficiel), alors historique complet (le Mac) → calculée
  au build ; sinon → lue dans `scripts/docs-index/a-reverifier.json`, écrit par `pnpm release`
  (donc par `pnpm deploy:prod`, sur le Mac) dans le commit de version : la page dit « Liste de la
  mise en prod du … » ; ni l'un ni l'autre → « indisponible », la page ne casse pas (décision de
  David du 2026-12-20). `release.ts` n'écrit la liste que si rien n'était déjà indexé
  (`--commit-all` emporterait le reste) ; un échec n'arrête pas la version. _Vérifié le 2026-12-20._
  **Docs publiées** (`src/lib/server/doc-index.ts`) : la carte, `systeme/`, `pratiques/` et `adr/` ;
  une doc de `systeme/` ou de `pratiques/` seulement si elle porte `verifie:` (revérifiée contre le
  code, date affichée sous le titre : « Revérifiée contre le code le … ») ; les ADR toutes ; une doc
  générée par un script (`GENERATED_DOCS` : `systeme/base-de-donnees-tables.md`) d'office, avec
  « Générée depuis les migrations » sous le titre (décision du 2026-12-13). `wip/`,
  les archives, le lore, le registre des écarts, `ref/` et les transcriptions restent dans le dépôt.
  Le plugin Vite `scripts/docs-index/plugin.ts` lit `docs/` au build et produit
  `virtual:docs-index` : l'index (chemin, titre, date), un `import()` (`?raw`) par doc publiée et
  l'adresse de leurs images (`DOC_IMAGES`, ci-dessous) ;
  seules celles-ci partent dans la fonction serveur, et les titres ne sont plus lus à chaque visite
  (serveur de dev : un `.md` changé invalide le module). Jamais de lecture sur le disque : un chemin
  `join(process.cwd(), 'docs')` faisait embarquer tout `docs/` (images, JSON) dans la fonction
  Vercel, refusée au-delà de 250 Mo (v0.133.0, 2026-12-08). Seules les docs publiées se lisent
  (`readDocFile`) : une autre adresse, ou un chemin qui sort de `docs/` (`..`), répond 404.
  **Rubriques** (`DOC_RUBRIQUES` de `doc-index.ts`, ordre de la page) : Pour commencer (la carte
  des fonctionnalités seule), Élèves et classes, Données personnelles (RGPD) (les docs de
  `systeme/conformite/`), Contenus, Jeux et motivation, Outils de maths, Le site public, Sous le
  capot, Comment Claude travaille, Décisions (2026-12-21). Chaque doc publiée de `systeme/` et `pratiques/` porte `rubrique: <slug>`
  dans son en-tête ; sans rubrique ou avec une rubrique inconnue, `buildDocIndex` lève une erreur qui
  nomme les docs fautives (tests et build rouges). Une ADR va d'office dans `decisions`, la doc
  générée des tables dans `sous-le-capot` (`GENERATED_RUBRIQUES`) ; la carte n'est dans aucune.
  Une rubrique sans doc est absente ; dans une rubrique, les docs suivent leur chemin (README d'un
  dossier en tête). La **ligne de résumé** (`docSummary`) : la première phrase de « Ce que ça
  fait », à défaut du premier paragraphe de « En clair », en texte simple, coupée au mot avec « … »
  au-delà de 160 caractères ; ni l'un ni l'autre → titre seul. **Recherche** (`?q=` sur l'accueil, Zod, 100 caractères au plus ;
  `searchPublishedDocs` → `searchDocs` de `src/lib/server/doc-search.ts`) : côté serveur, dans le
  titre, le chemin et le texte des docs publiées (carte comprise, en-tête YAML exclu), sans accents
  ni majuscules ; une seule lettre ne fouille que titre et chemin. Rang : titre, chemin, puis nombre
  de passages. Chaque résultat donne le titre, le chemin et la première phrase trouvée (markdown
  retiré, coupée autour du mot si elle est longue), le mot surligné sans HTML ; 30 résultats au plus,
  le total affiché. Les textes sont chargés à la première recherche et gardés en mémoire.
  _Vérifié le 2026-12-13._
- Rendu (`src/lib/server/markdown-parser.ts`, `parseMarkdown`, une instance de `marked` par doc) :
  l'en-tête YAML est retiré du texte et rendu à part (« Code décrit », replié, par `DocArticle.svelte`) ; un retour à la
  ligne ne coupe pas le paragraphe (`breaks: false`, les docs sont coupées par prettier) ; les
  liens se résolvent depuis le dossier de la doc lue (`resolveDocHref`), comme sur GitHub ; un
  fichier hors de `docs/`, ou une doc (un dossier) non publiée, s'ouvre sur GitHub ; les ancres des titres sont celles de GitHub
  (`githubSlug`, accents gardés) ; le code est coloré par highlight.js côté serveur, sa feuille
  de style est importée par le layout (plus de CDN, refusé par la CSP).
  **« En clair »** (chantier `doc-en-clair`, 2026-12-14) : une doc qui a une section `## En clair`
  (titre exact) la voit rendue à part (`enClair`, sans son titre, jusqu'au `##` suivant) ;
  `DocArticle.svelte` n'affiche qu'elle, et replie tout le reste (texte, « Code décrit », sommaire)
  sous « Détails techniques ». Le sommaire ne liste que la partie technique ; les ancres restent
  uniques dans l'ordre du fichier ; une adresse `#ancre` qui vise la partie repliée l'ouvre et y
  fait défiler. Sans section, ou section vide (`enClair: null`) : rendu d'avant.
  **Images** : `![texte](chemin)`, relatif à la doc ; une image png, jpg, jpeg, webp, avif ou gif de
  `systeme/`, `pratiques/` ou `adr/` (`resolveDocImageKey`) citée par une doc publiée est importée
  par le plugin (`docImageKeys`, lue par `marked` : pas dans du code ; `DOC_IMAGES`, `?url`) et
  rendue en `<img loading="lazy">` à l'adresse du build (`DOC_IMAGE_URLS`). Jamais de SVG (ouvert
  seul, il peut porter du script) ni d'adresse externe (CSP `img-src 'self'`) : une image non
  embarquée devient un lien (GitHub, ou l'adresse) portant son texte. Une image citée mais absente du disque n'est pas importée (avertissement du plugin) : elle devient un lien, la page ne tombe pas. Chemin décodé (`%20`). Poids mesuré le 2026-12-14 : l'adaptateur Vercel copie tout asset importé
  côté serveur dans la fonction (avatars et polices KaTeX déjà), donc chaque image compte deux
  fois, dans les fichiers statiques et dans la fonction (96 Mo, plafond 250 Mo).
  **Agrandir** (2026-12-15) : chaque image embarquée est dans un bouton `.doc-image-zoom`
  (« Agrandir l’image : <texte> ») ; un clic, ou Entrée au clavier, l'ouvre en grand dans une
  fenêtre (`Dialog`, jusqu'à 95 % de la largeur et 85 % de la hauteur de l'écran, son texte en
  légende) ; Échap ou un clic hors de l'image la ferme. Un seul écouteur par texte
  (`zoomImagesOnClick`, attachement de `DocArticle.svelte`). Limite : une image dans un lien
  (`[![…](…)](…)`) donnerait un bouton dans un lien ; aucune doc ne le fait.
  Limite : les liens HTML bruts (`<a href>`, `<img src>`) ne sont pas résolus. _Vérifié le 2026-12-15._

- `/dev/*` (admin seul, hors du tableau de bord) : pages d'essai (session, RLS, avatar, roue,
  PDF Typst et LaTeX, MathField, carte question, éditeur riche…), listées par `/dev`. Plus rien
  sous `/dashboard/admin/debug/`. Les anciennes adresses sont redirigées en 308 ([auth.md](auth.md)).
- `/dashboard/admin/integrite-donnees` (ex-`/dashboard/admin/debug/database`, « Intégrité des
  données ») : comptes par rôle, élèves non activés, profils sans nom, sans école ou sans classe,
  dernières inscriptions (`requireAdmin`, e-mails masqués).
- `POST /api/latex/compile` : relais vers `texlive.net`
  (`latexcgi`) pour la page `/dev/pdf-latex`, son seul appelant. Compte exigé
  (`requireAuth`, l'ancien relais ouvert du finding H13) ; Zod `compileLatexSchema`
  (`src/lib/server/validation/latex.ts` : 50 000 caractères au plus, `svg` / `png` / `pdf`,
  corps 8 à 72) : un refus rend 400 avec son message, jamais 500 (L111). La réponse de
  texlive.net est renvoyée telle quelle, avec son `Content-Type`.
- `src/lib/utils/version.ts` : `getVersion()` / `getRawVersion()`, lisent
  `__APP_VERSION__` injecté par `vite.config.ts`. Affichés par `InfoPanel.svelte` et la
  page admin des réglages.

_Vérifié le 2026-12-08._

### OpenAPI et la page Swagger

- `src/lib/server/openapi/generator.ts` : `generateOpenAPISpec()` écrit **à la main** une
  spécification OpenAPI 3.1 de 7 chemins.
- `GET /api/openapi.json` : admin seul, `Cache-Control: private, no-store`.
- `/dev/api` (ex-`/dashboard/admin/debug/api-docs` ; admin seul : garde de `/dev` et `requireAdmin`
  dans `+page.server.ts` ; `ssr = false`, entrée « API (Swagger) » de `/dev`) :
  Swagger UI chargé depuis `unpkg.com` (version épinglée 5.11.0, autorisée par la CSP de
  `src/hooks.server.ts`), qui lit
  `/api/openapi.json`. Jusqu'au 2026-10-13, la page était publique (`/api-docs`) et
  montrait un Swagger vide aux non-admins.

_Vérifié le 2026-12-08._

## Invariants

### Qui lit quoi

- `error_logs` et `error_occurrences` : **lecture admin seul** (policies
  `admin_view_error_logs`, `admin_view_error_occurrences`). Écriture par le client service
  dans `logError`. Les pages et routes de lecture de cette zone passent par `requireAdmin`.
- `bug_reports` : l'auteur voit les siens et modifie les siens **tant qu'ils sont
  `pending`** ; l'admin voit, modifie et supprime tout. Les routes recopient ces règles
  (403 si ce n'est ni l'auteur ni l'admin). L'auteur n'écrit que le titre, la description et
  la capture, et un rapport naît toujours `pending`, sans capture ni résolution : deux gardes
  en base (`20261126060048`) refusent le reste, même par l'API de la base →
  [base-de-donnees.md](base-de-donnees.md#exploitation-journaux-configuration-cache).
- `bug_reports_config` : lisible par tout compte connecté, modifiable par l'admin.
- Captures : bucket privé (5 Mo, JPEG / PNG / GIF / WebP, fixés par `seed.sql`) ; l'auteur lit,
  écrit, remplace et efface dans son propre dossier (premier segment = son id), l'admin tout. Les policies du storage sont dans
  `supabase/migrations/20261126060050_captures_rapports_de_bug_regles_de_stockage.sql`
  (recopie de celles de la prod) ; le bucket lui-même est créé par `supabase/seed.sql`.

_Vérifié le 2026-12-08._

### Données d'élèves mineurs

- `logError` masque les clés sensibles (`password`, `token`, `secret`, `api_key`, `auth`,
  `credential`, `session`, `cookie`, `bearer`) dans en-têtes, corps et contexte, et les
  adresses mail dans le message, la pile, l'URL **et toutes les valeurs texte** des en-têtes, du
  corps et du contexte, quel que soit le nom de la clé (depuis le 2026-10-13). Aucun appelant
  ne range plus `user_email` dans le contexte : `user_id` suffit.
- Le jeton d'un lien du carnet de liaison (ADR 0040) est dans le CHEMIN (`/carnet/<jeton>`,
  `/carnet/confirmer/<jeton>`), que `sanitizeUrl` ne voit pas : `logError` le remplace par
  `[token]` dans l'URL et le message (`redactSecretUrl`, `src/lib/utils/analytics-redact.ts`,
  depuis le 2026-11-16) ; de même le jeton d'une invitation de cours particulier
  (`/auth/register/invitation/<jeton>`, depuis le 2026-11-25), du consentement parental
  (`/consent/<jeton>`), d'un cours et d'un cahier partagés (`/cours/<jeton>`, `/cahier/<jeton>`,
  sous-pages comprises, depuis le 2026-12-20, L215), et, depuis le 2026-12-27, du lien qui confirme
  l'adresse d'un élève (`/auth/confirm-email/<jeton>`) et de celui qui choisit un mot de passe
  (`/auth/reset-password/parent`, paramètres retirés), et de l'abonnement d'agenda du professeur
  (`/agenda/<jeton>`). La pile (`stack_trace`) et le fichier
  (`file_path`) y passent aussi depuis le 2026-12-20 (L214) : une erreur d'un script inline les
  situe à l'adresse de la page. Un test lie chaque route de `TOKEN_ROUTE_IDS`
  (`referrer-policy.ts`) à son masque. Le code de classe du lien d'inscription
  (`/auth/register?code=…`, `/auth/register/parent?code=…`) devient `[code]` depuis le 2026-12-27
  (L280) ; ce masque ne touche pas le `code` des autres pages (`/python`). Toutes les sources y passent : navigateur (`/api/errors/log`), requête
  lente et exception de `hooks.server.ts`.
- L'exception de `hooks.server.ts` range les paramètres de l'adresse dans `context.search_params` :
  leurs valeurs sont masquées (`maskedSearchParams`, `report-page-url.ts`), sauf les réglages
  d'affichage connus (2026-12-27, L280).
- Les valeurs texte du `context` passent aussi par `redactSecretUrl` (`redactValue` dans
  `sanitizeObject`, depuis le 2026-11-25) : `freezeDetection` y range l'URL de la page
  (`context.url` d'une tâche longue ou d'un gel), que le masquage de `url` ne voyait pas.
- Une erreur porte `user_id` et `user_role` si l'utilisateur est connecté.
- Un signalement porte l'URL, le user-agent, les sélecteurs des dernières actions et, dans un
  exercice, la réponse en cours (texte libre d'un mineur, lu par son auteur et l'admin, effacé avec le
  signalement ; cité ligne à ligne dans l'export). Les
  erreurs récentes de l'auteur n'y sont **pas** enregistrées : son auteur peut le relire, et
  ces erreurs sont réservées à l'admin, qui les voit jointes à la lecture. La capture peut montrer n'importe quoi de l'écran (nom, copie d'un
  camarade) : d'où le bucket privé et les URL signées.
- L'élève retrouve ses signalements dans son export de données (`/api/account/export`, section
  `signalements`, écart T58), lien de l'image valable 1 jour, sans la copie du journal d'erreurs que
  portent les plus anciens ni l'identité de l'admin.
- L'export pour Claude Code ne donne que le rôle de l'auteur (« élève », « prof »), ni son nom ni son
  e-mail (décision de David, 2026-12-23 ; le nom reste visible sur la page admin). Il contient une URL
  de capture valable **1 jour** (7 jours jusqu'au 2026-12-19, écart D48) : l'image peut montrer un nom,
  et le chemin de l'URL porte l'identifiant du compte de l'auteur. Le texte libre (phrase, réponses, notes
  de résolution) sort tel quel : un élève qui y signe reste nommé.
- Suppression de compte : tout le dossier `<son id>/` du bucket des captures est retiré du
  storage, fichiers qu'aucun rapport ne nomme compris (lu dans `storage.objects`, écart T34 :
  `supabase/migrations/20261128162608_suppression_compte_dossier_captures.sql`) ; rien du
  dossier d'un camarade.

_Vérifié le 2026-12-08._

### Limites de débit

En base, partagées par toutes les instances (`rateLimit()`, voir [serveur.md](serveur.md) §1.5) : `error-log:<ip>` 20/min (IPv6 : préfixe /64, `rateLimitSubject`),
`bug-report:<userId>` 10/h (test : `src/routes/api/bug-reports/__tests__/rate-limit.test.ts`),
`search:<userId>` 30/min. Côté navigateur, 10 erreurs par minute.

_Vérifié le 2026-12-08._

### Validation

Toutes les routes `api/errors`, `api/bug-reports` et `api/search` valident leurs entrées
avec Zod (`src/lib/server/validation/{errors,bug-reports,search}.ts`) ; identifiants de
rapport en UUID. Exception : `POST …/screenshot` (corps `multipart` : taille, type et
signature vérifiés à la main).

_Vérifié le 2026-12-08._

### Conservation

`run_cleanup_expired_data()` (pg_cron `rgpd-retention-cleanup`, hebdomadaire, dimanche 3 h UTC ;
le cron lui-même est hors migrations : il figure dans
[procedure-restauration.md](../pratiques/procedure-restauration.md), non revu en prod ici) purge
`error_logs` et `error_occurrences` au-delà de **30 jours** (écrit par
`supabase/migrations/20261015090500_conservation_c11.sql`, définition courante dans
`20261121205833_mesures_web_vitals.sql`), et `web_vital_samples` au-delà de 90 jours
(`purge_web_vital_samples()`). `bug_reports` et leurs captures partent par une autre tâche,
`/api/cron/bug-reports-retention` (90 jours après traitement, 1 an au plus).

_Vérifié le 2026-12-08._

## Comment étendre

- **Remonter une erreur de plus côté navigateur** : `captureError(err, { severity, context, tags })`.
  Ne rien mettre dans `context` qu'on ne voudrait pas lire dans `error_logs`.
- **Côté serveur** : `logError(locals.supabase, { error_type, message, url, … })`. Le
  premier argument n'est plus utilisé (gardé pour compatibilité) ; l'insertion et la notification
  passent par le client service.
  `critical` réveille tous les admins : à garder pour le vrai critique.
- **Nouveau champ de signalement** : colonne (migration), `createBugReportSchema`, type dans
  `src/lib/types/bug-reports.ts`, `ReportProblemPanel`, puis l'export si utile.
- **Nouveau drapeau de configuration** : colonne de `bug_reports_config`,
  `updateBugReportsConfigSchema`, `BugReportsConfig` + `DEFAULT_BUG_REPORTS_CONFIG`,
  libellés `BUG_REPORTS_CONFIG_LABELS`, store, `BugReportsConfigCard`.
- **Afficher l'erreur d'une API** : `throw new Error(await readApiErrorMessage(response))`.
- **Documenter une route dans OpenAPI** : l'ajouter à la main dans `generator.ts`.

_Vérifié le 2026-12-08._

## Tests

- `src/lib/utils/__tests__/errorMonitoring-dedup.svelte.test.ts` : dédoublonnage côté navigateur.
- `src/lib/utils/__tests__/read-api-error-message.test.ts` : `readApiErrorMessage`.
- `src/lib/server/__tests__/bug-report-screenshots.test.ts` : URL signées.
- `src/lib/components/bug-reports/__tests__/work-in-progress.svelte.test.ts` : question, exercice et
  réponse relevés ; à l'écran, `e2e/verifs/un-souci-question.spec.ts`.
- `src/lib/components/bug-reports/__tests__/correction-work.svelte.test.ts` : réponse, attendu et
  verdict d'une correction, lien qui vise la sienne, jamais la réponse d'un autre ;
  `src/lib/server/__tests__/bug-report-work.test.ts` : modèle caché retrouvé, refusé si l'auteur
  n'était pas dans la partie ; à l'écran, `e2e/verifs/un-souci-correction.spec.ts`.
- `src/lib/components/bug-reports/__tests__/page-capture.svelte.test.ts` : pages sans image, textes
  lisibles, mots de passe masqués ; à l'écran, `e2e/verifs/un-souci-image.spec.ts`.
- `src/routes/api/bug-reports/__tests__/rate-limit.test.ts` : le 11ᵉ signalement reçoit 429.
- `src/lib/server/__tests__/bug-report-errors.test.ts` : erreurs de l'auteur dans la fenêtre de
  5 minutes, et seulement elles ; requêtes lentes à part ; copie ancienne remplacée ; une lecture
  pour toute la liste ; panne sans casse.
- `src/routes/api/bug-reports/__tests__/sans-erreurs-a-la-creation.test.ts` : la création ne lit
  pas `error_logs` et n'enregistre pas d'erreurs envoyées par le client.
- `src/routes/api/bug-reports/[reportId]/export/__tests__/erreurs-jointes.test.ts` : l'export
  contient l'erreur de l'auteur.
- `src/routes/api/bug-reports/__tests__/write-verdict.test.ts` : zéro ligne touchée n'est pas
  un succès — `DELETE` d'un rapport → 404 ; dans un lot, chaque rapport intact passe dans
  `failed` et `success` vaut `false` ; capture non rattachée au rapport → 403 et fichier retiré
  du bucket ; rapport supprimé → sa capture retirée du bucket avant la ligne, et ligne gardée
  si le bucket refuse.
- `src/lib/server/__tests__/errorMonitoring-journal.test.ts` : adresses masquées dans le
  contexte et l'URL, jeton du carnet masqué dans l'URL et le message, message de l'alerte
  critique échappé.
- `src/routes/api/errors/log/__tests__/log.test.ts` : `critical` ramené à `error` sans compte approuvé,
  taille du contexte bornée, rôle repris de `locals.profile` sans relire le profil.
- `tests/integration/database/error-monitoring-triggers.test.ts` : empreinte SHA-256 et
  regroupement en base.
- `tests/integration/resources-view-search.test.ts` : vue `resources` et `search_resources`
  (un élève ne voit rien de plus ; anon n'a aucun droit).
- `tests/integration/suppression-compte-art17.test.ts` : captures retirées à la suppression
  du compte.
- `src/lib/__tests__/cdn-versions-epinglees.test.ts` : l'URL Swagger d'`unpkg` porte une version.

- `src/lib/utils/__tests__/traces-onglet-effacees.svelte.test.ts` : les adresses visitées
  partent à la déconnexion, quand un autre compte prend l'onglet ou un autre onglet, restent pour
  le même compte ; une navigation est retenue sans ses paramètres.

- `src/lib/server/__tests__/docs-scanner.test.ts` : rubriques de la doc admin (ordre, docs
  rangées, aucune doc oubliée), listes d'améliorations, « À revérifier » avec les titres, lecture
  des seules docs publiées, recherche sur les vraies docs ;
  `src/lib/server/__tests__/doc-search.test.ts` : recherche dans le texte (accents, rang, phrase
  trouvée, en-tête YAML exclu, coupe des phrases longues) ;
  `src/lib/server/__tests__/doc-index.test.ts` : quelles docs sont publiées (`verifie:`, doc générée), titres,
  garde des rubriques, ligne de résumé, section des améliorations, index réel de `virtual:docs-index` ;
  `scripts/docs-index/__tests__/a-reverifier.test.ts` : d'où vient « À revérifier » (historique, fichier
  de la version, indisponible) ; `scripts/__tests__/release.test.ts` : la liste dans le commit de version.

- Autres tests des mesures : `src/lib/utils/__tests__/{web-vitals-mesures,web-vitals-visibilite,inp-tracker,errorMonitoring-web-vitals.svelte}.test.ts`,
  `src/lib/server/web-vitals/__tests__/{reception,releve}.test.ts`,
  `src/routes/api/web-vitals/__tests__/web-vitals.test.ts` et `releve/__tests__/releve.test.ts`,
  `tests/integration/mesures-web-vitals.test.ts` ; `src/routes/api/bug-reports/__tests__/reouverture.test.ts` :
  résolution effacée à la réouverture ; `src/lib/server/__tests__/markdown-parser.test.ts` : rendu des docs (« En clair », images comprises) ; `scripts/docs-index/__tests__/plugin.test.ts` : images embarquées.

Rien ne teste le battement ni la corroboration des gels de `freezeDetection.ts` (seuls sont testés
l'effacement des traces et l'arrêt par la configuration : `traces-onglet-effacees`,
`src/lib/components/__tests__/ecarts-moderation.svelte.test.ts`), ni les pages admin.

_Vérifié le 2026-12-08._

## Décisions

- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) : modèle un prof + un
  admin ; ici, seul l'admin lit journaux et signalements des autres.
- [ADR 0003](../adr/0003-donnees-hebergees-en-ue.md) : journaux et captures restent dans le
  projet Supabase européen.
- Conservation de 30 jours des journaux : décisions C11 de David (2026-10-11), en-tête de
  `supabase/migrations/20261015090500_conservation_c11.sql`.
- Erreurs jointes aux signalements : lisibles par l'admin seul (David, 2026-10-13). Lues à la
  lecture du signalement, jamais copiées dedans. Suppression de `GET /api/health` : David,
  même jour.

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._
