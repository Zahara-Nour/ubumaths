---
rubrique: eleves
couvre:
  - 'src/lib/server/stats/**'
  - src/lib/server/validation/teacher-analytics.ts
  - 'src/lib/components/teacher/analytics/**'
  - src/lib/types/point-errors.ts
  - 'src/routes/(protected)/dashboard/teacher/classes/*/analytics/**'
  - 'src/routes/api/teacher/classes/*/analytics/**'
  - 'src/routes/(protected)/dashboard/teacher/students/*/+page.*'
  - 'src/routes/(protected)/dashboard/teacher/students/*/__tests__/**'
verifie: 2026-12-19
---

# Où en sont les élèves d'une classe

> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section). Historique du chantier (V2.0, juin 2026) :
> [teacher-analytics-progress.md](../archive/wip/teacher-analytics-progress.md) (archivé, ne décrit
> pas le code actuel).

## En clair

### Ce que ça fait

Deux pages disent au prof **où en sont ses élèves**, sans rien leur demander de plus : tout vient de
ce qu'ils ont déjà fait (séries, contrôles, révisions, observations du prof).

**La page d'une classe** (bouton « Acquisition » de la liste des classes ; titre « Acquisition —
<nom du Bataillon> ») a trois onglets. Ses textes vouvoient le prof et disent « Bataillon » ; ni
« FSRS », ni « reviews », ni « flags » : « mémoire », « révisions », « signalements » (V299).

**📘 Connaissances**, de haut en bas :

- **La grille points × élèves** : une ligne par élève, une colonne par point du programme que la
  classe a travaillé, rangées dans l'ordre du programme, la notion écrite sous chaque point. Chaque
  case porte une petite icône, qui dit où en est la **mémoire** de l'élève sur ce point (la même
  que celle des révisions) : **À remédier** (raté, à revoir maintenant), **À renforcer** (réussi,
  mais il est temps de le revoir), **En apprentissage**, **Acquise**, **Non commencée**. Une
  légende sous le titre donne le nom de chaque icône ; il apparaît aussi au survol. Quand un point a plusieurs questions, la case montre la plus en
  retard. Sous chaque colonne : la part des élèves à « Acquise », puis celle des élèves à « À
  remédier » ou « À renforcer ».

<!-- capture: /dashboard/teacher/classes/44444444-4444-4444-8444-444444444444/analytics compte=prof zone="[data-slot=card]:has-text('Grille points ×')" -->

![La grille points × élèves de la Seconde Locale : une icône par élève et par point, la part « acquise / à remédier » en pied de colonne](images/analytique-grille.webp)

- **Top points à remédier** : les dix points où le plus d'élèves sont « À remédier » ou « À
  renforcer ». « Voir » ouvre une fenêtre à deux onglets : les élèves concernés, et **leurs
  erreurs** : pour chaque question du point, les réponses fausses ou en partie fausses, avec le
  nom de l'élève (« (avec indice) » s'il a ouvert le coup de pouce), l'énoncé qu'il avait, ce qu'il
  a répondu et la correction ; en tête, le nombre de « sans réponse », les erreurs case par case et
  leurs types. Elles viennent des contrôles (la meilleure copie de chaque élève) et des séries en
  Saisie, Contrôle blanc et Course aux nombres, et des combats de la Descente de la Vistule (les
  200 plus récentes par question, depuis sa dernière modification). Deux élèves qui ont eu le même énoncé et donné la même réponse sont
  regroupés (« 2 élèves ont répondu ainsi »). Les flash-cards n'y sont pas : l'élève n'y écrit
  rien.
