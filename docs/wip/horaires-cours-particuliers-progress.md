# Chantier `horaires-cours-particuliers`

## Reprendre ici

_Mis à jour le 2026-12-27, PR 5 en cours._

- **État** : PR 1 à 4 mergées, migrations en prod ; PR 2 à 4 livrées par la v0.185.0. PR 5 (S6, la dernière) codée, revue (code et sécurité, constats corrigés), PR ouverte
- **Prochaine action** : CI verte → merge ; puis `db:migrate` (`20261227154225`) AVANT toute mise en prod, et versement du journal (chantier fini)
- **En attente de David** : la preuve « tests rouges sans la migration » de la PR 5 demande de supprimer `busy_calendars` dans la base de TEST (refusé par le garde-fou) ; sans elle, pas de `db:migrate` autonome
- **Pièges** : l'adresse iCloud est un secret, ni affichée ni journalisée, et les erreurs d'`ical.js` recopient les titres ; un cours reste à l'heure de Paris
- **Worktree / branche** : `ubumaths-wt-horaires-cours-particuliers`, `feat/horaires-cours-particuliers-occupe`

## Demande de David (2026-12-27)

En cours particulier (école Akadada), les cours durent une heure et commencent à n'importe quelle
heure. Certains élèves ont une heure fixe chaque semaine ; d'autres changent souvent, ou viennent
quelques fois sur une courte période. David tient son agenda personnel dans Calendrier (Apple) et
veut l'articuler avec les cours du site.

## Décisions de David

- **D1** : cours réguliers ET cours ponctuels, les deux sont nécessaires.
- **D2** : les prochains cours sont vus par le prof, l'élève et le parent (carnet de liaison).
- **D3** : en ajoutant un cours, David voit les heures déjà prises dans son agenda Apple, lu par le
  lien « Calendrier public » d'iCloud (répondu « ok » à cette proposition).

- **D4** (Q1) : pendant les vacances de l'élève, ses cours réguliers sautent d'office ; une case « Cours
  aussi pendant les vacances » les maintient. Un cours ponctuel a toujours lieu.
