---
rubrique: eleves
couvre:
  - 'src/routes/(protected)/organisation/*'
  - 'src/routes/(protected)/organisation/pomodoro/**'
  - 'src/lib/stores/pomodoro/**'
  - 'src/routes/api/documents/**'
  - 'src/lib/components/documents/**'
  - 'src/lib/server/documents/**'
  - src/lib/server/validation/documents.ts
verifie: 2026-12-08
---

# Le pomodoro et les documents du prof

> Revérifiée en entier le 2026-12-08 (`verifie:`).
> Sujets voisins, cités et non recopiés : le kanban de `/organisation` est dans
> [outils-prof.md § 4](outils-prof.md) ; le RAG (`src/lib/server/rag/`), qui reçoit les documents
> déposés, dans [tuteur-ia.md](tuteur-ia.md) ; le dépôt des documents de **chapitre** et leur
> lecture par lien sans compte dans [cours-et-chapitres.md](cours-et-chapitres.md) ; `requireAuth`
> et les rôles dans [auth.md](auth.md).

## En clair

### Ce que ça fait

Cette page réunit trois choses qui n'ont rien à voir entre elles, sinon d'avoir grandi au même
endroit.

**Le minuteur pomodoro** (page « Pomodoro » de la section « Organisation », à côté du Kanban).
C'est la méthode de travail par tranches : 25 minutes de travail, 5 minutes de pause, et une pause
plus longue de 15 minutes tous les 4 pomodoros. Les durées se règlent dans la carte « Réglages »
(travail de 1 à 90 minutes, pause courte, pause longue, et le nombre de pomodoros « Avant pause
longue », de 2 à 8). Le minuteur affiche la phase en cours, le temps qui reste (aussi dans le titre
de l'onglet), et une tomate 🍅 par pomodoro fait aujourd'hui. Les boutons : « Démarrer » (puis « Pause »
et « Reprendre »), « Passer » à la phase suivante, et « Réinitialiser » le cycle (le compte du jour
reste).

<!-- capture: /organisation/pomodoro compte=prof -->

![Le minuteur pomodoro à l'ouverture : la phase, le temps qui reste et les boutons ; les réglages sont dessous](images/organisation-pomodoro.webp)

À la fin d'une phase, une **cloche** sonne (« Son de fin », activé d'office) et, si on l'a demandé,
une **notification du navigateur** s'affiche (« Notifications du navigateur », coupées d'office).
Le minuteur continue de tourner quand on passe à une autre page de Chiphre : la cloche sonne quand
même. Ouvert dans deux onglets, il reste le même dans les deux, et un seul sonne.

Tout reste **dans le navigateur** : Chiphre n'enregistre rien. Sur un autre appareil, ou après
avoir vidé le navigateur, on repart de zéro. Après une mise en veille, le minuteur reprend à
l'heure juste, mais il ne rattrape qu'un seul changement de phase.

**Les documents du tuteur IA** (page « Documents RAG »). Le prof y dépose des PDF, des fichiers
texte ou Markdown (10 Mo au plus), avec un titre, une description, des niveaux et des thèmes.
Chiphre en garde **seulement le texte**, découpé en morceaux, pour que le tuteur (le Père Ubu)
puisse en citer des passages quand un élève l'interroge. Le fichier lui-même n'est gardé nulle
part. Chaque document peut être activé, désactivé ou supprimé.

**La lecture d'un document de chapitre.** Quand un élève ouvre un PDF ou une image déposée dans un
chapitre de son cours, c'est ce morceau qui le lui sert. Il vérifie que l'élève est bien dans la
classe, que le chapitre est visible et que le document est publié ; sinon, rien. Le dépôt de ces
documents est décrit avec les cours ([cours-et-chapitres.md](cours-et-chapitres.md)).

### Comment s'en servir

**Le pomodoro** — tout compte connecté, élève compris :

1. Ouvrir la page : pour l'admin, « Suivi du site » dans le menu, puis l'onglet « Pomodoro » ;
   pour les autres, aucun menu n'y mène, il faut taper l'adresse `/organisation/pomodoro`.
2. Régler les durées si besoin, puis « Démarrer ».
3. Pour être prévenu hors de Chiphre, cocher « Notifications du navigateur » et accepter la
   demande du navigateur.

**Les documents du tuteur** — le prof seul : page « Documents RAG », sans lien qui y mène
(adresse `/dashboard/teacher/documents`). Onglet de dépôt : glisser le fichier, donner un titre ;
onglet de la liste : chercher par titre, activer, désactiver, supprimer. **Le tuteur est en pause
depuis le 2026-11-03** : la page marche, mais rien de ce qu'on y dépose ne sert pour l'instant.

