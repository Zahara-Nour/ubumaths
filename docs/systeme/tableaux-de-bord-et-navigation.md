---
rubrique: sous-le-capot
couvre:
  - 'src/routes/(protected)/dashboard/+layout.svelte'
  - 'src/routes/(protected)/dashboard/+layout.server.ts'
  - 'src/routes/(protected)/dashboard/+page.svelte'
  - 'src/routes/(protected)/dashboard/+page.server.ts'
  - 'src/routes/(protected)/dashboard/StudentDashboard.svelte'
  - 'src/routes/(protected)/dashboard/TeacherDashboard.svelte'
  - 'src/routes/(protected)/dashboard/AdminDashboard.svelte'
  - src/lib/config/dashboard-nav.ts
  - 'src/lib/components/navigation/**'
  - src/lib/navigation/resolve-path.ts
verifie: 2026-12-13
---

# Les tableaux de bord et la navigation

> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Une fois connecté, chacun arrive sur **son tableau de bord**. La charpente est la même pour tous :
un bandeau en haut, une barre d'icônes à gauche, la page au milieu. Le contenu dépend de qui l'on
est : élève, prof ou admin.

**Le bandeau** porte, sur ordinateur, le nom de l'espace : « Mon cabinet » pour l'élève, « Espace enseignant » pour
le prof, « Administration » pour l'admin. Dessous, la date du jour selon l'Almanach du Royaume. Sa
couleur change avec le rôle. On y trouve aussi :

- la **gidouille**, qui ramène à l'accueil du site ;
- l'**avatar**, qui ouvre « Mon Blason », la page du profil ;
- sur ordinateur, la **taille du texte**, la **Lecture facilitée** (une police plus lisible, des
  lettres et des lignes plus espacées), le **mode sombre** et le **plein écran** ;
- pour le prof, sur ordinateur seulement, l'interrupteur **« Mode Test »** (absent chez un prof qui
  est lui-même un compte de test) : allumé, toutes les listes d'élèves montrent
  ses élèves de test au lieu des vrais. Le réglage tient au compte, pas à l'ordinateur : il est le
  même partout.

<!-- capture: /dashboard compte=prof zone=header -->

