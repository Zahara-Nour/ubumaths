---
rubrique: eleves
couvre:
  - 'src/lib/server/carnet/**'
  - src/lib/validation/carnet.ts
  - 'src/lib/components/carnet/**'
  - 'src/routes/(public)/carnet/**'
  - 'src/routes/(protected)/dashboard/student/carnet/**'
  - 'src/routes/(protected)/dashboard/teacher/classes/[classId]/carnet/**'
  - src/lib/email-templates/carnet.ts
  - 'src/routes/api/cron/carnet-de-liaison/**'
  - 'src/routes/api/webhooks/brevo/**'
verifie: 2026-12-08
---

# Le carnet de liaison des parents

> Écrite au fil du chantier `partage-parents` (PR #2718, #2724, #2731, #2736, #2737,
> novembre 2026), versée à sa fin. Revérifiée en entier le 2026-12-08 (`verifie:`). Décision :
> [ADR 0040](../adr/0040-carnet-de-liaison-lien-par-parent.md). Registre RGPD : fiche T9 de
> [registre-traitements.md](conformite/registre-traitements.md).

## En clair

### Ce que ça fait

Le carnet de liaison permet aux parents de suivre le travail de leur enfant **sans créer de compte**.
Chaque parent (deux au plus par élève) reçoit par courriel un lien personnel vers une page qui montre :

- le prénom de l'enfant ;
- une case par semaine depuis la rentrée, qui dit combien de jours il a travaillé : 0, 1, 2 ou 3,
  4 et plus (jamais le nombre exact, ni les jours) ;
- le nombre de révisions en retard ;
- les évaluations des cinq dernières semaines et celles à venir, faites ou non (jamais la note) ;
- les liens du cahier de texte et du cours de sa classe ;
- en cours particulier, tout en haut, les **prochains cours** : le jour et l'heure, « Annulé » ou
  « Déplacé », et les vacances (« Pas de cours du 13 au 28 février 2027 : vacances d'hiver »). Un
  enfant qui vit à l'étranger y lit l'heure de chez lui, puis celle de Paris.

L'élève voit exactement la même page dans son Cabinet (« Tes parents voient cette page »), avec les
derniers courriels envoyés à ses parents.

Les parents ne reçoivent pas un bilan chaque semaine. Un courriel part **seulement quand quelque chose
cloche** : une évaluation pas faite à son échéance, des révisions en retard depuis longtemps,
plusieurs jours de classe sans travail. Au plus un par semaine pour un même enfant, et rien pendant
les vacances, sauf pour une évaluation pas faite. À la fin d'un trimestre, un courriel **positif**
part s'il y a du vrai à dire (« a travaillé régulièrement ce trimestre », « Ses révisions sont à
jour »). Un parent de deux enfants dont les alertes tombent le même jour reçoit un seul courriel qui
parle des deux.

Tout se compte depuis la rentrée, ou depuis l'arrivée de l'élève dans la classe ; un changement de
classe en cours d'année ne remet rien à zéro.

### Comment s'en servir

**Le prof** — bouton « Carnet de liaison » de la liste des classes :

1. **Activer le carnet de la classe** ; la page annonce d'avance combien de courriels vont partir.
2. Régler les alertes : « Une évaluation n'est pas faite à son échéance » (oui ou non), « Révisions
   en retard depuis (jours) » (7 au départ), « Aucun travail depuis (jours) » (15 au départ, en
   jours de classe, vacances exclues), « Un message positif en fin de trimestre » (oui ou non).
3. **« Envoyer les liens manquants »** : les parents qui ont donné le consentement parental sont
   ajoutés d'office, leur adresse déjà confirmée ; chaque adresse confirmée qui n'a pas encore de
   lien le reçoit.