- **Taux de réussite** : chaque notion travaillée depuis la rentrée, avec son pourcentage de
  réponses justes et le nombre d'élèves (« 64 % · 18 Galopins ») ; un clic déplie ses points. Ne
  comptent que les réponses **corrigées** par l'appli ou par le prof (séries en Saisie, Contrôle
  blanc, Course aux nombres, contrôles…) ; une carte où l'élève s'est jugé lui-même n'y entre pas
  (« Seulement déclaré » si un point n'a que ça). Chaque élève pèse autant, qu'il ait répondu deux
  fois ou cent. Moins de 3 élèves : « Pas assez de réponses ».
- **Régularité** : une ligne par élève, une case par semaine depuis la rentrée. La case dit
  combien de jours l'élève a travaillé de lui-même cette semaine-là, en quatre teintes : aucun,
  1 jour, 2 à 3, 4 ou plus. Un jour compte s'il a donné au moins 5 réponses ce jour-là,
  flash-cards et révisions comprises ; les contrôles ne comptent pas. Un trait marque les semaines de vacances.

<!-- capture: /dashboard/teacher/classes/44444444-4444-4444-8444-444444444444/analytics compte=prof zone="[data-slot=card]:has-text('Jours actifs par semaine')" -->

![La régularité de la Seconde Locale : une case par semaine depuis la rentrée, plus ou moins foncée selon les jours de travail](images/analytique-regularite.webp)

- **Détail par élève** : on choisit un élève et une branche du programme (Nombres et calculs,
  Fonctions…), et une courbe montre, semaine par semaine sur les huit dernières, sa **mémoire
  moyenne** : la probabilité qu'il se souvienne encore de ce qu'il a révisé dans cette branche, en
  pourcentage (« mémoire 82 % (5 révisions) » au survol d'un point). Rien n'est tracé sous
  3 révisions.

**🎯 Compétences** : la grille élèves × les six compétences mathématiques (Chercher, Modéliser,
Représenter, Raisonner, Calculer, Communiquer), avec le niveau que donnent les observations du prof
(Insuffisante, Fragile, Satisfaisante, Très bonne maîtrise), et pour toute la classe le temps
écoulé depuis la dernière saisie (« Dernière saisie : il y a 3 jours ») ; en dessous, les
observables que le plus d'élèves ratent plus souvent qu'ils ne les réussissent (« Voir » : qui, et
la date de sa dernière tentative). Un niveau pas encore saisi s'écrit « – », pour ne pas le
confondre avec l'icône d'« Insuffisante ». Les deux tops disent leur base : « 75 % des Galopins
(3 sur 4) » (tous les élèves pour les points, les élèves observés pour les observables).

**🚨 Surveillance** : les élèves que la surveillance des révisions aurait signalés. Vide aujourd'hui :
cette surveillance est éteinte (voir la doc des révisions). Chaque signalement dit son motif avec
les boutons de l'élève (« Presque toujours « Réussi » », « Jamais « Pas réussi » », « Rafale de
révisions »…, `flag-type-label.ts`) ; « Marquer comme vu » le range parmi les signalements vus.

**La page de suivi d'un élève** rassemble ce que la page de la classe dit de lui, en quatre blocs :

- **Points du programme** : les points de son niveau qu'il a travaillés, dans l'ordre du programme,
  chacun avec l'icône de la grille et deux comptes : **Corrigé** (« 4 réussies sur 6 », jugé par
  l'appli ou le prof, révisions en saisie ou en QCM comprises depuis le 2026-12-27) et **Déclaré** (ce
  que l'élève a dit de lui-même en flash-cards). La marque « seulement déclaré » signale un point que rien de corrigé ne confirme.
- **Contrôles** : sa meilleure note sur 20 à chaque contrôle qu'il a reçu (« 14/20 »), ou bien
  « Pas commencé », « En cours », « Rendu », « Non rendu, date limite passée », « Non rendu,
  contrôle archivé » ; un clic ouvre les résultats.
- **Régularité** : sa ligne de la grille de régularité.
- **Compétences** : son niveau dans chacune des six, ou « pas encore évaluée ».

<!-- capture: /dashboard/teacher/students/5eed0000-0000-4000-8000-000000000004?depuis=analytique&classe=44444444-4444-4444-8444-444444444444 compte=prof -->

![Le suivi d'un élève fictif : ses points du programme, chacun avec son icône et ses comptes « Corrigé » et « Déclaré »](images/analytique-suivi-eleve.webp)

Le suivi d'un élève ne montre **aucune date de travail**. La page de la classe ne montre que des
semaines (régularité, courbe du détail) et, dans les compétences, la date de la dernière tentative
d'un observable ; jamais quel jour un élève a travaillé, ni le nombre exact de jours.

### Comment s'en servir

**Le prof — la page d'une classe.** Dans « Classes », bouton « Acquisition » de la classe. Les
données se chargent à l'ouverture ; « Actualiser » les relit sans quitter la page.

- « Tout le niveau » (au-dessus de la grille) ajoute les points du niveau que la classe n'a pas
  encore travaillés ; « Tri : ordre du programme » passe à « Tri : % acquise », qui range les
  colonnes de la plus acquise à la moins acquise.
- **Avant de projeter la page en classe**, « Mode projection » remplace les noms par « Galopin 1 »,
  « Galopin 2 »… partout sur la page : grilles, survol des cases, liste du « Détail par Galopin »,
  fenêtres « Voir », Surveillance. Un même élève garde le même numéro d'un bloc à l'autre. Les
  numéros sont tirés au hasard à chaque activation, et chaque bloc range ses lignes par numéro. Les liens vers les suivis et le bouton « Exporter les compétences » (sa page montre les noms) disparaissent, et l'onglet
  « Erreurs » d'une fenêtre « Voir » dit seulement combien d'élèves ont répondu ainsi.
  « Afficher les noms » les remet.
- « Exporter les compétences » ouvre la page qui prépare le fichier pour l'ENT (voir sa doc).

**Le prof — le suivi d'un élève.** Cliquer sur le nom d'un élève dans la liste des classes (élèves
hors classe compris), ou sur son nom dans la grille de la page de la classe : le retour ramène alors
à cette page. En bas, « Journal des récompenses ».

**L'admin** — le compte admin n'y a pas accès : David consulte avec son compte de prof, élevé ou
non (l'élévation le laisse prof).

**L'élève, le parent** — ne voient pas ces pages. L'élève voit sa propre progression dans son
espace ; le parent voit le carnet de liaison, qui reprend la régularité (voir leurs docs).

### Les décisions et pourquoi

- **Réservé au compte de prof, admin refusé** (2026-10-11) : David enseigne avec son compte de prof
  et ne s'élève que pour administrer.
- **La régularité dit des paliers, jamais un nombre ni des jours** (2026-11-11) : elle remplace une
  carte jour par jour sur 30 jours, avec le nombre de réponses et une alerte après 5 jours sans
  travail, jugée trop précise. Seul le travail fait de soi-même compte : un contrôle est demandé
  par le prof, il ne dit rien de la régularité.
- **Le taux de réussite ne compte que le corrigé, et chaque élève pèse autant** (2026-11-14) : une
  carte où l'élève se juge lui-même ne prouve rien, et un élève qui répond cent fois ne doit pas
  écraser les autres. Moins de 3 élèves, pas de taux. Le nombre d'élèves reste affiché : il ne dit
  rien du résultat.
- **L'histogramme des notes de révision est retiré** (2026-11-11) : avec deux boutons, « Pas
  réussi » et « Réussi », la grille dit déjà tout.
- **Le suivi d'un élève est une page à part, sans date** (2026-11-14) : corrigé et déclaré y sont
  comptés séparément, mais l'icône reste celle de la grille, déclaré compris (chaque réponse
  compte, ADR 0060). Pas de lien vers le suivi en mode projection : il
  afficherait le vrai nom.
- **En projection, un numéro par élève pour toute la page** (David, 2026-12-19) : « Galopin 3 »
  désigne le même élève dans la grille des points, celle des compétences, la régularité, les
  fenêtres et la Surveillance ; on peut en parler au tableau sans se tromper d'élève.
- **Les numéros de projection sont tirés au hasard** (David, 2026-12-19, après l'audit de V298) :
  dans l'ordre alphabétique, un élève qui connaît la liste de sa classe devinait qui est
  « Galopin 1 ». Le tirage change à chaque activation, et les lignes suivent les numéros.
- **Les erreurs sont nominatives** (2026-11-14) : c'est le prof qui les lit, pour aider l'élève.
  Elles ne se regroupent qu'à énoncé identique : deux tirages différents n'ont pas la même bonne
  réponse.
- **Ni export des grilles, ni comparaison entre classes, ni mise en cache** (revue du 2026-06-10),
  tant qu'aucun prof n'en a besoin et qu'aucune mesure ne le justifie.
- **Deux sortes d'« acquis »** : l'icône de la grille vient de la mémoire des révisions ; le
  verdict d'acquisition d'un point (assez de réussites variées) est autre chose, que cette page ne
  montre pas. On n'y touche pas tant que ce verdict reste vide en prod (2026-10-12).

### Ce qu'on pourrait améliorer

- « Exporter les compétences » ne transmet pas la classe : la page d'export s'ouvre sur la première
  classe de la liste.
- Idée de 2026-06-10, jamais faite : un clic sur une case de la grille ouvrirait la courbe de
  l'élève sur la branche du point.
- La page ne montre pas le verdict d'acquisition des points, seulement la mémoire (voir plus haut).

## À quoi ça sert

Une page par classe, `/dashboard/teacher/classes/[classId]/analytics`, ouverte depuis la liste des
classes du prof. Elle montre l'état de la classe sous trois onglets :

| Onglet           | Ce qu'il montre                                                                                                                                              | Sources                                                                                   |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| 📘 Connaissances | Mémorisation (FSRS) des **points du programme** travaillés, activité, notes de révision                                                                      | `skill_attempts`, `question_template_points` → `curriculum_points`, `srs_card_stats`      |
| 🎯 Compétences   | Niveaux des six **compétences mathématiques** et observables à consolider                                                                                    | `math_competences`, `student_competence_level`, `student_observable_state`, `observables` |
| 🚨 Surveillance  | Drapeaux anti-triche non résolus (badge = leur nombre ; « ? » si le compteur est illisible, au chargement comme au rafraîchissement : `unresolved-count.ts`) | `srs_anti_fraud_flags` — voir [srs.md](srs.md) (anti-triche éteint en prod)               |

Termes ([CONTEXT.md](../../CONTEXT.md)) : Point du programme, branche, notion, compétences
mathématiques. L'interface et le code disent « point du programme » (`CurriculumPoint` dans les noms :
`ClassCurriculumPointGrid`, `getClassCurriculumPointGrid`, `CurriculumPointBadge`) ; « capacité » et
« famille A », vocabulaire du référentiel abandonné
([ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md)), ont été renommés (écart C10,
2026-11-04). Seule reste la colonne `srs_anti_fraud_flags.capacity_point_id` (renommage par
migration, à part). Les colonnes sont des **points**
du programme (posés sur un nœud de l'arbre, ADR 0020) ; seule la famille B (compétences) reste un
référentiel vivant.

**Accès** : `requireTeacherOfClass(locals, classId)` (`src/lib/server/stats/teacher-class-auth.ts`)
= `requireRole('teacher')` puis existence de la classe (404 sinon) ; la page elle-même passe
d'abord par le layout du tableau de bord prof, réservé au rôle `teacher`. Le compte admin est refusé
partout, page comme endpoints (analytique et anti-triche ; décision du 2026-10-11) : David enseigne avec son compte prof et
s'élève quand il a besoin de l'admin ; l'élévation laisse le rôle de session à `teacher`
([auth.md](auth.md)). Mono-prof : aucun
`teacher_id` de classe n'entre en jeu ([ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md)).

_Vérifié le 2026-12-08._

## Les widgets

Onglet 📘 Connaissances :

- **A — Grille élève × point** (`ClassCurriculumPointGrid.svelte`) : une colonne par point **non
  archivé** tagué sur un modèle que la classe a tenté (essais `skill_attempts` lus par pages de 1000,
  `readAllRows` : plafond `max_rows`, V123 ; via `question_template_points`, sans `!inner` ;
  points sans niveau et archivés écartés en mémoire par `isLivePoint`). Carte tagguée dans plusieurs
  programmes : seuls ses points du **niveau de la classe** comptent, s'il en a (`keepLinksOfGrade`,
  niveau lu sur le point). Colonnes dans l'**ordre de l'arbre** (branche, notion, puis ordre du BO,
  `placeInTree`) ; sous chaque nom (rendu par `InlineMarkdown`, LaTeX compris ; l'infobulle de la
  colonne et des cases le donne en texte simple, `toPlainText`, V122), la **notion** du
  point ; un point qu'on ne sait pas placer garde sa colonne, en dernier, sans notion. Cellule = badge
  FSRS agrégé 🆘 / 🔁 / ⏳ / ✅ / ◯ (`templateToBadge` + `BADGE_PRIORITY`,
  `src/lib/server/srs/curriculum-point-badge.ts`). Bascule « Tout le niveau » : ajoute les points non
  archivés du niveau de la classe, même non touchés. Tri optionnel par % acquis ; pied de colonne
  `% acquise / % à remédier`.
- **B — Courbe de rétention** (`StudentRetentionCurve.svelte`) : un élève × une **branche** de l'arbre,
  dans le programme du niveau de la classe (points non archivés de ce niveau dont la branche,
  lue en remontant sous-notion → notion → branche, est celle choisie). Retrievability moyenne par
  semaine (8 par défaut), lue dans `srs_card_stats.review_history`. Rien n'est tracé sous 3 révisions.
- **C — Régularité** (`ClassRegularityGrid.svelte`, `getClassRegularityGrid` dans
  `class-regularity.ts`, chantier `regularite`, 2026-11-12) : élève × **semaine** (lundi → dimanche,
  heure de Paris), de la rentrée (`start_date` de l'année scolaire active de l'école ; à défaut, ou
  rentrée à venir, le 1er septembre écoulé) à la semaine en cours. Case = **palier** de jours actifs :
  0 (vide), 1, 2-3, 4+, une seule couleur (`--color-primary`) en quatre intensités ; survol ou appui
  = le palier en toutes lettres. **Le serveur n'envoie que le palier** (ni nombre de jours, ni dates,
  ni compte de traces). Jour actif = au moins 5 traces le même jour de Paris, écrites par l'élève
  (sources `auto` / `srs` / `student_self`), hors contrôle (lieu `evaluation`) ; une trace sans lieu
  (antérieure à `formes-de-serie`) compte. Semaine qui touche un jour de `school_holidays` : repère
  dans l'en-tête, colorée comme les autres. Jours actifs **comptés par la base**
  (`class_regularity_weeks`, chantier `regularite-sql`, 2026-11-12 : une ligne par élève × semaine,
  avec les droits du prof ; le serveur ne lit plus une trace) ; une lecture en échec rend une erreur, affichée dans le cadre du widget. Remplace l'ancienne carte élève × jour
  (30 j, nombres de traces, alerte après 5 jours sans activité), jugée trop précise (besoin P5).
- **D — Histogramme des notes** : **retiré** le 2026-11-11 (chantier `formes-de-serie`) — avec deux
  boutons « Pas réussi / Réussi », la grille A dit déjà réussi / raté.
- **E — Top à remédier** (`TopCurriculumPointsToRemediate.svelte`) : points triés par % 🆘 + 🔁 ; clic →
  `PointDetailsModal.svelte`, deux onglets : **élèves concernés** (badge) et **Erreurs** (voir plus bas).
- **Taux de réussite** (`ClassSuccessRates.svelte`, `getClassSuccessRates` dans
  `class-success-rate.ts`, chantier `taux-par-point`, besoin P3, 2026-11-14), après E : les
  **notions** travaillées depuis la rentrée (même règle que C), dans l'ordre de l'arbre (branche ›
  notion, `placeInTree`), chacune avec son taux (« 64 % · 18 élèves ») ; un clic déplie ses
  **points**. Ne compte que le **prouvé** (sources `auto` + `teacher` : séries corrigées, contrôles,
  prof) ; flash-cards, en série ou en révision (déclaré), hors du taux, mention « Seulement déclaré » quand un point
  ou une notion n'a que du déclaré. **Chaque élève pèse autant** : taux de chaque élève (justes /
  faites), puis moyenne des élèves ayant au moins une réponse prouvée. Moins de **3** élèves → « Pas
  assez de réponses » (`MIN_STUDENTS_FOR_RATE`). L'effectif reste affiché sous le seuil (voulu : il ne dit rien du résultat, et le prof lit déjà chaque réponse). Points : liens modèle → point vivants, niveau de la
  classe (`keepLinksOfGrade`), comme A. Notion : chaque modèle compté une fois (un modèle lié à deux
  points de la même notion ne double pas l'élève) ; points qu'on ne sait pas placer → groupe « Points
  sans notion », en dernier. Comptes **faits par la base** (`class_template_success`, une ligne par
  élève × modèle, lue par pages de 1000 : plafond `max_rows`) ; le serveur n'envoie ni nom d'élève ni
  date. Classe sans réponse → « Aucune réponse depuis la rentrée. » ; rien de prouvé → message au-dessus
  de la liste ; lecture en échec → erreur dans le cadre du widget.

**Onglet « Erreurs » du widget E** (chantier `erreurs-frequentes`, besoin P4, PR 2 ;
`getClassPointErrors` dans `src/lib/server/stats/point-errors.ts`, route `point-errors?point=<uuid>`) : lu à
la première ouverture de l'onglet (un échec se relit à l'ouverture suivante). Pour chaque modèle du point
ayant au moins une réponse écrite, du plus de réponses fausses au moins, les mêmes blocs que le bilan d'un
contrôle (`QuestionErrorsPanel.svelte`, partagé avec [evaluations.md](evaluations.md) § Résultats) :

