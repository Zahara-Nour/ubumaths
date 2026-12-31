---
rubrique: eleves
couvre:
  - 'src/routes/api/admin/{add-to-class,annuaire,anti-fraud,class-composition-source,class-students,compose-class,elevate,exercises,health-stats,remove-from-class,schools,search-users,users,vip-cards}/**'
  - 'src/routes/api/{classes,students}/**'
  - 'src/routes/api/teacher/{classes,send-welcome-email}/**'
  - 'src/routes/api/student/{profile,age-declaration}/**'
  - 'src/routes/(protected)/dashboard/admin/{classes,schools,users,import-students,settings,backup,cours-particuliers}/**'
  - 'src/lib/server/private-lessons/**'
  - 'src/lib/server/admin-user-classes.ts'
  - src/lib/server/validation/private-lessons.ts
  - src/lib/email-templates/private-lesson-invitation.ts
  - src/lib/email-templates/private-lesson-welcome.ts
  - src/lib/email-templates/login-id-created.ts
  - src/lib/email-templates/private-lesson-transfer.ts
  - src/lib/utils/private-lesson-class-name.ts
  - src/lib/email-templates/private-lesson-layout.ts
  - static/images/email/**
  - src/routes/api/cron/invitations-cours-particulier/**
  - src/routes/api/cron/vacances-cours-particuliers/**
  - 'src/routes/(protected)/dashboard/teacher/{classes,students,welcome-email,settings}/**'
  - 'src/routes/(protected)/dashboard/profile/**'
  - 'src/lib/server/{students,staff-directory,school-year-errors,class-groups,class-lessons,class-holidays,lesson-agenda,lesson-calendar,busy-calendars,busy-ics}.ts'
  - 'src/lib/components/{classes,lessons}/**'
  - src/lib/utils/lesson-agenda.ts
  - src/lib/utils/busy-day.ts
  - 'src/routes/api/teacher/busy-day/**'
  - 'src/routes/api/teacher/current-lesson/**'
  - src/lib/utils/lesson-calendar.ts
  - 'src/routes/(public)/agenda/**'
  - 'src/lib/server/validation/{classes,schools,school-config,admin,backup}.ts'
  - 'src/routes/api/admin/backup/**'
  - 'src/routes/api/admin/questions/backup/**'
  - 'src/lib/components/admin/**'
  - 'src/lib/server/admin/**'
  - src/lib/email-templates/welcome.ts
  - src/lib/utils/welcome-email-state.ts
  - src/lib/utils/student-deletion.ts
  - 'src/lib/utils/{age-declaration,timezones,initial-class-tab,backup-batches,bank-archive,bank-backup-client,question-backup-format,class-lessons,class-holidays}.ts'
  - src/lib/components/AgeQuestionDialog.svelte
  - src/lib/components/MyPasswordInput.svelte
  - src/lib/utils/passwordStrength.ts
verifie: 2026-12-11
---

# Comptes, classes et écoles

> Ce que fait le code qui gère les comptes, les écoles, les classes et leurs élèves : écrans
> d'administration, écrans du professeur, et les quelques routes que l'élève appelle pour son propre
> profil. Les sujets voisins ne sont **pas** recopiés, seulement cités :
> [auth.md](auth.md) (identité, rôles, élévation admin, approbation des comptes, inscription par code
> et activation des élèves pré-importés), [base-de-donnees.md](base-de-donnees.md) (modèle d'accès
> RLS), [serveur.md](serveur.md) (conventions d'un endpoint, tâches planifiées `admin/cron`),
> [consentement-parental.md](conformite/consentement-parental.md) (consentement, délai de grâce,
> remise à zéro de la question d'âge), [rgpd.md](conformite/rgpd.md),
> [rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md). Vocabulaire :
> [CONTEXT.md](../../CONTEXT.md).
>
> Le `couvre:` déborde sur des sous-dossiers décrits ailleurs, cités ici sans détail :
> `api/admin/vip-cards`,
> `api/classes/[classId]/gidouilles`, `api/students/[id]/vip-cards` →
> [jeux-et-economie.md](jeux-et-economie.md) ; `api/admin/anti-fraud`,
> `api/teacher/classes/[classId]/anti-fraud` → [srs.md](srs.md) ;
> `api/teacher/classes/[classId]/analytics` et la page `analytics` → [analytique-prof.md](analytique-prof.md) ;
> `api/teacher/classes/[classId]/class-game` → [grand-prix.md](grand-prix.md) ;
> la page `classes/[classId]/carnet` et le bouton « Carnet de liaison » de la liste des classes →
> [carnet-de-liaison.md](carnet-de-liaison.md) ;
> `api/admin/elevate`, `api/admin/users/[id]/status`, `api/admin/users/[id]/password` → [auth.md](auth.md) ;
> `dashboard/teacher/settings/google` → [outils-prof.md](outils-prof.md) ; `api/admin/health-stats`
> et les widgets admin → [tableaux-de-bord-et-navigation.md](tableaux-de-bord-et-navigation.md).
>
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Chiphre a **un seul professeur**, **un admin** et des **élèves**. Le prof devient admin un moment
en tapant le mot de passe de l'admin (l'« élévation ») ; le reste du temps, il travaille en prof.

Les élèves sont rangés de deux façons qu'il ne faut pas confondre :

- **L'école** est une frontière : un élève ne parle, ne joue et n'échange qu'avec les élèves de son
  école. Elle porte aussi le calendrier : fuseau horaire, jours de classe, années scolaires,
  trimestres, vacances, heures de cours.
- **La classe** (« Bataillon » à l'écran) est un simple dossier pour s'organiser. Elle ne limite pas
  ce que voit le prof : il voit tous les élèves, même ceux qui ne sont dans aucune classe (« Non
  assignés »). Dans une classe, le prof peut faire des **groupes** (« Autonomes », « Besoin
  d'aide »…) pour donner un travail différent à chacun ; un élève est dans un groupe au plus, et
  aucun élève ne voit jamais le nom d'un groupe.

Ce que ce morceau de l'appli permet :

- **à l'admin** : créer les écoles et les classes, importer des élèves, composer les classes d'une
  nouvelle année, chercher et modifier les comptes, inviter un élève de cours particulier, sauvegarder
  les exercices ;
- **au prof** : voir ses classes et leurs élèves, ouvrir ou fermer les inscriptions, distribuer le
  code ou le lien d'inscription, tenir l'emploi du temps, faire les groupes, envoyer le courriel de
  bienvenue, approuver les comptes en attente ;
- **à l'élève de Seconde** : répondre une fois à « As-tu 15 ans ou plus ? », qui décide si l'accord
  de ses parents est nécessaire.

Un élève arrive de plusieurs façons : il s'inscrit seul avec le code de sa classe (son compte est
approuvé d'office), un parent l'inscrit, l'admin l'importe, ou l'admin invite un parent pour un cours
particulier. Les détails de l'inscription sont dans la doc de l'identification.

<!-- capture: /dashboard/teacher/classes?classe=44444444-4444-4444-8444-444444444444 compte=prof zone="[role=tabpanel][data-state=active] > div:first-child" -->

![L'en-tête d'une classe dans « Mes Bataillons » : code, inscriptions, boutons](images/classes-prof.webp)

### Comment s'en servir

**Le prof** — entrée « Classes » du menu, page « Mes Bataillons », un onglet par classe :

1. **Code de la classe** : « Copier », « Copier le lien » (le lien d'inscription, qui montre le nom
   de la classe et de l'école à qui l'ouvre), « QR code » du même lien, « Nouveau code » (après
   confirmation : les liens et QR codes déjà donnés ne marchent plus, les élèves déjà inscrits ne
   sont pas touchés).
2. **« Ouvrir les inscriptions » / « Fermer les inscriptions »** : tant que c'est ouvert, un élève qui
   a le code crée son compte seul et entre dans la classe.
3. Boutons vers le **« Cahier de texte »**, l'**« Acquisition »** (ce que la classe sait) et le
   **« Carnet de liaison »** de la classe.
4. **« Emploi du Temps »** : un clic sur une case vide pose un créneau « Maths », un clic sur un
   créneau l'ouvre pour le modifier ou le supprimer. Les heures sont celles de l'école **de la
   classe** ; si l'admin ne les a pas réglées, un bandeau « Attention » le rappelle.
   Une classe de **cours particuliers** n'a pas de grille mais une liste **« Prochains cours »** :
   « Ajouter un cours » demande le jour (week-end compris), l'heure de début et la durée, « une
   seule fois » ou « chaque semaine » (jusqu'à une date, sinon la fin de l'année scolaire). Un
   cours se déplace ou s'annule seul, ou avec les suivants ; annulé seul, il reste barré dans la
   liste, à rétablir ou à effacer. Les heures sont celles de Paris. **« Fuseau de l'élève »**, sous
   la liste, sert à un élève qui vit à l'étranger : lui et son parent lisent d'abord l'heure de chez
   eux, puis celle de Paris. **« Calendrier d'Apple »** donne un lien privé à coller dans ton agenda :
   tous tes cours particuliers y apparaissent, avec le nom de la classe. Le lien ne s'affiche qu'une
   fois ; « Remplacer le lien » coupe l'ancien. **« Heures prises dans votre agenda »** fait
   l'inverse : colle le lien « Calendrier public » d'un agenda iCloud (cinq au plus), et la fenêtre
   d'ajout ou de déplacement d'un cours montre les heures déjà prises ce jour-là, sans titre, avec
   tes autres cours. Une heure prise avertit, sans bloquer. Le lien collé n'est plus jamais affiché.
5. **Liste des élèves** : le nom mène au suivi de l'élève, l'icône à côté à l'historique de ses
   récompenses ; « Envoyer email » envoie le courriel de bienvenue (une seule fois, ensuite
   « Envoyé le … »). Un enfant inscrit par son parent n'a pas d'adresse : on voit son identifiant et
   « Lien au parent », vers la page des consentements parentaux.
6. **« Groupes »** : créer un groupe, le renommer, le supprimer, cocher ses élèves. Cocher un élève
   déjà dans un autre groupe le fait changer de groupe (« Léa passe de Besoin d'aide à
   Autonomes »). Les groupes servent ensuite à différencier une fiche distribuée.
7. En haut de la page : « Consentements parentaux ». En bas : « Non assignés », les élèves sans
   classe.

L'interrupteur **« Mode Test »**, en haut des pages du prof (sur ordinateur), montre soit les élèves de test, soit les vrais
élèves, jamais les deux.

**Les comptes en attente** (élève inscrit sans code valable) : page des utilisateurs, « En attente
d'approbation », boutons « Approuver » ou « Refuser l'inscription » (avec un motif si on veut). Le
prof n'approuve et ne modifie que des comptes d'élèves.

**L'admin** :

- **Écoles** : en créer une à la main, en remplir une depuis l'Annuaire de l'Éducation nationale, ou
  en coller plusieurs depuis un tableur ; régler fuseau et semaine (« Configuration ») ; régler les
  années, trimestres, vacances et heures de cours (« Organisation »). Supprimer une école demande de
  taper son nom, et n'est possible que si elle n'a plus aucun compte.
- **Classes** : créer (nom, niveau, école ; le code est tiré au sort si on le laisse vide), modifier,
  désactiver, réactiver. Une nouvelle classe prend l'année en cours de son école.
- **« Composer une classe »** pour une nouvelle année : choisir une classe de destination, cocher des
  élèves des années précédentes, « Inscrire dans la classe ». Si des élèves viennent d'une autre
  école, il faut cocher « Je comprends, déplacer ces élèves » : leur calendrier, leurs trimestres et
  leur marché suivent la nouvelle école.
- **Utilisateurs** : chercher un compte (3 lettres au moins), modifier prénom, nom, rôle, école,
  « Compte test », ajouter à une classe ou retirer d'une classe (le retrait garde la trace de
  l'inscription, une classe quittée n'apparaît plus) ; réinitialiser le mot de passe d'un élève.
- **« Importer des Étudiants »** : choisir l'école, coller une ligne par élève (adresse, prénom, nom,
  niveau, codes de classe). L'élève qui a déjà un compte entre aussitôt dans ses classes ; les
  autres y entrent quand ils s'inscrivent avec la même adresse.
- **« Cours particuliers »** : inviter un élève, quel que soit son âge (prénom, adresse du parent,
  niveau, nouvelle classe ou classe existante pour un petit groupe). Le nom de la nouvelle classe est
  proposé (« Jade 4e ») et se change ; s'il est déjà pris, y ajouter un repère (« Jade 4e mardi »). Le parent reçoit un lien
  valable 7 jours qui crée le compte de l'élève, dans sa classe, et enregistre son accord ; un seul
  courriel lui redit ensuite l'identifiant et lui donne le lien du carnet de liaison. On n'entre
  dans ces classes que par cette invitation : leur code n'est pas affiché et n'inscrit personne. « Renvoyer » (5 courriels au plus ; l'ancien lien ne marche
  plus), « Annuler ».
- **« Passer en cours particulier »**, sur la fiche d'un élève qui a déjà un compte : adresse d'un
  parent, niveau, classe, et une nouvelle adresse de l'élève si besoin. Le parent reçoit un lien et
  donne son accord ; **alors seulement** l'élève change d'école et de classe, ses anciennes classes
  sont archivées et le carnet de liaison s'ouvre. Il garde son compte, son travail et son mot de
  passe, et reçoit un identifiant : il se connecte au choix avec lui ou avec son adresse. Son parent le
  reçoit aussi. Identifiant absent : bouton « Créer un identifiant » sur la fiche. D'ici là, la fiche dit « En attente du parent », avec « Renvoyer » et « Annuler la demande ».
- **Sauvegarde des exercices** : télécharger tous les exercices, privés du prof compris, avec
  leur rangement (notions, thèmes, points du programme, sujet d'examen), et leurs modèles, et les
  restaurer (taper `RESTAURER`). « Télécharger la sauvegarde complète » donne une archive `.zip`
  qui porte aussi leurs images. Ce n'est pas une sauvegarde de toute la base.
- **Sauvegarde des modèles de questions** (même page) : une archive `.zip` avec tous les modèles,
  brouillons compris, leur rangement, leurs points du programme et leurs images. À la restauration,
  la page dit d'abord combien de modèles existent déjà et combien reviendront, puis demande :
  « garder ce qui existe » ou « remplacer par la sauvegarde » (le contenu redevient celui du
  fichier, y compris pour les élèves). Rien n'est jamais supprimé ; un modèle effacé revient avec
  le même identifiant ; une image déjà en place n'est pas touchée. Le bilan liste ce qui n'a pas pu
  revenir tel quel (point du programme ou nœud disparu).

**L'élève de Seconde** : à sa première visite, la fenêtre « As-tu 15 ans ou plus ? ». « Oui » : pas
besoin de l'accord des parents. « Non » : l'accord est demandé, avec 30 jours pour l'obtenir. Il ne
répond qu'une fois ; le prof peut annuler sa réponse depuis la page des consentements parentaux,
pour la lui faire reposer.

### Les décisions et pourquoi

- **Un seul prof, une école comme frontière, la classe comme dossier** (décidé le 2026-06-17,
  ADR 0002) : Chiphre est l'outil d'un seul professeur ; c'est l'école qui protège les élèves des
  inconnus, pas la classe. La base refuse un deuxième prof.
- **Changer un élève d'école se consent** : c'est lui changer de calendrier, de trimestres et de
  marché ; l'écran dit combien d'élèves sont concernés et attend la case cochée. L'inscription et le
  déplacement se font ensemble, jamais l'un sans l'autre.
- **Retirer un élève d'une classe ne l'efface pas** : l'inscription est archivée ; le remettre la
  réactive. Une classe quittée n'apparaît plus sur sa fiche (2026-12-01).
- **Un code saisi à la main fait 8 à 10 caractères** (2026-12-08) : le lien d'inscription montre le
  nom de la classe et de l'école, un code court se devinerait. Les anciens codes plus courts restent
  valables.
- **On ne demande jamais l'âge**, seulement la réponse à « 15 ans ou plus ? » et sa date, et
  seulement en Seconde, la classe où certains élèves ont déjà 15 ans et d'autres pas encore :
  15 ans est l'âge à partir duquel la loi ne demande plus l'accord des parents.
- **Le prof ne touche qu'aux comptes d'élèves** (2026-12-13) : le compte du prof ou de l'admin est
  l'affaire de l'admin seul.
- **L'élève voit le nom et l'avatar du prof, jamais son adresse.**
- **Le courriel de bienvenue part de l'adresse de Chiphre**, avec le prof en adresse de réponse : il
  n'a pas à brancher sa propre messagerie.
- **Cours particuliers** (2026-11-25 et 2026-12-02) : l'invitation crée un compte et une classe d'un
  seul élève ; une invitation finie est effacée au bout de 30 jours ; un compte resté à moitié créé
  (panne en route) est supprimé tout seul la nuit suivante. Le courriel présente Chiphre comme « la
  plateforme éducative personnelle de M. Le Jolly » et ne nomme pas l'école.
- **Groupes** (2026-12-11, ADR 0054) : un élève dans un groupe au plus ; une distribution part sans
  groupe et le prof y recopie les groupes de la classe quand il veut différencier ; changer un
  groupe ensuite ne change pas les distributions déjà faites.

### Ce qu'on pourrait améliorer

- L'**import d'élèves** ignore sans rien dire un code de classe inconnu : un élève peut se retrouver
  sans classe sans que l'admin le voie.
- Un **import d'écoles par tableur** n'enregistre jamais l'UAI : il faut le régler école par école.
- La **page des écoles** de l'admin est encore en partie en anglais (« School Management »,
  « Bulk Import »…).
- **Supprimer un créneau** passe par une fenêtre du navigateur, pas par la fenêtre de confirmation
  de Chiphre.
- **Cours particuliers** : si le courriel d'un renvoi ne part pas, l'ancien lien ne marche déjà
  plus ; l'admin voit « Courriel non parti » et doit renvoyer. Et une panne au mauvais moment peut
  créer un second compte, supprimé seulement la nuit suivante.
- Les **groupes** ne se font qu'à la main ; plus tard, des groupes créés d'après les résultats
  (séries, contrôles) pourraient les remplir.

## À quoi ça sert

Chiphre suit le **modèle mono-professeur** ([ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md)) :

- **un seul professeur** (`role = 'teacher'`), verrouillé en base par le trigger
  `trg_enforce_single_teacher` ;
- **un admin** distinct, que le prof rejoint par **élévation** (`requireAdmin`) ;
- des **élèves** (`role = 'student'`), mineurs.

Deux regroupements, à ne pas confondre (voir [CONTEXT.md](../../CONTEXT.md)) :

- **L'école** (`schools`, `profiles.school_id`) est la **frontière sociale** : un élève n'interagit
  qu'avec les élèves de son école. Elle porte aussi le calendrier : fuseau horaire, semaine de
  classe, années scolaires, trimestres, vacances, grille horaire.
- **La classe** (`classes`, adhésions dans `class_members`) est un **sous-groupe d'organisation**, un
  dossier. Ce n'est **pas** une frontière d'accès pour le prof : il voit tous les élèves, y compris
  ceux qui n'ont aucune classe active (rubrique « Non assignés »).

Ce code permet à l'admin de créer écoles et classes, d'importer des élèves, de composer les classes
d'une nouvelle année, de gérer les comptes et de sauvegarder les exercices. Il permet au prof de
gérer son emploi du temps, les codes d'inscription et le courriel de bienvenue. Il permet à l'élève
de 2nde de répondre une fois à la question d'âge.

## Carte du code

### Admin : écoles

- Page `src/routes/(protected)/dashboard/admin/schools/+page.server.ts` : actions `create`,
  `update`, `delete`, `bulk_create`. Validation `schoolUpsertSchema` (nom, ville, pays requis ;
  adresse, logo, UAI facultatifs) dans `src/lib/server/validation/schools.ts`.
- Recherche dans l'Annuaire de l'éducation nationale : `src/routes/api/admin/annuaire/search/+server.ts`,
  un proxy vers `data.education.gouv.fr` (jeu `fr-en-annuaire-education`). La réponse externe est
  validée par Zod (`annuaireResponseSchema`) avant d'être renvoyée.
- Fuseau horaire et semaine de classe : `src/routes/api/admin/schools/[schoolId]/config/+server.ts`
  (GET, PUT), schéma `updateSchoolConfigSchema` (`src/lib/server/validation/school-config.ts`). La
  semaine est rangée dans `schools.timetable.week_config`. Écran : `src/lib/components/admin/SchoolConfigModal.svelte`,
  avec `TimezoneSelect.svelte` et `WeekConfigEditor.svelte`. Liste des fuseaux :
  `src/lib/utils/timezones.ts` (`ALL_TIMEZONES`, `DEFAULT_TIMEZONE = 'Europe/Paris'`).
- Organisation d'une école (années, trimestres, vacances, grille horaire, duplication d'une année) :
  `src/routes/(protected)/dashboard/admin/schools/[schoolId]/organisation/+page.server.ts`. Les
  schémas viennent de `src/lib/server/validation/academic.ts`, décrit dans
  [cours-et-chapitres.md](cours-et-chapitres.md). Un doublon refusé par la base (nom déjà pris,
  `unique_school_year` ; autre année déjà active, `idx_one_active_year_per_school`) rend un 409 au
  message clair, via `schoolYearConflictMessage` (`src/lib/server/school-year-errors.ts`), dans
  les actions qui créent, modifient ou dupliquent une année.

### Admin : classes

- Page `src/routes/(protected)/dashboard/admin/classes/+page.server.ts` : actions `create`,
  `update`, `deactivate`, `activate`. Le code d'inscription est saisi ou tiré par la fonction SQL
  `generate_join_code`. Un code saisi à la main a **8 à 10 caractères** (`JOIN_CODE_MIN_LENGTH`,
  `src/lib/server/validation/admin.ts`, décision du 2026-12-08) : la page du lien d'inscription
  montre la classe d'un code ouvert, un code court se devinerait. `update` n'applique la longueur
  minimale qu'à un code qui change : les codes existants plus courts restent valables. À la création, la classe prend l'**année active de son école**
  (`school_year_id`) ; une école sans année active donne une classe sans année et un avertissement
  à l'admin, une classe sans école reste sans année. `update` ne touche pas à l'année.
- **Composer une classe** pour une nouvelle année : page
  `src/routes/(protected)/dashboard/admin/classes/composer/+page.server.ts` (destinations = classes
  actives d'une année non terminée), candidats lus par
  `src/routes/api/admin/class-composition-source/+server.ts`, écriture par
  `src/routes/api/admin/compose-class/+server.ts`, qui appelle la fonction SQL `admin_compose_class`.
- Ajout ou retrait un par un : `src/routes/api/admin/add-to-class/+server.ts`,
  `src/routes/api/admin/remove-from-class/+server.ts`. Retirer **archive** l'adhésion
  (`status = 'archived'`), ne la supprime pas ; ajouter un élève archivé le réactive.
- Les **classes d'un élève** montrées par l'admin (étiquettes de sa fiche, Admin › Utilisateurs)
  sont ses inscriptions **actives** seulement : `activeClassIds`
  (`src/lib/server/admin-user-classes.ts`) dans `add-to-class`, `remove-from-class`,
  `users/[id]`, `class-students` et `search-users/pending`, et la jointure de la fonction SQL
  `search_users_unaccent` (migration `20261201203257_recherche_admin_classes_actives`). Une classe
  quittée n'y apparaît plus (décision de David du 2026-12-01) ; son inscription archivée reste en base.

### Admin : comptes et élèves

- Page `src/routes/(protected)/dashboard/admin/users/+page.svelte` (+ `+page.server.ts`). Elle
  appelle : `src/routes/api/admin/search-users/+server.ts` (fonction SQL `search_users_unaccent`,
  3 caractères minimum ; une panne de la fonction rend 500, et l'écran affiche « La recherche a
  échoué » au lieu de « Aucun résultat trouvé » ; de même pour les comptes en attente), `src/routes/api/admin/search-users/pending/+server.ts`,
  `src/routes/api/admin/class-students/+server.ts`, `src/routes/api/admin/users/[id]/+server.ts`
  (PATCH : prénom, nom, rôle, école, `is_test`), `src/routes/api/admin/users/[id]/status/+server.ts`
  (approuver, refuser), et les routes d'adhésion ci-dessus. Pour un élève approuvé, le panneau
  porte « Réinitialiser le mot de passe » (`src/lib/components/admin/StudentPasswordReset.svelte`
  → `src/routes/api/admin/users/[id]/password/+server.ts`) : mot de passe provisoire affiché une
  fois, à changer à la connexion suivante ([auth.md § Mots de passe des élèves](auth.md#mots-de-passe-des-élèves)).
  La route refuse aussi elle-même un compte en attente ou refusé (409, L212), même par appel direct.
  Le panneau lit le **statut** du profil (`pending`, `approved`, `rejected`) pour choisir entre ce
  bouton et le bloc d'approbation : chaque source de la liste le rend donc. `search_users_unaccent`
  ne le rend pas, `search-users` le lit à part dans `profiles`, avec le nom complet (une panne rend 500) ;
  `class-students` le demande dans sa jointure. Sans lui, le bouton n'apparaissait jamais après une
  recherche (V320, 2026-12-18).
- **Supprimer définitivement un élève** (David, 2026-11-25) : pour l'admin seulement (vrai
  compte admin ou élévation, `canDeleteStudents` du `+page.server.ts`), un encadré rouge en bas
  de la fiche de tout élève (`src/lib/components/admin/StudentDeletion.svelte`). La fenêtre dit ce
  qui disparaît ; l'admin retape le nom affiché (« Prénom Nom », sinon nom complet, sinon
  adresse : `src/lib/utils/student-deletion.ts`), bouton grisé sinon. Route
  `src/routes/api/admin/users/[id]/delete/+server.ts` (DELETE) : admin, UUID, Zod, jamais
  soi-même, 20 suppressions par heure et par admin, élève seulement (403 sinon, 404 s'il n'existe
  plus), nom revérifié (400). Puis le déroulé de la page Profil (`deleteStudentAccount`,
  [rgpd.md § 7.2](conformite/rgpd.md#72-droit-a-loubli)), la personne qui a cliqué notée dans
  `account_deletion_audit.requested_by` (le prof, même en mode administration) ; si cette ligne ne s'écrit pas, 500 et rien n'est
  supprimé (par l'élève lui-même, un journal en échec ne bloque pas). L'élève sort des listes, la fiche se ferme. Chez les
  autres, son nom devient « Élève supprimé » dans l'historique des échanges, et les notifications
  qui le citent disparaissent (celle du prof à l'approbation comprise, `about_user_id`). Retirer un
  élève d'une classe, lui, ne fait qu'archiver l'adhésion (ci-dessus).
- **Import d'élèves** : `src/routes/(protected)/dashboard/admin/import-students/+page.server.ts`,
  action `import`. Les élèves vont dans `pending_students` (avec `class_ids` résolus depuis les
  codes de classe). Chaque élève est validé avant toute écriture (`importedStudentsSchema` :
  courriel, prénom et nom de 100 caractères au plus, 20 codes de classe au plus, 1 000 élèves par
  import) et son niveau est ramené à son code (« 6ème » → `6`, `gradeFlexibleSchema`) ; une erreur
  rend 400 en nommant l'élève (« Élève n° 3 : Courriel invalide »). Une panne de la base pendant l'import rend 500
  (« Impossible de vérifier l'état actuel » si la lecture d'un profil existant échoue), jamais
  « Données invalides », réservé à un JSON illisible. Un élève dont le profil existe déjà est rattaché directement : `school_id`,
  `grade`, adhésions `class_members`. L'activation à la première connexion est décrite dans
  [auth.md](auth.md).
- Schémas Zod de ces écrans : `src/lib/server/validation/admin.ts`. Les actions des classes
  (`adminClassCreateSchema`, `adminClassUpdateSchema`, `adminClassIdSchema`) bornent le nom
  (100 caractères), la description (500), exigent un UUID pour la classe et l'école, un code de
  niveau connu, et un code d'inscription en `[A-Z0-9_-]` de 10 caractères au plus (mis en
  majuscules ; obligatoire en modification, généré par la base s'il est vide à la création).
  L'action `delete` des écoles valide `id` comme l'action `update`.

### Admin : cours particuliers

Chantier `invitation-cours-particulier` ([journal archivé](../archive/wip/invitation-cours-particulier-progress.md), clos le 2026-12-02) :
l'admin invite un élève sans code de classe ; le parent reçoit un lien qui crée
le compte et la classe (page du lien : § « Page du parent » ci-dessous). Chantier
`parcours-inscription` (décisions du 2026-12-27) : même accord du parent **à tout âge**, choix de la
classe, carnet de liaison d'office, aucune inscription par code. Table et accès :
[base-de-donnees.md § Cours particuliers](base-de-donnees.md).

- Page `src/routes/(protected)/dashboard/admin/cours-particuliers/+page.svelte` (+ `+page.server.ts`),
  entrée « Cours particuliers » du menu admin. `requireAdmin` à chaque chargement et chaque action.
  L'école est **toujours** celle du réglage `schools.is_private_lessons` (Akadada), relue par le
  serveur ; le formulaire n'en envoie aucune. Sans année scolaire commencée (`current_school_year`),
  l'écran le dit et l'envoi est refusé (409).
- **Aucune inscription par code** (D8) : `resolve_open_class_by_code`, par où passent toutes les
  inscriptions, ignore les classes de l'école `is_private_lessons`, même `registration_open`
  (migration `20261227094748`, qui ferme aussi celles qui étaient ouvertes). « Mes classes » et la
  page admin des classes n'affichent ni code, ni lien, ni bouton d'ouverture pour elles ;
  `toggleRegistration` refuse de les ouvrir (409).
  L'import d'élèves ignore aussi leurs codes.
- **Classe** (D8) : « Nouvelle classe » (défaut) ou une classe active de l'école, gardée dans
  `private_lesson_invitations.target_class_id` et vérifiée à l'envoi (`class_unavailable`). Classe
  archivée ou supprimée avant le clic du parent : l'élève reçoit une classe neuve, le parent n'est
  pas bloqué ; la liste des invitations le dit.
  **Nom de la classe neuve** (S5, 2026-12-27) : champ prérempli avec le prénom et le niveau court
  (`defaultClassName`, `src/lib/utils/private-lesson-class-name.ts`), gardé dans
  `private_lesson_invitations.class_name`, colonne fermée aux comptes connectés. Refusé à l'envoi
  (`class_name_taken`) si une classe active de l'école ou une invitation ouverte le porte déjà, casse
  et espaces ignorés ; un nom pris **après** l'envoi ne bloque pas le parent. Groupe choisi : le
  serveur garde un nom de secours, au cas où ce groupe serait archivé (non réservé : deux classes
  peuvent alors porter le même nom, sans autre effet). Même règle sur la fiche d'un
  élève qui a déjà un compte. L'identifiant, lui, ne sert qu'à se connecter.
  Une classe nommée d'après l'**identifiant** d'un de ses élèves (`JADE123`, classe neuve d'une
  invitation d'avant ce champ) n'est jamais proposée, même renommée (son salon garde l'ancien nom) : un camarade y
  lirait cet identifiant. Pour un petit groupe, créer d'abord une classe à son nom.
- Actions `invite` (prénom, adresse du parent, niveau, classe), `resend`, `cancel`. Schémas :
  `src/lib/server/validation/private-lessons.ts` — mêmes règles de prénom et d'adresse que
  l'inscription par le parent (`childFirstnameSchema`, `parentContactEmailSchema` de
  `validation/auth.ts`), adresse au format de la contrainte de la base, niveau en code
  (`'5'`, pas `'5e'`).
- Écritures : `src/lib/server/private-lessons/invitations.ts`, en `service_role` après la garde
  (la base n'ouvre aucune écriture aux comptes connectés). Jeton de 32 octets (base64url), seul son
  sha256 est en base. `email_sent_at` et `sent_count` ne bougent que si Brevo accepte le courriel :
  un refus laisse l'invitation dans la liste, « Courriel non parti », à renvoyer. La liste montre
  les invitations ni utilisées ni annulées ; une expirée y reste jusqu'à sa purge et peut être
  renvoyée.
- **Inviter** : refusé si une invitation ouverte existe déjà pour le même prénom (sans tenir compte
  de la casse) et la même adresse — on passe par « Renvoyer ».
- **Renvoyer** : nouvelle empreinte et 7 jours neufs, l'ancien lien ne s'ouvre plus. Refusé après
  usage ou annulation, pendant une réservation de moins de 5 minutes (parent en train de créer le
  compte), ou après 5 courriels. L'écriture est gardée par l'empreinte lue : de deux clics
  simultanés, un seul passe et un seul courriel part ; l'autre lit « L'invitation vient de
  changer : réessayez ». ⚠️ Assumé (décision 9) : si Brevo refuse le courriel d'un renvoi, l'ancien
  lien est déjà mort ; la liste affiche « Courriel non parti » et l'admin renvoie.
- **Annuler** : refusé pendant une réservation de moins de 5 minutes (la création du compte
  échouerait à sa dernière étape).
- **Limite de débit** : 20 « Inviter » ou « Renvoyer » par heure et par admin
  (`checkPrivateLessonInvitationRateLimit`, `src/lib/server/rateLimiter.ts`, fermée en cas de panne) :
  le quota de Brevo (300 courriels par jour) sert aussi aux consentements et au carnet.
- Courriel : `src/lib/email-templates/private-lesson-invitation.ts` (« Créez l'espace de <prénom>
  sur Chiphre »), envoyé par `sendPrivateLessonInvitationEmail` (`src/lib/server/email/brevo.ts`).
  Lien `https://www.chiph.re/auth/register/invitation/<jeton>`. Le courriel ne nomme pas l'école ;
  il présente Chiphre comme « la plateforme éducative personnelle de M. Le Jolly » (David, 2026-12-02).
- **Habillage des deux courriels** (invitation et courriel final, maquette B choisie par David le
  2026-12-02) : `src/lib/email-templates/private-lesson-layout.ts` (`wrapPrivateLessonEmail`) —
  bandeau crème avec la spirale (`static/images/email/logo-chiphre.png`, fond transparent, servie
  par le site : rien avant la mise en prod) et « Chiphre », titre à empattements, bouton orange,
  signature « M. Le Jolly, Professeur de mathématiques ». Mise en page par tableaux et styles en
  ligne ; image bloquée par la messagerie → texte et bouton restent lisibles. Orange cuivré
  `#b85309` (texte blanc à 4,9 : 1, David, 2026-12-02) ; cadre de 600 px entre commentaires
  conditionnels `<!--[if mso]>` pour Outlook de bureau, qui ignore `max-width`.
- **Purge à 30 jours** (décision 8 de David, 2026-11-25) : `purgeEndedInvitations` efface les
  invitations utilisées, annulées ou expirées depuis plus de 30 jours (date d'utilisation,
  d'annulation, sinon d'expiration). Cron Vercel quotidien `src/routes/api/cron/invitations-cours-particulier/+server.ts`
  (`vercel.json`, 3 h 30 UTC), lançable depuis `/dashboard/admin/cron` ; journal
  `background_job_runs` (job `private_lesson_invitations_purge`), nombres seulement.
- **Page du parent** `src/routes/(public)/auth/register/invitation/[token]/` (publique, sans
  session ; décrite aussi dans [auth.md](auth.md#invitation-de-cours-particulier-authregisterinvitationtoken)).
  `load` lit l'invitation par `get_private_lesson_invitation` (service role) : prénom, niveau,
  école, échéance ; jamais l'adresse du parent. Lien mal formé, inconnu, expiré, annulé ou utilisé :
  la même page « Ce lien n'est plus valable », rien de révélé. Formulaire
  (`privateLessonRedeemFormSchema`) : mot de passe deux fois, case CGU, case d'accord du parent (même texte
  à tout âge, D9) ; le prénom n'est pas un champ. Limite par IP des inscriptions (`checkSignupRateLimitByIP`) sur
  l'action `create`.
- **Création** : `redeemInvitation` (`src/lib/server/private-lessons/redeem.ts`), en service role.
  1. **Réservation** : `claimed_at` posé par un `update` gardé (empreinte du lien, ni utilisée ni
     annulée, pas expirée, réservation absente ou de plus de 5 minutes). De deux validations
     simultanées, une seule réserve ; l'autre lit « déjà en cours de création » (409).
  2. **Compte** par `createChildAuthUser` (`src/lib/server/child-registration.ts`, identifiant
     `prenom` + 3 chiffres, domaine fictif), **sans** code de classe : `handle_new_user` le crée en
     attente, puis le serveur le passe `approved` avec l'école et le niveau de l'invitation.
  3. **Classe** choisie par l'admin si elle est encore active ; sinon une classe neuve au nom gardé dans l'invitation (`class_name`), école et niveau de
     l'invitation, année en cours (`current_school_year`), `registration_open = false`, code tiré
     par `generate_join_code` ; l'enfant y est inscrit (`class_members`).
  4. **CGU** (`terms_acceptances`), puis **consentement** : demande `parental_consents` à l'adresse
     de l'invitation, accordée aussitôt par `grant_parental_consent` avec l'IP et le navigateur de
     la requête ([conformite/consentement-parental.md](conformite/consentement-parental.md)).
  5. **Invitation utilisée** : `used_at`, `student_id` et `class_id` ensemble, gardés sur NOTRE
     `claimed_at` et `cancelled_at is null`. Une annulation passée entre-temps (l'admin est refusé
     pendant une réservation, mais une réservation périmée ne le retient plus) fait échouer la
     création.
  6. **Carnet de liaison** (D10), une fois l'invitation utilisée : activé dans la classe
     (`enableClassCarnet`, jamais avant : pas de courriel pour un compte orphelin), adresse du parent confirmée par son
     accord et lien émis (`issueLinkForNewConsent`, `src/lib/server/carnet/envois.ts`). ⚠️ Activer le
     carnet d'un groupe existant fait partir, au passage de nuit, le lien des autres parents du
     groupe qui ont donné leur accord et n'en ont pas.
  7. **Courriel final** au parent (`sendPrivateLessonWelcomeEmail`,
     `src/lib/email-templates/private-lesson-welcome.ts`, objet « Chiphre : l'espace de <prénom> est
     prêt ») : identifiant, adresse de connexion et lien du carnet, en un seul courriel. Son échec
     n'annule rien ; l'écran affiche l'identifiant dans tous les cas, et le lien du carnet, que
     personne ne connaît, est révoqué : le passage de nuit du carnet en envoie un autre.

  Si le parent a donné l'adresse de l'élève (facultative), `requestStudentEmail` lui écrit pour la
  confirmer. Celle du parent est refusée avant toute création ; prise par un autre compte ou en panne,
  le compte est créé sans elle : le parent ne le lit pas, la fiche de l'élève le dit au prof si elle est
  prise. Voir [auth.md](auth.md#ladresse-personnelle-de-lélève).

  Échec à une étape 2 à 5 : la classe **neuve** puis le compte sont supprimés ; une classe existante n'est jamais touchée (le profil, l'adhésion, les CGU
  et le consentement partent avec le compte), la réservation est retirée, le lien reste valable
  (« Réessayez dans un instant »). École sans année en cours : même chose. Défait **en partie**
  (suppression de la classe ou du compte en échec) : la réservation n'est pas retirée (le lien
  reste bloqué 5 minutes) et le journal nomme compte et classe « à retirer » à la main.

- **Passage d'un élève qui a déjà un compte** (S3 et D7 du chantier `parcours-inscription`,
  2026-12-27) : `src/lib/components/admin/StudentPrivateLessons.svelte`, sur la fiche (admin
  seulement), → `src/routes/api/admin/users/[id]/private-lessons/+server.ts` (GET, POST, PATCH pour
  renvoyer, DELETE pour annuler) → `src/lib/server/private-lessons/transfers.ts`.
  - La demande est une invitation avec `transfer_student_id` : même lien, plafonds et purge ; elle
    figure aussi dans la liste « Cours particuliers » (« a déjà un compte »). Une seule ouverte par
    élève.
  - Refusée si : pas un élève validé, prénom qui n'en est pas un (l'élève peut le changer, et il
    part dans un courriel), déjà dans une classe de l'école, adresse du parent = celle de l'élève,
    adresse de l'élève prise, invitation ordinaire ouverte pour le même enfant (son lien créerait un
    second compte), deux autres adresses de parents déjà actives (pas de place au carnet).
  - Page du parent : la même route, action `accept`, l'accord seul (`TransferConsent.svelte`).
  - Le passage : fonction SQL `apply_private_lesson_transfer`, **une transaction** (échec : rien n'a
    changé, lien valable) : école, niveau, classe choisie ou neuve (nom de la demande, « Jade 4e », jamais
    l'identifiant), classes des autres écoles archivées, accord avec sa preuve. Un élève mis entre-temps
    dans une classe de l'école y reste. Réponse perdue : le serveur relit et finit.
  - Ensuite, sans rien annuler en cas d'échec : carnet, confirmation de l'adresse de l'élève (sauf
    si une autre a été saisie sur la fiche depuis), courriel final
    (`src/lib/email-templates/private-lesson-transfer.ts`), avec l'identifiant.
  - **Identifiant** (décision de David, 2026-12-28 : l'élève se connecte au choix par son adresse ou un
    identifiant, et le parent d'un cours particulier est toujours informé) :
    `src/lib/server/private-lessons/login-id.ts`, `giveLoginId`, juste après la transaction.
    L'adresse du compte est rangée dans `student_emails`, puis `auth.users` et `profiles` prennent
    l'adresse fictive ; un échec défait, le passage reste valable et l'élève garde son adresse. Il
    reçoit l'identifiant par `sendLoginIdCreated`. **Exception** : élève qui avait déjà un
    identifiant et aucune adresse confirmée, le parent ne le lit pas (l'adresse de ce
    parent a pu être mal tapée ; « Mot de passe oublié » n'écrit qu'au parent qui a inscrit l'élève).
  - **Bouton « Créer un identifiant »** (`StudentLoginId.svelte`, admin seulement), sur la fiche d'un élève en
    cours particulier qui n'en a pas : `POST /api/admin/users/[id]/login-id`, 5 essais par heure ;
    prévient le parent (accord le plus récent) et l'élève. Adresse jamais confirmée : refus.
    La recherche d'utilisateurs trouve encore l'élève par son adresse, tapée en entier.
    Test : `tests/integration/identifiant-cours-particulier.test.ts`.
  - Test : `tests/integration/passage-cours-particulier.test.ts`.

- **Limites connues** (revues de la PR 3, 2026-11-25) :
  - une fonction tuée en route (délai de Vercel, crash) entre le compte et `used_at` laisse un
    compte approuvé et une classe ; la réservation se périme au bout de 5 minutes et un nouvel
    essai crée un second compte. L'orphelin est supprimé la nuit suivante (§ « Comptes
    orphelins », PR 4) ;
  - les journaux de requêtes de Vercel gardent le chemin, donc le jeton (comme `/carnet/[token]`) ;
  - le formulaire marche aussi sans JavaScript : la page porte `strict-origin` (Referer réduit à
    l'origine, jamais le chemin) ; avec l'ancien `no-referrer`, un POST natif partait avec
    `Origin: null`, refusé par la garde CSRF (écart E98).

- **Comptes orphelins** (PR 4, décision de David du 2026-11-25 : suppression automatique) :
  `src/lib/server/private-lessons/orphans.ts`. À la création, `redeemInvitation` pose sur le
  compte la marque serveur `app_metadata.private_lesson_invitation_id` (`INVITATION_MARK`, par
  `createChildAuthUser`) ; elle tombe au succès (`clearInvitationMark`). Le cron de nuit des
  invitations appelle ensuite `cleanupOrphanAccounts` : chaque compte encore marqué depuis plus
  d'une heure (`auth.admin.listUsers`, toutes les pages) est regardé.
  - invitation utilisée par CE compte → succès dont la marque n'est pas tombée : marque retirée ;
  - invitation présente, pas utilisée par lui, compte jamais connecté → **orphelin** : sa classe
    puis son compte sont supprimés. La classe visée : même nom que l'identifiant, même école,
    inscriptions fermées, née après le compte, et dont il est le seul élève (ou sans élève, née
    dans l'heure qui suit le compte). Une classe plus ancienne de même nom (identifiant libéré
    puis redonné) n'est jamais touchée. Classe non supprimée → le compte reste marqué, la nuit
    suivante recommence ;
  - compte déjà connecté, ou invitation disparue (purgée) → gardé, journalisé « à vérifier ».

  Seuls les comptes marqués sont regardés : aucun autre élève ne peut être supprimé par ce
  nettoyage. Un compte en échec n'arrête pas les suivants. Le cron lance le nettoyage puis la
  purge, indépendants : l'échec de l'un n'empêche pas l'autre, le passage est alors noté
  `failed` avec le rapport partiel. Le rapport (`checked`, `cleared`, `deleted`, `kept`,
  `failed`) va dans `background_job_runs` (clé `orphans`), sans prénom ni adresse.

- **Réponse perdue à l'étape 5** de `redeemInvitation` (erreur réseau après l'écriture) :
  l'invitation est relue avant de rien défaire ; si elle désigne déjà le compte, c'est un succès
  (défaire effacerait l'invitation avec le compte, cascade).
- Tests : `tests/integration/invitations-cours-particuliers-orphelins.test.ts` (succès : marque
  retirée ; orphelin de plus d'une heure supprimé avec sa classe ; de moins d'une heure, connecté,
  invitation disparue, non marqué : gardés ; classe partagée gardée),
  `tests/integration/invitations-cours-particuliers-parent.test.ts` (création complète,
  double validation, liens plus valables, réservation récente ou périmée, annulation pendant la
  création, école sans année, courriel final refusé, classe existante, carnet, Terminale, sur la
  vraie base), `tests/integration/cours-particuliers-sans-code.test.ts` (code refusé),
  `src/routes/(public)/auth/register/invitation/[token]/__tests__/page.server.test.ts`,
  `tests/integration/invitations-cours-particuliers-envoi.test.ts` (écritures, doublon,
  renvoi et renvois simultanés, annulation, purge, sur la vraie base),
  `src/routes/(protected)/dashboard/admin/cours-particuliers/__tests__/garde.test.ts` (prof non
  élevé et élève refusés avant tout envoi, limite de débit), `src/lib/server/validation/__tests__/private-lessons.test.ts`,
  `src/lib/email-templates/__tests__/private-lesson-invitation.test.ts`,
  `src/routes/api/cron/invitations-cours-particulier/__tests__/route.test.ts`.

### Admin : sauvegarde des exercices, réglages

- Page `src/routes/(protected)/dashboard/admin/backup/+page.svelte` (« Sauvegarde des banques »,
  entrée « Sauvegarde » du menu admin) : un titre et deux cartes de même forme, une par banque
  (contenu de la sauvegarde, bouton « Télécharger la sauvegarde », restauration, bilan). Carte des
  exercices : `src/lib/components/admin/ExerciseBankBackup.svelte` (archive .zip avec les images ;
  JSON seul et SQL en « autres formats »). Aucun mot du lore sur cette page. Routes
  `src/routes/api/admin/exercises/backup/+server.ts` (GET : export JSON ou SQL ; POST : restauration)
  et `src/routes/api/admin/exercises/backup-stats/+server.ts`. Logique :
  `src/lib/server/admin/exercise-backup.ts` (`getBackupStats`, `exportBackupJSON`,
  `exportBackupSQL`, `restoreFromBackup`). Format et bornes : `src/lib/server/validation/backup.ts`
  (`BACKUP_FORMAT = 'chiphre-backup'`, 50 Mo au plus, plafond par table dans `MAX_RECORDS`).
  Accès (David, 2026-12-23, L238) : `requireBackupAdmin` (`src/lib/server/admin/backup-access.ts`)
  passe la garde `requireAdmin`, puis rend le client **service**. Aucune policy n'ouvre à l'admin les
  exercices privés du prof ni l'écriture d'un exercice : avec son client, le fichier était incomplet
  sans erreur. Partout ailleurs, la RLS les lui cache toujours. Les lectures sont paginées par 1000 ;
  un remplacement qui ne touche aucune ligne est compté en échec. L'hébergeur refuse
  plus de 4,5 Mo par requête : le fichier part en flux, et la page découpe la restauration en envois
  de 3 Mo (`src/lib/utils/backup-batches.ts`), donc un envoi refusé n'annule pas les précédents ;
  relancer est sans danger. Un auteur restauré est prof ou admin, jamais élève ; un lien de partage
  révoqué depuis la sauvegarde reste révoqué. Tests :
  `tests/integration/sauvegarde-exercices-admin.test.ts`.
  Quatre tables : `exercises`, `exercise_templates`, `exercise_favorites`, `exercise_share_tokens`.
  Rangement de l'exercice (L244, 2026-12-23 ; `src/lib/server/admin/exercise-backup-placement.ts`) :
  ses notions, ses thèmes, ses points du programme, son sujet d'examen avec le numéro et son type de
  source partent dans son enregistrement (`classifications`, `theme_ids`, `point_ids`,
  `exam_paper_id`, `exam_exercise_number`, `source_type_id`), en JSON comme en SQL. « Remplacer »
  remet le rangement exactement comme dans le fichier : ce qui a été ajouté depuis est retiré
  (David, 2026-12-23). Un fichier antérieur, sans ces clés, laisse le rangement en place. Un élément
  qui ne peut pas revenir (disparu, notion ou thème archivés et pas déjà posés, point hors des notions de l'exercice, numéro de
  sujet pris par un autre exercice) est écarté et l'exercice revient sans lui : le compte rendu JSON
  le signale, le fichier SQL l'écarte sans rien dire. Les listes de référence elles-mêmes (arbre,
  thèmes, points, sujets) ne sont pas sauvegardées. Une sauvegarde d'avant le 2026-12-24 peut porter le
  thème libre (`topic`), les niveaux cochés (`grades`), la notion principale (`is_primary`) et l'ancien champ `variables` : elle est
  acceptée, ces champs sont ignorés (ADR 0058). Test :
  `tests/integration/sauvegarde-exercices-rangement.test.ts`.
  Le titre anglais (`exercises.translations`) est sauvegardé et restauré ; une sauvegarde antérieure
  à la colonne ne l'efface pas à la restauration. De même pour « possible aussi en… »
  (`exercises.extra_grades`, ADR 0058) : sauvegardé (JSON et SQL), restauré, gardé en place quand
  la sauvegarde ne le porte pas ; et pour la case « Hors programme » avec la note du prof
  (`off_programme`, `off_programme_note`), décochée avant les points du programme et recochée après
  eux, que la base refuse ensemble. Les versions d'un exercice (ADR 0044) suivent
  dans `versions` (export JSON et SQL) ; le contenu de premier niveau est celui de la dernière (il
  ne s'écrit jamais sur la ligne d'`exercises`, qui n'a plus de colonnes de contenu). À la
  restauration, chaque version est écrite par numéro (une version plus récente que la sauvegarde
  reste ; deux versions au même numéro → fichier refusé). Une sauvegarde sans `versions` devient la
  version 1 d'un exercice qui n'en a pas ; sur un exercice qui en a déjà, elle devient une
  **nouvelle** version (note « Restaurée depuis une sauvegarde antérieure aux versions »), jamais la
  v1 qu'une fiche peut pointer, et rien si son contenu est déjà celui de la dernière. Un exercice
  sans version (incohérence) est exporté sans contenu, avec `versions: []`, au lieu d'interrompre
  l'export.
  Catégorie et format ([ADR 0058](../adr/0058-classement-des-exercices.md)) : l'export garde la
  catégorie telle qu'en base ; à la restauration JSON, l'ancienne `automatisme` (sauvegarde d'avant
  le renommage des lignes) devient `technique` (`fromFormerCategory`), toute autre valeur passe
  telle quelle (1 à 50 caractères ; la contrainte, réduite aux quatre catégories, refuse ligne par
  ligne une valeur inconnue). Un vieux dump SQL en `automatisme`, rejoué tel quel, serait refusé. Le `format` est sauvegardé ; une sauvegarde antérieure à la colonne
  laisse le format en place. _Vérifié le 2026-12-21._
  Ce n'est **pas** une sauvegarde de la base : voir
  [procedure-restauration.md](../pratiques/procedure-restauration.md).
- **Modèles de questions et images des deux banques** (2026-12-30, validé par David). Carte
  `src/lib/components/admin/QuestionBankBackup.svelte`. Aucune migration ; mêmes garde et client
  service (`requireBackupAdmin`).
  - Lecture : `GET /api/admin/questions/backup?after=<id>` rend une page de 200 modèles dans
    l'ordre des identifiants (`exportQuestionPage`, `src/lib/server/admin/question-backup.ts`),
    chacun avec `classification_node_id` et `point_ids`. La page admin enchaîne les pages
    (`fetchQuestionPages`, `src/lib/utils/bank-backup-client.ts`) : la banque pèse ~45 Mo de texte,
    l'hébergeur plafonne une réponse d'un bloc.
  - Images : `GET /api/admin/backup/images?bank=exercises|questions` liste le compartiment
    (`exercise-images`, `question-images`, dossiers parcourus, marqueur de dossier vide ignoré),
    `GET …/images/file` rend un fichier (tout fichier du compartiment se sauvegarde, même s'il
    n'est pas une image : `storedPathSchema` n'interdit que de sortir du compartiment ; type neutre,
    jamais affiché). `POST …/images` (formulaire, mot `RESTAURER`) remet une image **absente**,
    plus strictement : `imagePathSchema` (segments simples, extension d'image), contenu confronté à
    l'extension, 4 Mo au plus, SVG seulement pour les exercices (qui en acceptent déjà au dépôt),
    jamais d'écrasement (`src/lib/server/admin/backup-images.ts`). Un refus dit sa raison
    (`ImageRefusal`). Une image illisible pendant la sauvegarde l'arrête, avec son nom.
  - Archive : assemblée et lue **dans le navigateur** (`src/lib/utils/bank-archive.ts`, jszip) :
    `sauvegarde.json` (banque, date, comptes), `donnees.json`, `images/<chemin>`. Une archive d'une
    autre banque, abîmée, de plus de 500 Mo, ou à qui il manque une image annoncée est refusée avant
    tout envoi. Pour les modèles, **tout le fichier** est validé avant le premier lot
    (`questionBackupDefect`, schéma de `src/lib/utils/question-backup-format.ts`) : un modèle abîmé
    au milieu ne laisse pas le début restauré. Pour les exercices, `donnees.json` est le JSON de
    `exportBackupJSON`, inchangé ; un `.json` seul se restaure toujours.
  - Restauration : `POST /api/admin/questions/backup` par lots de 100 modèles et 3 Mo au plus
    (`splitQuestionBackup`), format `chiphre-backup-modeles` revalidé par Zod côté serveur : un lot
    invalide n'écrit rien, et la page s'arrête là. `POST …/backup/preview` compare d'abord les
    identifiants du fichier à la base, sans écrire.
    « Remplacer » remet contenu **et** rangement comme dans le fichier (un point ajouté depuis est
    retiré), dans l'ordre que les règles de la base imposent : retirer les points en trop, écrire le
    modèle, poser les points qui manquent ; si la base refuse le modèle, les points retirés sont
    remis. `updated_at` est réécrit par la base (date du jour), pas `created_at`.
    Nœud disparu ou archivé : un modèle neuf revient sans rangement ni points, un modèle présent
    garde son rangement ; point disparu ou refusé par `question_template_points_check_rules` :
    signalé, le modèle revient sans lui. Auteur disparu (ou élève) : un modèle neuf revient sans
    auteur, un modèle présent garde le sien. Panne passagère pendant les rattachements d'un modèle
    neuf : il est retiré et compté en échec, pour qu'une relance en « garder » le reprenne en entier
    (présent, il serait « gardé » sans ses points). Chaque écriture relit ses lignes (`.select()`).
  - **Le fichier n'est pas repassé par le schéma de l'éditeur** (décision à confirmer par David,
    signalée par l'audit de sécurité du 2026-12-30) : une sauvegarde rend ce qu'elle a pris. Mesuré
    sur la base locale, 2 modèles sur 7 132 seraient refusés par l'éditeur d'aujourd'hui (plus de
    50 variations, énoncé vide) ; ils reviennent, avec un avertissement « l'éditeur le refuserait »
    dans le bilan. Conséquence : restaurer en « remplacer » une archive retouchée à la main publie
    son contenu tel quel ; seul l'admin le peut, après avoir tapé `RESTAURER`.
  - Accès : six routes, admin seul, refus avant toute lecture et sans client service
    (`tests/integration/sauvegarde-banques-acces.test.ts`, vraies sessions prof, élève, visiteur).
  - Mesuré le 2026-12-30 sur la base locale (7 132 modèles, 254 images) : sauvegarde 7 s, archive
    de 13,6 Mo ; « remplacer » toute la banque par elle-même : 72 lots, rien de changé.
  - Tests : `tests/integration/sauvegarde-modeles-questions.test.ts` (règles de la base et stockage
    pour de vrai, panne simulée au milieu), `src/lib/utils/__tests__/bank-archive.test.ts`,
    `src/lib/server/admin/__tests__/backup-images.test.ts`.
- Page `src/routes/(protected)/dashboard/admin/settings/+page.svelte` : version de l'application et
  carte de configuration des signalements de bugs. Le réglage de numérotation des listes, qui ne
  valait que pour le navigateur de l'admin, est retiré (V120, 2026-11-28 ;
  [utilitaires-et-demos.md](utilitaires-et-demos.md)).
- `src/lib/components/admin/TypedConfirmDialog.svelte` : boîte de confirmation où l'on tape un mot
  (nom de l'école, `RESTAURER`…). Le serveur revérifie avec `assertTypedConfirmation`
  (`src/lib/server/confirmAction.ts`).

### Professeur

- Page `src/routes/(protected)/dashboard/teacher/classes/+page.server.ts` : liste des classes avec
  élèves (filtrés par le **mode test**), élèves « Non assignés », état du courriel de bienvenue,
  emploi du temps (heures de l'école de chaque classe, `classes[].timetable`). Actions :
  `createScheduleEntry`, `updateScheduleEntry`, `deleteScheduleEntry`
  (schémas dans `src/lib/server/validation/classes.ts`), `associateCourse` (Google Classroom),
  `toggleRegistration` (`classes.registration_open`), `newJoinCode`. À côté du code : « Copier »,
  « Copier le lien » (lien d'inscription `/auth/register?code=…`, `classSignupPath`), « QR code »
  de ce lien et « Nouveau code » (`newJoinCode`, toujours après une fenêtre de confirmation ;
  [auth.md § Inscription autonome](auth.md#inscription-autonome-authregister)).
  `?classe=<id>` ouvre l'onglet de cette classe (`initialClassTab`,
  `src/lib/utils/initial-class-tab.ts`) ; classe absente de la liste ou pas de paramètre : la
  première. Sert aux captures de la doc, qui visent la classe fictive « Seconde Locale ».
- **Cours particuliers : cours datés** (`class_lessons`, 2026-12-27) : dans une classe de l'école
  `is_private_lessons`, `src/lib/components/classes/ClassLessonsCard.svelte` remplace la grille.
  Une ligne par cours, date et heures de Paris ; « chaque semaine » écrit une ligne par semaine
  (53 au plus), reliées par `series_id`. Actions `addLessons`, `moveLesson`, `cancelLesson`,
  `restoreLesson`, `deleteLesson` → `src/lib/server/class-lessons.ts`, règles pures dans
  `src/lib/utils/class-lessons.ts`. Déplacer et annuler passent par `move_class_lesson` et
  `cancel_class_lesson` (droits de l'appelant), qui refusent un cours passé. « Et les suivants »
  laisse en place les cours déjà déplacés ou annulés à part ; à l'annulation, la suite est effacée.
  `GET /api/teacher/current-lesson` (professeur, admin ; `loadCurrentLesson`) rend la classe et les
  heures du cours prévu qui a lieu maintenant, ou `null` ; usage :
  [cours-et-chapitres.md](cours-et-chapitres.md) (`findCurrentClass`).
- **Abonnement de l'agenda du professeur** (2026-12-27) : carte
  `src/lib/components/classes/CalendarLinkCard.svelte`, action `replaceCalendarLink`,
  `src/lib/server/lesson-calendar.ts`. `/agenda/[token]` rend, sans compte, les cours de toutes les
  classes actives de cours particuliers au format iCalendar (`src/lib/utils/lesson-calendar.ts`,
  heures en UTC), un an en arrière compris (ceux d'une classe fermée aussi), sans les cours annulés ou sautés. Le titre est le **nom de
  la classe**, prénom de l'élève compris s'il y figure (choix de David, 2026-12-27). Le jeton n'est
  montré qu'une fois, la base garde son empreinte ; lien faux ou remplacé : même 404 ; panne : 500,
  jamais un agenda vide, qui effacerait les cours chez l'abonné. Adresse en `https://`, pas
  `webcal://`, qui pourrait envoyer le jeton en clair. Tests :
  `tests/integration/abonnement-agenda-cours.test.ts`, `src/lib/utils/__tests__/lesson-calendar.test.ts`,
  `e2e/verifs/cours-particuliers-abonnement.spec.ts`. _Vérifié le 2026-12-27._
- **Heures prises dans l'agenda du professeur** (2026-12-27) : carte
  `src/lib/components/classes/BusyCalendarsCard.svelte` (actions `addBusyCalendar`,
  `removeBusyCalendar`), panneau `src/lib/components/classes/BusyDayPanel.svelte`, route
  `/api/teacher/busy-day`. `src/lib/server/busy-calendars.ts` lit le lien à chaque demande, sans rien
  garder : hôtes iCloud seulement, redirections comprises, 8 s et 5 Mo au plus. `busy-ics.ts`
  (`ical.js`, arrêté de force après 2 s : une invitation piégée le ferait tourner sans fin) n'en
  tire que des heures de Paris ; les rendez-vous annulés ou marqués « disponible » et
  les cours de Chiphre (`LESSON_UID_SUFFIX`) sont écartés, ceux d'une journée entière comptés à part.
  Le lien est un secret : ni rendu, ni journalisé, erreurs comprises. Agenda illisible : « Agenda
  indisponible », jamais une journée libre. Pour un cours « chaque semaine », seul le premier jour est
  regardé, le panneau le dit. Tests : `tests/integration/heures-prises-agenda.test.ts`,
  `src/lib/server/__tests__/busy-ics.test.ts`, `busy-calendars.test.ts`. _Vérifié le 2026-12-27._
- **Prochains cours vus par l'élève et le parent** (2026-12-27) : carte
  `src/lib/components/lessons/LessonAgendaCard.svelte`, sur le tableau de bord de l'élève
  (`loadStudentAgendas`, `src/lib/server/lesson-agenda.ts`, à ses droits) et dans le carnet de liaison
  (`carnet_payload`). Fuseau : `classes.time_zone`, action `setTimeZone`, liste fermée
  `LESSON_TIME_ZONES`. La conversion se fait à l'affichage seulement
  (`src/lib/utils/lesson-agenda.ts`) : sans changement d'heure dans le pays, l'heure locale bouge
  d'une heure deux fois par an. « Pas de cours du … » n'est écrit que si aucun cours n'a lieu pendant
  ces vacances. Tests : `tests/integration/cours-particuliers-carnet.test.ts`,
  `src/lib/utils/__tests__/lesson-agenda.test.ts`. _Vérifié le 2026-12-27._
- **Vacances d'une classe de cours particuliers** (2026-12-27) : carte
  `src/lib/components/classes/ClassHolidaysCard.svelte`, serveur `src/lib/server/class-holidays.ts`,
  actions `setHolidayMode`, `saveHoliday`, `deleteHoliday`, `keepSeries`. Réglage dans
  `class_holiday_settings` (`none` au départ, `academy`, `manual`), périodes dans `class_holidays`
  (deux jours de congé, bords compris). Un cours « chaque semaine » qui tombe dedans prend le statut
  `skipped`, posé par la base seule (triggers `class_lessons_skip_holidays` et
  `class_holidays_refresh_lessons`) à chaque écriture de cours ou de vacances ; un cours ponctuel,
  déplacé à part, annulé ou passé n'est jamais touché. `during_holidays` maintient toute la série.
  Dates officielles : jeu `fr-en-calendrier-scolaire` de data.education.gouv.fr (seul le nom de
  l'académie part) ; sa fin est le jour de la **reprise**, et sont écartées les lignes « Enseignants », celles d'une
  partie d'un territoire et les « Début des vacances… » (reprise pas encore publiée). Illisibles : message, rien ne change. Changer d'académie
  remplace les vacances à venir ; passer à la main garde la liste. Le cron hebdomadaire
  `/api/cron/vacances-cours-particuliers` ajoute les périodes publiées depuis, chacune une seule
  fois (`imported_periods`) : une date corrigée ou une période effacée le reste. Tests :
  `tests/integration/vacances-cours-particuliers.test.ts`, `src/lib/server/__tests__/class-holidays.test.ts`.
- **Groupes de la classe** (ADR 0054) : carte « Groupes » de chaque onglet de classe
  (`src/lib/components/classes/ClassGroupsCard.svelte`). Créer, renommer, supprimer (confirmation)
  un groupe, cocher ses élèves ; un élève coché alors qu'il est dans un autre groupe en change
  (« Léa passe de Besoin d'aide à Autonomes »), son groupe actuel est écrit à côté de son nom ; les
  élèves sans groupe forment « le reste de la classe ». Actions `createGroup`, `renameGroup`,
  `deleteGroup`, `setGroupMembers` (élèves en une chaîne `id,id`) ; schémas, lecture et refus
  traduits dans `src/lib/server/class-groups.ts`. Les comptes masqués par le mode test restent dans
  leur groupe quand le prof enregistre. Règles et accès :
  [base-de-donnees.md § Établissement et personnes](base-de-donnees.md#établissement-et-personnes).
  `GET /api/classes/[classId]/groups` (`src/routes/api/classes/[classId]/groups/+server.ts`,
  professeur ou admin) rend ces groupes, élèves actifs seulement, au formulaire de distribution
  qui les recopie ([fiches-et-pdf.md](fiches-et-pdf.md), « Différencier par groupes »).
  _Vérifié le 2026-12-11._
- Aides de lecture : `src/lib/server/students.ts`. `getTeacherClassesWithCounts` (fonction SQL
  `get_teacher_classes_with_data`), `getTeacherClassesWithStudents` (fonction SQL
  `get_teacher_classes_with_students` : seuls les élèves encore dans la classe, `status = 'active'`,
  écart L147), `getUnassignedStudents`. Toutes lisent la préférence de mode
  test par `getTeacherTestMode` (`src/lib/server/test-mode.ts`).
- Routes JSON des classes : `src/routes/api/teacher/classes/+server.ts` (les classes du prof,
  avec leurs effectifs),
  `src/routes/api/classes/[classId]/students/+server.ts`,
  `src/routes/api/classes/[classId]/warnings/+server.ts`.
- **Courriel de bienvenue** : page `src/routes/(protected)/dashboard/teacher/welcome-email/+page.server.ts`
  (aperçu), envoi par `src/routes/api/teacher/send-welcome-email/+server.ts` via Brevo
  (`sendWelcomeEmail` dans `src/lib/server/email/brevo.ts`). Texte unique :
  `src/lib/email-templates/welcome.ts` (dans la version HTML, le prénom est échappé, écart L142).
  Chaque envoi est noté dans `welcome_emails_sent`.
  **Enfant inscrit par son parent** (adresse fictive du domaine `CHILD_ACCOUNT_DOMAIN`) : jamais de
  courriel de bienvenue. Dans la liste des classes, `welcomeEmailState`
  (`src/lib/utils/welcome-email-state.ts`) affiche son identifiant et un bouton « Lien au parent »
  vers `dashboard/teacher/consent` ; la page d'aperçu redirige (303) vers cette même page.
  L'en-tête de « Mes classes » porte aussi un lien « Consentements parentaux », seul accès à cette
  page depuis l'interface.
- **Suivi d'un élève** : `src/routes/(protected)/dashboard/teacher/students/[studentId]/` — dans la liste
  des classes, le nom de l'élève (en classe et « Non assignés ») y mène, comme le nom dans la grille A de
  l'analytique ; voir
  [analytique-prof.md](analytique-prof.md#suivi-dun-élève-page-à-part).
- Journal d'un élève (récompenses) : `src/routes/(protected)/dashboard/teacher/students/[studentId]/journal/+page.server.ts`,
  ouvert par l'icône à côté du nom ou depuis le suivi (`?depuis=suivi`, retour vers le suivi).
- Chatterie d'un élève (lecture seule) : `src/routes/(protected)/dashboard/teacher/students/[studentId]/chatterie/`,
  prof seul (`requireRole(locals, 'teacher')`, le journal admet aussi l'admin) puis
  `verifyTeacherStudentWithRole`, comme le journal ; voir [mathoux.md](mathoux.md#vue-du-professeur).

### Élève et tous les comptes

- **Question d'âge en 2nde** : `src/lib/components/AgeQuestionDialog.svelte` (monté dans
  `src/routes/(protected)/dashboard/student/+layout.svelte`), règles dans
  `src/lib/utils/age-declaration.ts`, écriture par `src/routes/api/student/age-declaration/+server.ts`.
- **Annuaire du personnel** : `src/lib/server/staff-directory.ts` (`fetchStaffDirectory`,
  `soleTeacher`, `indexStaffById`), sur la fonction SQL `get_staff_directory`. C'est ainsi qu'un
  élève lit le nom et l'avatar du prof.
- Page « Mon profil » : `src/routes/(protected)/dashboard/profile/+page.svelte` (pour un élève, la
  boutique d'avatars, voir [jeux-et-economie.md](jeux-et-economie.md) ; préférences,
  « Changer mon mot de passe » → `/auth/update-password?depuis=profil`, export des données (un réussi par heure, cinq essais au plus),
  suppression du compte, déconnexion). Pour un enfant inscrit par son parent, elle affiche
  « Identifiant : noelie042 » au lieu de l'adresse fictive (`childLoginIdOf`), et son adresse
  personnelle si elle est confirmée.
- Champ mot de passe : `src/lib/components/MyPasswordInput.svelte` (afficher/masquer ; `data-secret` : masqué sur l’image d’un signalement), utilisé par
  les pages de connexion, d'inscription, de nouveau mot de passe (dont celle du lien du parent) et d'élévation. Jauge de force :
  `src/lib/utils/passwordStrength.ts`, **indicative** ; la règle qui fait foi est côté serveur dans
  `src/lib/server/passwordPolicy.ts` (voir [auth.md](auth.md)).

## Invariants

### Qui peut faire quoi

- **Pages admin** : `src/routes/(protected)/dashboard/admin/+layout.server.ts` laisse passer l'admin
  ou l'élévation active, renvoie le prof non élevé vers `/dashboard/elevate`, refuse les autres en 403. Exception : `/dashboard/admin/users` (et `friendships`) restent ouvertes au prof.
- **Chaque action et chaque route** refait sa propre garde : un formulaire ne passe pas par le
  layout. `requireAdmin` (`src/lib/server/middleware/auth.ts`) rend le client d'élévation
  (`locals.adminSupabase`) si l'élévation est active, sinon le client de l'admin connecté, sinon 403.
- **Prof ou admin** (`requireRoles`) : approbation des comptes, liste des comptes en attente,
  avertissements, journal d'un élève. **Prof seul** (`requireRole(locals, 'teacher')`) : courriel de
  bienvenue, codes d'inscription, `api/teacher/classes`, suivi d'un élève.
- `verifyTeacherStudent` (`src/lib/server/middleware/student-access.ts`) vérifie seulement que
  l'appelant est prof ou admin et que la cible est un élève : la classe n'est pas une frontière.

### Le professeur unique

- Promouvoir un compte en prof : `api/admin/users/[id]` vérifie
  qu'aucun autre prof n'existe ; la base a le dernier mot (`trg_enforce_single_teacher`, et
  `guard_profile_role_change` sur le changement de rôle).
- `is_test` (élève de test) n'est modifiable que par l'admin : la base le refuse au prof, et
  `api/admin/users/[id]/status` renvoie un 403 clair au prof non élevé qui essaie.
- Le prof n'approuve, ne refuse et ne modifie (statut, nom, école) que des comptes d'**élèves** :
  le compte d'un prof ou de l'admin est l'affaire de l'admin seul (écart T40, décision de David
  du 2026-12-13). La policy « Teachers and admins can update user status » exige
  `role = 'student'` (`20261213092758`) ; `api/admin/users/[id]/status` répond 403 au prof non
  élevé sur un autre compte, et 403 aussi quand la base n'a écrit aucune ligne.

### Écoles et classes

- **Changer d'école se consent.** Inscrire un élève dans une classe d'une autre école déplace son
  profil (`profiles.school_id`), donc ses trimestres, son calendrier et son marché. `compose-class`
  refuse en 409 sans `confirmSchoolChange: true` et dit combien d'élèves sont concernés.
  L'inscription et le déplacement se font **ensemble** dans `admin_compose_class`.
- On ne compose pas dans une classe archivée ni dans une année terminée (409). Au plus 200 élèves
  par appel (`composeClassSchema`).
- Les candidats à la composition viennent des classes des **autres** années, **toutes écoles
  confondues** ; un élève déjà membre de la destination est montré, marqué `already_member`.
- `profiles.class_ids` est une copie des adhésions **actives**, tenue par le trigger
  `sync_class_members_to_class_ids`. À l'insertion d'une adhésion, ce trigger recopie aussi le
  niveau de la classe dans `profiles.grade`. La source de vérité reste `class_members`.
- Une école qui a encore des comptes ne se supprime pas : l'action `delete` refuse, et exige de taper
  le nom de l'école.
- La semaine d'une école doit couvrir les 7 jours sans chevauchement (`isValidWeekConfig`) ; le
  fuseau doit appartenir à `ALL_TIMEZONES`.

### Données d'élèves mineurs

- **Âge** : la question n'est posée qu'à un élève de 2nde (`AGE_QUESTION_GRADE = '2'`), sans
  réponse, encore soumis au consentement (`shouldAskAgeQuestion`). On enregistre la **réponse** et sa
  date (`age_declaration`, `age_declared_at`), jamais l'âge. Une seule réponse : 409 ensuite.
- « Oui » → `15_plus` et `consent_required = false`. « Non » → `under_15`, `consent_required = true`,
  et un délai de grâce de 30 jours s'ouvre si aucun consentement ni délai n'est en cours.
- Ces champs sont écrits par le **client service** (`createServiceRoleClient`) : la base refuse à
  l'élève de les écrire lui-même (`guard_profile_consent_fields`). La route relit le profil côté
  serveur, filtre `.is('age_declaration', null)` contre les doubles réponses, et vérifie qu'une ligne
  a bien été écrite.
- **Annuaire du personnel** : `get_staff_directory` rend six colonnes (id, prénom, nom, nom complet,
  avatar, rôle), **jamais l'e-mail**. Une fonction plutôt qu'une policy, parce que la RLS filtre des
  lignes, pas des colonnes. En cas de panne, `fetchStaffDirectory` rend une liste vide.
- **Mode test** : les listes du prof montrent soit les élèves de test, soit les vrais, jamais les
  deux.
- **Courriel de bienvenue** : envoyé par Brevo depuis l'expéditeur de la plateforme ; le prof est en
  `Reply-To`. Aucun jeton Gmail du prof n'est nécessaire. 503 si Brevo n'est pas configuré.
- **Import d'élèves** : réservé à l'admin. Les e-mails sont mis en minuscules ; les codes de classe
  inconnus sont ignorés sans message.
- **Archive des modèles de questions** : aucune donnée d'élève ; elle porte l'identifiant (UUID) de
  l'auteur de chaque modèle, prof ou admin, et les chemins d'images d'exercices commencent par
  l'identifiant du prof. À garder comme un fichier privé.
- **Sauvegarde** : le fichier exporté contient les exercices privés du prof, ses liens de
  partage (jetons) et des e-mails (auteurs des exercices, comptes qui ont
  mis un favori). La restauration exige de taper `RESTAURER`, refuse un fichier de plus de 50 Mo,
  valide tout le fichier par Zod, puis écrit table par table (`skip` ou `replace` en cas de conflit).
  Un enregistrement dont l'auteur n'existe plus est ignoré, ou rattaché à l'admin si
  `reassign_orphans_to_admin` est coché. Réponse 207 dès qu'un enregistrement a produit une erreur
  (un auteur introuvable compte).

### Validation

- Les routes JSON de la zone valident leurs entrées par Zod (`safeParse`, puis 400 avec le premier
  message). Les schémas des écrans admin sont dans `validation/admin.ts`, ceux des écoles dans
  `validation/schools.ts` et `validation/school-config.ts`, ceux des créneaux dans
  `validation/classes.ts`. Exceptions : voir Écarts connus, qui renvoie au registre.

## Comment étendre

- **Nouvelle route admin** : la placer sous `src/routes/api/admin/`, appeler `requireAdmin(locals)`
  en premier et utiliser le `supabase` qu'il rend (il porte l'élévation). Valider par Zod. Les
  conventions générales sont dans [serveur.md](serveur.md).
- **Nouvelle page admin ouverte au prof** : l'ajouter à `TEACHER_ALLOWED_PREFIXES` dans
  `src/routes/(protected)/dashboard/admin/+layout.server.ts`, **et** garder la page elle-même
  (`requireRoles`).
- **Écriture** (`.update()`, `.delete()`) : ajouter `.select()` et vérifier les lignes rendues, sinon
  un refus RLS passe pour un succès ([rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md)).
  Modèle : les actions de créneau de `dashboard/teacher/classes`, et la route `age-declaration`.
- **Lister des élèves pour le prof** : passer par `src/lib/server/students.ts` pour hériter du filtre
  de mode test.
- **Afficher le nom du prof à un élève** : `fetchStaffDirectory` + `soleTeacher`, jamais
  `.from('profiles').eq('role', 'teacher')`, qui rend vide pour un élève sans erreur.
- **Toucher à l'école d'un élève** : passer par `admin_compose_class` ou garder le consentement
  explicite ; un élève dont l'école diffère de celle de sa classe est à moitié cassé.
- **Nouvelle colonne d'exercice** : l'ajouter à `exerciseBackupRecordSchema`, en `.optional()` pour
  relire les anciennes sauvegardes (exemple : `search_indexed`).
- **Toute policy ou fonction SQL** : question d'accès d'abord, puis test d'intégration (voir
  CLAUDE.md, § Migrations).

## Tests

Unitaires (mocks Supabase) :

- `src/routes/api/admin/compose-class/__tests__/server.test.ts` : refus du changement d'école non
  consenti, classe archivée, année terminée, non-élèves refusés, appel de `admin_compose_class`.
- `src/routes/api/admin/class-composition-source/__tests__/server.test.ts` : candidats lus même
  quand leurs adhésions sont archivées (après clôture d'année) ; membres déjà inscrits marqués.
- `src/routes/api/admin/schools/[schoolId]/config/__tests__/config.test.ts` : garde, validation,
  écriture de la configuration.
- `src/routes/api/admin/users/[id]/status/__tests__/is-test.test.ts` : `is_test` refusé au prof non
  élevé, client admin en élévation.
- `src/routes/api/admin/users/[id]/status/__tests__/notification-prof.test.ts` : le professeur
  est prévenu d'un élève approuvé déjà inscrit en classe, sans lire `classes.teacher_id` (supprimée).
- `src/routes/api/student/age-declaration/__tests__/age-declaration.test.ts` : Oui, Non et délai de
  grâce, 409, 403 hors 2nde, écriture par le client service avec `.select()`.
- `src/routes/(protected)/dashboard/teacher/classes/__tests__/schedule-write-verdict.test.ts` : une
  écriture de créneau qui ne touche aucune ligne n'annonce pas un succès ; même règle pour
  `toggleRegistration` et `newJoinCode` dans `class-write-verdict.test.ts` (même dossier), qui
  vérifie aussi que l'ancien `regenerateJoinCode` à un clic n'existe plus.
- `src/routes/api/admin/remove-from-class/__tests__/write-verdict.test.ts` (404 sans inscription
  archivée ; la classe quittée sort des classes renvoyées),
  `src/routes/api/admin/add-to-class/__tests__/classes-actives.test.ts`,
  `tests/integration/admin-search-users-classes-actives.test.ts` (recherche : classes actives
  seulement, élève sans classe active trouvé, prof refusé), `src/routes/(protected)/dashboard/admin/classes/__tests__/write-verdict.test.ts`
  (`update`, `deactivate`, `activate`) et
  `src/routes/(protected)/dashboard/admin/schools/__tests__/write-verdict.test.ts` (`delete`) :
  zéro ligne touchée n'annonce pas un succès.
- `src/lib/server/admin/__tests__/exercise-backup.test.ts` : validation et restauration.
- `tests/integration/sauvegarde-modeles-questions.test.ts` : sauvegarde et restauration des modèles
  de questions et de leurs images ; `src/lib/utils/__tests__/bank-archive.test.ts` : l'archive.
- `src/lib/components/admin/__tests__/SchoolConfigModal.svelte.test.ts` (la semaine enregistrée est
  bien chargée, malgré les proxys `$state`) et `WeekConfigEditor.svelte.test.ts` (les préréglages
  changent aussi premier et dernier jour).
- Validation : `src/lib/server/validation/__tests__/admin.test.ts`, `schools.test.ts`,
  `school-config.test.ts`, `misc-modules.test.ts` ; utilitaires :
  `src/lib/utils/__tests__/age-declaration.test.ts`, `src/lib/utils/__tests__/timezones.test.ts` ;
  garde : `src/lib/server/middleware/__tests__/requireAdmin.test.ts`.

Intégration (base locale, `pnpm test:integration`) :

- `tests/integration/admin-compose-class.test.ts` : inscription et changement d'école ensemble.
- `tests/integration/annuaire-personnel.test.ts` : l'annuaire ne rend pas l'e-mail.
- `tests/integration/profiles-class-ids-scope.test.ts` : `class_ids` ne concerne que les élèves.
- `tests/integration/single-teacher-rls.test.ts`, `tests/integration/mono-teacher-class-cluster-rls.test.ts` :
  le prof unique voit tous les élèves, la classe n'est plus une frontière.
- `tests/integration/security-join-code.test.ts` : entropie de `generate_join_code`.
- `tests/integration/class-membership-side-effects.test.ts` : quitter une classe fait aussi quitter
  son salon et ses cartes.
- `tests/integration/profil-is-test-bonus.test.ts`, `tests/integration/consentement-champs-profil.test.ts` :
  champs du profil verrouillés pour l'élève.

Validation des entrées (400 avant toute requête, puis écriture normalisée) :
`src/routes/(protected)/dashboard/admin/{classes,schools,import-students}/__tests__/validation-entrees.test.ts`.
Panne du serveur pendant l'import : `import-students/__tests__/panne-serveur.test.ts`.
Panne de la recherche d'utilisateurs : `src/routes/api/admin/search-users/__tests__/panne.test.ts`.
Aucun test trouvé pour : le reste de l'import d'élèves (profil existant, doublons), l'envoi du
courriel de bienvenue ; `add-to-class` et `remove-from-class` n'ont que les tests cités plus haut.

## Décisions

- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) : un seul prof, admin par
  élévation, classe = dossier, école = frontière sociale.
- [ADR 0003](../adr/0003-donnees-hebergees-en-ue.md) : données hébergées en UE.
- [ADR 0005](../adr/0005-publication-par-element-acces-herite-de-la-classe.md) : l'accès d'un élève
  aux contenus publiés suit ses adhésions de classe.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- `restoreOptionsSchema` n'est utilisé que via `validateRestoreOptions` (schéma encapsulé par sa fonction).
- **`bulk_create` des écoles** force `uai: ''` : un import en masse n'enregistre jamais d'UAI. Le
  collage tableur n'a pas de colonne UAI, l'UAI se règle à l'unité (formulaire simple, Annuaire).
