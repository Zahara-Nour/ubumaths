# Chantier `cahier-de-texte` — activités écrites dans le texte de la séance

## Reprendre ici

_Mis à jour le 2026-12-09, PR 6 revue, à pousser._

- **État** : PR 1 à 5 mergées. PR 6 (ménage) en cours, phase 0 validée (section PR 6). Code non déployé.
- **Prochaine action** : PR 6 — revue faite et corrigée ; pousser, ouvrir la PR, `pnpm pr:merger` (section « PR 6 — réalisation »). Serveur de dev du worktree sur 5176 (l'arrêter par le port avant le retrait du worktree).
- **Après la PR 6** : versement de fin de chantier (commit doc direct sur `main`) ; plus tard, après un `deploy:prod`, PR destructive qui supprime `journal_entry_activities` (go de David, grep des usages collé).
- **Pièges en cours** : recopier une fonction SQL = sa DERNIÈRE définition ; `db:a-jour` ne rejoue pas une migration modifiée ; nouvelle page testée en intégration → motif dans `nightly-integration.yml`.
- **Worktree / branche** : `../ubumaths-wt-cahier-de-texte-menage` · `feat/cahier-de-texte-menage`.

## Constat (2026-12-08)

- Les activités d'une séance s'ajoutent aujourd'hui par trois menus sous l'éditeur (exercice, série, contrôle), libellés avec le vocabulaire du jeu (« Corvée », « Décervelage ») ; `course` et `textbook` sont acceptés par l'API sans aucun bouton. La doc annonce six sortes sans le dire.
- La couverture du programme vient de deux sources : cases cochées à la main (`journal_entry_points` `manual`) et ressources citées / activités (`auto`, `reconcileAutoCoverage`).
- La saisie `[[` existe (préfixes `exo:`, `fiche:`, `chapitre:`…, `#3,5-7` sur une fiche) mais rien ne la signale, rien n'est proposé avant de taper, et **les séries ne sont pas dans le catalogue** de recherche (le préfixe `serie:` cherche les **contrôles**, libellés à tort « Série de questions »).
- Encadrés typés d'ubumark (`> [!rappel]`, `méthode`, `attention`) : base naturelle des encadrés d'activité. Pastilles : extensions `hashtag` / `mention` de l'éditeur (nœud atomique en ligne).
- Un chapitre de Mon cours ne porte **aucun** lien direct vers des points du programme (objectifs = texte libre) ; ses points se déduisent de ses séries et fiches.
- Prod (lecture seule, 2026-12-08) : 2 séances, 0 point coché, 0 activité, 2 travaux → rien à reprendre. 6 chapitres, 60 sections, 187 séries de chapitre, 2 fiches, 0 objectif.
- Défauts d'écran relevés : « homework » affiché (« Ajouter un homework »…), accents manquants (« Nouvelle entree », « Publie »…), sous-titre « Corvées Domestiques ».

## Décisions (David, 2026-12-08)

1. **Les activités s'écrivent dans le texte de la séance**, en encadrés à mise en forme préétablie, insérés au clavier (menu `/`, raccourcis) ou par un bouton de la barre ; complétés par du texte et des références `[[…]]`. Les trois menus « Activités » disparaissent.
2. **Cinq types** : Cours, Exercices, Évaluation, Automatismes, Correction.
   - **Cours** : notions abordées + pastilles de points du programme.
   - **Exercices** : exercice d'un manuel, exercice écrit dans le cahier, lien internet, référence à des exercices de fiches (alimente les points vus) ; pastilles manuelles possibles.
   - **Évaluation** : contenu de l'évaluation ; **sans distribution** ; **plusieurs fiches (sujets)** possibles pour éviter la triche ; après l'évaluation, liens vers énoncé et correction.
   - **Automatismes** : séries de questions travaillées (alimentent les points vus, par les tags des modèles ; pas de pastille manuelle à prévoir).
   - **Correction** : de travaux à la maison ou d'évaluations.
3. **Plus aucune case à cocher** dans « Programme travaillé » : seules les pastilles du texte et les ressources citées font foi ; « Programme travaillé » devient un **bilan en lecture seule** (origine de chaque point).
4. Pastilles **partout** dans le texte (pas seulement Cours / Exercices).
5. Bilan mis à jour **après une pause de frappe**.
6. Le **chapitre** se cite en tête de séance ; il sert de contexte pour proposer d'abord ses points (déduits de son contenu).
7. Bien distinguer **pastilles manuelles** (écrites dans le texte) et **pastilles automatiques** (apportées par une ressource citée).

## Propositions de Claude en attente de validation

- Pastille manuelle : `[[point:…` (même saisie que les ressources), intitulé court, intitulé complet au survol ; invisible pour l'élève, le lien public et les aperçus.
- Pastille automatique : **non écrite dans le texte**, affichée par l'éditeur après la référence (style pointillé), recalculée (une séance de septembre s'allume quand son contenu est tagué en juin) ; on la retire en retirant la référence. Doublon manuel/auto : signalé dans la liste, compté une fois.
- Évaluation : énoncés visibles après la date de la séance, corrections par un bouton « Montrer la correction » unique pour l'encadré ; avant la date, ni lien ni nom de sujet ; points = union des sujets.
- `[[point:` : points des chapitres cités en tête, puis tout le programme du niveau et la liste d'automatismes ; pas de section de chapitre.
- Séries ajoutées au catalogue de `[[` ; suggestions avant toute frappe (contenu des chapitres de Mon cours, ressources citées récemment) ; plus tard, panneau « Ressource » (parcours par Mon cours et par le programme).
- Travail à faire : reste hors du texte (échéances).