4. Par élève : voir où en est chaque adresse (à confirmer, confirmée, rejetée par la messagerie…),
   ajouter une adresse (« Envoyer la confirmation »), « Renvoyer la confirmation » (trois envois au
   plus), « Envoyer un nouveau lien », « Retirer cette adresse » si elle est fausse, « Couper le
   partage » (par exemple pour un élève majeur qui le demande).

<!-- capture: /dashboard/teacher/classes/44444444-4444-4444-8444-444444444444/carnet compte=prof -->

![Le carnet de liaison d'une classe, côté prof](images/carnet-prof.webp)

Ensuite, rien à faire : chaque jour vers 17 h (18 h l'été), Chiphre envoie les liens aux nouveaux
arrivés et les alertes.

**L'élève** — entrée « Carnet de liaison » du menu : voir sa page et les 30 derniers courriels
partis, ajouter l'adresse d'un parent.

<!-- capture: /dashboard/student/carnet compte=eleve -->

![Le carnet de liaison, côté élève](images/carnet-eleve.webp)

**Le parent** :

1. Il reçoit « Confirmer mon adresse » (sauf si l'adresse vient du consentement parental : elle est
   déjà confirmée). Il peut aussi répondre « Je ne suis pas le parent de cet élève ».
2. Après confirmation, il reçoit son lien par courriel ; à garder.
3. « Ne plus recevoir ces courriels » en un clic : la page reste ouverte.
4. Lien perdu : page « J'ai perdu le lien de mon carnet », bouton « Recevoir un nouveau lien » ; un
   nouveau lien arrive, l'ancien ne marche plus.

**L'admin** — page « Tâches planifiées » : « Relancer cette tâche » lance le passage du jour à la main.

### Les décisions et pourquoi

Décidé le 2026-11-16 (ADR 0040), complété ensuite :

- **Pas de compte parent** : trop lourd, et la règle d'octobre est que le parent ne voit rien du compte
  de l'enfant. À rediscuter pour l'offre payante.
- **Un lien par parent**, pas un par famille : on peut couper l'un sans l'autre, et on sait d'où
  vient une fuite.
- **Des courriels sur alerte seulement**, pas de bilan hebdomadaire : les familles sont déjà
  submergées.
- **Une évaluation oubliée n'alerte que pendant une semaine après l'échéance** : c'est le temps de la
  rattraper ; au-delà, plus d'alerte.
- **Jamais les notes** : elles relèvent de l'offre payante et ouvriraient une nouvelle question de
  confidentialité.
- **L'élève ne peut pas cacher son carnet** : l'autorité parentale court jusqu'à 18 ans. Un élève
  majeur demande au prof de couper le partage ; pas d'arrêt automatique à 18 ans, qui obligerait à
  enregistrer la date de naissance.
- **Ni temps passé** (mal mesuré : un onglet ouvert compterait comme du travail), **ni avertissements
  de comportement** (mal compris hors de la classe).
- **« Retirer cette adresse » sert à corriger une adresse fausse**, pas à écarter un parent : un
  parent qui a l'autorité parentale a le droit d'être informé.
- **Accepté le 2026-11-16** : un nouveau lien annule l'ancien avant l'envoi du courriel ; si l'envoi
  échoue, le prof voit « dernier envoi en échec » et le passage du lendemain réessaie tout seul. Une
  gêne, sans fuite.
- **Un seul courriel par parent et par jour** (2026-11-24), même avec deux enfants.

### Ce qu'on pourrait améliorer

- Les **élèves hors classe** n'ont pas de carnet.
- Un **nouveau type de travail** n'apparaît dans le carnet que si on l'y ajoute exprès.
- Retirer une adresse ou couper le partage **ne ferme pas les liens du cahier et du cours** que le
  parent a déjà vus : il faut que le prof les renouvelle.
- Dans un courriel qui parle de deux enfants, le « Se désabonner » de la messagerie n'arrête que le
  **premier** ; les autres s'arrêtent par leur propre bouton.
- Un parent de deux enfants dont les alertes tombent des jours différents peut recevoir **deux
  courriels dans la semaine**.
- Le prof n'a **pas de liste des courriels partis** ; l'historique est effacé au bout d'**un an**.
- Plus tard, avec l'offre payante : les notes, un compte parent.

## À quoi ça sert

Le **carnet de liaison** est la page d'**un** parent sur **un** élève, lue sans compte par un
lien qui lui est propre ([CONTEXT.md](../../CONTEXT.md)). L'élève voit le même carnet depuis
son Cabinet, avec « Tes parents voient cette page ».

Le carnet montre seulement (question d'accès Q16) : le prénom, un **palier** de jours de
travail pour chaque semaine depuis la rentrée (0, 1, 2-3, 4+ ; jamais le nombre exact ni les
jours), le nombre de révisions en retard, les évaluations faites ou non (**jamais la note**),
et les liens du cahier et du cours de la classe. En **cours particulier** seulement, il montre aussi
les prochains cours et les vacances (`private_lessons` de chaque classe, décisions D2 et D7 du
2026-12-27) : date, heures de Paris, annulé ou déplacé, nom et dates des vacances, fuseau de
l'élève ; ni cours sauté, ni série, ni académie. Rendu : `LessonAgendaCard`, la carte du tableau de
bord de l'élève ; conversion d'heure dans `src/lib/utils/lesson-agenda.ts`. _Vérifié le 2026-12-27._

La régularité s'affiche en **une rangée de cases**, une par semaine, la plus ancienne à
gauche : une ligne de la grille du professeur (`RegularityTable`, sans colonne de nom, en
« jours de travail » et non « jours actifs »), calée à droite pour que la semaine en cours soit
visible sur téléphone. Elle part de la semaine de la rentrée (ou de l'arrivée de l'élève,
ci-dessous), 53 semaines au plus (`carnetSchema` et SQL). Année scolaire inconnue (classe sans
école, ou école sans année active) : les 5 dernières semaines, faute de rentrée et de vacances
connues. Les **évaluations** gardent leur fenêtre de 5 semaines (Q14).

Tout se compte depuis la rentrée **et depuis l'arrivée de l'élève** dans une classe au carnet
(Q43 ; la plus ancienne de ses adhésions actives, `class_members.joined_at`) : ni semaine, ni
évaluation échue d'avant son arrivée. **Un changement de classe ne remet rien à zéro** (D39,
migration `20261205145217`) : pour la régularité et l'alerte d'inactivité, une adhésion
archivée quittée depuis la rentrée (`left_at`) compte aussi ; le parent garde les cases depuis
la rentrée. Les évaluations restent celles des classes actuelles, depuis l'arrivée dans
celles-ci (une évaluation de la nouvelle classe échue avant l'arrivée n'alerte pas). Une évaluation sans échéance non faite reste tant
qu'elle n'est pas faite, si elle date de l'année scolaire en cours (créée au plus tôt un mois
avant la rentrée : préparation d'été ; Q27).

## Les surfaces

| Adresse                                       | Qui                    | Ce qu'elle fait                                                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/carnet/[token]`                             | le parent, sans compte | Le carnet (`CarnetView`) ; arrêter ou reprendre les courriels. Tout échec (révoqué, expiré, inexistant, partage coupé, élève sorti de la classe) rend le **même** 404.                                                                                                                                                                                                                                              |
| `/carnet/confirmer/[token]`                   | l'adresse saisie       | Deux boutons : « Confirmer mon adresse » (émet le lien et l'**envoie par courriel** — la page ne le montre pas, Q26 : un antivirus qui clique n'emporte rien) et « Je ne suis pas le parent » (adresse effacée). L'affichage seul n'appelle pas la base.                                                                                                                                                            |
| `/carnet/lien-perdu`                          | le parent, sans compte | Saisir son adresse : chaque élève dont elle est confirmée et le carnet ouvert reçoit un lien **neuf** (l'ancien est révoqué). Même réponse que l'adresse soit connue ou non ; envoi après la réponse ; limites par IP (5 / 10 min, préfixe /64 en IPv6) et par empreinte d'adresse (3 / jour). Le courriel du lien y mène : « Gardez ce courriel. Si vous ne le retrouvez plus un jour, demandez un nouveau lien ». |
| `/dashboard/student/carnet`                   | l'élève                | Son carnet, l'état du partage, les courriels envoyés à ses parents (date, nature, motifs ; jamais les adresses). Ajouter l'adresse d'un parent (carnet ouvert, moins de 2 parents ; 6 ajouts / heure). Entrée « Carnet de liaison » du menu, toujours visible.                                                                                                                                                      |
| `/dashboard/teacher/classes/[classId]/carnet` | le professeur          | Activer (en annonçant le nombre de courriels), désactiver, seuils des exceptions ; « Envoyer les liens manquants » ; par élève : état des adresses, ajouter, renvoyer une confirmation, nouveau lien, retirer une adresse, couper / rétablir le partage. Bouton « Carnet de liaison » de la liste des classes.                                                                                                      |

## Les envois

Toutes les écritures sur les adresses et les liens passent par
`src/lib/server/carnet/envois.ts` (service role), après les gardes de la route (rôle, élève
membre actif de la classe, limite de débit). Courriels : `src/lib/email-templates/carnet.ts`.

- **Confirmation** (A2, A4) : vers une adresse saisie par le professeur ou l'élève ; le prénom
  de l'élève et le nom du professeur seulement (Q18). Jeton neuf à chaque envoi (seul le
  dernier courriel confirme), valable 7 jours ; 3 envois au plus par adresse, réservés par
  mise à jour conditionnelle et rendus si Brevo refuse.
- **Lien** (A1, A6, D2, Q26) : vers une adresse **confirmée** seulement ; le lien neuf révoque
  le précédent ; si le courriel ne part pas, le lien neuf est révoqué (il redevient
  « manquant »).
- **Adresse déjà connue** de l'élève (unicité élève × empreinte), saisie par le
  **professeur** : en attente → nouvelle confirmation ; invalide → remise en attente (sauf
  quota épuisé) ; retirée → remise en attente, quota à zéro ; refusée → jamais ; confirmée →
  rien. Saisie par l'**élève** : rien ne part, et il lit une réponse **neutre** (la page ne lui
  dit pas l'état d'une adresse de ses parents, ni ne lui laisse épuiser un quota). Reste, accepté :
  il distingue une adresse connue d'une adresse neuve, pour son propre carnet (6 essais par
  heure). Deux
  adresses actives au plus (`UBP01`).
