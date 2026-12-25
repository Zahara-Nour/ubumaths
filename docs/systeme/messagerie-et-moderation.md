---
rubrique: eleves
couvre:
  - 'src/routes/(protected)/messages/**'
  - 'src/routes/api/{messages,moderation,notifications,warnings}/**'
  - 'src/routes/api/{student,classes,students}/*/warnings/**'
  - 'src/routes/api/student/warnings/**'
  - 'src/lib/components/{moderation,notifications,student-inbox}/**'
  - 'src/lib/components/{AddFriend,FriendRequests,FriendsList,OnlineStatus}.svelte'
  - 'src/lib/stores/{privateMessages,notifications,hashtags}.svelte.ts'
  - 'src/lib/server/{notifications,auto-notifications,warnings,student-inbox,student-today}.ts'
  - src/lib/utils/student-today.ts
  - src/lib/utils/daily-automatismes.ts
  - 'src/lib/server/validation/{messages,moderation,notifications,warnings}.ts'
  - src/lib/server/message-attachments.ts
  - src/lib/server/moderation-attachments.ts
  - src/lib/utils/message-attachment-rules.ts
  - src/lib/utils/message-reply.ts
  - 'src/lib/types/{notification,warnings,student-inbox}.ts'
  - 'src/lib/utils/{notification-formatters,sanitize-notification}.ts'
  - src/lib/navigation/goto-notification.ts
  - 'src/routes/(protected)/dashboard/{teacher,admin}/{moderation,notifications,friendships}/**'
  - 'src/routes/(protected)/dashboard/notifications/**'
verifie: 2026-12-08
---

# Messagerie, modération et amitiés

> Décrit ce qui relie les personnes entre elles hors du chat : messages privés élève ↔ prof,
> modération du chat (signalements, restrictions, suppression), notifications, avertissements
> de comportement, amitiés, modèles de messages, et la « boîte de travail » de l'élève.
> Le chat temps réel et la présence des amis sont décrits par [realtime.md](realtime.md) (non
> recopié ici). Rôles et garde d'accès : [auth.md](auth.md). Tables : [base-de-donnees.md](base-de-donnees.md)
> et [base-de-donnees-tables.md](base-de-donnees-tables.md). Mode lecture seule (consentement
> parental) : [conformite/consentement-parental.md](conformite/consentement-parental.md).
> Nettoyage HTML partagé : [editeur-riche.md](editeur-riche.md). Caches du tableau de bord
> (avertissements compris) : [coquille-et-caches.md](coquille-et-caches.md). Vocabulaire :
> [CONTEXT.md](../../CONTEXT.md).
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette page regroupe ce qui relie les personnes entre elles, en dehors du chat lui-même : la
**messagerie** (un courrier entre l'élève et le prof), la **modération** du chat, les
**avertissements**, les **notifications** et les **amitiés** entre élèves.

**La messagerie** (« Messages » dans le menu, avec une pastille qui compte les messages non lus)
ressemble à une boîte aux lettres : boîte de réception, envoyés, brouillons, archivés, et les
conversations, où un message et ses réponses se lisent à la suite. Elle relie **un élève et le
prof, et rien d'autre** : deux élèves ne s'écrivent que par le chat. L'admin peut écrire à tout le
monde. Le prof peut écrire à un élève, à plusieurs, ou à **toute une classe** d'un coup ; un élève
qui reçoit un message de classe ne voit pas qui d'autre l'a reçu, seulement « et N autres
destinataires ». Un message peut porter jusqu'à **trois pièces jointes** (photos ou PDF, 10 Mo
chacune) : un élève envoie par exemple la photo de son cahier.

<!-- capture: /messages/inbox compte=prof -->

![La boîte de réception du prof : les messages des élèves, avec leur sujet et leur date](images/messagerie-boite-prof.webp)

Un message envoyé **ne se modifie plus**. « Supprimer » ne le retire que de **sa propre** boîte :
l'autre le garde.

**La modération du chat.** Un élève peut **signaler** un message du chat (spam, harcèlement,
contenu inapproprié, autre). De son côté, Chiphre **marque tout seul** les messages qui contiennent
un mot d'une liste d'environ 125 gros mots et propos blessants (insultes, propos sexistes,
racistes, homophobes, moqueries, menaces) ; le message part quand même, mais il porte la mention
« Ce message a été signalé automatiquement ». Le prof retrouve tout cela dans **« Modération »,
puis « Gestion »**, en quatre onglets :

- **Signalements** (une pastille rouge compte ceux qui attendent) : le prof ouvre un signalement
  et voit le message **tel que l'élève l'a lu** (formules et images comprises), les messages qui le
  précèdent, et ses pièces jointes. Il le classe (vu, sans suite, ou action prise), peut
  **supprimer** le message et **restreindre** son auteur ;
- **Messages marqués** : les 100 derniers messages marqués automatiquement, à lire seulement ;
- **Restrictions actives** : les élèves que le prof empêche d'écrire dans le chat, avec le bouton
  pour lever la restriction ;
- **Historique** : ce que la modération a fait (restrictions, suppressions).

<!-- capture: /dashboard/teacher/moderation/gestion compte=prof -->

![La page « Gestion » de la modération : les quatre onglets et la liste des signalements](images/messagerie-moderation-gestion.webp)