- **D5** : les vacances se règlent par classe de cours particulier : une académie (dates officielles),
  à la main (élève à l'étranger), ou aucune (réglage de départ).
- **D6** : David saisit toujours l'heure de Paris ; l'élève et le parent d'un autre fuseau lisent aussi
  l'heure de chez eux.
- **D7** (question d'accès de la PR 2) : l'élève et le parent lisent le nom et les dates des vacances
  de la classe (« Pas de cours du 13 au 28 février : vacances d'hiver »), jamais l'académie. Le prof
  et l'admin seuls les modifient. Affichage en PR 3.

- **D8** (question posée en PR 4) : l'agenda d'Apple affiche le **nom de la classe tel quel**, prénom de
  l'élève compris (« Jade 4e ») : les classes neuves portent ce prénom depuis `parcours-inscription`.
  Remplace « sans nom d'élève » de S5.

- **D9** (question d'accès de la PR 5) : le lien iCloud est gardé en base, lu par le serveur seul et
  jamais réaffiché, pas même au prof ; le prof seul voit les heures « occupé ».

## Phase 0 : comportements (validés par David le 2026-12-27)

**S1. Ajouter un cours.** Classe d'Akadada : une liste « Prochains cours » remplace la grille.
« Ajouter un cours » : date (tous les jours, week-end compris), heure de début libre, durée (1 h par
défaut), « une seule fois » ou « chaque semaine » avec une date de fin facultative.

**S2. Modifier.** Un cours ponctuel se déplace ou s'annule. Pour un cours régulier : « ce cours
seulement » ou « celui-ci et les suivants ». Les cours passés ne changent jamais.

**S3. Qui voit.** L'élève voit les prochains cours de sa classe dans son espace, le parent dans le
carnet de liaison : date, heures, et « déplacé » ou « annulé ». Rien d'autre.

**S4. Cahier de texte.** Les jours de cours et les échéances de devoirs suivent les dates réelles :
cours ponctuels et déplacés compris, cours annulés exclus.

**S5. De Chiphre vers Apple.** Un lien d'abonnement privé, donné une fois au prof, à ajouter dans
Calendrier. Il contient les cours d'Akadada, sans nom d'élève (nom de la classe seulement). Un bouton
le remplace : l'ancien lien cesse alors de marcher.

**S6. D'Apple vers Chiphre.** Le prof colle un ou plusieurs liens « Calendrier public ». En ajoutant
un cours, il voit la journée : « occupé » de telle heure à telle heure, et ses autres cours. Les
titres ne sont ni affichés ni enregistrés.

**S7. Vacances.** Sur la page de la classe : « Académie » (liste), « À la main » (nom, du, au) ou
« Aucune ». L'académie remplit les dates officielles, modifiables pour cette classe, et reprises
chaque année ; celles écrites à la main sont à ressaisir. Effet : D4.

**S8. Fuseau horaire.** Réglé sur la classe (Paris par défaut), pas deviné d'après l'appareil. S'il
n'est pas celui de Paris, l'élève et le parent lisent d'abord l'heure de chez eux, puis celle de
Paris : « 19 h 20 (17 h 20 à Paris) ». Le jour affiché est celui de chez eux, même s'il diffère.

**Limites**

- Heure déjà prise : avertissement, jamais un blocage.
- Rendez-vous d'une journée entière : signalé à part, sans marquer toute la journée occupée.
- Un cours régulier garde son heure de Paris toute l'année. Dans un pays sans changement d'heure,
  l'heure locale bouge donc de 1 h deux fois par an (Doha : 19 h 20 l'hiver, 18 h 20 l'été).
- Vacances modifiées après coup : les cours à venir sont recalculés, les cours passés ne bougent pas.
- Les cours de Chiphre abonnés dans Apple ne doivent pas revenir en double comme « occupé ».
- Les classes du lycée gardent leur grille et leurs créneaux.

**Erreurs**

- Dates officielles indisponibles : le site le dit et garde les dates déjà enregistrées ; la saisie à
  la main reste possible.
- Agenda Apple illisible : « Agenda indisponible », jamais une journée présentée comme libre ; le
  cours peut quand même être ajouté.
- Lien collé qui n'est pas un calendrier iCloud : refusé, avec l'explication.
- Lien d'abonnement remplacé ou faux : page introuvable, sans rien révéler.

**Question d'accès** : l'élève lit les prochains cours de sa classe active, le parent ceux de la
classe de son enfant par le lien du carnet (D2). Les liens iCloud et les « occupé » : le prof seul.
Quiconque a le lien d'abonnement lit les heures et les noms de classes.

## Découpage proposé

- **PR 1** : cours ponctuels et réguliers, page du prof, cahier de texte (S1, S2, S4).
- **PR 2** : vacances par classe (S7).
- **PR 3** : vue de l'élève et du parent, avec le fuseau (S3, S8).
- **PR 4** : abonnement dans Apple (S5).
- **PR 5** : heures prises dans l'agenda Apple (S6).

Chaque PR : tests d'intégration, `code-reviewer` et `security-auditor`.

## Constats (code et prod lus le 2026-12-27)

1. `dashboard/teacher/classes/+page.server.ts` charge l'école de `profile.school_id` et la page dessine
   ses heures sous toutes les classes. Les classes d'Akadada montrent donc la grille du lycée.
2. Akadada n'a aucune heure réglée et aucun créneau enregistré : rien à réparer ni à reprendre.
3. `class_schedules` ne connaît qu'un jour de semaine et deux heures, sans date. Lu aussi par
   `class-sessions.ts`, `journal.ts`, `student-today.ts`, les deux routes `api/whiteboard/classes-*`
   et des fonctions SQL (cahier, bilan quotidien) : à relire une par une en PR 1.
4. Aucun export ni lecture de calendrier n'existe dans le code.
5. S6 fait lire au serveur une adresse saisie : n'accepter que les hôtes iCloud, redirections
   comprises, avec une taille et une durée limitées. Le délai de mise à jour d'iCloud reste à mesurer.
6. Le lien iCloud est un secret : illisible par l'élève et le parent, absent des journaux.
7. Dates et fuseaux : chaque cours est une ligne, avec sa date et ses heures de Paris ; il n'est
   converti en instant qu'à l'affichage (PR 3) et dans l'abonnement (PR 4). L'heure de Paris reste
   donc la même après un changement d'heure. Fuseau de la classe en nom IANA (`Asia/Qatar`), jamais
   un décalage fixe. Tests à prévoir en PR 3 : les deux changements d'heure, un pays sans
   changement, un jour qui diffère.
8. Vacances : `school_holidays` dépend d'une année d'école, et Akadada n'en a aucune. Dates
   officielles : jeu `fr-en-calendrier-scolaire` de data.education.gouv.fr, 2026-2027 présent pour 32
   académies et territoires. Ses dates sont en UTC (`2026-12-18T23:00` = 19 décembre à Paris) et sa fin
   est le jour de la reprise, alors que `school_holidays.end_date` est le dernier jour de congé.

## Choix faits en PR 1

- Séance du cahier dont le cours a été déplacé ou annulé : un sujet d'évaluation y reste caché
  jusqu'à la fin du prochain cours (audit de sécurité), jamais ouvert plus tôt.
- « Chaque semaine » sans date de fin s'arrête à la fin de l'année scolaire de l'école (un an au plus).
- « Celui-ci et les suivants » : les cours déjà déplacés ou annulés à part ne bougent pas. À
  l'annulation, la suite est effacée ; un cours annulé seul reste affiché, à rétablir ou à effacer.
- Aucun cours daté à venir : l'échéance d'un devoir se choisit librement (sinon la saisie bloquerait).
- « La classe en cours maintenant » (tableau de bord, tableau blanc) ne connaît pas encore les cours
  datés : elle lit les créneaux de la semaine.

## Choix faits en PR 2

- Un cours sauté garde sa ligne (`skipped`) : vacances corrigées ou effacées, il revient. Le prof le
  voit barré dans la liste, avec « Maintenir la série ».
- La case « Cours aussi pendant les vacances » se coche à l'ajout ; ensuite, « Maintenir la série » ou
  « Sauter les vacances » sur un cours concerné change toute la suite.
- Changer d'académie remplace les vacances à venir, dates corrigées comprises (la fenêtre le dit) ;
  passer « à la main » garde la liste ; les vacances finies restent.
- Calendrier officiel : les congés d'une partie d'un territoire (Saint-Martin, Saint-Barthélemy…) ne
  sont pas repris, à ajouter à la main. Une correction officielle après la reprise n'est pas suivie :
  choisir à nouveau l'académie.
- L'été est souvent publié en deux temps (« Début des Vacances d'Été », sans reprise) : écarté tant
  qu'il est incomplet, ajouté ensuite par la tâche du dimanche. D'ici là, les cours de cet été-là ne
  sautent pas. Polynésie : dates du second degré.

## Choix faits en PR 3

- L'élève voit ses cours sur son tableau de bord, et dans le carnet comme son parent (même carte).
- Heure identique à Paris ce jour-là (Madrid) : pas de seconde heure entre parenthèses.
- « Pas de cours du … » seulement si aucun cours n'a lieu pendant ces vacances ; sinon leur nom et
  leurs dates.
- Le fuseau se choisit dans une liste de villes en français, sous les cours de la classe.
- Politique de confidentialité (version 1.12) et registre (T9) complétés : le carnet montre aussi les
  prochains cours et les vacances.

## Choix faits en PR 4

- Un seul lien pour toutes les classes de cours particuliers ; montré une fois, puis seulement ses dates.
- L'agenda garde un an de cours passés ; un cours annulé ou sauté en disparaît. Classe
  fermée : ses cours passés restent, ceux à venir disparaissent.
- Lien copié en `https://`, pas `webcal://` : le jeton ne part jamais en clair.
- Politique de confidentialité (1.13), registre (T1) et analyse d'impact : le prénom part chez Apple.

## Choix faits en PR 5

- `ical.js` (sans dépendance) lit les répétitions, les exceptions et les fuseaux.
- Rien n'est gardé des agendas : ils sont relus à chaque jour choisi.
- Un lien est lu une fois avant d'être ajouté : s'il ne marche pas, il est refusé.
- Rendez-vous marqué « disponible » dans Apple : pas occupé, sauf s'il dure la journée (signalé à part).
- « Chaque semaine » : seul le premier jour est regardé.
- Lecture d'un agenda arrêtée de force à 2 s (`node:vm`) : `ical.js` tourne sans fin sur « chaque
  30 février », et une invitation reçue peut porter une telle règle (audit).
- `add_busy_calendar` vérifie tout avant d'écrire : une contrainte violée recopierait le lien dans les
  journaux de PostgreSQL (audit).