![Le bandeau du prof sur ordinateur : « Espace enseignant » et la date de l'Almanach, l'interrupteur « Mode Test », l'avatar, la taille du texte, la Lecture facilitée, le mode sombre et le plein écran](images/tableaux-de-bord-prof.webp)

**La barre latérale** aligne des icônes avec leur nom. Sur téléphone, elle se range dans un menu
qu'ouvre le bouton en haut à gauche ; ce menu reprend aussi la taille du texte, le thème et la
Lecture facilitée. Une **pastille** compte les messages non lus et, chez le prof, les demandes de
cartes VIP en attente. Sur ordinateur, la cloche des notifications est dans la barre. En bas, sous un trait,
« Mon Blason » et « Quitter le Royaume » (la déconnexion).

- **Élève** : Mon Cabinet (l'accueil), Mes cours, Ma progression, Mon travail, Cahier de texte,
  Carnet de liaison (ce que reçoivent ses parents), Messages, Conjurés (les amis), Chat, le Marché
  Polonais quand il est ouvert, La Chatterie, la Trappe à Trésors (l'inventaire), Mes
  Signalements.
- **Prof** : Accueil, Classes, Mes cours, Cahier de texte, Programme, Avancement, Mes contenus,
  Aide à l'écriture, Recherche, Observations, Export des compétences, Séries, Contrôles en ligne,
  Mes exercices Python, Mes exercices Blocs, Figures, Récompenses, Modération, Messages, Conjurés,
  Chat, Administration : vingt-deux entrées, la barre défile.
- **Admin** : Accueil, Administration, puis les pages de l'admin : écoles, cours particuliers,
  utilisateurs, classes, questions, cartes VIP, signalements, « Suivi du site » (le kanban),
  tâches planifiées, Documentation, Intégrité des données, « Débogage » (les pages de démonstration)
  et réglages.

L'entrée de la page ouverte est **surlignée**. Une rubrique à onglets (Mes contenus, Récompenses,
Modération…) le reste sur toutes ses pages, et « Mon travail » aussi sur les listes qu'il ouvre :
toutes les fiches, tous les contrôles, les révisions.

**La page** prend le reste de l'écran. Pendant un chargement, une silhouette grise de la page
attend à sa place. Quand le signalement est activé, une **petite fourmi**, en bas à droite, ouvre « Signaler un
problème ». Une
page qu'on ouvre depuis la barre n'a pas de bouton retour ; une sous-page en a un, au-dessus du
titre, qui mène toujours à la même page parente.

**L'accueil de l'élève** (« Mon Cabinet »), de haut en bas :

1. tant qu'il n'a ni choisi son Palotin ni fermé le rappel, une invitation à le choisir ; en cours
   particulier, la carte **« Prochains cours »** vient juste après ;
2. **« Mon travail »**, réduit à l'urgent : en retard ou à rendre cette semaine, cinq au plus ;
   « Voir tout » mène à la page entière ;
3. la tuile **« Ma progression »** : les notions atteintes et en cours, les compétences observées,
   et les notions « à remédier ». Elle n'apparaît que s'il y a quelque chose à résumer ;
4. la tuile **« Énigmes »**, avec le nombre d'énigmes résolues (« Découvre les énigmes » à zéro) ;
5. les tuiles **« Grand Prix »** et **« Bataille contre le Czar »**, pour rejoindre une partie
   lancée par le prof avec le code affiché au tableau ;
6. ses **récompenses** : gidouilles, bonus et cartes VIP, et ses avertissements de la période.

<!-- capture: /dashboard compte=eleve -->

![L'accueil de l'élève sur téléphone : le bouton du menu en haut à gauche, l'invitation à choisir son Palotin, puis « Mon travail » réduit à ce qui est à rendre bientôt](images/tableaux-de-bord-eleve.webp)

**L'accueil du prof** (« Espace enseignant ») sert pendant le cours :

- la **période** en cours (trimestre, semestre…), en haut à droite ;
- le choix de la **classe** (le bloc s'intitule « Mon Bataillon ») : une liste (`MySelect`) pour choisir la classe et un bouton **« Auto-détecter »**, qui
  trouve la classe du cours particulier qui a lieu maintenant, week-end compris, ou à défaut celle
  de l'emploi du temps, d'après le jour et l'heure. Le week-end, sans emploi du
  temps ou sans cours à cette heure, il le dit ;
- une fois la classe choisie, la **roue de la fortune** (tirer un élève au sort ; grisée tant que
  la classe est vide) et les cinq **cartes VIP** à jouer en classe : Batman & Robin, Mathémagie,
  Jeu, Help !, Trou de mémoire ;
- une fois la classe choisie, et s'il y a une période en cours, les **actions rapides** : un
  tableau des élèves de la classe où, d'un clic, on donne une gidouille ou un bonus (avec sa
  raison), on ajoute un avertissement, on regarde ses cartes VIP. Cliquer sur le score
  d'avertissements applique la sanction graduée : trois gidouilles en moins, sinon une carte VIP
  retirée au hasard, sinon un avertissement. Une petite icône à côté du nom
  ouvre l'historique de ses récompenses (voir la doc des jeux et de l'économie) ;
- un accès aux **paquets de révision espacée** (« Gérer les paquets »).

**L'accueil de l'admin** surveille la santé du site : état critique, activité des utilisateurs,
performances et erreurs, contenus et activité des dernières 24 heures, tâches de fond. Un bouton
« Rafraîchir », et un interrupteur pour le rafraîchir toutes les deux minutes.

### Comment s'en servir

- **L'élève** commence par son accueil : le travail urgent d'abord, puis les tuiles. Toute liste
  de son espace a une entrée : dans la barre, sur l'accueil (énigmes, Grand Prix, Czar), ou sur
  « Mon travail » (toutes les fiches, tous les contrôles, « Mes révisions »).
- **Le prof, en début de cours** : « Auto-détecter » (ou la liste) pour la bonne classe, puis la
  roue, les cartes VIP et les actions rapides au fil de l'heure. Pour un jeu de classe, les
  boutons **« Grand Prix »** et **« Czar »** de la même carte : choisir une série, et la course ou
  la bataille se lance pour cette classe ; si une partie est déjà ouverte, le bouton y mène. La classe choisie est retenue
  **dans le navigateur** : sur un autre ordinateur, il faut la rechoisir.
- **Le prof qui veut voir ses élèves de test** : « Mode Test » dans le bandeau ; la page se
  recharge.
- **Le prof qui a besoin de l'admin** : « Administration » dans la barre. Le compte admin est un
  compte à part : l'écran d'élévation le demande. Élevé, il a la barre de l'admin mais garde son
  accueil de prof.
- **Sur téléphone**, pour tous : le bouton en haut à gauche ouvre le menu.

### Les décisions et pourquoi

- **Un nom d'espace dans le bandeau, pas « Dashboard »** (2026-05-24) : pour qu'un élève comprenne
  tout de suite où il est. Le nom va dans le bandeau parce que la barre, étroite, n'a pas la place
  d'un titre. L'espace élève est devenu « Mon cabinet » le 2026-08-26, avec l'univers du Royaume.
- **L'avatar mène au profil, sans menu déroulant** (2026-05-24) : le thème et la taille du texte
  passent au menu du téléphone ; l'export des données et la suppression du compte, à « Mon
  Blason ».
- **Une seule entrée « Ma progression »** (2026-09-15) : « Mes objectifs » et « Mes compétences »
  étaient côte à côte, avec les mêmes icônes et les mêmes couleurs, et on ne les distinguait pas.
  Ce sont maintenant deux onglets d'une même page, résumés par une seule tuile.
- **Toute liste de l'élève a une entrée** (2026-10-12) : trois listes (fiches, contrôles, énigmes)
  n'étaient atteintes qu'en tapant leur adresse. Fiches et contrôles s'ouvrent depuis « Mon
  travail » ; les énigmes ont leur tuile, qui ne promet pas d'énigme du jour : certains jours n'en
  ont pas.
- **« Mes révisions » s'ouvre depuis « Mon travail », sans nombre de cartes** (2026-12-15) : un
  chiffre de cartes à réviser peut faire peur à l'élève.
- **Le « Mode Test » suit le compte, pas l'ordinateur** : sur un autre appareil, l'interrupteur dit
  la même chose que les listes d'élèves affichées.
- **L'accueil suit le vrai rôle, la barre suit l'élévation** : un prof élevé en admin garde son
  accueil de prof, mais navigue dans les pages de l'admin.

### Ce qu'on pourrait améliorer

- **La classe choisie ne suit pas le prof d'un ordinateur à l'autre** : elle est retenue dans le
  navigateur ; la retenir dans le compte, comme le « Mode Test », serait à décider.

## À quoi ça sert

Toutes les pages sous `/dashboard` partagent une coquille : un en-tête, une barre latérale
d'icônes (un tiroir sur mobile) et une zone de contenu. `/dashboard` lui-même est l'**accueil**,
avec un écran par rôle : élève, prof, admin.

Cette doc couvre la navigation (en-tête, barre latérale, onglets de rubrique, bouton retour) et les
trois accueils. Le reste de la coquille a sa doc ou attend la sienne :

- realtime, notifications, présence : [realtime.md](realtime.md) ;
- caches des tableaux de bord, layouts racine, modales : [coquille-et-caches.md](coquille-et-caches.md).

La règle du bouton retour (quand, où, vers quelle page) est dans
[composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire).

## Carte du code

| Fichier                                                                       | Rôle                                                                                                                                                                                                                                                                                                                                                                                      |
| ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/(protected)/dashboard/+layout.server.ts`                          | Pour tous : la date de l'Almanach du jour, calculée au serveur (fuseau de Paris, pas d'écart à l'hydratation). Prof : nombre de demandes d'activation de cartes VIP en attente, mode test du compte. Élève : marché ouvert ou non. Une lecture en échec rend 0 ou `false`, journalisé.                                                                                                    |
| `src/routes/(protected)/dashboard/+layout.svelte`                             | En-tête, barre latérale, tiroir mobile, zone de contenu, bouton de signalement de bug. Ses parties realtime sont décrites dans [realtime.md](realtime.md).                                                                                                                                                                                                                                |
| `src/lib/config/dashboard-nav.ts`                                             | `getZoneTitle` (nom de l'espace), `getNavLinks` (liens par rôle), `isNavLinkActive` (lien surligné). Hors du layout pour être testé.                                                                                                                                                                                                                                                      |
| `src/lib/components/navigation/MobileNavDrawer.svelte`                        | Tiroir mobile : les mêmes liens, plus le thème, la taille du texte et « Lecture facilitée ». Aussi utilisé par le layout de `/messages`, avec ses propres liens.                                                                                                                                                                                                                          |
| `src/lib/components/navigation/GroupedRouteLayout.svelte`                     | Libellé de rubrique et onglets (Mes contenus, Gamification, Modération) ; un onglet est actif sur toute adresse qui commence par la sienne ; pastille `badge` (nombre > 0, ou `'?'` quand il est inconnu, avec `badgeLabel` pour l'infobulle et le nom lu).                                                                                                                               |
| `src/lib/navigation/resolve-path.ts`                                          | `resolvePath(chemin)` : adresse d'un chemin porté par une variable (`item.href`), préfixée du chemin de base. SvelteKit 3 lit `resolve('/x')` comme un id de route et ne sait pas typer une chaîne quelconque ; un chemin écrit en dur passe par `resolve('x')`, vérifié contre les routes.                                                                                               |
| `src/lib/components/navigation/BackLink.svelte`                               | Bouton retour, voir [composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire).                                                                                                                                                                                                                                                                     |
| `src/routes/(protected)/dashboard/+page.server.ts`                            | Données des accueils : semaine de l'école et périodes scolaires (prof, élève) ; pour l'élève, boîte de travail, progression et nombre d'énigmes résolues. Avec `?bienvenue=1` (lien du courriel de confirmation), `welcome` : « Ton adresse est confirmée. Bienvenue dans la classe … ! » pour l'élève (ses classes actives), « … Bienvenue ! » sans nom de classe pour les autres rôles. |
| `src/routes/(protected)/dashboard/+page.svelte`                               | Choisit l'accueil d'après `profile.role`. Montre `welcome` une fois (toast), puis retire `bienvenue` de l'adresse (`replaceState`).                                                                                                                                                                                                                                                       |
| `StudentDashboard.svelte`, `TeacherDashboard.svelte`, `AdminDashboard.svelte` | Les trois accueils (même dossier).                                                                                                                                                                                                                                                                                                                                                        |

## L'en-tête

De gauche à droite : le menu (mobile), la gidouille (lien vers l'accueil du site, `/`), le nom de l'espace
(« Mon cabinet », « Espace enseignant », « Administration ») avec la date de l'Almanach dessous, la
bascule du mode test (profs ; état du **compte**, `teacherTestMode` lu par `+layout.server.ts`, jamais celui du navigateur, L40), « Un souci ? » (signaler un problème, [surveillance-des-erreurs.md](surveillance-des-erreurs.md)), l'avatar (lien vers le profil), puis sur ordinateur la taille du
texte, « Lecture facilitée », le thème et le plein écran. Le nom de l'espace n'est pas un titre : le seul `h1` est celui
de la page.

Couleur de fond selon le rôle du profil (élève, prof, admin).

## La barre latérale

- **Les liens dépendent du rôle de navigation** : `admin` si le profil est admin ou si une
  élévation admin est active (`adminElevation`, voir [auth.md](auth.md)), sinon le rôle du profil.
- **Élève** : accueil, Mes cours, Ma progression, Mon travail, Cahier de texte, Carnet de liaison
  (ce que reçoivent ses parents, toujours visible, ADR 0040), Messages (messagerie privée `/messages` ; pastille : messages non lus), amis, Chat, le
  marché s'il est ouvert, la Chatterie (Mathoux, [mathoux.md](mathoux.md)), inventaire, Mes
  Signalements.
- **Prof** : accueil, Classes, Mes cours, Cahier de textes, Programme, Avancement, Mes contenus (dont
  l'onglet Dictionnaire, écart D43),
  Aide à l'écriture (`/aide-ecriture`, espace réservé au prof : jamais chez l'élève ni l'admin), Recherche, observations, export des compétences, Séries, Contrôles en ligne, Mes exercices
  Python, Mes exercices Blocs (`/blocs/exercices/mes-exercices`), Figures (figures géométriques stockées), Récompenses (`/dashboard/teacher/gamification`, badge : demandes de cartes VIP en attente), Modération, Messages (pastille : messages non lus), amis, Chat,
  Administration. Ce dernier lien renvoie un prof non élevé vers l'écran d'élévation
  (`dashboard/admin/+layout.server.ts`).
- **Admin** : accueil, Administration et ses pages (écoles, cours particuliers, utilisateurs, classes, questions,
  cartes VIP, signalements, suivi du site, tâches CRON, documentation, intégrité des données, débogage,
  réglages). « Debug » mène à `/dev`, espace hors du tableau de bord ; « Intégrité des données »
  (`/dashboard/admin/integrite-donnees`) a son propre lien.
- **Pied**, sous un séparateur : Mon profil, Déconnexion.
- **Surlignage** (`isNavLinkActive`) : un lien est surligné sur sa propre adresse, et seulement
  elle. Exception : les entrées de `ACTIVE_PREFIXES` restent surlignées sur toute adresse qui
  commence par l'un de leurs préfixes. Ce sont les rubriques (docs et signalements de
  l'admin, Mes contenus, Figures, Récompenses, Modération, signalements, messagerie) et **Mon travail**, qui couvre
  aussi les listes complètes de fiches (`/dashboard/student/worksheets`) et de contrôles
  (`/dashboard/student/assessments`) : elles s'ouvrent depuis lui et y reviennent (#1121) ; et
  « Mes Révisions » (`/dashboard/revisions` et ses paquets), qui s'ouvre depuis lui (D54).

## La zone de contenu

Largeur `max-w-4xl`, sauf le tableau d'échange du marché (`/marketplace/trade/`), en pleine
largeur. Pendant une navigation, la page se masque derrière un squelette choisi d'après l'adresse
(`getSkeletonType`, `src/lib/utils/skeleton-detector.ts`).

Son `<main>` porte l'ancre `contenu-principal` (`tabindex="-1"`) : le lien d'évitement « Aller au
contenu » du layout racine (`src/routes/+layout.svelte`, WCAG 2.4.1, K19 D18 du 2026-10-12) y
mène, après l'en-tête et la barre latérale du tableau de bord. Hors tableau de bord, c'est le
`<main>` racine qui porte l'ancre ; sur le tableau de bord il la lui cède (une seule à la fois).
Test : `src/lib/__tests__/accessibilite-k19.test.ts`.

## Les trois accueils

`+page.svelte` choisit l'écran d'après `profile.role`, pas d'après le rôle de navigation : un prof
en élévation admin garde l'accueil prof. Un rôle inconnu affiche un message d'erreur.

### Élève (`StudentDashboard.svelte`)

En tête, le bandeau `PalotinChoiceReminder` tant que le Palotin tiré au hasard à l'inscription
n'est ni choisi ni écarté (cf. [buddy-palotins.md](buddy-palotins.md)).

En cours particulier seulement, d'abord la carte **« Prochains cours »** (`LessonAgendaCard`), la même
que dans le carnet de liaison ; cours illisibles : la carte le dit
(cf. [comptes-classes-ecoles.md](comptes-classes-ecoles.md)). _Vérifié le 2026-12-27._

Dans l'ordre :

1. **Travail urgent** (`InboxWidget`) : en retard et à rendre cette semaine, cinq au plus. La
   boîte entière est sur « Mon travail » (`getStudentWorkInbox`).
2. **Tuile « Ma progression »** vers `/dashboard/student/progression`, si l'élève a un
   programme pour son niveau ou une compétence observée. Elle compte les notions atteintes et en
   cours. Ses chiffres viennent de `#lib/server/progression`, la même source que la page. Une lecture en échec retire la tuile
   sans fermer l'accueil.
3. **Tuile « Énigmes »** vers `/dashboard/student/riddles`, seule entrée vers les énigmes
   (#1121). Elle affiche le nombre d'énigmes résolues (`riddle_attempts` où `is_correct`), ou
   « Découvre les énigmes » à zéro. Elle ne promet pas d'énigme du jour : certains jours n'en ont
   pas.
4. **Tuile « Grand Prix »** vers `/grand-prix`, toujours visible : l'élève y tape le code affiché
   au tableau pour rejoindre la course lancée par son prof (cf. [grand-prix.md](grand-prix.md)).
   Juste dessous, **tuile « Bataille contre le Czar »** vers `/czar`, de même pour la bataille
   (cf. [bataille-czar.md](bataille-czar.md)).
5. **Récompenses** (`RewardsBlock`) : gidouilles, bonus, cartes VIP, avertissements de la période
   en cours, lus dans le cache élève (`studentCache`), chargé au montage.

Les listes de l'espace élève absentes de la barre latérale ont chacune une entrée : fiches et
contrôles depuis « Mon travail », « Mes Révisions » aussi (bouton « Mes révisions », sans nombre de
cartes : un nombre peut faire peur à l'élève ; D54, 2026-12-15), énigmes, Grand Prix et bataille contre le Czar depuis cet accueil. Il n'y a plus de liste « Mes
exercices » (`/dashboard/student/exercises`, retirée le 2026-11-26) : un exercice hors fiche
s'ouvre par sa carte de « Mon travail » ou par un chapitre de cours.

### Prof (`TeacherDashboard.svelte`)

- La période scolaire en cours.
- **Ma classe** : choix de la classe (retenu dans le navigateur, store `selectedClass`) et
  « Auto-détecter ». Ce bouton demande d'abord au serveur le cours particulier en cours, à l'heure
  de Paris (`fetchCurrentLesson`, `/api/teacher/current-lesson`) : il passe avant tout, week-end
  compris ; lecture en panne : message, rien n'est choisi. Sinon, il cherche la classe dont
  l'emploi du temps correspond au jour et à l'heure, d'après la semaine de l'école (`weekConfig`). Un week-end, une absence de classe ou
  d'emploi du temps donnent un message.
- **Boutons de classe** : la roue de la fortune (tirage d'un élève, `Wheel`) et cinq cartes VIP
  (`VipCardUseDialog` : Batman & Robin, Mathémagie, Jeu, Help !, Trou de mémoire).
- **Jeux de classe** : boutons « Grand Prix » et « Czar » (grisés sans élève), qui montent
  `ClassGameLauncher` pour la classe choisie : partie ouverte, sinon choix de la série puis
  lancement ([grand-prix.md](grand-prix.md) § Les écrans). _Vérifié le 2026-12-18._
- **Actions rapides** (`StudentQuickActionsTable`, une fois classe et période choisies) : le journal d'un élève s'ouvre avec
  `?depuis=accueil` et y revient.
- Lien vers les decks SRS.

Classes et périodes viennent de `/api/teacher/classes` et `/api/teacher/periods`, gardées dans le
cache prof (`teacherCache`). Après une lecture réussie des classes, la classe retenue est confrontée
à la liste (`reconcileSelectedClass`) : une classe supprimée ou désactivée est remplacée par la
première, ou vidée s'il n'y en a aucune ([coquille-et-caches.md](coquille-et-caches.md)).

### Admin (`AdminDashboard.svelte`)

La santé du système, lue dans `/api/admin/health-stats` (statistiques mises en cache au serveur,
`healthStats.ts`, voir [serveur.md](serveur.md)) : état critique, activité des utilisateurs,
performance et erreurs, contenu et activité, tâches de fond (une tâche « Partielle », dont une
étape au moins a échoué, compte avec les échecs). Chargée à l'ouverture ; bouton
« Rafraîchir » ; actualisation automatique toutes les 2 minutes quand l'interrupteur « Auto-refresh (2 min) » est activé.

## Invariants

- **Un seul `h1` par page.** Le nom de l'espace dans l'en-tête et le libellé de
  `GroupedRouteLayout` sont des libellés. Les accueils élève et prof ont un `h1` masqué
  « Tableau de bord », l'accueil admin un `h1` visible.
- **Pas de bouton retour** sur une page qu'on ouvre depuis la barre latérale ou un onglet de
  rubrique ([composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire)).
- **Toute liste de l'espace élève a une entrée** : dans la barre latérale, sur l'accueil, ou sur
  sa page parente (#1121).
- **Tuile-lien de l'accueil** : la carte (`Card.Root`), opaque, recouvre le fond du lien. Le
  survol colore donc la carte (`group` sur le lien, `group-hover:bg-accent/50` sur la carte) et le
  focus clavier est un anneau sur le lien (`focus-visible:ring-4 focus-visible:ring-ring/30`),
  jamais `focus:outline-none` seul.
- **Une tuile de résumé ne prive pas l'élève de son accueil** : une lecture en échec est
  journalisée et retombe sur un repli (pas de tuile, ou un compte à zéro).

## Comment étendre

- **Nouvelle entrée de la barre latérale** : `getNavLinks`. Si elle couvre des sous-pages, ajouter
  ses préfixes à `ACTIVE_PREFIXES` et un cas à `dashboard-nav.test.ts`.
- **Nouvelle page élève hors de la barre** : lui donner une entrée (tuile de l'accueil ou lien
  depuis sa page parente), et un `BackLink` vers ce parent si c'en est une sous-page.

## Tests

- `src/lib/config/__tests__/dashboard-nav.test.ts` : noms d'espace, liens par rôle, surlignage.
- `src/routes/(protected)/dashboard/student/__tests__/entrees-listes-eleve.svelte.test.ts` :
  entrées des fiches, des contrôles et des énigmes.
- `src/routes/(protected)/dashboard/__tests__/layout.server.test.ts` : date de l'Almanach.
- `src/lib/components/navigation/__tests__/` : `BackLink`, `GroupedRouteLayout`.
- `src/lib/__tests__/accessibilite-k19.test.ts` : lien d'évitement et ancre du contenu.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- Deux barres latérales : `src/lib/components/Sidebar.svelte`, rendue par le layout racine, a sa propre fonction `isActive`, qui n'est pas décrite dans cette doc.