## Décisions du 2026-12-08 (suite)

8. **On n'écarte jamais un point automatique** : un point traité dans un exercice est vu.
9. **Pas de type « Activité »** : une activité de découverte s'écrit dans un encadré Cours ou Exercices.
10. **Corrections d'évaluation visibles aussi sur le lien public** (élèves sans compte).
11. **Manuel en texte libre.**
12. **Copier une séance vers une autre classe du même niveau** : important, **plus tard** (hors de ce chantier).

## Phase 0 validée (David, 2026-12-08)

Les comportements A à F et le découpage en 6 PR, proposés le 2026-12-08, sont **validés**, avec ces corrections :

- **Encadré d'activité** : une **étiquette seule, sans icône** (une couleur d'accent). `/` en début de ligne, bouton « Activité ▾ » ; ~~Ctrl+Alt+1 à 5~~ (retiré par David le 2026-12-08 : inutile) ; `/` au milieu d'une phrase reste un `/`.
- **Évaluation** : énoncé **et** correction apparaissent **automatiquement** (pas de bouton) après la **dernière** séance, toutes classes du prof confondues, dont l'encadré Évaluation cite ce sujet (calcul **par fiche**). Une séance ajoutée plus tard re-masque le sujet jusqu'à sa date. Calcul côté serveur, lien public compris (corrections visibles sans compte). Avant : texte seul, ni lien ni nom de sujet.
- **Évaluation, moment exact** (David, 2026-12-08) : **dès la fin de l'heure de cours** de la dernière séance (toutes classes) qui utilise le sujet. Heure de fin lue dans l'emploi du temps de la classe ce jour-là ; plusieurs créneaux le même jour → le dernier (à confirmer en PR 5).
- **Recherche `[[`** : **validé** — liste cliquable des **types** (Point, Fiche, Exercice, Série, Contrôle, Chapitre, Document…) qui écrit le préfixe, puis suggestions (contenu des chapitres cités, ressources citées récemment) ; aujourd'hui seule une ligne d'aide s'affiche.

Découpage : (1) recherche `[[` ; (2) encadrés d'activité ; (3) pastilles manuelles + bilan en lecture seule, cases retirées ; (4) pastilles automatiques ; (5) évaluation (migration, RLS, lien public → `security-auditor`) ; (6) ménage (menus, libellés, doc).

## Décisions du 2026-12-08 (séries citées)

13. **Séries dans la recherche `[[`** : aucun accès nouveau (le prof voit les siennes, l'admin toutes, l'élève celles qu'il lit déjà ; recherche réservée prof/admin). Un contrôle et sa série apparaissent tous deux, chacun étiqueté.
14. **Lien d'une série citée pour l'élève** : un lien qui la fait retravailler. La référence reste `[[series:<id>|…]]` ; une page `/automaths/serie/<id>` lit la série **en base** au clic (version à jour) et lance l'entraînement en **Saisie**.
15. ~~Accès : seulement une série citée dans une séance publiée de sa classe.~~ **Remplacée par la décision 17.**
16. Découpage : PR 1 = séries dans la recherche (catalogue) ; **PR 1b** = lien « Lancer » de l'élève (page + règle d'accès, `security-auditor`).
17. **(2026-12-08, remplace 15) Toute série se lance par son lien, d'où qu'elle vienne** : élève, visiteur du lien public, et donc quiconque a l'identifiant. Raisons : la règle par classe se contournait par l'adresse de l'entraînement (`?modeles=…`, liste des modèles) ; une série ne porte aucune donnée d'élève, le catalogue d'Automaths est public ; un contrôle se prépare **toujours avec la même série** (l'élève doit pouvoir s'y entraîner avant). Seule différence avec « toute série montrée » : les séries en préparation, protégées de fait par un identifiant indevinable. Conséquence : une seule page `/automaths/serie/<id>` pour tous, sans jeton ; la page ne montre que des questions (ni notes, ni résultats).

## Questions ouvertes