- **Élèves** : membres actifs de la classe (`class_members`) ; noms en texte, nominatif (décision Q2).
- **Contrôles** : réponses `test_answers` des séances de contrôle (`evaluation_id` non nul), meilleure
  copie de chaque élève **pour chaque contrôle** (`bestCopies`), énoncé tiré lu tel quel.
- **Séries** (Saisie, Contrôle blanc, Course aux nombres : lieux `typing`, `mock_test`, `number_race`)
  et combats de la Descente (lieu `descente`) :
  traces `skill_attempts` avec graine, **postérieures à `question_templates.updated_at`** ; énoncé rejoué
  par `generateInstance(modèle, graine)` (une génération par graine) ; trace réussie = juste, ratée =
  faux ; verdict par case = `part_verdicts` stocké, jamais recalculé (longueur différente des réponses →
  détail indisponible) ; rien de tapé = sans réponse. Les `POINT_ERRORS_TRACE_CAP` (200) traces les plus
  récentes par modèle, plafond posé par la base (tri `created_at` décroissant, `range`). Trace « répondu en
  QCM » (`answered_as_choice`, chantier `idees-format`, idée 4) : rejouée en QCM (`asChoiceInstance`, même
  graine, mêmes choix dans le même ordre) ; un tirage qui ne se pose plus en QCM est écarté. Traces en saisie
  et en QCM d'un même modèle mêlées, chaque groupe posé en QCM porte la mention « en QCM » (`asChoice`,
  décision Q3 du 2026-11-22). Trace « avec indice » (`with_help`, coup de pouce ouvert, idée 5) : le nom
  de l'élève est suivi de « (avec indice) » (`seriesTraceAnswer`).