**La lecture d'un document de chapitre** : rien à faire ; l'élève clique sur le document dans son
chapitre.

### Les décisions et pourquoi

- **Le pomodoro ne garde rien sur le serveur** (mai 2026) : un outil personnel, sans rien à
  partager ni à suivre. L'historique des pomodoros a été remis à plus tard ; seul le compte du
  jour existe.
- **Le tuteur ne garde que le texte des documents**, pas le fichier : c'est le texte qu'il cite.
- **Un document de chapitre n'est servi qu'après avoir vérifié le droit de l'élève de le lire**
  (2026-10-14, avec les modèles de chapitre) : c'est cette vérification, et non le rangement des
  fichiers, qui protège les documents.
- **Seuls les PDF et les images s'ouvrent dans le navigateur** (2026-08-30) ; tout autre fichier
  se télécharge. Une page web déposée comme document pourrait sinon faire agir un programme caché
  au nom de l'élève qui l'ouvre.
- **Un document de chapitre n'est jamais gardé dans le navigateur** : un document retiré par le
  prof ne reste pas lisible chez l'élève.

### Ce qu'on pourrait améliorer

- Le pomodoro n'a **ni menu pour le prof ni menu pour l'élève** : il faut taper l'adresse.
- Le pomodoro ne garde rien d'un appareil à l'autre, n'a pas d'historique, et ne rattrape
  qu'**un seul changement de phase** après une veille.
- La page des documents du tuteur n'a **aucun lien** qui y mène, et elle attend la reprise du
  tuteur. Plusieurs défauts y sont relevés, suspendus avec lui : un document désactivé disparaît
  de la liste au rechargement (on ne peut plus le réactiver ni le supprimer) ; un bouton
  « Modifier » grisé « bientôt disponible » ; la suppression ouvre la boîte de confirmation du
  navigateur au lieu de celle du site ; un document est annoncé indexé même quand rien n'a été
  enregistré.
- La page s'appelle « Documents RAG », un mot technique.
- **Aucun test** ne couvre les documents du tuteur.

## À quoi ça sert

La zone réunit trois morceaux sans lien fonctionnel entre eux :

1. **`/organisation`** : une section à sous-navigation (Kanban / Pomodoro). Le kanban est décrit
   ailleurs ; ici, le layout et le **minuteur pomodoro**, entièrement côté navigateur.
2. **Les documents du tuteur IA** (`rag_documents`) : le professeur dépose un PDF, un TXT ou un MD
   dont le texte est extrait puis indexé pour le Père Ubu. Page `/dashboard/teacher/documents`
   (hors zone), composants `src/lib/components/documents/`, routes `GET`/`PATCH`/`DELETE
/api/documents` et `POST /api/documents/upload`.
3. **La lecture d'un document de chapitre** (`chapter_documents`, fichier dans le bucket
   `chapter-documents`) : `GET /api/documents/[id]`, la seule route du dossier qui touche des
   fichiers stockés. Malgré le dossier commun, elle n'a rien à voir avec le n° 2.

## Carte du code