- ~~**PR 5** : classe sans emploi du temps~~ → tranché le 2026-12-09 (section PR 5).
- Mesurer la part des 187 séries de chapitre dont les modèles sont tagués (points déduits d'un chapitre) ?

## PR 6 — ménage : comportements validés (2026-12-09)

Constat (prod, lecture seule, 2026-12-09) : 0 activité dans `journal_entry_activities`, 2 séances, 0 point coché à la main.

- **N1** Le bloc « Activités » (trois menus exercice / série / contrôle, liste des activités) disparaît du bilan « Programme travaillé ». **N2** Partent avec lui : routes `/api/teacher/curriculum/activities` (GET, POST, DELETE), activités en attente d'une séance neuve, chargement des trois listes. **N3** Le bilan ne lit plus les anciennes activités. **L1** Séances existantes inchangées.
- **E1** La table `journal_entry_activities` reste ; suppression par une PR destructive à part, **après** le `deploy:prod` qui livre ce code (David, 2026-12-09, reco suivie).
- **N4** Plus de « homework » affiché (« Ajouter un travail », « Retirer ce travail », « Aucun travail à faire pour cette séance », « Chaque travail a sa propre échéance »). **N5** Accents rétablis (prof et élève). **N6** « entrée » → « séance ». **N7** « Corvées Domestiques » → « Travail à faire » ; sous-titre élève « Prochains travaux à rendre » (David, 2026-12-09).
- **N8** Doc système touchée par le ménage dans la PR. **N9** Versement de fin de chantier : commit doc direct sur `main` après le merge (David, 2026-12-09).
- Revue : `code-reviewer` (Sonnet).

### PR 6 — réalisation (2026-12-09)

- Retirés : bloc « Activités » de la page de séance, routes `api/teacher/curriculum/activities` (GET, POST, DELETE), `journal-activities.ts` (`parsePendingActivities`), chargement des listes (`exerciseOptions`, `seriesOptions`, `evaluationOptions`, `questionLabels`, `seriesLabels`), lecture des activités dans `curriculum-coverage.ts` (`TAGGED_ACTIVITY_KINDS`, origine `activity`), schémas `createActivitySchema` / `activityListQuerySchema`, types `JournalEntryActivity` / `TextbookRef`, motifs de `nightly-integration.yml`. Table `journal_entry_activities` gardée (E1).
- Libellés : page de séance, listes prof et élève, page séance élève, `JournalWeekGrid` et `HomeworkCard` (« Travail à faire », « Aucune séance »), messages du serveur (« Séance invalide », « les travaux à faire »).
- Tests : unitaires de couverture convertis aux références citées (le faux client refuse `journal_entry_activities`) ; `page.server.test.ts` (rien de lu, aucune clé rendue) ; intégration `curriculum-coverage.test.ts` (tests d'activités réécrits par référence citée, tests de l'API seule supprimés, + « une ligne de l'ancienne table n'apporte aucun point ») ; `journal-pending-activities.test.ts` renommé `journal-create-coverage.test.ts` (`pendingActivities` ignoré). Preuve rouge des deux tests d'intégration neufs sur l'ancien code. e2e #1577 réécrit (cite la série par `[[serie:`), vert sur `ordi-chrome` ; il était rouge la nuit (menu retiré).
- Revue `code-reviewer` (Sonnet, 2026-12-09) : aucun bloquant ; deux phrases de doc corrigées (`TAGGED_ACTIVITY_KINDS`, « depuis les activités »), « Aucune entrée » déjà corrigé. Commentaires du code qui disent encore « homework » : laissés (identifiants, invisibles).
- Vu à l'écran (`pnpm voir`, base locale) : page de séance du prof (plus de bloc « Activités », « Ajouter un travail »), liste du prof, cahier de l'élève (« Travail à faire », « Aucun travail à rendre », « Voir le détail »).

## PR 5 — évaluation : comportements validés (2026-12-09)

Constats (code et prod en lecture seule) : le lien public ouvre une fiche citée dans une séance publiée **dès minuit le jour de la séance** (`get_worksheet_by_share_token`, `entry_date <= current_date`), encadré Évaluation compris ; l'élève avec compte n'ouvre une fiche que **distribuée** (`student_has_worksheet_access`) → un sujet ne s'ouvre jamais ; la page du lien public n'a pas de mode correction (`variant="reader"`). Prod : 7 classes actives, 4 avec emploi du temps (`class_schedules`), 7 écoles avec horaires (`schools.timetable`).

Exemple : Sujet A cité dans l'encadré Évaluation de la 2de 3 lundi 14 (10 h–11 h) et de la 2de 5 jeudi 17 (14 h–15 h).

- **N1** Énoncé **et** correction s'ouvrent jeudi 17 à 15 h, dans les deux classes, pour l'élève avec compte (accès nouveau : fiche non distribuée) et le lien public. **N2** Avant : texte de l'encadré visible, la référence non (ni lien, ni nom). **N3** Points de l'encadré = union des sujets (déjà le cas, PR 4).
- **L1** Séance ajoutée plus tard → le sujet est re-caché jusqu'à la fin de ce cours. **L2** Règle par fiche (A ouvert, B caché dans le même encadré). **L3** Masquage fait aussi **en base** : la fonction du lien public appelée directement ne rend ni le nom ni la fiche avant l'heure.
- **E1** Fiche cachée = fiche inexistante : même 404.
- **Repli sans emploi du temps** (David, 2026-12-09) : fin de la **dernière heure de cours de l'école** ce jour-là ; école sans horaires → **lendemain 0 h**.
- **Deux cours le même jour** (David, 2026-12-09) : fin du **dernier**.
- **Sujet cité aussi ailleurs** (encadré Exercices, travail à faire) (David, 2026-12-09) : **caché là aussi** jusqu'à son heure.
- **Question d'accès tranchée** (David, 2026-12-09, « d'accord ») : l'élève avec compte lit énoncé + correction d'un sujet non distribué, après l'heure, s'il est cité dans une séance publiée de sa classe ; le lien public gagne la correction à la même heure et voit l'énoncé plus tard qu'avant ; personne d'autre ne gagne d'accès.
- Réalisation prévue : table des sujets cités par encadré Évaluation (tenue à l'enregistrement), fonctions `SECURITY DEFINER` (heure d'ouverture ; lecture élève), fonction du lien public modifiée, mode correction de la page publique ; revues `code-reviewer` + `security-auditor`.