- **Budget de temps** (`REQUEST_BUDGET_MS`, 5 s) partagé par toute la requête : rejeu des énoncés et verdicts
  recalculés des contrôles. Au-delà : plus aucun énoncé rejoué, verdict « indisponible ». Un modèle dont des
  traces ne sont pas montrées (plafond ou budget) le dit (« seules les réponses les plus récentes »).
- **Écart connu** : les copies de contrôle de la classe sont lues sans borne de date (règle du bilan :
  copie avec réponses, tous modèles confondus) ; sans effet à l'échelle mono-prof.
- **Exclus** : flash-cards (aucune réponse tapée), traces de contrôle (ni réponse ni graine, déjà dans
  `test_answers`), anciennes séries libres (`test_answers` d'une séance sans contrôle, circuit fermé le
  2026-11-11, décision Q7).
- Aucune réponse écrite → « Pas encore de réponse écrite sur ce point (les flash-cards ne gardent pas de
  réponse). » ; lecture en échec → message dans l'onglet, les élèves restent.

Le widget B apparaît dans « Détail par élève », pour l'élève et la branche choisis (le premier élève et la première branche le sont d'office). Le sélecteur ne propose que les branches du niveau de la classe, dans l'ordre de l'arbre
(`getProgrammeTree`). Classe sans niveau : pas de sélecteur, B est remplacé par « Le niveau de votre
Bataillon n'est pas renseigné. » (et l'API rend une courbe vide).