- **Retirer une adresse** (D2, Q31) : état `removed` (migration
  `20261116204753_carnet_adresse_retiree.sql`) ; adresse effacée, empreinte gardée, liens
  révoqués par trigger, place libérée. Elle ne revient ni par l'élève, ni par un
  consentement, ni par « lien perdu » ; le professeur seul la ressaisit. Les liens du cahier
  et du cours de la classe déjà vus restent ouverts (dit à l'écran).
- **Carnet fermé** (classe désactivée ou archivée, élève sorti) : `sendCarnetLink` regarde
  `carnet_student_is_shared` avant d'émettre ; aucun lien ne part vers un carnet qui
  afficherait « lien plus valide ».
- **Liens manquants** d'une classe (A1, Q29) : `planMissingLinks` (pure) crée, confirmées, les
  adresses des consentements accordés (dans la limite de deux), confirme les adresses en
  attente qu'un consentement couvre, puis envoie un lien à chaque adresse confirmée sans lien
  actif ; élèves au partage coupé exclus. Le même plan donne le nombre annoncé avant
  d'activer (Q30). Rejouable sans doublon ; l'envoi automatique (élève arrivé après) est fait
  par le passage quotidien (ci-dessous).
- **Couper le partage** (D3) : une ligne `student_carnet_opt_outs` écrite par le client du
  professeur (le trigger révoque les liens) ; les liens du cahier et du cours de la classe
  restent ouverts. **Rétablir** : ligne retirée, puis lien neuf pour chaque adresse
  confirmée.
- Chaque courriel, parti ou non, laisse une ligne `parent_notifications` (sans l'adresse) ;
  le professeur voit « dernier envoi en échec » (E6).

### Cours particuliers : activé d'office

En cours particulier (école `is_private_lessons`), le carnet n'attend pas le geste du professeur
(décision D10 du 2026-12-27) : quand le parent crée l'espace de l'élève par son invitation,
`redeemInvitation` active le carnet de la classe (`enableClassCarnet`), confirme l'adresse du parent
par son accord et émet son lien **sans courriel** (`issueLinkForNewConsent`) : il voyage dans le
courriel final de l'invitation, puis `recordLinkDelivery` note l'envoi, ou révoque le lien si le
courriel n'est pas parti. Un élève qui passe en cours particulier avec son compte suit le même chemin
(`acceptTransfer`) : son adresse de parent déjà connue, en attente, est confirmée par l'accord ;
refusée par le parent, elle le reste (A5) et aucun lien ne part. Déroulé :
[comptes-classes-ecoles.md § Admin : cours particuliers](comptes-classes-ecoles.md#admin--cours-particuliers).

### Limite connue (Q32, acceptée)

Un lien neuf révoque l'ancien **avant** l'envoi du courriel (fonction SQL
`issue_parent_carnet_link`). Si Brevo échoue, le parent n'a plus de lien jusqu'au renvoi (le
professeur voit « dernier envoi en échec ») ; une personne qui connaît son adresse peut faire
tourner son lien par « J'ai perdu mon lien » (3 fois par jour au plus). Rien ne fuit : le
lien neuf ne part qu'à l'adresse du parent. De même, une nouvelle confirmation remplace la
précédente. Tranché par David le 2026-11-16 : accepté, pas de changement de la fonction.

Les échecs de Brevo sont journalisés par statut HTTP et code court de Brevo seulement
(`describeBrevoError`, `src/lib/server/email/brevo.ts`) : l'objet d'erreur garde l'adresse et le
corps du courriel, donc les liens à jeton.

### Les retours de Brevo après l'envoi

Brevo accepte un courriel, puis apprend parfois que la boîte n'existe pas. Il appelle alors
`POST /api/webhooks/brevo` (`src/lib/server/carnet/rejets.ts`, écart L78), avec
`Authorization: Bearer <BREVO_WEBHOOK_SECRET>` posé à la déclaration du webhook ; sans la
variable, la route est fermée (503). Décisions du 2026-11-28 :

- **Rejet définitif** (`hard_bounce`, `invalid_email`) : toutes les adresses de parents de cette
  empreinte, en attente ou confirmées (un parent de deux élèves = deux lignes), passent
  `invalid`. Le professeur lit « Adresse rejetée par la messagerie » ; la place se libère
  (deux adresses actives au plus) ; il peut la ressaisir (remise en attente) ou en saisir une
  autre. Le lien actif du parent reste valable.
- **Signalement en spam** (`spam`) : comme « Ne plus recevoir » (`emails_stopped_at`), adresses
  confirmées seulement.
- **Tout le reste** (boîte pleine, livraison, ouverture…) et toute adresse qui n'est pas celle
  d'un parent (courriels d'inscription, de professeurs : le webhook couvre tout le site) :
  rien.

L'adresse reçue n'est ni stockée ni journalisée : seule son empreinte sert à chercher. Corps
mal formé → 400 ; panne de base → 500, Brevo réessaie ; un même événement reçu deux fois ne
change rien de plus. Une entrée illisible dans un lot est ignorée, le reste du lot s'applique.

Déclaration dans Brevo et variable dans Vercel : gestes de David. L'URL déclarée est
exactement `https://www.chiph.re/api/webhooks/brevo`, **sans slash final** : la garde CSRF
n'exempte que ce chemin exact (`SERVER_WEBHOOK_PATHS` de `csrfHandle.ts`), toute variante
répond 403. Changer le secret : nouvelle valeur dans Vercel (redéploiement) puis dans la
déclaration Brevo ; entre les deux, les appels de Brevo reçoivent 401 et sont rejoués.
Qui détient le secret peut passer `invalid` une adresse de parent qu'il connaît, ou arrêter
ses courriels ; il ne peut rien lire (audit du 2026-11-28).

## Le passage quotidien

Cron Vercel `/api/cron/carnet-de-liaison`, chaque jour à 16 h UTC (17 h à Paris l'hiver, 18 h
l'été), `Bearer CRON_SECRET` ; journal `background_job_runs` (job `carnet_de_liaison`, nombres
seulement). Module `src/lib/server/carnet/courriels.ts` (`runCarnetDaily`), dans cet ordre :

1. **Effacement** (Q21, Q35) : `carnet_erase_orphan_contacts` marque `orphaned_since` le premier
   jour où l'élève n'est dans aucune classe active, retire la marque s'il revient, efface les
   adresses marquées depuis 90 jours (ligne entière, liens et épisodes ; le journal des
   courriels garde ses lignes sans adresse). Une adresse « Je ne suis pas le parent » effacée
   ainsi peut être ressaisie. Puis `carnet_erase_old_notifications` (Q42) efface les lignes du
   journal des courriels de plus d'un an (rapport : `erasedNotifications`).
2. **Liens manquants** (Q29, Q36) : `sendClassMissingLinks` sur chaque classe active au carnet
   activé (élève arrivé après, consentement accordé après, rentrée, envoi en échec).
3. **Exceptions** (E1-E3, E7) : `carnet_sync_exception_episodes` ouvre un épisode par adresse
   et par exception en cours (évaluation non faite dans les 7 jours après l'échéance, une par
   évaluation, si l'échéance suit l'arrivée de l'élève ; plus ancienne révision en retard depuis plus de N jours ; aucun jour actif sur
   les N derniers jours de classe hors vacances, depuis la rentrée et l'arrivée de l'élève ; année scolaire inconnue →
   pas d'inactivité) et ferme ceux qui ont disparu ; `carnet_exception_plan` rend une ligne
   par adresse et par élève qui a des épisodes non signalés, si aucun courriel d'exception ou
   trimestriel n'est parti vers elle depuis 6 j 12 h (Q19, Q33) ; pendant les vacances, seules
   les évaluations non faites partent. **Un courriel par adresse** (D38, `groupByEmail`, casse
   ignorée) : un parent inscrit pour deux enfants reçoit le même jour un seul courriel, une
   partie par enfant ; deux adresses ne sont jamais regroupées. Épisode marqué signalé après l'envoi ; en échec, nouvel
   essai le lendemain (E6).
4. **Trimestriel** (E4, Q34), lu **après** l'envoi des exceptions : `carnet_quarterly_plan`,
   trimestre fini depuis 30 jours au plus (`academic_periods`), hors vacances, sous le
   plafond ; « a travaillé régulièrement » (un jour actif dans 2 semaines de classe sur 3) et
   « révisions à jour », sans aucun nombre ; rien de vrai → rien ne part. Même regroupement
   par adresse que les exceptions (D38).

Au plus 150 courriels par passage (la moitié du quota Brevo), le reste le lendemain ; seuls les
courriels tentés comptent (un courriel de deux enfants compte pour un). Deux passages ne tournent jamais ensemble : un passage `running` de
moins de 30 min dans `background_job_runs` fait répondre 409 au suivant (cron et bouton de
l'admin). Courriels :
`getCarnetException*`, `getCarnetQuarterly*` (`src/lib/email-templates/carnet.ts`),
une phrase par motif, jamais plus que le carnet. Ils prennent la liste des enfants du
courriel : un seul enfant, le courriel d'avant D38 mot pour mot ; plusieurs, l'objet nomme
chacun (« Léa et Tom ») et chaque partie a son bouton et son « Ne plus recevoir ».

**Jeton d'un courriel** (Q38) : chaque enfant d'un courriel d'exception ou trimestriel a sa
ligne et son propre jeton, haché dans `parent_notifications.access_token_hash` (lignes écrites
« sent » avant l'envoi, toutes repassées « failed » si Brevo refuse : un courriel parti compte toujours dans le plafond,
même si le passage est coupé). `carnet_contact_by_token` accepte le lien du parent ou ce
jeton, tant que le lien qui était actif au moment de l'envoi vit : un lien neuf (retrait puis
ressaisie, rentrée, lien perdu) ne ranime pas les anciens courriels. Le courriel mène au carnet
et à son bas (`#courriels`, bouton « Ne plus recevoir ») ; en-tête `List-Unsubscribe` vers ce
même lien (un lien par enfant, dans l'ordre du courriel). Pas de `List-Unsubscribe-Post` : SvelteKit refuse, avant tout hook, un POST de
formulaire sans `Origin` de notre site (Q39).

### Limites connues

- Le plafond d'un courriel par semaine vaut par adresse **et par élève** : un parent de deux
  élèves dont les alertes tombent à deux jours différents reçoit deux courriels (le même jour,
  un seul : D38) ; un lien et un courriel d'exception peuvent partir le même jour (Q33 : les
  liens ne comptent pas).
- Épisodes non marqués après un envoi réussi (erreur de base) : ils repartent une semaine plus
  tard. Le passage quotidien finit alors en erreur, que le cron journalise (L80) ; les courriels
  suivants partent quand même.
- Courriel de plusieurs enfants (D38) : le « Se désabonner » de la messagerie
  (`List-Unsubscribe`) suit en général le premier lien de l'en-tête, donc n'arrête que le premier
  enfant ; les autres s'arrêtent par leur propre lien, dans leur partie du courriel.
- Arrêter puis reprendre les courriels resignale une exception encore en cours (voulu : le
  parent qui reprend veut l'état présent).
- Une adhésion archivée sans date de départ (`left_at` nul, archivée avant
  `20260915160000`) ne compte pas : pour cet élève, le carnet repart de l'arrivée dans sa
  classe actuelle.
- L'effacement des 90 jours efface aussi les adresses « Je ne suis pas le parent » et retirées :
  leur empreinte ne bloque plus une ressaisie.
- Le journal des courriels (`parent_notifications`) est effacé au bout d'**un an** (Q42) : l'élève,
  le professeur et l'admin ne voient plus les courriels plus anciens.

## Les portes

- Les fonctions SQL qui reçoivent un lien (`get_carnet_by_token`, `confirm_parent_contact`,
  `issue_parent_carnet_link`, `refuse_parent_contact`, `set_parent_emails_stopped`) sont
  réservées au **service role** ; seuls `src/lib/server/carnet/carnet.ts` et `envois.ts` les
  appellent (avec `carnet_student_is_shared` avant chaque lien émis), après la
  forme du jeton et la limite de débit par IP des routes (30 lectures / min, 10 gestes de
  confirmation / min ; IPv6 comptée par préfixe /64, `rateLimitSubject`). Aucune policy `anon`.
- L'élève lit par **son** client : `get_my_carnet` (garde d'appelant, lui seul) et la RLS de
  `parent_notifications`.
- La forme du carnet (`src/lib/validation/carnet.ts`, Zod) **retire** toute clé hors liste :
  une colonne ajoutée par erreur côté SQL ne descend pas jusqu'à la page.

## Le jeton

- 32 octets aléatoires en base64url (43 caractères) ; la base ne garde que l'empreinte
  sha256. Un lien perdu ne se renvoie pas : on en émet un neuf, qui révoque l'ancien.
- Le lien expire à la fin de l'année scolaire de l'école de l'élève (`schoolYearExpiry`, comme le
  cahier et le cours : ses dates saisies, sinon le 31 août ; une fin d'année à plus de 18 mois
  de l'envoi retombe sur le 31 août qui vient ; un lien émis avant le 2026-11-28 garde son 31 août) ; le
  courriel du lien annonce ce jour.
- Le jeton ne sort pas : `noindex`, `Cache-Control: private, no-store`, Referer réduit à
  l'origine du site (`<meta name="referrer" content="strict-origin">` : jamais le chemin ;
  `no-referrer` faisait partir les formulaires sans JavaScript avec `Origin: null`, refusés par
  la garde CSRF, écart E98) et le même en-tête `Referrer-Policy: strict-origin` posé par
  `hooks.server.ts` sur `/carnet/[token]` et `/carnet/confirmer/[token]`
  (`src/lib/server/referrer-policy.ts`, écart L148), liens `noreferrer`, masqué en `[token]`
  dans l'analytique Vercel et dans le journal des erreurs (`redactSecretUrl`,
  [surveillance-des-erreurs.md](surveillance-des-erreurs.md)). Il reste dans les journaux
  d'exécution de Vercel (inhérent à un jeton dans l'adresse).