### PR 5 — réalisation (2026-12-09)

- Migration `20261209000829_cahier_sujets_evaluation.sql` : colonne `class_journal_entries.assessment_worksheet_ids` (≤ 50, GIN), fonctions internes (`journal_session_end_at`, `assessment_release_at`, `unreleased_assessment_worksheets`, `strip_worksheet_references`, `cited_worksheet_ids`, `worksheet_reader_payload`, `safe_time_zone`), DEFINER `hidden_assessment_worksheets` et `get_assessment_worksheet_for_student` ; `get_worksheet_by_share_token` (refus du sujet caché, `correction_visible`) et `get_class_journal_by_share_token` (sujets cachés retirés en base) remplacées.
- Choix : sujets écrits dans le MÊME update que le texte (pas de table à part, pas d'échec à mi-chemin) ; séances en brouillon comptées (gardent le sujet caché) ; séance un jour sans créneau → repli école comme une classe sans emploi du temps.
- App : `assessment-subjects.ts` (parser du cahier), `journal-assessments.ts` (`assessmentMaskFor`, échec → toutes les fiches retirées), `contentForReader(content, hide)`, page `/dashboard/student/cahier-texte/fiche/[id]` (énoncé + correction), résolution `worksheets/fiche/[id]` → elle faute de distribution, `PdfPreview` `withCorrection`.
- Tests : intégration `cahier-sujets-evaluation.test.ts` (21, rouge sans la migration : colonne absente), `assessment-subjects.test.ts` (14) ; `cadres-lignes-partage` (clé `correction_visible` sur le lien du cahier), liste blanche DEFINER.
- Vu à l'écran (`pnpm voir`, base locale, séance d'essai 1SPE 1 du 2026-12-07 laissée en base locale) : avant l'heure, encadré sans lien (élève et lien public), fiche 404 ; après, lien, page élève et lien public en « Fiche + corrigé » (11 pages), fiche ordinaire sans correction (2 pages).
- Revues (2026-12-09) : `security-auditor` et `code-reviewer` (opus) — **bloquant commun** corrigé : `worksheet_reader_payload` recopiait `get_worksheet_by_share_token` de 20261203192014 au lieu de 20261204063208 (filtre des déclinaisons perdu ; `versions-fiche-declinaisons.test.ts` rouge) → corps repris de 20261204063208, rollback corrigé (+ `cited_worksheet_ids`). Corrigés aussi (contre-vérifiés par `security-auditor`, plus de bloquant) : recherche de citation insensible à la casse (`lower`) ; `hidden_assessment_worksheets` bornée aux fiches citées dans les séances que l'appelant lit sous la RLS (plus d'oracle entre écoles ; classe désactivée comprise, comme la RLS) ; test du `load` de la page séance élève (vu rouge sans le masque) ; `e instanceof Error`. Reprise des séances existantes : prod = 0 séance à encadré Évaluation (2 séances en tout, 2026-12-09) → rien.
- **Connu, accepté par David le 2026-12-09** (pas de chantier) : l'élève qui lit ses séances par l'API (RLS, PostgREST) voit le NOM et l'identifiant d'un sujet caché (pas la fiche) ; le fermer = lecture élève par fonction DEFINER et retrait du SELECT direct (gros changement). Hors de cette PR.