| Fichier                                               | Rôle                                                                                                |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `src/routes/(protected)/organisation/+layout.svelte`  | Fil d'Ariane (segments UUID masqués) et sous-navigation ; tableau `tools` à étendre.                |
| `src/routes/(protected)/organisation/+page.server.ts` | Redirection 307 vers `/organisation/kanban`.                                                        |
| `src/routes/(protected)/organisation/pomodoro/`       | Page (titre d'onglet « MM:SS — phase »), `PomodoroDisplay`, `PomodoroControls`, `PomodoroSettings`. |
| `src/lib/stores/pomodoro/logic.ts`                    | Machine à états **pure** (temps passé en `now`), bornes des réglages, schéma Zod de stockage.       |
| `src/lib/stores/pomodoro/pomodoro.svelte.ts`          | Singleton `pomodoroStore` : état réactif, boucle de 250 ms, `localStorage`, synchro d'onglets.      |
| `src/lib/stores/pomodoro/broadcast.ts`                | `BroadcastChannel` `chiphre:pomodoro:v1` ; ignore ses propres messages (`getTabId`).                |
| `src/lib/stores/pomodoro/effects.ts`                  | Cloche synthétisée (Web Audio, aucun fichier son), notifications du navigateur.                     |
| `src/lib/stores/pomodoro/PomodoroEffects.svelte`      | Seul consommateur des transitions : cloche, notification, région `aria-live`.                       |
| `src/lib/components/documents/`                       | `DocumentManager` (liste paginée + onglet de dépôt), `DocumentUploader`, `DocumentCard`.            |
| `src/routes/api/documents/+server.ts`                 | Lister, modifier (`PATCH`), supprimer les documents du tuteur.                                      |
| `src/routes/api/documents/upload/+server.ts`          | Dépôt multipart → extraction du texte → `indexDocument` (`src/lib/server/rag/processor.ts`).        |
| `src/lib/server/documents/pdf-extractor.ts`           | `extractText` : `pdf-parse` (import dynamique) pour le PDF, nettoyage du MD et du texte brut.       |
| `src/lib/server/validation/documents.ts`              | Schémas Zod du dépôt, du fichier, de la liste, de la modification, de la suppression.               |
| `src/routes/api/documents/[id]/+server.ts`            | Sert un document de chapitre depuis le storage (en ligne ou en pièce jointe).                       |

## Le pomodoro

- **Accès** : tout utilisateur connecté (garde du groupe `(protected)`), élève compris ; aucune
  vérification de rôle. Aucun menu n'y mène : on y arrive par la sous-navigation de
  `/organisation`, elle-même atteinte par « Suivi du site » (menu admin) ou par l'adresse.
- **Aucune donnée serveur.** L'état vit dans le `localStorage` du navigateur, clé
  `chiphre:pomodoro:v1` (`STORAGE_KEY`), relu au démarrage et validé par Zod (`deserialize`) : une
  valeur forgée ou périmée est ignorée, les réglages sont rebornés par `clampSettings`.
- **Phases** : travail → pause courte, et pause longue après `pomodorosUntilLongBreak` pomodoros.
  Bornes (`LIMITS`) : travail 1-90 min (25), pause courte 1-30 (5), pause longue 1-60 (15), 2 à 8
  pomodoros par cycle (4). Son activé, notifications désactivées par défaut.
- **Temps absolu** : `endsAt` est une date (epoch ms), pas un compte à rebours ; après une veille
  ou un rechargement, `tick` rattrape **une seule** transition, jamais plusieurs d'affilée.
- **Compteur du jour** (`todayCount`) remis à zéro au changement de date locale ; « Réinitialiser »
  remet le cycle à zéro, pas le compteur du jour.
- **Hors de la page** : `PomodoroEffects` est monté dans `src/routes/(protected)/+layout.svelte`,
  et le singleton tourne tant que l'onglet est ouvert : la cloche sonne sur n'importe quelle page
  connectée. Plusieurs onglets restent d'accord par `BroadcastChannel` ; seul l'onglet d'origine
  sonne et notifie, tous annoncent la phase au lecteur d'écran.

## Les documents du tuteur IA (`rag_documents`)

**Qui fait quoi.** Toutes les routes exigent `requireAuth` puis le rôle `teacher` ou `admin`
(sinon 403). Les écritures passent par `locals.supabase` : la RLS de l'appelant s'applique.
Policies (`20260616220000_baseline_schema.sql`, `20260620090000_drop_class_teacher_id_mono_teacher.sql`) :

| Opération | Policy                                           | Qui                                                                      |
| --------- | ------------------------------------------------ | ------------------------------------------------------------------------ |
| SELECT    | « Teachers can read own and system documents »   | ses documents, et les documents système (`teacher_id` NULL)              |
| SELECT    | « Students can read system and class documents » | tout membre d'une classe (`class_members`) : documents de tout `teacher` |
| INSERT    | « Teachers can create own documents »            | `teacher_id = auth.uid()` et rôle `teacher` ou `admin`                   |
| UPDATE    | « Teachers can update own documents »            | les siens seulement                                                      |
| DELETE    | « Teachers can delete own documents »            | les siens ; `rag_chunks` suit en cascade                                 |

Aucune policy ne donne à l'admin les documents d'un autre (voir Écarts connus, qui renvoie au registre). `anon` n'a aucun
droit sur la table (`20261001170000_anon_retrait_droits_herites.sql`).

**Pas de fichier stocké.** Le dépôt ne garde **que le texte extrait** : `rag_documents.content`
plus les fragments de `rag_chunks`. Le fichier d'origine n'est écrit ni dans un bucket ni ailleurs ;
`metadata` garde son nom, son type, sa taille, le nombre de pages et la description.

**Validation et limites** (`src/lib/server/validation/documents.ts`) :

- fichier : `application/pdf`, `text/plain`, `text/markdown`, `text/x-markdown` (type MIME déclaré
  par le navigateur), **10 Mo** au plus (`MAX_FILE_SIZE`, répété dans la route, et `maxSizeMB` dans
  `DocumentUploader`) ;
- métadonnées (`documentUploadSchema`) : titre 1-200 caractères, description ≤ 1 000, 15 niveaux
  (`gradeCodeSchema`), 10 thèmes libres de 50 caractères ; sans métadonnées, le titre est le nom
  du fichier ;
- texte extrait de moins de 50 caractères → 400 « trop peu de texte » ;
- liste (`documentListQuerySchema`) : `limit` ≤ 100 (20 par défaut), `search` ≤ 200 (filtre `ilike`
  sur le titre), `enabledOnly` vrai par défaut ;
- suppression : `documentId` UUID (`documentDeleteSchema`).

**Vérification de propriété** : `PATCH` et `DELETE` relisent `teacher_id` avant d'agir pour un
`teacher` (403 « réservée à l'auteur du document ») ; l'admin saute cette relecture.

## La lecture d'un document de chapitre (`GET /api/documents/[id]`)

- **Entrée** : `id` validé comme UUID ; `?download` force la pièce jointe.
- **Garde dans la route** : connecté (`locals.profile`, sinon 401). Admin et professeur : accès
  (mono-professeur, tout chapitre est le sien). Élève : chapitre `is_visible` **et** adhésion
  `active` à la classe du chapitre (`class_members.status`), sinon 403.
- **Garde en base** : la ligne est lue avec la RLS de l'appelant. Pour un élève, « Students can view
  documents of visible chapters » (`20260915140000_chapter_content_publication.sql`) exige en plus
  `published_at <= now()` et `is_class_student` (adhésion active depuis
  `20260915220000_is_class_student_active_only.sql`) : un document non publié rend 404.
- **Fichier** : bucket **privé** `chapter-documents` (`public = false` dans `supabase/seed.sql`),
  25 Mo au plus (`20260915200000_chapter_documents_25mb.sql`), chemin `chapters/<chapter_id>/…`
  ou, pour un élément de modèle relié par le chapitre (ADR 0029), `templates/<template_id>/…`.
  Depuis l'étape 3b, le téléchargement passe par le **client service**, APRÈS la lecture de la
  ligne sous RLS ci-dessus — c'est elle, la garde : l'élève n'a, à dessein, aucune règle de
  stockage sur `templates/…`. Le chemin téléchargé est toujours celui de la ligne lue, borné à
  `chapters/` ou `templates/` (sinon 404). Une ligne de modèle (sans chapitre) n'est lisible que
  du professeur. L'élève n'a plus aucune règle de stockage sur le bucket : l'ancienne règle de
  `chapters/…` (« Students can read visible chapter documents », sans test de `published_at`) a
  été retirée par `20261016103800_modeles_ancien_systeme_supprime.sql`.
- **Type servi** : seuls PDF, PNG, JPEG, GIF et WebP s'affichent en ligne ; tout autre
  `mime_type` part en `application/octet-stream` et en pièce jointe (finding M6 : un HTML ou un
  SVG servi en ligne s'exécuterait sur notre origine). Un document `google_drive` rend 400.
- `Cache-Control: private, no-store` : un document dépublié ne reste pas lisible dans le cache du
  navigateur de l'élève.

## Invariants

- Le pomodoro n'écrit **rien** côté serveur ; un nouveau réglage passe par `LIMITS`,
  `clampSettings` **et** `SettingsSchema` (sinon un ancien stockage le rejette entier).
- Une seule consommatrice des transitions (`PomodoroEffects`) ; la page n'en draine aucune.
- Toute nouvelle route sous `api/documents` revalide le rôle elle-même : le groupe `api/` n'a pas
  de garde de layout.
- La liste blanche des types servis en ligne est la même que celle de
  `src/routes/(public)/cours/[token]/document/[id]/+server.ts` ; elles bougent ensemble.

## Comment étendre

- **Nouvel outil d'organisation** : un dossier sous `src/routes/(protected)/organisation/`, une
  entrée dans `tools` du layout, et une ligne au `couvre:` de la doc qui le décrit.
- **Nouveau format déposable** : `ALLOWED_MIME_TYPES`, `acceptedTypes` de `DocumentUploader`, et
  une branche dans `extractText`.

## Tests

- `src/lib/stores/pomodoro/__tests__/logic.test.ts` : la machine à états (réglages, actions,
  `tick`, compteur du jour, sérialisation, rejet des états incohérents).
- `tests/integration/modele-serveur.test.ts` appelle `GET /api/documents/[id]` : l'élève lit le
  PDF publié de son chapitre (`Cache-Control: private, no-store`), refus (404) pour une autre
  classe, un document non publié, une ligne du modèle.
- **Aucun test** des routes du tuteur (`GET`/`PATCH`/`DELETE /api/documents`, `upload`), de
  l'extracteur ni des composants de documents. `tests/integration/anon-option-b.test.ts` vérifie
  seulement que `anon` ne lit pas `rag_documents` ;
  `tests/integration/chapter-documents-size-limit.test.ts` porte sur le plafond.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