Onglet 🎯 Compétences :

- **F — Grille élève × compétence** (`ClassCompetenceGrid.svelte`) : niveau
  🔴 insuffisante / 🟠 fragile / 🟢 satisfaisante / ✨ très bonne, lu dans `student_competence_level`
  (colonnes = lignes de `math_competences`) ; date de dernière saisie ; pied `% satisfaisante+`.
- **G — Observables à consolider** (`TopObservablesToConsolidate.svelte`) : observables vus au moins
  une fois dans la classe, triés par part d'élèves dont `count_minus > count_plus`.

En-tête : bouton **Exporter les compétences** (→ [export-competences.md](export-competences.md)),
**Mode projection** (noms anonymisés « Galopin N », `lore.entities.student`), **Actualiser** (incrémente `refreshNonce`, que
chaque widget suit dans son `$effect` de chargement).

Mode projection (V298) : à chaque activation, la page tire au hasard les numéros de ses élèves
(`data.students`, membres actifs, le même ensemble que les API) avec `projectionNumbers` (mélange
de Fisher-Yates), et passe ces numéros
(`projectionNumbers`) avec `anonymized` aux grilles A, C (`RegularityTable`), F, aux widgets E et G
(leurs fenêtres) et à la Surveillance ; `projectionName` donne « Galopin N », « Galopin ? » pour un
élève absent de la liste de la page, la place dans le bloc pour un bloc monté sans numéros. Les
titres des cases, la liste du sélecteur et le titre de la courbe B passent par le même nom. En
projection, chaque bloc range ses lignes par numéro (`sortByProjection`, élèves sans numéro à la
fin) : la grille C range avant `RegularityTable`, dont la navigation au clavier suit les lignes,
et le remonte à chaque nouvel ordre (`{#key}`, la case choisie est retenue par numéro de ligne).
À l'activation, le sélecteur de la courbe B passe au Galopin 1 (le choix par défaut, premier
par ordre alphabétique, trahirait son numéro) et reprend son choix d'avant en sortant.
L'onglet « Erreurs » du widget E rend `QuestionErrorsPanel` en `hideNames` (le nombre d'élèves
par groupe, sans noms : les groupes n'ont que des noms, pas d'identifiants).