## PR 4 — pastilles automatiques : comportements validés (2026-12-09)

- **A1** Points d'une référence affichés après elle en pastilles **pointillées**, non écrites dans le texte (décoration), retirées avec la référence. **A2** Calcul après ~1,5 s de pause, seulement si les références ont changé ; bilan mis à jour en même temps (N6). **A3** Calcul à blanc, rien en base avant « Enregistrer ». **A4** Aussi dans le travail à faire. **A5** Invisibles pour l'élève, le lien public, les aperçus.
- **L1** Point manuel + auto : deux pastilles, compté une fois, deux origines. **L2** Autre niveau / archivé : pas affiché. **L3** Anciennes activités : comptées au bilan, sans pastille (disparaissent en PR 6). **E1** Calcul en échec : pas de pastille pointillée, bilan « pas à jour », rien de bloqué.
- **Q1** Beaucoup de points : 2 premières pastilles puis « +N » qui déplie au survol / toucher. **Q2** Ressource sans point tagué : pastille discrète « aucun point ».
- **Q3** Séance ancienne dont le contenu est rattaché au programme plus tard : **(a)** (David, 2026-12-09) — Avancement et « vu en classe » ne s'allument qu'au réenregistrement ; la réconciliation au rattachement (b) est notée dans `outils-manquants.md`.
- Réalisation : lecture seule serveur (références → points par référence, Zod, bornes), décoration dans l'éditeur ; aucune migration ; revue `code-reviewer` opus.

### PR 4 — réalisation (2026-12-09)

- Serveur : `coverageOfTexts` (calcul commun), `computeEntryCoverage` rend aussi `pointsByReference` (clé `referenceKey`, déplacée dans `references.ts`) ; `previewCoverage` (classe relue sous RLS → `ClassNotReadableError` ; séance d'une autre classe → `EntryNotReadableError`) ; route `POST /api/teacher/curriculum/coverage/preview` (Zod : `coveragePreviewSchema`, mêmes bornes que l'enregistrement).
- Éditeur : `ReferencePoints` (`reference-points-extension.ts`, décorations, `describeAutoPoints`, `refreshReferencePoints`), prop `referencePoints` de `RichTextEditor`, cache `v33`, styles `.reference-points` / `.curriculum-point--auto`.
- Page : `scheduleCoverage` (1,5 s, seulement si la signature des références change) ; `refreshCoverage` = calcul à blanc (après pause, enregistrement, activité) ; seule la dernière réponse compte ; échec → bilan « non à jour », pas de pastille automatique.
- Tests : `curriculum-coverage-references.test.ts`, `coverage/preview/__tests__/server.test.ts`, `reference-points-extension.svelte.test.ts`, intégration « Calcul à blanc » (prof sous RLS, autre classe 404, élève 403), à l'écran `e2e/verifs/cahier-pastilles-auto.spec.ts` (n'enregistre rien).
- Vu à l'écran : série « Généralités sur les suites · Bilan » → 2 pastilles + « +10 », dépliées au survol ; bilan rempli sans enregistrer ; `journal_entry_points` inchangé.
- Remarqué, hors PR : inscrit au registre des écarts — V277 (intitulé avec formules : LaTeX brut dans les pastilles, vide dans le bilan), D52 (deux pastilles identiques une fois coupées à 40 caractères).

### PR 4 — revues (2026-12-09)

- **`security-auditor`** (opus) : rien de bloquant, aucun accès nouveau (tout sous la RLS du prof ; ressource d'un autre ou inexistante → `[]`, pas d'oracle). À corriger, fait : plafond de 200 références distinctes sur le calcul à blanc (une fiche citée = plusieurs lectures une à une). Noté sans correctif : le même coût existe déjà à l'enregistrement ; une fiche dont la déclinaison est illisible fait échouer tout le calcul (L183) ; test d'intégration « série d'un autre » et « fiche à sélection » absents.
- **`code-reviewer`** (opus) : « prêt pour PR ». Faits : minuteur arrêté en quittant la page (`onDestroy`) ; échec → la pause suivante relance (`coverageFailedNow`) ; clé du widget = ce qu'il montre (un calcul identique garde « +N » déplié) ; `role="note"` ; 404 « Classe introuvable ». Noté sans correctif : une référence dont une partie est mise en forme (gras) n'a pas de pastille dans l'éditeur (V278).
- Test de la PR 3 (`cahier-pastilles.spec.ts`) : vise les pastilles manuelles seules (`[data-point-id]`), les automatiques portent aussi `.curriculum-point`.

## PR 3 — pastilles manuelles et bilan : comportements validés (2026-12-08)