Une **restriction** se choisit parmi « Muet », « Temporaire » (jusqu'à une date) et « Ban », pour une
conversation ou pour toutes : dans les trois cas, l'élève ne peut plus écrire dans le chat, et un
bandeau le lui dit.

**Les avertissements** (« Modération », puis « Avertissements ») : une note de conduite, classe par
classe, pour la période en cours (trimestre ou semestre). Quatre sortes : **C** comportement,
**M** matériel, **R** retard, **T** travail. Chaque élève part de **20/20** et perd un point par
avertissement ; le prof en ajoute ou en retire, et « Historique » montre les périodes
passées. L'élève voit sa note dans son tableau de bord. Une **carte VIP** peut effacer des
avertissements (de 1 à 5), et une semaine sans avertissement rapporte une gidouille.

**Les notifications** (la cloche, et la page « Notifications ») : de courts messages, du prof ou de
l'admin vers les élèves, ou écrits par Chiphre. Chiphre en écrit tout seul quand le prof donne une
évaluation, quand il accepte ou refuse le signalement d'erreur d'un élève sur une fiche (avec le
lien vers l'exercice), et pour le marché. Le prof peut en écrire à ses classes ou à certains
élèves, hors-classe compris, depuis sa page « Mes notifications » ; l'admin, à tout le monde.

**Les amitiés** (« Conjurés » dans le menu de l'élève) : un élève demande un autre élève **de son
école** en ami ; une fois la demande acceptée, chacun voit le profil de l'autre et ils peuvent se
parler à deux dans le chat. Le prof et l'admin voient toutes les amitiés et peuvent en supprimer
une.

### Comment s'en servir

**Le prof** :

1. **Répondre à un élève** : « Messages », ouvrir le message, « Répondre ». « Nouveau message »
   pour écrire à un élève ou à une classe.
2. **Surveiller le chat** : « Modération », puis « Gestion ». Ouvrir chaque signalement de l'onglet
   « Signalements », le classer, et si besoin supprimer le message ou restreindre l'élève. Jeter un
   œil à « Messages marqués ».
3. **Noter la conduite** : « Modération », puis « Avertissements », choisir la sorte d'avertissement
   dans la ligne de l'élève ; cliquer sur une lettre pour en retirer un.
4. **Envoyer une notification** : page « Mes notifications » (type, priorité, titre, message,
   destinataires). Aucun lien n'y mène : il faut taper son adresse (voir plus bas).
5. **Défaire une amitié** : la page des amitiés de l'espace admin, ouverte au prof, elle aussi sans
   lien.

**L'élève** :

- « Messages » pour écrire au prof, joindre une photo de son cahier, lire les réponses ;
- dans le chat, « Signaler » sur un message qui le gêne ;
- sa note de conduite dans la tuile des récompenses de son tableau de bord ;
- « Conjurés » pour demander un ami, accepter ou refuser une demande ;
- page « Notifications » : toucher une notification la marque comme lue et ouvre son lien ; « Marquer
  comme lue » la range sans l'ouvrir (sous le texte au téléphone, à droite au survol sur ordinateur).

**L'admin** : écrire à n'importe qui ; envoyer une notification à tous ou à un rôle (sa page des
notifications, sans lien elle aussi). Les pages « Modération » sont **au prof seul** : l'admin
n'y entre pas, même si le site le laisserait supprimer n'importe quel message du chat.

### Les décisions et pourquoi

- **Un élève n'écrit qu'au prof** : entre élèves, seul le chat, où la modération s'exerce. Les
  amitiés et tout lien entre élèves restent dans **leur école**, frontière fixée pour protéger
  des mineurs (ADR 0002).
- **Les pièces jointes** (2026-10-13) : pour qu'un élève envoie son cahier. Elles ne sont jamais
  publiques : chaque ouverture vérifie le droit de lire et passe par un lien valable une heure.
- **Un message envoyé ne se réécrit pas** (messagerie le 2026-10-13, chat le 2026-11-25) : sinon un
  élève remplaçait son insulte par un texte propre avant que le prof la lise, ou antidatait son
  message pour le faire sortir de la liste.
- **Supprimer ne retire que chez soi** (2026-12-04) : comme dans une vraie boîte aux lettres ; avant,
  le message disparaissait aussi chez l'autre.
- **Un élève ne voit pas les autres destinataires** d'un message de classe (2026-11-26) : ce serait
  la liste des élèves, donnée qui ne le regarde pas.
- **Le filtre marque, il ne bloque pas** (liste relue par David le 2026-11-25) : un mot interdit
  n'empêche pas d'envoyer, il alerte le prof. Le mot est cherché en entier, majuscules et accents
  ignorés : « con » marque « t'es trop CON », pas « content ».
- **Le signalement montre le message tel qu'il a été lu** (2026-11-28) et ses pièces jointes, mais
  pas celles des messages voisins (2026-12-05) : juger sur ce qu'a vu l'élève, sans en ouvrir plus.
- **Les messages marqués sont pour le prof seul** (2026-11-25) et ne mènent pas à la conversation
  entière : seul un **signalement** d'élève ouvre les messages qui l'entourent (2026-12-13). Une
  conversation à deux entre élèves reste privée tant que personne ne se plaint.
- **Les modèles de messages ont été retirés** (2026-11-25 et 26) : aucun envoi ne s'en servait.
- **Un élève en lecture seule** (consentement parental pas encore donné) ne peut ni écrire au prof
  ni écrire dans le chat.

### Ce qu'on pourrait améliorer

- **Trois pages sans lien** : « Mes notifications » du prof, celle de l'admin, et la page des
  amitiés ne s'ouvrent qu'en tapant leur adresse.
- **L'admin n'a aucune page de modération** : il ne voit ni les signalements ni les restrictions.
- **Une question à trancher** : un message marqué automatiquement dans une conversation à deux
  entre élèves vaut-il un signalement ? Aujourd'hui le prof en lit le texte et le nom de l'auteur
  sans qu'aucun élève ne se soit plaint (T43).
- **« Muet », « Temporaire » et « Ban » ont le même effet** : seule la date de fin les distingue.
- **« Messages marqués »** n'a ni lien vers la conversation ni état « traité » : le prof ne sait pas
  lesquels il a déjà regardés.
- **Le filtre de mots** laisse passer une faute voulue (« c0nnard ») ; les messages privés et les
  notifications n'ont aucun filtre.
- **Notifications** : deux corrections attendent la mise en prod, le compteur des non lues qui
  retombait à 0 et l'arrivée en direct des notifications (E104, L187).

## À quoi ça sert

Les élèves sont **mineurs** (RGPD). Le modèle est mono-professeur ([CONTEXT.md](../../CONTEXT.md),
section « Les personnes et les frontières ») : un seul **professeur**, un **admin**, des
**élèves**. L'**école** est la frontière sociale et de safeguarding : un élève n'entre en
relation qu'avec des élèves de son école. La **classe** n'est qu'un dossier d'organisation.

Cette zone couvre cinq choses :

- **Messages privés** : un courrier (boîte de réception, envoyés, brouillons, archivés, fils).
  Seulement entre un élève et le prof. Deux élèves ne s'écrivent **que** par le chat
  ([realtime.md](realtime.md)).
- **Modération** : le prof traite les signalements du chat, restreint un élève, supprime un
  message du chat.
- **Notifications** : messages descendants (prof ou admin vers des élèves), et notifications
  « système » écrites par le serveur.
- **Avertissements** : quatre types (C Comportement, M Matériel, R Retard, T Travail), comptés
  par période scolaire ; note = 20 − total.
- **Amitiés** : demandes entre élèves de la même école ; une amitié acceptée ouvre le profil de
  l'autre et le chat à deux.

## Carte du code

### Messages privés

- Pages : `src/routes/(protected)/messages/` — `inbox/`, `sent/`, `drafts/`, `compose/`,
  `archived/`, `[id]/`, `thread/[id]/`. `+page.ts` redirige vers `/messages/inbox`. Le menu
  vit dans `+layout.svelte` (deux listes de liens : `mobileNavItems` pour le téléphone,
  `navItems` pour l'ordinateur, où « Archivés » est un lien à part). Il charge le compteur
  « Messages non lus » à son arrivée (`loadUnreadCount`) : la messagerie n'est pas sous
  `/dashboard`, dont le layout le charge aussi (`activityStore`) ; la pastille du menu sur
  téléphone suit ce compteur (V215).
- Store : `src/lib/stores/privateMessages.svelte.ts` (`privateMessages`). Il n'appelle que les
  routes `/api/messages/*`, jamais la base directement.
- API : `src/routes/api/messages/` —
  - `send/` → RPC `send_private_message` (après `requireConsent(profile, 'send_message')`) ;
  - `recipients/` → RPC `get_allowed_recipients` (+ `get_teacher_classes_for_messaging` pour le prof) ;
  - `inbox/` → `get_user_inbox` (boîte de réception et archives, selon `status`) ; `sent/` →
    `get_user_sent_messages` ; `unread-count/`. La route de recherche, sans appelant, est retirée
    (M41, 2026-11-28) ; la RPC `search_private_messages` reste en base. Un
    paramètre absent prend le défaut du schéma (50 messages, depuis le premier, tous dossiers).
    La réponse suit la forme de la RPC, `id` en plus (copie de `message_id`) : `inboxMessagesResponseSchema`
    et `sentMessagesResponseSchema`, sans adresse de courriel. La marque « Conversation » des listes
    (boîte, archives, envoyés) et le bouton « Voir la conversation » d'un message lisent
    `in_conversation`, que rendent `get_user_inbox`, `get_user_sent_messages` et
    `get_message_details` : vrai quand le fil compte au moins deux messages que l'appelant voit
    (fonction d'aide `messagerie_dans_une_conversation`, même règle que `get_message_thread`). Un
    message racine porte son propre `thread_root_id` : ce champ ne dit donc pas s'il y a un fil
    (`20261204224351`, L130) ;
  - `thread/` → `get_message_details` + `get_message_thread` ; chaque message y porte ses
    destinataires (identifiant et nom), pour « Répondre » ;
  - `[id]/` : GET (`get_message_details`, `mark_message_as_read`), PATCH (actions
    `updateStatus`, `moveToFolder`, `toggleRead`, `toggleStar`), DELETE (côté expéditeur
    `deleted_by_sender`, côté destinataire `message_inbox.deleted`) : supprimer ne retire le
    message que chez celui qui supprime (décision de David, 2026-12-04, L128) ;
  - `drafts/`, `drafts/[id]/` → table `message_drafts`. Le brouillon garde le HTML de l'éditeur ;
    `saveDraftSchema` lui applique les limites de l'envoi : 10 000 caractères de texte, balises
    retirées et entité comptée pour un (`draftHtmlTextLength`), 100 000 caractères en tout (L129 :
    la limite comptait le HTML, et un brouillon mis en forme ne se sauvait plus).
- Validation : `src/lib/server/validation/messages.ts` (`sendMessageSchema` : sujet 1-200,
  100 destinataires max ; `updateMessageSchema` en union discriminée). Le **contenu** d'un envoi
  est le document de l'éditeur riche (`{ type: 'doc', content: [...] }`, le jsonb de
  `send_private_message`), jamais une chaîne : `messageDocumentProblem` le refuse s'il n'a pas
  cette forme (« Message illisible », 20 niveaux d'emboîtement au plus), s'il dépasse 10 000
  caractères de texte (« Message trop long (10 000 caractères au plus) »), 100 000 caractères une
  fois écrit en JSON (« Message trop lourd : allégez la mise en forme ou retirez une image »), ou
  s'il ne montre rien (« Le message est vide » ; une formule seule compte). Tests :
  `src/routes/api/messages/send/__tests__/send.test.ts` (le corps exact de la page) et le
  parcours `e2e/verifs/messagerie.spec.ts` (l'élève écrit, le prof répond, l'élève lit ; un
  brouillon repris part sans y toucher). La page n'envoie jamais le HTML d'un brouillon :
  `RichTextEditor` rend le document dès qu'il pose un contenu venu de `htmlValue`
  (`syncJsonFromHtml`).
- Tables : `private_messages` (le message), `message_inbox` (une ligne par destinataire :
  lu, étoilé, dossier, statut).

#### Pièces jointes

Décision de David (2026-10-13) : un élève envoie par exemple le scan de son cahier au prof.
Jusque-là, le bucket n'existait pas en prod et toute pièce jointe échouait en silence.

- **Règles** (`src/lib/utils/message-attachment-rules.ts`, communes au navigateur et au
  serveur) : images JPEG, PNG, WebP, HEIC et PDF ; 10 Mo ; 3 par message. Le bucket
  `message-attachments` applique les mêmes limites (migration `20261016101300`).
- **Bucket privé, sans policy de storage** : seul le client service y dépose et en signe les
  liens. L'accès est décidé par `src/lib/server/message-attachments.ts` avec le client de
  l'utilisateur, donc sa RLS :
  - **envoi** — `POST /api/messages/[id]/attachments` : l'utilisateur est l'expéditeur du message,
    moins de 3 pièces jointes **et** moins de 3 fichiers déjà déposés dans le dossier du message, consentement `send_message` ; le serveur choisit le chemin (`messages/<message>/<uuid>-<nom>`) et
    rend un lien d'envoi à usage unique. Le navigateur dépose le fichier directement dans le
    storage (Vercel refuse les corps de plus de 4,5 Mo), puis enregistre la ligne
    `message_attachments_v2`, dont la policy d'insertion exige ce rangement ;
  - **lecture** — `GET /api/messages/attachments/[attachmentId]` : la RLS de
    `message_attachments_v2` rend la ligne (expéditeur, destinataire qui n'a pas supprimé le
    message, admin), **et** un chemin de la forme exacte du serveur (`isServerAttachmentPath`), puis redirection (`no-store`, sans Referer) vers un lien signé d'une heure ; sinon 404. La ligne est écrite par le navigateur : sans ce contrôle, `%2e%2e` ou `\` dans le chemin sortaient du message, voire du bucket (audit de #1256). La policy d'insertion exige la même forme (`20261016101400`).
- **Aucun lien public** : `public_url` n'est plus écrit ni lu.
- **Fin de vie** : la suppression du compte de l'élève retire ses fichiers
  ([conformite/rgpd.md](conformite/rgpd.md)) ; la purge des messages et le retrait d'une pièce
  jointe effacent la ligne, et le cron du dimanche retire les fichiers restés sans ligne
  (`list_orphan_message_attachment_files`).
- **Limite connue** : le type d'un fichier est celui que déclare le navigateur (le bucket le
  vérifie, pas le contenu). Le fichier est servi avec ce type et en téléchargement : un faux PDF
  ne s'exécute pas.

Tests : `tests/integration/messagerie-pieces-jointes.test.ts` (bucket, policies),
`tests/integration/messagerie-pieces-jointes-liens.test.ts` (envoi et lecture de bout en bout),
`src/routes/api/messages/__tests__/attachments.test.ts` (routes).

#### Index de recherche et nom de l'expéditeur

Chaque message inséré ou modifié passe par le trigger `trigger_update_message_search_index` (fonction
`update_message_search_index`), qui écrit
une ligne de `message_search_index` (sujet, texte, nom et rôle de l'expéditeur). La colonne
`sender_name` est obligatoire, alors que `profiles.full_name` ne l'est pas : **en prod, presque
tous les élèves ont un nom complet vide** (prénom et nom remplis). Depuis la migration
`20261126094959`, le trigger prend le nom complet, sinon « prénom nom », sinon `Sans nom` ;
avant, l'envoi d'un message par un de ces élèves rendait 500 (V131). Le nom est figé à l'envoi.
Seules deux fonctions de trigger SECURITY DEFINER y écrivent : celle-ci et
`update_search_index_on_attachment` (`has_attachments`, à l'ajout d'une pièce jointe) ; `anon` n'y a aucun droit, `authenticated`
seulement SELECT (`20261128161241`, T37).

Tests : `tests/integration/database/messaging-triggers.test.ts`, bloc « expéditeur sans nom
complet ». La fabrique de profils de test donne un nom complet à tout le monde : un test de
messagerie qui doit ressembler à la prod le vide lui-même.

#### Noms affichés

Les fonctions de lecture (`get_allowed_recipients`, `get_user_inbox`, `get_user_sent_messages`,
`get_message_details`, `get_message_thread`) rendent le nom par `messagerie_nom_affiche` : nom
complet, sinon « prénom nom », sinon rien (la page écrit alors « Inconnu »). Cette fonction
d'aide n'est appelable ni par `anon` ni par `authenticated`. `get_allowed_recipients` garde le
nom de colonne `full_name` et trie par ce nom (migration `20261126132310`, V134). Le rôle
s'affiche par `messageRoleLabel` (`src/lib/utils/message-reply.ts`), jamais par son nom technique.

#### Répondre

`replyRecipientId` (`src/lib/utils/message-reply.ts`) choisit le destinataire d'une réponse,
depuis un message ouvert comme depuis un fil : le dernier qui m'a écrit ; sinon l'unique
destinataire de mon message ; sinon personne, et les pages ne proposent pas « Répondre » (V133 :
avant, l'élève qui avait ouvert un fil s'écrivait à lui-même). Elle reçoit aussi mon rôle
(`page.data.profile.role`) et ne propose qu'un compte à qui je peux écrire, selon la règle de
`validate_message_recipients` : l'élève ne répond pas à un message de l'admin (V135). Le sujet
de la réponse vient de `replySubject` (même fichier) : « Re: » devant le sujet, sans le doubler,
coupé avec « … » pour tenir en 200 caractères (L130 : un sujet de 197 caractères ou plus faisait
refuser la réponse). Un rôle
inconnu ne retire rien. La page d'écriture affiche alors ce seul destinataire, sans liste ; le
serveur décide : un élève de test est refusé (L84), même s'il a écrit au prof, qui voit alors
« Répondre » mais reçoit un refus ; une réponse à un message ni envoyé ni reçu est refusée par
« Vous ne pouvez pas répondre à ce message. » (L127, L131). Les refus de la base ne sont jamais
rendus tels quels par `send/` : 403 (destinataire non permis), 400 (classe sans élève actif,
code `P0002`), 500 sans le message technique. Tests : `src/lib/utils/message-reply.test.ts`,
`send.test.ts`, bloc « comptes sans nom complet » de `e2e/verifs/messagerie.spec.ts`.

### Modération et signalements (chat)

La modération porte sur la table `messages` **du chat**, pas sur `private_messages`.

- Pages prof : `src/routes/(protected)/dashboard/teacher/moderation/` — la racine redirige vers
  `avertissements/` ; `gestion/` charge restrictions actives, journal (`moderation_logs`),
  signalements (`get_reports_for_moderation`) et le compteur `get_pending_reports_count`
  (aussi lu par `+layout.server.ts` pour le badge). Lien de menu : `src/lib/config/dashboard-nav.ts`.
  Une lecture des signalements en échec ne ressemble pas à « aucun signalement » : `load` rend
  `reportsLoadFailed` et la page affiche une alerte à la place de la liste ; un compteur
  illisible vaut `null` (pastille « ? », nommée « Nombre de signalements inconnu », et une
  alerte), jamais 0. Restrictions et journal en échec
  lèvent un 500.
- Composants : `src/lib/components/moderation/` — `MessageReportsTable` → `ReviewReportDialog`
  (→ `RestrictUserDialog`) ; `ReviewReportDialog` montre le message signalé et son contexte
  par `ReportedMessageContent`, **comme le destinataire l'a vu** : même chemin que le chat
  (`tipTapToMarkdown` → `MarkdownRenderer` en rendu restreint), formules et images comprises
  (écart T36, décision de David du 2026-11-28) ; `plain_text` n'en retient ni formule, ni
  légende, ni bloc, il ne sert plus que de repli à un contenu qui n'est pas un document. Le
  marquage et la recherche lisent toujours `plain_text`. Sous le message signalé, et sous lui
  **seulement**, `ReportedMessageAttachments` liste ses pièces jointes (nom, taille), comme le
  chat les montrait au destinataire ; jamais celles des messages de contexte (écart L143,
  décision de David du 2026-12-05). La liste (`MessageReportsTable`) en
  garde un aperçu de 60 caractères ; `ActiveRestrictionsTable`, `ModerationLogsTable` ;
  `DeleteMessageDialog` et `RestrictedUserBanner` servent dans le chat (`ChatMessageList`,
  `ChatWindow`). « Supprimer » n'y est proposé que là où la route l'accepte : à l'admin partout, au
  prof sur ses messages et ceux d'un élève (`canDeleteMessage`, d'après `chatStore.staffIds` ;
  personnel inconnu : sur les siens seulement).
- API : `src/routes/api/moderation/` —
  - `reports/[id]/` (PUT) → RPC `review_report` (statut `reviewed` / `dismissed` / `actioned`,
    option de suppression du message : le prof ne supprime qu'un message d'élève, l'admin tout ;
    refus = 403, rien d'écrit) ;
  - `restrict-user/` (POST) → insert `user_restrictions` (`mute` / `timeout` / `ban`, portée
    `global` ou `conversation`) puis `log_moderation_action` ;
  - `unrestrict-user/` (DELETE, corps `{ restrictionId }`) → delete `user_restrictions` ; un prof ne lève que ses propres
    restrictions, l'admin toutes ;
  - `messages/[id]/` (DELETE) → `messages.deleted_at` posé par le client service, après
    contrôle ; `messages/[id]/context/` → `get_message_context_for_moderation` (message
    **signalé** seulement, 403 sinon ; 50 messages précédents au plus, bornés en base), plus
    `reported_attachments` : les pièces jointes du message signalé, sans lien ;
  - `messages/[id]/attachments/[attachmentId]/` (GET, prof ou admin) → 303 vers un lien signé
    d'une heure (`no-store`, `no-referrer`), sinon 404 muet. Le bucket `chat-attachments` ne
    signe qu'aux participants de la conversation, et le modérateur n'en est pas : la décision
    vit dans `src/lib/server/moderation-attachments.ts` (client service) — message signalé
    (une ligne `message_reports`), pièce jointe de ce message, chemin de la forme
    `<conversation du message>/<uuid>/<nom>`. Preuve :
    `tests/integration/signalement-pieces-jointes-chat.test.ts`.
- Le signalement lui-même part du chat : `src/routes/api/chat/reports/+server.ts` → RPC
  `report_message` (motifs `spam`, `harassment`, `inappropriate`, `other`).
- Validation : `src/lib/server/validation/moderation.ts` (motif 5-500 caractères ; portée
  `global` ⇔ `scopeId` nul).

### Avertissements

- Page prof : `src/routes/(protected)/dashboard/teacher/moderation/avertissements/+page.svelte`
  (l'ancienne adresse `/dashboard/teacher/warnings` est redirigée en 308 par `redirectHandle`,
  `src/lib/server/redirectHandle.ts`, branché dans `src/hooks.server.ts`).
- Serveur : `src/lib/server/warnings.ts` — `getCurrentAcademicPeriod`, `getActiveSchoolYear`,
  `getSchoolYearPeriods` (lus aussi par `dashboard/teacher/+layout.server.ts`),
  `getClassWarnings`, `addWarningsBulk`, `removeWarningsBulk`. Un échec de la base y lève
  un 500 au message français, le détail part au journal (`throwServerError`, écart L42).
- API prof (`requireRoles(['teacher','admin'])`) : `src/routes/api/warnings/bulk/`
  (`add_warnings_bulk`, un ajout ou plusieurs), `warnings/remove-bulk/` (`remove_warnings_bulk`,
  contexte `teacher` ou `vip_card`), `classes/[classId]/warnings/` (lecture par classe).
- API élève : `src/routes/api/student/warnings/[periodId]/` — ses avertissements de la période.
  Affichés par `src/lib/components/RewardsBlock.svelte` (tableau de bord élève).
- Types : `src/lib/types/warnings.ts` (`WarningType`, `WARNING_TYPE_LABELS`) ; validation
  `src/lib/server/validation/warnings.ts` (1 à 20 types par geste).

### Notifications

- Serveur : `src/lib/server/notifications.ts` — `createNotification` (prof/admin, client du
  compte), `insertSystemNotification` (seul chemin des notifications système, client service),
  `createSystemNotification`, `getUnreadNotifications`, `getUnreadCount`, `markAsRead`,
  `markAllAsRead`, `deleteNotification` (masquage), `getCreatedNotifications`,
  `notifyAdminsOfPendingUser`, `notifyAdminsOfNewBugReport`.
- Notifications automatiques : `src/lib/server/auto-notifications.ts`. Quatre fonctions ont un
  appelant : `notifyNewAssessment` (évaluation affectée : une notification pour les classes, une par
  élève choisi), `notifySeriesGiven` (série donnée : une par élève ; **jamais une notification pour
  plusieurs élèves choisis**, le destinataire lit toute sa ligne, `target_user_ids` compris) et
  `notifyErrorReportValidated` / `notifyErrorReportRejected` (signalements d'erreur de fiche :
  numéro de l'exercice dans la copie de l'élève, « 3+ » dans une déclinaison, ou aucun numéro s'il
  est inconnu, et lien
  « Voir l'exercice » vers `/dashboard/student/worksheets/<affectation>#exercice-<id>`, voir
  [fiches-et-pdf.md](fiches-et-pdf.md)).
  Le marché écrit les siennes via `src/lib/server/marketplace/notifications.ts`.
- **Bilan quotidien** : écrit en base par `run_daily_summaries` (pg_cron, chaque heure), à 18 h
  dans le fuseau de l'école, le lendemain d'un jour où la classe a cours (`class_schedules`).
  Seul l'élève actif, hors compte de test, dont les gidouilles, bonus, cartes VIP ou
  avertissements ont changé la veille le reçoit (un avertissement retiré le jour même ne compte pas) ; une ligne `daily_summaries` par élève, classe et
  jour, donc pas de doublon si la tâche est relancée. Les chiffres sont dans `metadata`, la page
  les met en phrases (`formatDailySummaryFromMetadata`, gidouilles à la virgule) ; `message` n'est
  qu'un titre de repli. Une panne laisse une ligne « failed » dans `background_job_runs`, lue par
  la page admin des tâches (la fonction ne relève pas l'erreur : `cron.job_run_details` reste
  « succeeded »). Tests : `tests/integration/bilan-quotidien.test.ts`. _Vérifié le 2026-12-24._
- API : `src/routes/api/notifications/` — `unread/`, `unread-count/`, `mark-read/`,
  `mark-all-read/`. Store `src/lib/stores/notifications.svelte.ts` (`notificationStore`) ;
  le temps réel passe par `notificationsRealtime` ([realtime.md](realtime.md)).
- Affichage : `src/lib/components/notifications/NotificationBanner.svelte` et
  `NotificationDropdown.svelte` (montés par `src/routes/(protected)/dashboard/+layout.svelte`) ;
  au téléphone, le bandeau passe les flèches et le lien sous le texte et ne montre que la croix
  (« Fermer », qui marque comme lue ; « Marquer comme lue » paraît dès 768 px) ;
  page `src/routes/(protected)/dashboard/notifications/+page.svelte` (message rendu par
  `{@html}` après `sanitizeNotificationHtml` de `src/lib/utils/sanitize-notification.ts`,
  résumé quotidien par `src/lib/utils/notification-formatters.ts`). Le clic sur une
  notification suit son `action_url` par `gotoNotification`
  (`src/lib/navigation/goto-notification.ts`) : `goto`, et chargement complet de la page si
  SvelteKit refuse l'adresse (route renommée depuis l'envoi, la page ou la 404 s'affiche) ;
  seuls les chemins du site (`/…`, jamais `//…`) sont suivis.
- Envoi manuel : `src/routes/(protected)/dashboard/teacher/notifications/` et
  `dashboard/admin/notifications/` (form actions, `createNotificationSchema`, limite de débit).
- Types : `src/lib/types/notification.ts` (`NotificationType` = les quatre sortes de
  `notifications_type_check` : `info`, `alert`, `announcement`, `reminder`) ; validation
  `src/lib/server/validation/notifications.ts`.
- Ordre des non lues (`getUnreadNotifications`) : urgentes, importantes, normales, puis la plus
  récente d'abord ; tri en mémoire sur toute la liste avant la pagination (la colonne texte
  triée en SQL rangeait « important » après « normal », V107).

### Modèles de messages

- **Plus aucun code** : les modèles de message ne servaient à aucun envoi (la page d'écriture
  d'un message ne les lit pas). La page du prof a été retirée le 2026-11-25 (écarts E58 à E60),
  puis le reste le 2026-11-26 : pages admin (`dashboard/admin/message-templates/`), routes
  `api/messages/templates/`, store, moteur de variables (`templateEngine`, `advancedEngine`, `templateVariables`), composants
  `FiltersHelp` et `VariableAutocomplete`, types et validation.
- **Plus rien en base** : la table `message_templates`, ses quatre tables liées (versions,
  usages, journal, favoris) et leurs huit fonctions ont été supprimées par
  `20261126224009_suppression_modeles_de_message.sql` (écart M60 ; 0 ligne en prod le
  2026-11-26). La suppression de compte (`delete_user_account`) n'efface donc plus rien dans
  `template_audit_log`. Garde : `tests/integration/suppression-modeles-de-message.test.ts`.

### Amitiés

- Composants : `src/lib/components/AddFriend.svelte`, `FriendRequests.svelte`,
  `FriendsList.svelte`, `OnlineStatus.svelte`. Les trois premiers passent par `friendsManager`
  (`OnlineStatus` n'affiche que l'état qu'on lui donne)
  (`src/lib/stores/friends.svelte.ts`, décrit par [realtime.md](realtime.md)) ; la page est
  `src/routes/(protected)/dashboard/friends/`.
- Outil de modération : `src/routes/(protected)/dashboard/admin/friendships/` (liste et
  suppression d'une amitié). Ouvert au prof sans élévation (`TEACHER_ALLOWED_PREFIXES` de
  `src/routes/(protected)/dashboard/admin/+layout.server.ts`).

### Hors sujet malgré le nom

- **« Aujourd'hui »** (chantier `aujourd-hui`, PR 1), encadré `TodayCard` en tête de « Mon
  travail » : `getStudentToday` (`src/lib/server/student-today.ts`) lit, aux droits de l'élève, le
  calendrier de chacune de ses classes actives (`getClassSessionCalendar` : emploi du temps et
  vacances de son école) et s'il a des cartes à revoir (paquets de chapitre `toReview`, paquets à lui
  `due_count`), puis la règle pure `buildToday` (`src/lib/utils/student-today.ts`) range la boîte
  déjà construite : travaux en retard d'abord, puis dus au plus tard au **prochain cours de leur
  classe** (premier jour de cours après aujourd'hui, à Paris, vacances retirées) ; sans classe ou
  sans emploi du temps, dus aujourd'hui ou demain ; 3 au plus (`TODAY_MAX_ITEMS`), puis « Et N
  autres » ; ligne « Réviser quelques cartes » **sans nombre ni durée** (D54, David le 2026-12-15) ; rien d'urgent → « Tu
  peux t'avancer » et le premier travail suivant ; toutes les classes en vacances (l'été compris : l'école a une année finie depuis moins de 100 jours
  (`SUMMER_MAX_DAYS`) et aucune en cours, `betweenSchoolYears` ; sans école ou sans année saisie, jamais) → « Pendant les
  vacances », révisions et automatismes seuls. Une lecture en échec retire sa seule ligne. Rien d'assigné et rien à
  réviser : l'encadré ne s'affiche pas. **Automatismes du jour** (PR 2, David les 2026-12-15 et
  2026-12-16) : élève d'une classe de 1re (`1_GEN`, `1_SPE`, `1_TECHNO`, `AUTOMATISMES_GRADES` de
  `src/lib/utils/daily-automatismes.ts`) → ligne « Automatismes du jour », sans nombre : 5 modèles
  publiés (cartes de cours exclues) de 5 points ⚡ différents du niveau (`curriculum_point_automatismes`),
  vus en classe ou non, tirés avec une graine du jour (FNV-1a de « élève:jour de Paris »), donc les
  mêmes toute la journée ; lien en Saisie (`/automaths/test?…&mode=typing&graine=…&depuis=mon-travail`,
  « Quitter » ramène à « Mon travail »). La ligne disparaît quand chacun des 5 modèles a une trace
  (`skill_attempts`) du jour de Paris. Lot de liens au plafond PostgREST (1000) → ligne retirée plutôt
  que série tronquée. _Vérifié le 2026-12-16._
- `src/lib/server/student-inbox.ts` (`getStudentWorkInbox`) est la **boîte de travail** de
  l'élève : évaluations, exercices, fiches, Python, exercices Blocs et séries données à faire, rangés en cinq sections
  (`late`, `thisWeek`, `later`, `noDeadline`, `doneRecently`). Une affectation d'exercice
  `public` n'y figure pas (elle n'ouvre rien, cf. [exercices.md](exercices.md)). Seules les fiches,
  les exercices Blocs et les exercices donnés à l'élève **lui-même** y entrent : une distribution ou
  une affectation à la classe ouvre le contenu sans le mettre dans « Mon travail » (ADR 0053, Q13 ;
  Blocs : mon-travail PR 4, `fetchBlocklyItems` ; exercices : PR 8, Q36, `fetchExerciseItems` ne lit
  que les affectations `student` à son nom ; exercices Python : PR 9, `fetchPythonItems` de même,
  « fait » = premier essai réussi, Q39 ; séries : `fetchSeriesItems`, « fait » = un passage terminé, même
  avec des erreurs, carte « 6 sur 10 » et « Refaire », cf. [evaluations.md](evaluations.md#donner-une-série-à-des-élèves)). Une fiche est « faite » quand l'élève a positionné
  tous les exercices de **sa** copie : version et déclinaison de son groupe
  (`fetchStudentCopies` de `journal-homework-worksheets.ts`,
  [ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md)). Les **travaux à faire du cahier
  de texte** y arrivent aussi (source `homework`, [ADR 0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md)) :
  dès la date de leur séance, publiée ou non ; échéance = fin du jour (UTC) ; « en retard » 7 jours
  (`HOMEWORK_LATE_ARCHIVE_MS`) ; sans échéance gardée `NO_DEADLINE_KEEP_DAYS` (14, décision de David du 2026-12-10)
  après la séance ; carte `HomeworkItemCard` (texte rendu, classe, case `MyCheckbox` « Fait »,
  pas de lien vers la séance), coche par `POST /api/student/journal-homework/done`. Une fiche citée
  par la ligne (`citedWorksheets` de l'élément, `readStudentHomeworkWorksheets`) mène à la
  distribution retenue, ou reste du texte avec « Pas encore ouverte par ton professeur » ; de même
  un exercice Blocs cité (`citedBlocks` de l'élément, `readStudentHomeworkBlocks` ; ouvert =
  affecté à la classe de la ligne ou à l'élève, sinon « Pas encore ouvert par ton professeur ») ;
  `HomeworkItemCard` y affiche le badge « Réussi » ou « k / n exercices Blocs réussis » ; ligne qui
  ne fait que citer (fiches, exercices Blocs, contrôles, exercices) → « fait » automatique, sans case ; ligne mixte → case et avancement.
  Un contrôle cité (`citedAssessments`, `readStudentHomeworkAssessments` de `journal-homework-assessments.ts`) est
  « donné » quand une assignation à la classe de la ligne ou à l'élève est lisible sous sa RLS (publié ou archivé,
  jamais brouillon), sinon texte et « Pas encore donné par ton professeur » ; « fait » = au moins une tentative
  terminée ; lien = celui de la carte du contrôle (résultats s'il est fini et sans reprise, sinon la passation).
  **Une seule carte** : une ligne qui ne fait que citer des contrôles tous donnés, publiés et **datés** n'a pas de
  carte à part (la carte du contrôle, avec son échéance, suffit) ; un contrôle sans date limite laisse la carte de la
  ligne, avec sa date (PR 7) ; un contrôle donné à la classe reste dans « Mon travail » (à la
  différence des fiches, des Blocs et des exercices). Un exercice cité (`citedExercises`,
  `readStudentHomeworkExercises` de `journal-homework-exercises.ts`, mon-travail PR 8) est ouvert
  quand `student_has_exercise_access(exercice, élève)` le dit, sinon texte et « Pas encore ouvert
  par ton professeur » ; « fait » = marqué « complété » par l'élève ; badge « Exercice fait » ou
  « k / n exercices faits ». Un exercice Python cité (`citedPython`, `readStudentHomeworkPython` de
  `journal-homework-python.ts`, mon-travail PR 9) est ouvert quand l'élève le lit sous sa RLS
  (public, ou donné), sinon texte et « Pas encore ouvert par ton professeur » ; « fait » = un essai
  réussi ; badge « Exercice Python réussi » ou « k / n exercices Python réussis ». Une série citée
  (`citedSeries`, `readStudentHomeworkSeries` de `journal-homework-series.ts`, mon-travail PR 10)
  se lance toujours ; « fait » = chaque modèle réussi depuis la séance ; badge « k / n modèles
  faits » ou « Série faite » ; série introuvable : « Série introuvable » et la case revient. Une
  construction citée (`citedConstructions`, `readStudentHomeworkConstructions` de
  `journal-homework-constructions.ts`, mon-travail PR 11) n'est pas suivie : la case reste ;
  publiée = lien, brouillon ou effacée = titre inerte et « Pas encore disponible »
  (détail : [cours-et-chapitres.md](cours-et-chapitres.md)). Rien à voir avec les messages.
  Composants `src/lib/components/student-inbox/` ; appelée par
  `src/routes/(protected)/dashboard/+page.server.ts` et `dashboard/student/work/+page.server.ts`.
- `src/lib/stores/hashtags.svelte.ts` alimente l'extension `#` de l'éditeur riche
  (`src/lib/components/rich-text/editor-config.ts`). Taper `@` n'y propose personne : la liste
  n'avait que des personnes inventées (V106, retirée le 2026-11-28) ; le nœud `mention` affiche
  seulement les mentions déjà écrites.

_Vérifié le 2026-12-13._

## Invariants

### Qui peut écrire à qui (messages privés)

1. **Élève → prof seulement ; prof → élèves seulement ; admin → tout le monde.** Tenu par
   `validate_message_recipients` (migration `20260618093000_option_b_unification_remove_inter_teacher_sharing.sql`,
   dernière définition `20261128161241`),
   appelée dans `send_private_message`. Le prof n'écrit pas à un élève de test, que sa liste ne
   propose pas non plus (`20261128161241`, L84). Un destinataire en double ne compte qu'une fois
   (même migration et `sendMessageSchema`, L134). Hors envoi à une classe, le message ne porte ni
   `is_group_message` ni `class_id` (L132). Un élève hors-classe peut écrire au prof (ADR 0002).
   Test : `tests/integration/option-b-messaging.test.ts` (« student -> another student stays
   forbidden »).
2. **On n'envoie qu'en son nom.** `send_private_message` refuse un `p_sender_id` différent de
   `auth.uid()` (hors admin) — `20260902091000_security_rpc_caller_guards.sql`. Même garde sur
   `get_allowed_recipients` et `search_private_messages`. **On ne répond qu'à un message qu'on a
   envoyé ou reçu** : un autre `p_parent_message_id` est refusé en `42501` (`20261128161241`,
   L127 / L131 ; avant, une réponse s'accrochait au fil d'un autre). Tests :
   `tests/integration/messagerie-ecarts-lot.test.ts`.
3. **Un message de groupe** ne part que du prof ou de l'admin, vers une classe active
   (`validate_class_message_recipients`) ; la fonction remplace les destinataires par les élèves
   de la classe (`get_students_in_class` : membres actifs d'une classe active). Une classe sans
   élève actif est refusée, aucun message n'est créé (`20261126132310`, V132). Tests :
   `tests/integration/message-group-recipients.test.ts`,
   `tests/integration/messagerie-noms-et-classe.test.ts`.
4. **Un fil ne montre que ses propres messages** : `get_message_thread` filtre sur
   expéditeur ou destinataire (`20260902102000_security_message_thread_filter.sql`, finding
   H12 : la réponse privée d'un élève fuitait vers ses camarades). Test :
   `tests/integration/security-message-thread.test.ts`. Un message que son destinataire a
   supprimé (`message_inbox.deleted`) ne lui est plus ouvert, ni par `get_message_details` ni
   dans le fil ; l'expéditeur garde son exemplaire (`20261128161241`, L133). À l'inverse, un
   message que son expéditeur a supprimé (`deleted_by_sender`) ne quitte que ses envoyés et son
   fil : le destinataire le garde dans sa boîte et dans le fil, réponses comprises (décision de
   David, 2026-12-04, `20261204224351`, L128 ; avant, il disparaissait chez le destinataire, qui
   le comptait encore comme non lu). L'admin, qui lit tout le fil, y voit aussi ces messages,
   sans marque de suppression. Test : `tests/integration/messagerie-ecarts-lot-2.test.ts`.
   4 bis. **Un élève ne lit pas l'identité des autres destinataires** (décision de David,
   2026-11-26) : `get_message_details` ne rend la liste complète des destinataires qu'à
   l'expéditeur du message et aux comptes prof ou admin ; tout autre destinataire n'y lit que sa
   propre ligne, avec le nombre de destinataires (`20261126132310`). La page écrit « et N autres
   destinataires ». Test : `tests/integration/messagerie-noms-et-classe.test.ts`.
5. **On n'agit que sur sa boîte** : `update_message_status`, `move_message_to_folder`,
   `toggle_message_star`, `mark_message_as_read` refusent un autre `p_user_id`
   (`20261003190000_rpc_lot3_compte_autrui.sql`).
6. **Élève en lecture seule** : le trigger `guard_read_only_author_trg` refuse l'INSERT dans
   `private_messages` (et dans `messages` du chat) quand l'auteur n'a pas l'accès complet
   (`20261014110000_lecture_seule_garde_base.sql`). Test :
   `tests/integration/lecture-seule-garde-base.test.ts`.
7. **Un message envoyé ne se réécrit plus** (décision de David, 2026-10-13) : `anon` et
   `authenticated` n'ont plus le droit UPDATE sur `private_messages`, sauf la colonne
   `deleted_by_sender` (« retirer de mes envoyés »). La policy « Senders can edit their
   messages » reste le filtre « mes messages » ; une autre colonne est refusée en `42501`
   (`20261016101500_messages_prives_non_modifiables.sql`). Test :
   `tests/integration/messages-prives-non-modifiables.test.ts`.
8. **Une ligne de boîte de réception ne se détourne pas** (décision de David, 2026-10-13) :
   sur `message_inbox`, le destinataire ne change que ses marques. En direct, seulement `read_at`
   et `deleted` ; statut, dossier et étoile passent par `update_message_status`,
   `move_message_to_folder` et `toggle_message_star`. Changer `message_id` aurait ouvert la
   lecture du message d'un autre, la policy SELECT de `private_messages` passant par
   `message_inbox` (`20261016101600_boite_reception_non_detournable.sql`). Test :
   `tests/integration/boite-reception-non-detournable.test.ts`.

### Frontière d'école

- **Amitié** : la policy d'INSERT de `friendships` exige `same_school(addressee_id)` et
  `status = 'pending'` ; le trigger `friendships_freeze_parties` interdit de réécrire
  `requester_id` / `addressee_id` (`20260915480000_amities_non_forgeables.sql`). On ne se
  déclare donc pas ami tout seul, ni avec un élève d'une autre école. Test :
  `tests/integration/amities-non-forgeables.test.ts`.
- Prof et admin lisent et suppriment toutes les amitiés (`is_teacher_or_admin()`,
  `20260915560000_suppression_amities_admin.sql`).
- Les messages privés ne touchent pas la frontière : un élève n'écrit qu'au prof.

### Grossièretés

- Le seul filtre actif est en base, sur le **chat** : le trigger `process_message_content` de
  `messages` appelle `check_profanity_simple` et pose `is_flagged` + `flag_reason`. Il **marque**,
  il ne bloque pas. `ChatMessageList` affiche « Ce message a été signalé automatiquement ».
- La liste (migration `20261124230639`, relue par David le 2026-11-25) compte environ 125 mots et
  expressions : gros mots, propos sexistes ou sexuels, racistes, homophobes, moqueries sur le
  physique ou le handicap, menaces et incitations à se faire du mal. Le mot est cherché **en
  entier**, sans tenir compte des majuscules, des accents, de la ponctuation ni d'un « s » final :
  « con » marque « t'es trop CON », pas « content ». Changer la liste = une migration qui
  redéfinit la fonction. Un accent saisi en deux caractères, une lettre de pleine chasse ou un
  caractère invisible glissé dans le mot ne le cachent pas (forme NFKD, puis retrait des accents
  et des caractères invisibles). Limites : une faute voulue (« c0nnard », « meeerde ») ou une
  lettre d'un autre alphabet qui ressemble à la nôtre passe ; les messages envoyés avant la migration ne sont pas relus.
- **La marque ne se maquille pas.** Le trigger joue à l'envoi et sur **tout** `UPDATE` de
  `messages`. `plain_text` est toujours recalculé depuis `content`, pour tout le monde. Un élève
  n'écrit ni `is_flagged` ni `flag_reason` : à l'envoi elles viennent de la détection ; ensuite
  une marque posée reste (ses valeurs sont écrasées, sans erreur). Prof, admin
  et serveur (pas d'utilisateur connecté) écrivent la marque à la main. La détection ne rejoue
  que si le contenu change, donc seulement quand le serveur réécrit un message : retirer une
  marque à la main tient. Test : `tests/integration/messages-marque-non-maquillable.test.ts`.
- **Un message envoyé ne se réécrit pas.** Aucun compte connecté (élève, prof, admin) ne change
  le contenu, le texte (`plain_text`), la date d'envoi, la date de modification ni l'auteur d'un
  message du chat : le trigger `guard_message_reecriture_trg` refuse (`42501`, « Un message
  envoye ne se reecrit pas »). Décision de David du 2026-11-25, comme pour les messages privés ;
  l'application n'a pas de bouton « modifier ». Sans lui, un élève remplaçait l'insulte de son
  message marqué par un texte propre, que le prof lisait à la place dans l'onglet « Messages
  marqués », ou antidatait le message pour le sortir de l'onglet ; le prof pouvait réécrire le
  message d'un élève du chat de sa classe. C'est une **liste blanche** : un compte connecté ne
  change que `deleted_at` (supprimer), `is_reported` (signaler, et un signalement posé ne se
  retire pas), `is_flagged` et `flag_reason` (la marque, règle ci-dessus) ; une colonne ajoutée
  plus tard est refusée tant qu'elle n'est pas dans la liste. Renvoyer une valeur identique
  n'est pas une réécriture. Le serveur (pas d'utilisateur connecté) garde la main.
  Test : `tests/integration/messages-chat-non-reecrits.test.ts`.
- **Un compte connecté ne choisit pas la date de son message.** À l'envoi, le trigger
  `guard_message_envoi_trg` force la date d'envoi à maintenant et vide la date de modification
  et la date de suppression, sans erreur : le message part. Sans lui, un élève envoyait par
  l'API un message daté d'il y a quatre ans (hors de l'onglet du prof, effacé par la purge de
  conservation) ou de 2099 (en tête de l'onglet pour toujours). L'application n'envoie aucune
  de ces dates. Le serveur garde la main. Même fichier de tests, § « à l'envoi ».
- **Un message trop lourd ne part pas.** Le chat écrit directement dans `messages`, sans borne
  côté site ; le trigger `guard_message_taille_trg` refuse à l'envoi, pour un compte connecté,
  un contenu de plus de 200 000 caractères (JSON écrit par la base), erreur `22001` « message
  trop long », que le store du chat dit à l'élève (toast « Message trop long »). Borne à
  l'envoi seulement, pas une contrainte CHECK : trois messages de janvier 2026, plus lourds
  (images rangées dans le message avant les pièces jointes), restent et se suppriment toujours.
  Test : `tests/integration/messages-taille-a-l-envoi.test.ts` (écart L124).
- **Un message ne change pas de conversation.** Aucun compte connecté (élève, prof, admin) ne
  modifie `conversation_id` d'un message : le trigger `guard_message_conversation_trg` refuse
  (`42501`). Sans lui, un élève sortait son message marqué de l'onglet du prof en le déplaçant
  vers une conversation avec un adulte. Le serveur (pas d'utilisateur connecté) garde la main.
  Test : `tests/integration/messages-conversation-non-modifiable.test.ts`.
- **Une participation ne change pas de conversation.** Aucun compte connecté (élève, prof, admin)
  ne modifie `conversation_id` d'une ligne de `conversation_participants` : le trigger
  `guard_participation_conversation_trg` refuse (`42501`). Sans lui, un élève qui connaissait
  l'identifiant d'une conversation entre deux autres élèves y déplaçait sa participation et en
  lisait les messages. Archiver, mettre en sourdine et marquer comme lu restent possibles. Le
  serveur (pas d'utilisateur connecté) garde la main.
  Test : `tests/integration/participation-conversation-non-modifiable.test.ts`.
- Aucun filtre sur `private_messages`, ni sur les notifications.
- L'ancien filtre côté serveur (`profanity-filter.ts`, jamais branché) a été retiré le 2026-10-13.

### Ce que voit et fait le prof (ou l'admin)

- Signalements : tous, via `get_reports_for_moderation` (`is_teacher_or_admin()`), triés
  `pending` d'abord. Il ouvre les pièces jointes du message signalé, pas celles du contexte
  (L143).
- Messages marqués automatiquement : onglet « Messages marqués » de `gestion/`
  (`FlaggedMessagesList.svelte`), 100 plus récents, lecture seule, **prof seulement** : l'admin
  reçoit un 403 du layout de `dashboard/teacher/moderation/` (gardé par David le 2026-11-25 ; la
  branche de lecture admin, morte, est retirée, M59). Lecture (`loadFlaggedMessages` dans
  `+page.server.ts`) :
  - fonction `get_flagged_messages_for_teacher` (`SECURITY DEFINER`, réservée au rôle
    `teacher` : élève, admin et visiteur refusés en `42501`). Décision de David du 2026-11-25.
    Elle rend les messages `is_flagged`, **et eux seuls**, de ses conversations, des chats de
    groupe et des **conversations à deux entre deux élèves** (en classe ou hors-classe) : texte,
    date, raison, nom de l'auteur ; jamais les messages non marqués de la conversation ni le nom
    de l'autre élève. ⚠️ Mais elle rend l'`id` de chaque message, et `GET
/api/moderation/messages/[id]/context` (`get_message_context_for_moderation`) ne rend le fil
    que d'un message **signalé** (une ligne de `message_reports`) : un message seulement marqué
    `is_flagged` est refusé (403). Décision de David du 2026-12-13 (écart T39,
    `20261213092758`) ; avant, toute conversation se lisait au-delà de ses messages marqués. Un
    identifiant inconnu rend le même refus. Un signalement ne se réécrit pas (trigger
    `guard_message_report_immutable` : message, auteur, motif, détails et date figés ; seuls le
    statut et les champs de traitement changent), sinon le prof le ferait pointer sur n'importe quel
    message. Elle rend aussi les messages marqués **supprimés**, texte compris, avec
    `deleted_by_moderation` (une suppression tracée dans `moderation_logs`) : l'onglet écrit
    « supprimé par la modération » quand elle est tracée, « supprimé » seul sinon. Faux ne veut
    pas dire « par l'élève » : `review_report` (suppression depuis un signalement) et
    `soft_delete_message` ne tracent rien, et il n'y a pas de colonne `deleted_by`. Une conversation à deux où l'un
    des deux n'est pas un élève reste fermée. Un élève qui **quitte** la conversation (possible
    par l'API) ne cache pas son message : une conversation non groupe à moins de deux
    participants reste lue si l'auteur du message est un élève et qu'aucun participant restant
    n'est autre chose qu'un élève. La lecture directe de `messages` et de `conversations` par
    le prof ou l'admin ne rend ni ces conversations ni les messages supprimés : les policies
    SELECT ne leur ouvrent, hors participation, que les chats de groupe (décision de David du
    2026-12-13, écart T41, `20261213112931` ; avant, elles nommaient les conversations à deux
    entre élèves de classe, branche que la RLS de `conversation_participants` rendait déjà
    morte). Tests : `tests/integration/messages-marques-prof.test.ts`,
    `tests/integration/ecarts-rgpd-acces-messages.test.ts`.

  Une lecture en échec rend `flaggedMessagesLoadFailed` et une alerte, jamais « aucun message ».
  Pas de lien direct vers la conversation, pas d'état « traité ».

- Restrictions : la page `gestion/` ne liste que celles qu'**il** a posées (`restricted_by`).
  Un prof ne restreint qu'un élève (contrôle de rôle dans `restrict-user/`).
- **Une restriction bloque l'écriture dans le chat** : la policy « Users can send messages to
  their conversations » de `messages` refuse l'INSERT si une restriction `global` ou de la
  conversation n'a pas expiré. Les trois types (`mute`, `timeout`, `ban`) ont le même effet
  en base. `ChatWindow` lit la restriction pour afficher `RestrictedUserBanner`.
- Suppression d'un message du chat par `DELETE /api/moderation/messages/[id]` : admin partout ;
  prof seulement s'il participe à la conversation (une conversation à deux entre élèves ne
  s'ouvre à lui que par un signalement, T41) ; le prof ne supprime qu'un message d'élève ou le
  sien, jamais celui de l'admin ni un message sans auteur (T42, 2026-12-13). Même règle dans
  `soft_delete_message` (créateur d'un chat de groupe ; un message sans auteur ou inexistant y
  est refusé, la garde `!=` laissait avant n'importe quel compte supprimer un message sans
  auteur) et dans la policy UPDATE « Teachers can delete messages in their class chats », qui
  ne sert qu'à la marque : par un UPDATE direct personne ne remplit `deleted_at` (la nouvelle
  ligne ne passe plus la policy SELECT). Chaque suppression par la route est tracée par `log_moderation_action`
  (`moderation_logs` ; une trace en échec est journalisée, la suppression reste). `review_report`
  avec suppression : le prof ne supprime qu'un message signalé écrit par un élève, l'admin tout
  (T39, `20261213092758`) ; le refus ne marque pas le signalement traité.
- Messages privés : la policy « Teachers can view messages for moderation » laisse le prof lire
  tout message impliquant un élève (`can_moderate_message`) ; l'admin lit tout.
- Avertissements : seuls prof et admin écrivent (RPC SECURITY DEFINER gardées par
  `is_class_teacher`, 20 avertissements actifs au plus par élève, classe et période), et
  seulement pour un élève inscrit dans la classe (adhésion active : fonctions et policy
  d'insertion, `20261128163026_avertissement_adhesion_active_compteur_lien_parent.sql`, L82). L'élève
  ne lit que les siens, non supprimés (policy « Students can view their own active warnings »).

### Notifications

- **Notification système = serveur seul.** Policy d'INSERT système réservée à `service_role`
  (`20261001140000_notifications_systeme_reservees_au_serveur.sql`) ; `insertSystemNotification`
  impose `is_system = true` et `created_by = null`. Test :
  `tests/integration/notifications-systeme-serveur.test.ts`.
- **Notification d'un compte = à son nom, figée après envoi** (seul `deleted_at` bouge) :
  trigger `guard_notification_authorship_trg` (`20261001220000_securite_points_mineurs.sql`, Q77).
- **Un prof ne cible que des classes ou des comptes élèves**, hors-classe compris (D37,
  `20261205144955` ; un prof, un admin ou un identifiant inconnu sont refusés), jamais `all` ni
  `role` (`createNotification`, et policy « Teachers can create notifications for their
  classes » pour l'insertion directe). La page d'envoi propose la rubrique « Non assignés » en
  ciblage par élève (`getUnassignedStudents`). Test : `tests/integration/ecarts-messagerie.test.ts`.
- **Élève archivé** : ne voit plus les notifications de la classe quittée
  (`20260912200000_archived_members_lose_class_notifications.sql`, test
  `tests/integration/archived-member-class-notifications.test.ts`).
- **Vocabulaire des cibles** : `all`, `role`, `classes`, `users` — contrainte
  `notifications_target_type_check` ; test `tests/integration/notification-target-vocabulary.test.ts`.

### Nettoyage HTML

- Toute notification passe par `sanitizeNotificationHtml` (`src/lib/server/sanitization.ts`)
  avant l'écriture, et de nouveau côté client avant `{@html}`. Configuration partagée
  `NOTIFICATION_SANITIZE_CONFIG` (voir [editeur-riche.md](editeur-riche.md)).
- `notifications.ts` importe `sanitization.ts` **à l'écriture seulement** (`sanitizeMessage`) :
  il tire jsdom (~650 modules), et `hooks.server.ts` importe `notifications` via
  `errorMonitoring`. Test : `notifications-chargement-paresseux.test.ts`.
- `auto-notifications.ts` échappe (`escapeHtml`) les textes saisis avant de les insérer dans
  le gabarit.
- Bannière et menu déroulant n'affichent que `title` et `action_label` en texte, sans `{@html}`.

### RLS et écritures vérifiées

- `deleteNotification` masque par le client service et vérifie qu'**une** ligne a bougé
  (`.select('id')`). Même chose pour `DELETE /api/moderation/messages/[id]` et l'action
  `deleteFriendship` de `admin/friendships` (commentaire « `.select()` n'est pas décoratif »).
- `restrict-user/` fait `.insert(...).select().single()`.
- `unrestrict-user/` (`.delete().select('id')`, 403 sur zéro ligne), `DELETE /api/messages/[id]`
  (403 côté expéditeur, 404 sans entrée de boîte de réception) et l'action `toggleRead` de
  `PATCH /api/messages/[id]` (404 sans entrée, 403 sinon) vérifient les lignes rendues.
- `reports/[id]/` lit le signalement avant la RPC `review_report` (qui rend `void` et ne compte
  pas les lignes) : un identifiant inconnu rend 404.

### Zod

Toutes les entrées passent par un schéma : `sendMessageSchema`, `updateMessageSchema`,
`restrictUserSchema`, `unrestrictUserSchema`, `deleteMessageSchema`, `addWarningsBulkSchema`,
`removeWarningsBulkSchema`, `createNotificationSchema`, `markNotificationReadSchema`. `reports/[id]/` porte son schéma en local (`reviewReportSchema`) et valide l'identifiant par une
expression régulière ;
`messages/[id]/context/` borne `count` à la main (1 à 50) ;
`messages/[id]/attachments/[attachmentId]/` valide ses deux UUID par `validateUuidParam`.

## Comment étendre

- **Nouvelle notification automatique** : une fonction dans `src/lib/server/auto-notifications.ts`
  qui appelle `createSystemNotification` ; échapper tout texte venu d'un utilisateur ; choisir
  `type` dans les quatre valeurs que la base accepte (`info`, `alert`, `announcement`, `reminder`).
- **Nouveau geste de modération** : route sous `src/routes/api/moderation/`, contrôle de rôle,
  schéma dans `validation/moderation.ts`, `.select()` après l'écriture, puis
  `log_moderation_action`. Une nouvelle valeur d'action doit exister dans la contrainte de
  `moderation_logs` (le code de `unrestrict-user/` le rappelle).
- **Toute relation nouvelle entre deux élèves** : bornée par `same_school()` en base
  (ADR 0002), avec un test d'intégration qui échoue sans la garde.
- **Nouveau type d'avertissement** : contrainte SQL, RPC, `WarningType`, `WARNING_TYPE_LABELS`
  et `warningTypeSchema` ensemble.

## Tests

- Routes : `src/routes/api/messages/__tests__/api-routes.test.ts`,
  `src/routes/api/messages/thread/__tests__/thread.test.ts`,
  `src/routes/api/moderation/messages/__tests__/messages-delete.test.ts`,
  `src/routes/api/moderation/restrict-user/__tests__/restrict-user.test.ts`,
  `src/routes/api/moderation/unrestrict-user/__tests__/unrestrict-user.test.ts`.
- Écritures vérifiées (zéro ligne touchée n'annonce pas un succès) :
  `src/routes/api/messages/[id]/__tests__/write-verdict.test.ts`,
  `src/routes/api/moderation/unrestrict-user/__tests__/write-verdict.test.ts`,
  `src/routes/api/moderation/reports/[id]/__tests__/write-verdict.test.ts` (signalement inconnu → 404).
- Serveur : `src/lib/server/__tests__/delete-notification.test.ts`,
  `notifications-pagination.test.ts`, `notifications-pagination-logic.test.ts`,
  `system-notifications.test.ts`, `student-inbox.test.ts` (même dossier).
- Routes : `src/routes/api/messages/inbox/__tests__/inbox.test.ts`,
  `sent/__tests__/sent.test.ts`, `thread/__tests__/thread.test.ts` (le `GET` appelé avec l'adresse
  de la page et des lignes à la forme réelle des RPC).
- Validation : `src/lib/server/validation/__tests__/warnings.test.ts`,
  `rewards-messages-notifications.test.ts`.
- Client : `src/lib/stores/__tests__/notifications.test.ts`,
  `src/lib/utils/__tests__/sanitize-notification.test.ts`,
  `src/lib/components/student-inbox/__tests__/`,
  `src/routes/(protected)/messages/inbox/__tests__/inbox-theme.svelte.test.ts`.
- Intégration (Supabase local) : `tests/integration/option-b-messaging.test.ts`,
  `messages-prives-non-modifiables.test.ts`,
  `boite-reception-non-detournable.test.ts`,
  `message-group-recipients.test.ts`, `security-message-thread.test.ts`,
  `amities-non-forgeables.test.ts`, `notifications-systeme-serveur.test.ts`,
  `securite-points-mineurs.test.ts`, `archived-member-class-notifications.test.ts`,
  `notification-target-vocabulary.test.ts`, `lecture-seule-garde-base.test.ts`,
  `database/messaging-triggers.test.ts` (tous sous `tests/integration/`).
- `review_report` et `get_message_context_for_moderation` : `tests/integration/ecarts-rgpd-acces.test.ts`
  (message signalé seulement, plafond de 50, suppression réservée aux messages d'élèves hors admin).
- **Aucun test d'intégration** ne vise `get_reports_for_moderation`, ni le comportement de
  `user_restrictions` (seulement
  nommée dans `tests/integration/anon-option-b.test.ts`). `student_warnings` est couverte pour
  l'ajout (L82, `tests/integration/ecarts-messagerie.test.ts`) ; `message_reports` n'y paraît que
  comme décor (`signalement-pieces-jointes-chat.test.ts`, `messages-chat-non-reecrits.test.ts`).

## Décisions

- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) — mono-professeur, école =
  frontière sociale ; un élève hors-classe fait tout avec le prof (messagerie, modération).
- [ADR 0003](../adr/0003-donnees-hebergees-en-ue.md) — données hébergées en UE.
- Décisions consignées en tête de migration : messagerie option B (`20260618093000`), gardes
  d'appelant (`20260902091000`, `20261003190000`), fil filtré (`20260902102000`), amitiés non
  forgeables et suppression par l'admin (`20260915480000`, `20260915560000`), notifications
  système au serveur (`20261001140000`), Q77 (`20261001220000`), lecture seule gardée par la
  base (`20261014110000`, décision de David du 2026-10-10).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- L'en-tête de `student-inbox.ts` parle de « quatre systèmes d'affectation » (évaluations,
  exercices à l'unité, fiches, Python), plus les exercices Blocs : Python en regroupe trois
  tables, donc la fonction interroge sept sources.
- Aucune page ne pointe vers `dashboard/teacher/notifications`, `dashboard/admin/notifications` ni
  `dashboard/admin/friendships` (grep sur `src/` du 2026-12-08 : seule mention,
  `TEACHER_ALLOWED_PREFIXES` du layout admin, qui n'est pas un lien).