_Vérifié le 2026-12-19._

## Suivi d'un élève (page à part)

Chantier `suivi-eleve` (besoins P8 et P9, 2026-11-14). Une page par élève,
`/dashboard/teacher/students/[studentId]`, ouverte depuis la liste des classes (nom de l'élève, en classe
comme dans « Élèves non assignés ») et depuis la grille A de l'analytique (nom en tête de ligne,
`?depuis=analytique&classe=<uuid>` : le retour ramène à l'analytique de cette classe ; **aucun lien en mode
projection**, le suivi afficherait le vrai nom). Elle rassemble ce que l'analytique de classe montre d'un
élève ; le journal des récompenses reste à part (`…/journal?depuis=suivi`, retour vers le suivi).

- **Accès** : `requireRole('teacher')` (admin refusé, comme l'analytique), UUID par Zod (400),
  `verifyTeacherStudent` (403 si la cible n'est pas un élève). Aucune garde de classe : mono-prof, la RLS
  (`is_my_student`) borne les lectures. Lecture seule.
- **Bloc « Points du programme »** (`getStudentPointFollowUp`, `src/lib/server/stats/student-follow-up.ts` ;
  calcul pur `buildStudentPointFollowUp`) : les points vivants **du niveau de l'élève** (`profiles.grade`,
  `keepLinksOfGrade` comme la grille A) dont il a tenté un modèle, dans l'ordre de l'arbre (branche →
  notion → point, `placeInTree`). Par point :
  - le **badge** de la grille A (pire badge des modèles du point, déclaré compris : ADR 0060) ;
  - deux comptes de traces (P9) : **corrigé** = origines `auto` + `teacher` (l'appli ou un adulte a jugé),
    **déclaré** = `student_self` + anciennes `srs` ; chacun « réussies sur faites » ; une moitié vide
    n'est pas affichée ;
  - la marque **« seulement déclaré »** quand rien n'est corrigé.
    Trace sans verdict (`success` NULL) ou d'origine inconnue : comptée nulle part (l'origine inconnue est
    journalisée, une fois). **Aucune date** (vie privée, comme la régularité). Traces lues **paginées**
    (`readInBatches`). Une lecture en échec : le bloc le dit, la page reste.
- **Bloc « Contrôles »** (`getStudentEvaluations`) : `getStudentAssignments` (celle de l'écran de l'élève)
  appelée avec le **client du prof** (RLS : ses contrôles, ses classes, les séances de ses élèves). Un
  contrôle publié ou archivé assigné deux fois (classe et nommément) : une ligne. Par ligne : titre, **meilleure note
  sur 20** (Q36) ou statut (« Pas commencé », « En cours », « Rendu », « Non rendu, date limite passée », ou « Non rendu, contrôle archivé » pour un archivé, D22),
  lien vers les résultats (`?depuis=suivi&eleve=<uuid>`, retour vers le suivi). Du plus récent au plus
  ancien (création du contrôle), **sans date affichée** ; ni contenu de série ni tentatives envoyés.
- **Bloc « Régularité »** (`getStudentRegularity`) : la ligne de l'élève, **mêmes règles que la grille C**
  (palier par semaine, repère de vacances, jamais de nombre ni de date de jour actif), affichée par le même
  tableau (`RegularityTable.svelte`). Rentrée = année scolaire active de **l'école de l'élève**
  (`profiles.school_id`, `readSchoolYearOfSchool`) ; sans école, le 1er septembre écoulé. Comptée en
  TypeScript (`countActiveWeeks`, même règle que `class_regularity_weeks`) sur **ses** traces autonomes
  depuis la veille de la rentrée, paginées : la fonction de base compte par classe, l'élève peut être hors
  classe (décision R1, 2026-11-14).
- **Bloc « Compétences »** (`getStudentCompetences`) : toutes les lignes de `math_competences`
  (`display_order`) avec le niveau de l'élève (`student_competence_level`) ou « pas encore évaluée » ; sans
  date de dernière saisie.
- Les quatre blocs sont lus en parallèle (`Promise.allSettled`) : un bloc en échec le dit (journalisé), les
  autres restent.

_Vérifié le 2026-12-08._

## Carte du code

- Page : `src/routes/(protected)/dashboard/teacher/classes/[classId]/analytics/+page.svelte` et
  `+page.server.ts` (classe, élèves actifs, branches du niveau, compte des drapeaux non résolus). Les widgets
  chargent leurs données eux-mêmes, côté client.
- Agrégations (`src/lib/server/stats/`, barrel `index.ts`) :
  - `class-knowledge.ts` : `getClassCurriculumPointGrid`, `getClassTopCurriculumPointsToRemediate`,
    `getStudentRetentionCurve` ;
  - `point-errors.ts` : `getClassPointErrors` (onglet « Erreurs » du widget E ; hors barrel) ;
  - `duration-signals.ts` : `getDurationSignals` (durées trop courtes et durées observées du panier et
    de l'éditeur de série, hors barrel ; décrit dans [evaluations.md](evaluations.md)) ;
  - `class-regularity.ts` : `getClassRegularityGrid` (et ses fonctions pures, testées seules, dont
    `countActiveWeeks` pour le suivi d'un élève ; `readSchoolYearOfSchool`) ;
  - `class-success-rate.ts` : `getClassSuccessRates` (et ses fonctions pures `pointsOfTemplates`,
    `buildClassSuccessRates`) ;
  - `class-competence.ts` : `getClassCompetenceGrid`, `getClassTopObservablesToConsolidate` ;
  - `student-follow-up.ts` : `getStudentPointFollowUp`, `getStudentEvaluations`, `getStudentRegularity`,
    `getStudentCompetences` (page de suivi d'un élève ; hors barrel).
    Requêtes groupées (pas une requête par élève) ; les listes de modèles sont découpées par
    `fetchInChunks`.
- Endpoints `GET` sous `src/routes/api/teacher/classes/[classId]/analytics/` : `knowledge-grid`
  (`?includeAllCycle`), `knowledge-top-remediate` (`?topN`), `knowledge-retention/[studentId]`
  (`?branch=<uuid>&weeks`), `regularity` et `success-rate` (sans paramètre), `competence-grid`,
  `competence-top-consolidate` (`?topN`), `point-errors` (`?point=<uuid>`). Tous : Zod puis `requireTeacherOfClass` ; la route par élève vérifie en plus l'appartenance à la classe
  dans `class_members`.
- Zod : `src/lib/server/validation/teacher-analytics.ts` (5 schémas, bornes : `topN` 1-30,
  `weeks` 1-26).
- Composants : `src/lib/components/teacher/analytics/` (`curriculum-point-badge-meta.ts` : icône, couleur et libellé d'un badge, partagés avec la page de suivi ; `projection-names.ts` : numéros et noms du mode projection ; `RegularityTable.svelte` : tableau de régularité, partagé par la grille C, le suivi et le carnet de liaison (une rangée, sans colonne de nom, en « jours de travail ») ; 7 widgets, `AnalyticsModal` du widget G, `PointDetailsModal` du widget E) ; onglet
  Surveillance : `src/lib/components/teacher/anti-fraud/`.

_Vérifié le 2026-12-19._

## Invariants

- Lecture seule : la page n'écrit rien. Les niveaux de compétence viennent des caches tenus par le
  trigger de `skill_attempts` ([base-de-donnees.md](base-de-donnees.md), « Programme et suivi par
  compétences »).
- Un élève hors classe ne passe pas par les routes par élève (contrôle `class_members`).
- Carte partagée entre deux programmes : une seule colonne, celle du niveau de la classe.

_Vérifié le 2026-12-08._

## Tests

Serveur : `src/lib/server/stats/__tests__/` (`class-knowledge`, `class-competence`, `class-regularity`, `point-errors`, `student-follow-up`, `student-follow-up-blocs`, `class-success-rate`) ; routes `point-errors`, `regularity` et
`success-rate` : `analytics/<route>/__tests__/server.test.ts`. Composants : un `*.svelte.test.ts` par widget dans
`src/lib/components/teacher/analytics/__tests__/`. Garde : `src/lib/server/stats/__tests__/teacher-class-auth.test.ts` (prof accepté,
admin et élève refusés). Loader : `classes/[classId]/analytics/__tests__/page.server.test.ts`
(compteur de signalements illisible → `null`, pas 0). Suivi d'un élève : `students/[studentId]/__tests__/` (`suivi-load.test.ts` : loader, 400, 403, admin refusé, chaque bloc en échec seul ; `suivi-page.svelte.test.ts` : rendu de la page, quatre blocs, retour selon l'origine) ; retours dans `src/lib/navigation/__tests__/return-links.test.ts`. Intégration base : `tests/integration/regularite-comptee-en-base.test.ts` et
`taux-par-point-compte-en-base.test.ts` (fonctions de comptage).

_Vérifié le 2026-12-08._

## Décisions

- Revue du 2026-06-10 : pas d'export CSV des grilles, pas de comparatif inter-classes, pas de cache
  HTTP ni de vue matérialisée tant qu'aucun prof n'en exprime le besoin ou qu'aucune mesure ne le
  justifie. Seul candidat retenu « si friction confirmée » : ouvrir B + D depuis une cellule de la
  grille A (non fait).
- [ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md) — famille A abandonnée.

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

- **Deux « acquis » différents** : la grille A calcule un badge **FSRS** depuis `srs_card_stats` ;
  elle ne lit pas `student_point_state` (régime d'acquisition `fluence` / `diversite`). Un point
  peut être « acquis » pour l'un et pas pour l'autre ; la page ne montre pas le second. Tranché le
  2026-10-12 : on ne change rien tant que `student_point_state` est vide en prod (non vérifié le 2026-12-08 : état de la prod).

_Vérifié le 2026-12-08._