- **N1** `[[point:tang` : points des chapitres cités d'abord, puis le niveau, puis la liste d'automatismes ; « Point » en tête des types après `[[`. **N2** Pastille = intitulé coupé (~40 car., « … »), complet au survol / toucher ; s'efface d'un bloc. **N3** Partout dans le texte de la séance **et dans le travail à faire** (David : un travail à faire compte déjà par ses références ; le point compte pour la séance qui le donne). **N4** Invisible pour l'élève, le lien public, les aperçus. **N5** Bilan sans cases, branche › notion, origine de chaque point ; Avancement inchangé. **N6** Pastilles en direct dans le bilan ; ressources recalculées à l'enregistrement (après une pause de frappe : PR 4).
- **L1** Point déjà apporté par une ressource : marqué dans la liste ; ajouté quand même → compté une fois, deux origines. **L2** Archivé : pastille marquée, ne compte plus. **L3** Autre niveau : seulement via la liste d'automatismes. **L4** « Aucun point du programme dans cette séance ». **L5** Anciennes cases (0 en prod) : effacées au prochain enregistrement si sans pastille. **L6** Plus de décoche d'un point automatique.
- **E1** Point introuvable : pastille barrée chez le prof, ne compte pas, enregistrement OK. **E2** L'identifiant fait foi, intitulé actuel affiché.
- Points d'un chapitre : **recalculés à l'ouverture** de la séance (séries + fiches du chapitre), rien de stocké. Pas de lien travail ↔ correction : une correction qui recite la fiche compte pour sa séance.

### PR 3 — réalisation (2026-12-08)

- Serveur : `computeEntryCoverage` (point → origines : pastille, référence citée, activité) et `reconcileCoverage` (remplace `reconcileAutoCoverage` : une ligne par point, `manual` si pastille, tout le reste supprimé, écritures relues) ; `chapterCurriculumPoints`. Les **séries citées** `[[series:…]]` apportent désormais leurs points (avant : seulement en activité).
- API `coverage` : GET seul (bilan avec origines) ; POST / DELETE retirés, `coveredPointIds` de la création retiré.
- ubumark : `CurriculumPointNode` (rendu vide) ; `extractPointIds`, `stripPointReferences` ; aperçus sans pastille.
- Éditeur : nœud `curriculumPoint` (`curriculum-point-extension.ts`, registré partout), `[[point:` local (`src/lib/curriculum/point-catalog.ts`), prop `pointCatalog` de `RichTextEditor` ; cache d'extensions `v32`.
- Page : bilan en lecture seule (pastilles du texte en direct, origines du serveur), arbre à cases supprimé.
- Tests : `curriculum-coverage-pastilles.test.ts`, `point-catalog.test.ts`, `curriculum-point-roundtrip.test.ts`, `curriculum-point-extension.svelte.test.ts`, intégration (`curriculum-coverage`, `journal-pending-activities`), à l'écran `e2e/verifs/cahier-pastilles.spec.ts` (`VERIFS_PORT=5176 … --project=ordi-chrome` ; écrit puis remet la séance de 1SPE 1).
- Vu à l'écran : pastille insérée, bilan « — pastille » et « — Épreuves successives », relue après enregistrement.

### PR 3 — audit de sécurité (2026-12-08, aucun bloquant)

