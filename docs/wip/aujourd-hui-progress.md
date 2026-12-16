# Chantier `aujourd-hui` — « Aujourd'hui » dans « Mon travail »

## Reprendre ici

_Mis à jour le 2026-12-16, après #4200._

- **État** : tout le découpage validé est mergé : PR 1 (#4159, migration en prod), été + libellé
  (#4163), borne de l'été (#4164), PR 2 automatismes de 1re (#4200). Code pas encore en prod :
  prochain `deploy:prod` (David).
- **Prochaine action** : clore le chantier : versement du durable (déjà dans
  `docs/systeme/messagerie-et-moderation.md`), « Préparer le contrôle » (Q5, reporté) dans
  `futurs-chantiers.md`, journal archivé.
- **En attente de David** : rien.
- **Pièges** : D54 ; la ligne révisions compte les cartes nouvelles des chapitres ; une série
  d'automatismes dont un modèle ne se génère pas reste affichée la journée ; E112 (Saisie en
  miroir sous WebKit) au registre. Dossier `../ubumaths-wt-aujourd-hui` (`.svelte-kit` seul) à
  supprimer à la main.
- **Worktree / branche** : aucun (clôture = doc, direct sur `main`).

## Origine

- Futur chantier noté le 2026-12-10 (Q4 du chantier `mon-travail`, réponse A : « chantier suivant,
  bâti sur ce socle ; "Mon travail" l'accueillera »). ADR
  [0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md) § Q4.
  Journal : [mon-travail](../archive/wip/mon-travail-progress.md).
- Contenu annoncé : quoi faire ce jour, avec **ce qui est dû au prochain cours**, **les cartes de
  révision**, **l'automatisme**, **préparer le contrôle**.
- Réflexion voisine, non validée : [outils-organisation-idees.md](outils-organisation-idees.md),
  pistes 1 « Ma semaine » et 2 « Préparer mon contrôle ».

## Faits vérifiés (2026-12-15)

- « Mon travail » (`/dashboard/student/work`) : sections En retard / Cette semaine / Plus tard /
  Sans échéance / Fait cette semaine, remplies par `getStudentWorkInbox`
  (`src/lib/server/student-inbox.ts`) : affectations + travaux du cahier de texte. En tête :
  boutons « Toutes mes fiches », « Tous mes contrôles », « Mes révisions » (D54, sans nombre).
- L'accueil élève (`StudentDashboard.svelte`) montre déjà un aperçu de l'inbox (`InboxWidget`,
  5 éléments) ; son ancien bloc « Révisions Espacées » est en commentaire.
- Prochain cours : l'emploi du temps (`class_schedules`) et les vacances permettent de le calculer
  (`src/lib/utils/class-sessions.ts`, `computeSessionDates`).
- Contrôles à venir : un sujet d'évaluation est rangé sur la séance du jour du contrôle
  (`class_journal_entries.assessment_worksheet_ids`). Une séance future est un brouillon que
  l'élève ne voit pas : **rien ne dit à l'élève qu'un contrôle approche**, sauf si le prof l'écrit
  dans un travail à faire.
- Automatismes : les points du programme portent `automatisme_grades` (lycée, « ⚡ automatisme »
  sur la page d'une notion) ; les points vus en classe sont rattachés aux séances
  (`journal_entry_points`). Aucune « dose du jour » n'existe.
- **Prod (comptes seulement)** : 8 classes actives, 9 classes avec emploi du temps ;
  2 travaux à faire dans le cahier, 0 qui parle de contrôle ; 0 séance avec sujet d'évaluation ;
  cartes de révision : 16 élèves en ont (118, toutes dues), **0 séance de révision en 30 jours**,
  0 paquet attribué.

## Phase 0 — comportements proposés (à valider)

Un encadré **« Aujourd'hui »** en haut de « Mon travail », au-dessus des sections, court
(4 lignes au plus), qui dit quoi faire **maintenant**, dans cet ordre :

1. **Nominal** — Léa (4e B, cours lundi et jeudi), mercredi soir :
   - « À rendre jeudi : exercices 3 et 4 p. 52 » (travaux dus au prochain cours, et ceux en
     retard en premier, en rouge) ; chaque ligne mène à la même carte que dans les sections.
   - « Réviser quelques cartes (5 min) » s'il y a des cartes dues, **sans nombre** (D54), lien
     vers « Mes révisions ».
   - « Automatismes du jour » (voir Q4).
   - (Q5) « Contrôle jeudi : prépare-le » si un contrôle est connu.
2. **Limite** — rien n'est dû au prochain cours et aucune carte n'est due : « Rien d'urgent
   aujourd'hui. Tu peux t'avancer : » + le travail suivant de « Cette semaine » ou « Plus tard ».
3. **Limite** — classe sans emploi du temps : « prochain cours » inconnu → voir Q2.
4. **Limite** — élève dans deux classes (maths + option) : le prochain cours de **chaque** classe.
5. **Limite** — vacances : le prochain cours est celui de la rentrée ; l'encadré dit « Pendant
   les vacances » et ne montre que révisions et automatismes.
6. **Erreur** — une source échoue (emploi du temps, révisions) : sa ligne manque, le reste
   s'affiche, comme les sections d'aujourd'hui (aucune page blanche).
7. Une ligne cochée ou faite quitte l'encadré tout de suite, comme dans les sections.

**Question d'accès** (si Q5 ≠ B) : l'élève ne lit **rien de nouveau** ; l'encadré range
autrement ce que « Mon travail », l'emploi du temps de sa classe et ses propres cartes lui
montrent déjà. Pas de migration.

## Questions à David

- **Q1. Où ?** A : en haut de « Mon travail » seulement (reco : l'ADR 0053 dit que « Mon
  travail » l'accueille) · B : sur l'accueil seulement · C : les deux (l'accueil montre le même
  encadré, à la place de l'aperçu de 5 éléments).
- **Q2. « Dû au prochain cours » sans emploi du temps** (exemple : classe sans horaires, travail
  pour vendredi, on est mardi). A : ce qui est dû **aujourd'hui ou demain** (reco) · B : rien de
  plus, seulement « Cette semaine » en dessous.
- **Q3. Révisions sans nombre** : A : la ligne « Réviser quelques cartes (5 min) » seulement s'il y
  a des cartes dues (reco) · B : toujours la ligne · C : une séance courte toute prête (ex. 10
  cartes au plus, puis « C'est bon pour aujourd'hui »).
- **Q4. Qu'est-ce que « l'automatisme » ?** Exemple : Léa a vu en classe « calculer avec des
  fractions » le 2 décembre. A : **5 questions par jour** tirées des points vus en classe
  (cahier de texte) depuis le début de l'année, tous niveaux (reco) · B : seulement les points
  ⚡ automatisme du lycée · C : plus tard, une PR à part.
- **Q5. « Préparer le contrôle »** : aujourd'hui la base ne connaît pas de contrôle à venir (une
  séance future est un brouillon caché). A : **reporté**, l'encadré n'en parle pas pour l'instant
  (reco pour la PR 1) · B : le prof **annonce** un contrôle (date + chapitre) dans le cahier de
  texte, que l'élève voit tout de suite ; « Aujourd'hui » propose alors de le préparer (donnée
  neuve, migration, question d'accès à part) · C : deviner d'après le texte des travaux (« contrôle
  jeudi »), fragile.
- **Q6. Quand rien n'est urgent** : A : « Rien d'urgent, tu peux t'avancer » + le travail suivant
  (reco) · B : l'encadré disparaît.
- **Q7. Le Palotin** dit-il la phrase de l'encadré (« Ton DM est pour jeudi ! ») ? A : non, texte
  simple d'abord (reco ; c'est le futur chantier « rappels du Palotin ») · B : oui dès la PR 1.

**Découpage proposé** (après réponses) : PR 1 encadré + dû au prochain cours + révisions ·
PR 2 automatismes du jour · PR 3 contrôle annoncé (si Q5 B, avec sa propre phase 0 d'accès).

## Réponses de David

- **Q4 (2026-12-15)** : « Automatismes » seulement pour les niveaux qui ont des automatismes
  officiels d'après le BO, surtout la 1re (épreuve anticipée avec un exercice d'automatismes).
  Restent à trancher : Q4a (quels niveaux, la base en marque de la 6e à la Tle) et Q4b (tous les
  automatismes du niveau, ou seulement ceux vus en classe). Q3 et Q4 restent donc deux lignes.
- **Faits (prod, 2026-12-15)** : `curriculum_point_automatismes` marque des points pour **tous**
  les niveaux de la 6e à la Tle : 6e 39 points (60 modèles publiés), 5e 49, 4e 53, 3e 43,
  2de 120 (383 modèles), 1re spé 189 (541), 1re gén. 166, 1re techno 181, Tle spé 200,
  Tle compl. 193, Tle techno 138. Classes actives : 1re spé ×3, 2de, 3e ×2, 6e, Tle compl.
- **Q4a → A, Q4b → A (2026-12-15, « je valide tes propositions »)** : ligne « Automatismes » en
  **1re seulement** (gén., spé, techno), élargissable ensuite ; questions tirées de **tous** les
  automatismes du niveau, vus en classe ou non (entraînement à l'exercice de l'épreuve anticipée).
- **Q1, Q2, Q3, Q5, Q6, Q7 → A (2026-12-15, « je valide »)**, comportements 1–7 compris.
  Découpage : **PR 1** encadré + dû au prochain cours + révisions · **PR 2** automatismes de 1re ·
  « Préparer le contrôle » reporté (retour dans `futurs-chantiers.md` à la clôture).

## PR 1 — encadré, dû au prochain cours, révisions

**Règles précises** (tirées des comportements validés) :

- **Prochain cours d'une classe** : premier jour de cours **après aujourd'hui** (heure de Paris)
  d'après `class_schedules`, vacances retirées. Aujourd'hui est un jour de cours : le travail dû
  aujourd'hui est « à rendre aujourd'hui » et entre aussi.
- **Dans l'encadré** : les travaux « à faire » **en retard** (rouges, en premier), puis ceux dont
  l'échéance tombe **au plus tard au prochain cours de leur classe** ; travail sans classe
  (donné à l'élève) ou classe sans emploi du temps : échéance **aujourd'hui ou demain** (Q2).
  Au plus 3 lignes de travail, puis « et N autres dans la liste ».
- **Révisions** : ligne « Réviser quelques cartes (5 min) » vers `/dashboard/revisions` s'il y a
  au moins une carte à revoir (paquets de l'élève ou paquets de chapitre), **sans nombre** (Q3).
- **Rien d'urgent** (Q6) : « Rien d'urgent aujourd'hui. Tu peux t'avancer : » + le premier travail
  à faire de « Cette semaine », « Plus tard » ou « Sans échéance ». Rien du tout : « Rien à faire
  pour l'instant. »
- **Vacances** (comportement 5) : toutes les classes de l'élève en vacances aujourd'hui → titre
  « Pendant les vacances », seulement la ligne des révisions.
- **Panne** d'une source : sa ligne manque, le reste s'affiche.

**Q8 — question d'accès (avant tout SQL)** : l'élève ne lit pas aujourd'hui les **dates de
vacances** de son école (`school_holidays` n'a pas de policy pour lui). Sans elles, pendant les
vacances, « prochain cours » tomberait sur un jour de vacances. Proposition : **l'élève pourra lire
le nom et les dates des vacances de l'année scolaire de son école** (« Vacances de Noël, du 19/12
au 04/01 »), qu'il ne pouvait pas lire avant ; rien d'autre (ni les autres écoles, ni les
classes). Migration additive (une policy de lecture), tests d'intégration rouges sans elle.

- **Q8 → A (2026-12-15, « oui »)** : l'élève lit les vacances de son école. Migration
  `20261215170547_eleve_lit_vacances_de_son_ecole.sql` ; preuve rouge : le test « l'élève voit les
  vacances de SON école » de `teacher-multi-school-calendar.test.ts` échouait sans elle.

### PR 1 — fait (2026-12-15)

- `src/lib/utils/student-today.ts` (`buildToday`, `dueDateOf`) + 20 tests ;
  `src/lib/server/student-today.ts` (`getStudentToday`) ; `TodayCard.svelte` + 5 tests de rendu ;
  `tests/integration/aujourd-hui.test.ts` (vacances, veille des vacances, hors vacances) : verts.
- Vu à l'écran (`pnpm voir`, iPhone, `eleve01`) : 3 travaux pour jeudi, « Et 2 autres », 0 erreur.
  Les cartes de l'encadré sont les mêmes que celles des sections (comportement 1) : sur téléphone,
  l'encadré occupe tout le premier écran.
- **Revues (2026-12-15)** : `security-auditor` : aucun bloquant (élève sans école, autre école,
  anonyme : rien ; test « élève sans école » ajouté). `code-reviewer` : corrigés : lectures
  lancées en même temps que la boîte (`readTodayContext`), paquets de l'élève lus en parallèle,
  classe au calendrier illisible retirée de la table (une panne n'annule plus les vacances),
  retard recalculé à l'heure de Paris et affiché « En retard » en rouge, champ mort `hasSchedule`
  retiré, cas heure d'été testé. **Laissés, à dire à David** : l'été (aucune année scolaire en
  cours → pas de vacances connues, « prochain cours » = prochain jour de l'emploi du temps) ;
  « (5 min) » gardé tel que validé, alors que la séance de révision peut être plus longue.
- Tests à l'écran de « Mon travail » (6 specs, `ordi-chrome`) : 90 verts ; 2 rouges rejoués seuls,
  hors de cette PR (tournoi du démineur : 21 participants dans la base locale ; séance « Saisie »).
- **Été et libellé → recos suivies (2026-12-15, « je te suis »)** : l'été compte comme des
  vacances quand l'école a une année finie et aucune en cours (`betweenSchoolYears` de
  `getClassSessionCalendar`) ; sans école ou sans année saisie, jamais. « (5 min) » retiré : la
  ligne dit « Réviser quelques cartes ». Tests rouges puis verts (été en intégration, libellé).
- Revue `code-reviewer` (PR été) : aucun bloquant ; mock complété ; cas « dernier jour de l'année »
  testé. **Limite à dire à David** : une école dont on oublie de saisir l'année suivante reste
  « en vacances » sans fin (borne possible : année finie depuis moins de N jours).
- **Borne de l'été → 100 jours (2026-12-15, « oui »)** : `SUMMER_MAX_DAYS` ; au-delà, une année
  suivante non saisie ne laisse plus l'encadré « en vacances ». Test rouge puis vert.

## PR 2 — automatismes de 1re : phase 0 (2026-12-16, validée)

**Faits** : un entraînement se lance par `/automaths/test?modeles=…&mode=typing` (Saisie,
corrigée, gain du Palotin) ; chaque réponse laisse une trace (`skill_attempts`, `template_id`,
`created_at`) que l'élève relit déjà (`skill_attempts_select_own`). Les modèles publiés sont
déjà publics (catalogue). **Question d'accès** : l'élève ne lit rien de nouveau, pas de migration.

**Comportements proposés** :

1. **Nominal** — Léa, 1re spé, mardi : sous la ligne des révisions, « Automatismes du jour »,
   lien qui lance la série du jour en Saisie. Questions tirées des modèles publiés des points ⚡
   automatisme de **son** niveau (1re gén., spé ou techno), vus en classe ou non (Q4b).
2. **Mêmes questions toute la journée** : graine du jour (élève + date de Paris) ; recharger la
   page ou revenir le soir redonne la même série ; demain, une autre.
3. **Faite** : quand toutes les questions du jour ont une trace aujourd'hui, la ligne quitte
   l'encadré (comportement 7).
4. **Limite** — élève hors 1re (2de, Tle, collège), ou sans classe : pas de ligne.
5. **Limite** — élève dans deux classes de 1re (spé + techno, cas rare) : le niveau de la
   première classe de 1re, une seule ligne.
6. **Limite** — vacances (comportement 5) : la ligne reste, avec les révisions.
7. **Limite** — niveau sans modèle publié d'automatisme : pas de ligne.
8. **Erreur** — lecture des modèles ou des traces en échec : la ligne manque, le reste s'affiche.

**Questions** :

- **Q9. Combien de questions ?** A : **5** (≈ 5 min, une dose quotidienne ; reco) · B : 12
  (un exercice entier de l'épreuve) · C : 5 en semaine, 12 le week-end et en vacances.
- **Q10. Lesquelles ?** A : au hasard, **une par point**, 5 points différents (reco) · B : d'abord
  les points jamais travaillés ou ratés (d'après les traces) · C : A maintenant, B plus tard.
- **Q11. Quelle forme ?** A : **Saisie** (corrigée, comptée, gain du Palotin ; reco) · B : Flash-cards
  (auto-évaluées, rien de compté) · C : Contrôle blanc (chronométré).
- **Q12. Une fois faite**, A : la ligne disparaît (comportement 7 ; reco) · B : elle devient
  « Automatismes du jour faits ✓ — encore une série ? ».

- **Q9, Q10, Q11, Q12 → A (2026-12-16, « oui »)** : 5 questions, une par point au hasard, en
  Saisie, la ligne disparaît une fois la série faite.

### PR 2 — en cours (2026-12-16)

Worktree `../ubumaths-wt-aujourd-hui-automatismes`, branche `feat/aujourd-hui-automatismes`.

- `src/lib/utils/daily-automatismes.ts` (niveau, graine du jour FNV-1a élève:jour, tirage, lien) +
  tests ; `buildToday` porte `automatismesHref` (aussi en vacances) ; `TodayCard` : ligne
  « Automatismes du jour » (icône ⚡, sans nombre, comme les révisions) ; retour
  `?depuis=mon-travail` → « Retour à Mon travail » (`practiceReturn`).
- Lecture (`readAutomatismesHref`) : niveaux des classes actives → points ⚡ du niveau → liens
  `question_template_points` + modèle publié (`!inner`, cartes de cours exclues par
  `options->courseCard`, lots de 100) → tirage → traces du jour des 5 modèles seulement.
- Intégration (`aujourd-hui.test.ts`) : 5 nouveaux cas, rouges avant la lecture ; le filtre des
  cartes de cours retiré à la main fait échouer le test 3 fois sur 3.
- « Faite » = chaque modèle tiré a une trace aujourd'hui (jour de Paris) ; un modèle qui ne se
  génère pas laisserait la ligne toute la journée (limite connue).
- **Revues (2026-12-16)** : `security-auditor` : aucun bloquant (rien de nouveau lisible ; la
  graine, 31 bits d'un FNV-1a, ne rend pas l'id de l'élève). `code-reviewer` : corrigés : filtres
  testés directement (`readAutomatismeCandidates` : ni brouillon, ni carte de cours, ni point d'un
  autre niveau — les points ⚡ de 2de sont tous aussi de 1re spé, le test prend la 3e), frontière
  de minuit à Paris testée (0 h 30 compte, 23 h 30 la veille non), lot au plafond PostgREST →
  ligne retirée, `data-testid`. Preuves rouges : chaque test casse quand on retire le filtre ou
  raccourcit la fenêtre.
- Vu à l'écran (`pnpm voir`, `eleve01`, 1re spé) : ligne « Automatismes du jour » sous les
  travaux, 0 erreur ; le lien ouvre « Question 1 / 5 » en Saisie (Chrome). En WebKit, la carte de
  Saisie s'affiche en miroir côté « Réponse », même hors de cette ligne → **E112** au registre.