## Tests

- `src/lib/server/carnet/__tests__/carnet.test.ts` : jeton, empreinte, portes.
- `src/lib/server/carnet/__tests__/envois.test.ts` : confirmations, liens, quota, plan des
  liens manquants, lien perdu. `src/lib/email-templates/__tests__/carnet.test.ts` : courriels.
- `src/routes/(protected)/dashboard/teacher/classes/[classId]/carnet/__tests__/` : gardes,
  appartenance à la classe, gestes.
- `src/routes/(public)/carnet/**/__tests__/`, `src/routes/(protected)/dashboard/student/carnet/__tests__/`.
- `src/lib/components/carnet/__tests__/CarnetView.svelte.test.ts` : une case par semaine
  (ordre, palier, vacances, sans nom), rangée calée sur la semaine en cours, évaluations par
  ligne, aucune note.
- `src/lib/validation/__tests__/carnet.test.ts` : 53 semaines au plus, palier connu seulement.
- `tests/integration/carnet-courriels-exception.test.ts` : exceptions, épisodes, plafond,
  vacances, jeton d'un courriel, Q27, trimestriel, effacement.
- `tests/integration/carnet-passage-quotidien.test.ts` : `runCarnetDaily` contre la base locale,
  Brevo simulé (lien manquant, courriel et jeton, second passage, échec Brevo, plafond).
- `src/lib/server/carnet/__tests__/courriels.test.ts` (journal des courriels, Q42),
  `courriels-marquage.test.ts` (épisodes marqués ou non après l'envoi),
  `courriels-regroupement.test.ts` (`groupByEmail`, D38).
- `src/routes/api/cron/carnet-de-liaison/__tests__/route.test.ts` : jeton du cron, journal.
- Retours de Brevo : `src/lib/server/carnet/__tests__/rejets.test.ts` (`applyBrevoEvents`,
  `isBrevoWebhookToken`), `src/routes/api/webhooks/brevo/__tests__/route.test.ts`,
  `tests/integration/carnet-rejets-brevo.test.ts` (rejet définitif, spam, contre la base locale).
- `tests/integration/carnet-de-liaison.test.ts` : fonctions SQL et droits ; bloc « PR 3 » :
  empreinte du serveur = celle du trigger, porte `carnet_student_is_shared`, upsert des
  réglages et de l'opt-out par le professeur.
- `tests/integration/cours-particuliers-carnet.test.ts` : prochains cours lus par le parent et par
  l'élève, rien d'une autre classe ni de l'académie ; `e2e/verifs/cours-particuliers-agenda.spec.ts`.