1. **À corriger** : `[[point:` est lu par le parser PARTOUT, chat compris → un élève peut cacher du texte au prof qui modère (rendu vide). N'interpréter `point:` que pour le cahier (option du parser, comme `activityCallouts`) ; ailleurs texte visible ; test du rendu restreint (chat) où `[[point:…|x]]` reste visible. Revoir aussi l'ajout de `curriculum-point` dans `restricted-rendering.ts`.
2. **À corriger** : tests d'intégration des pastilles et du GET via le client service (pas de RLS). Ajouter un test prof authentifié (`createAuthenticatedClient`) : pastille ajoutée puis effacée, GET ; et un élève : `computeEntryCoverage` ne rend rien, pas d'écriture.
3. Mineur : pastille masquée ≠ secrète (markdown brut envoyé à l'élève et au lien public). Soit `stripPointReferences` côté serveur avant l'envoi élève / public, soit le dire dans `ubumark.md`.
4. Mineur : `[[point:<uuid>#3|x]]` reste brut dans les aperçus (`POINT_REFERENCE_WITH_SPACE` sans sélection).
5. Info : une pastille peut viser un point d'un autre niveau (choix du prof, pas de fuite).
   Vérifié sans problème : accès par `entry_id`, libellés d'origine tirés du texte, RLS silencieuse relue, injection du repère, prod 0 ligne `journal_entry_points`.

### PR 3 — revue de code (2026-12-08, `code-reviewer`)

- **F1** = audit 1 (chat : texte caché) : rendu restreint → montrer le repère en texte, ou nœud produit pour le cahier seulement.
- **F2** anciennes cases `manual` effacées sans que le bilan les montre ; aussi à chaque POST/DELETE d'activité. Couvert par L5 validé (0 ligne en prod) : rien à faire, le dire dans la PR.
- **F3 à corriger** : `computeEntryCoverage` sur une séance illisible (`entry` null, RLS) → origines vides → `reconcileCoverage` efface TOUT. `if (!entry) throw` + test.
- **F4** N+1 : `templatePointIds` / évaluations / séries appelés par référence → grouper par type puis répartir.
- **F5** concurrence : compte de lignes supprimées faussement « droits ? » ; relire ce qui reste ; remonter un `warning` dans `update` / `create` au lieu d'avaler.
- **F6** `$`, `*`, `_`, `` ` `` dans le repère → marqueur `§M:0§` fuit ; les retirer dans `markupLabel` et l'export.
- **F7** pastille dans une cellule de tableau coupée par `|` (défaut ancien pour les références) : échapper ou refuser.
- **F8** séance ou travail fait seulement de pastilles : « non vide » pour l'élève (`hasLesson`, `sessionIsEmpty`) → tester après `stripPointReferences` ; `<p>` vide.
- **F9** `chapterCurriculumPoints` et lecture `exercise_curriculum_points` non paginées (plafond 1000).
- **F10** pastille d'un point hors arbre : le serveur la compte, le bilan client non → aligner (filtrer côté serveur sur niveau + automatismes, ou l'afficher).

### PR 3 — suites des revues (2026-12-08)

- **Audit 1 / F1** : option `curriculumPoints` du parser ; sans elle, `[[point:…]]` redevient le texte tapé (`pointsAsText`, objets ordinaires seulement : une copie des `Map` cassait les tableaux de variations). Activée dans `JournalContent` et dans `RichTextEditor` quand `pointCatalog` est fourni (import, collage, aperçu).
- **Audit 3 / F8** : `contentForReader` / `homeworkForReader` retirent les pastilles avant l'envoi : pages élève (liste, séance), `getUpcomingHomework`, `resolveShareToken`. Séance ou travail faits seulement de pastilles → vides pour l'élève. Dit dans `ubumark.md` : invisible ≠ secret (l'API sous RLS rend encore le brut).
- **Audit 4** : `stripPointReferences` retire aussi `[[point:…#3|…]]`.
- **Audit 2** : intégration sous la RLS (prof : pastille écrite puis effacée, GET ; élève : séance illisible, rien d'effacé, GET 403) ; lien public et « travail à venir » sans pastille (`journal-entry-homework.test.ts`).
- **F3** : `EntryNotReadableError` ; GET → 404. **F4** : une lecture par type puis répartition (`*PointsById`). **F5** : suppression relue ; échec → avertissement « le bilan du programme n'a pas pu être mis à jour ». **F6** : `pointMarkupLabel`. **F7** : `splitCells` (le `|` d'une référence ne coupe plus une cellule ; défaut ancien des ressources corrigé aussi). **F9** : `readAllPages` partout. **F10** : `pastillesOfClass` — pastille comptée seulement pour un point du niveau de la classe ou de sa liste d'automatismes ; classe sans niveau : aucune. Conséquence en intégration : classes de test mises au niveau des points (`setClassGrade`).
- **F2** : rien à faire (L5, 0 ligne en prod) — à dire dans la PR.
- **Revue de contrôle** (`code-reviewer` opus, commit `a0629cd`) : rien de bloquant, « prêt pour PR ». Suivie : parcours `pointsAsText` seulement si le texte contient `[[point:` ; `splitCells` ne protège qu'une référence `[[type:` ; commentaire du lien public juste (la fonction SQL appelée directement rend encore les pastilles) ; ids des modèles publiés comparés en minuscules. Noté sans correctif : une pastille dans une cellule de tableau reste du texte brut chez le prof (retirée chez l'élève).

## PR 2 — encadrés d’activité : comportements validés (2026-12-08)

Constats : l'éditeur du cahier (TipTap) **perd** le marqueur d'un encadré `> [!méthode]` (essai : `> [!méthode] Titre` revient `> Titre`) ; l'aperçu (`journalContentPreview`) garde `> [!méthode]` tel quel.

- **N1** `/` en début de ligne → menu des 5 types (Cours, Exercices, Évaluation, Automatismes, Correction), filtré par la frappe (`/ex` → Exercices), Entrée insère l'encadré, curseur dedans. **N2** bouton « Activité ▾ » : même menu. **N3** Pas de raccourci clavier (David, 2026-12-08). Texte sélectionné puis menu ou bouton → les paragraphes passent dans l'encadré.
- **N4** Dans l'éditeur : étiquette seule en haut (une couleur d'accent, pas d'icône), dedans texte, listes, formules, références `[[…]]` (recherche `[[` comprise). **N5** Clic sur l'étiquette → changer de type ou « Retirer l'encadré » (le contenu reste, en texte normal).
- **N6** Enregistré en ubumark `> [!cours]` … ; rouvert à l'identique. **N7** Page élève et lien public : même encadré. Aperçus (grille, cartes) : « Cours : » suivi du texte, jamais `> [!cours]`. **N8** Plusieurs encadrés par séance, même type répété permis, texte libre entre eux.
- **L1** `/` au milieu d'une phrase ou dans un encadré reste un `/` (pas d'encadré dans un encadré). **L2** Entrée deux fois en fin d'encadré → on en sort ; Retour arrière au début d'un encadré vide → il disparaît. **L3** Séances existantes inchangées. **L4** Les trois menus « Activités » restent jusqu'à la PR 6 ; les encadrés n'apportent encore aucun point (PR 3-5). **L5** Encadrés proposés dans l'éditeur du cahier seulement (séance et travail à faire ?), pas dans les autres éditeurs.
- **E1** `> [!devoir]` tapé à la main (mot inconnu) → citation ordinaire, rien de perdu. **E2** Texte collé contenant `> [!exercices]` → encadré.

**Validé par David (2026-12-08)**, avec : (1) les 5 mots ne sont reconnus **que dans le cahier** (ailleurs : citation ordinaire) ; (2) aucun raccourci clavier ; (3) l’éditeur du cahier garde aussi Rappel / Méthode / Attention (réparation) ; (4) encadré vide **supprimé** à l’enregistrement ; (5) encadrés dans le **texte de la séance seulement**, pas dans le travail à faire.

### PR 2 — réalisation (2026-12-08)

- Mots du cahier : `src/lib/ubumark/utils/activity-kinds.ts` ; option `activityCallouts` de `parseMarkdown`, champ `activity` du nœud citation. `JournalContent` et l'éditeur de la séance l'activent.
- Éditeur : `src/lib/extensions/activity-callout-extension.ts` (attributs `callout` / `activity` sur la citation de StarterKit, vue avec étiquette, menu `/`, commande `setActivityCallout`) ; prop `activityCallouts` de `RichTextEditor` (bouton « Activité ▾ »).
- Réparé au passage : l'éditeur perdait `> [!méthode|rappel|attention]` (tous les éditeurs).
- Aperçu : `journalContentPreview` → « Cours : … ».
- Défaut trouvé par le test à l'écran : après le menu « Activité ▾ », la 1re lettre tapée se perdait (focus rendu au bouton) → `onCloseAutoFocus`.
- Revue (`code-reviewer`) : corrigés — encadré d'activité vide aussi sauté dans une liste et une citation imbriquée ; marqueur seul (`> [!cours]`) importé avec un paragraphe vide (la citation TipTap exige un bloc) ; `JournalContent` ne lit les encadrés que pour le texte de la séance (prop `activityCallouts`, décision 5 : pas dans les travaux) ; encadré inséré après l'élément de liste, pas après la liste ; vue reconstruite si l'éditeur change de mode. Laissés (mineurs) : attribut `activity` qui survivrait à un collage interne vers un autre éditeur ; aperçu qui retire les `>` d'un bloc de code ; `[!cours]` tapé en tête d'une citation ordinaire hors du cahier.
- Test à l'écran : le texte chargé peut être remis en place juste après l'ouverture de la page (ligne vide perdue) ; le test recommence son geste. Non creusé (antérieur à la PR ?).
- Tests : `activity-callouts.test.ts`, `callouts-roundtrip.test.ts`, `activity-callout-extension.svelte.test.ts`, `content.test.ts`, `JournalContent.svelte.test.ts`, `e2e/verifs/cahier-encadres.spec.ts` (`VERIFS_PORT=5177 … --project=ordi-chrome`).

## PR 1b — lien d'une série citée (2026-12-08)

- Comportements validés par David (1-10, après la décision 17) : élève et visiteur du lien public cliquent la série citée → relue en base → Saisie ; prof → page d'édition ; composition illisible → « Cette série n'a plus de questions » ; identifiant inconnu ou mal formé → même 404.
- Progression de l'élève : rien à coder, `/automaths/test` envoie déjà une trace par question pour un compte connecté (`/api/skill-attempts`), comme depuis Mon cours.
- Fichiers : `supabase/migrations/20261208194742_series_lancement_par_lien.sql`, `src/lib/server/series-launch.ts`, `src/routes/(public)/automaths/serie/[id]/`, registre (`student` et `public` de `series`), garde DEFINER (`non-personnel`), docs `ubumark.md`, `questions.md`, `base-de-donnees.md`.
- Mergée (#3782) ; CI rouge une fois : nouvelle page publique absente de `SITEMAP_EXCLUSIONS` (garde `sitemap-pages.test.ts`). `db:migrate` fait le 2026-12-08 après `migration list --linked` (seule en attente).
