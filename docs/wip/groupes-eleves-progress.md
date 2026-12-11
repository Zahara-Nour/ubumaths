# Chantier « groupes-eleves » : groupes d'élèves et distribution différenciée

## Reprendre ici

_Mis à jour le 2026-12-11, PR 4 prête à pousser (branche `feat/groupes-eleves-progression`)._

- **État** : PR 1 à 3 mergées, leurs migrations en prod (`20261211125342` vérifiée le 2026-12-11). PR 4 (avancement, aperçu, impression, corrigé par groupe) codée, vue à l'écran ; § 9. Code pas déployé (`deploy:prod` = David).
- **Prochaine action** : push, PR, CI, merge (`pnpm pr:merger`). Revues faites et corrigées (§ 9). Puis clore le chantier (versement, journal archivé), sauf si David veut la grille élève × exercice. Puis clore le chantier (versement dans `docs/systeme/`, journal archivé), sauf si David veut la grille élève × exercice.
- **En attente de David** : Q5 de la phase 0 (« colonnes = exercices, cases grisées ») : la page « Avancement » n'a pas de colonnes par exercice ; faut-il une grille élève × exercice ? (§ 9)
- **Pièges en cours** : nom de groupe jamais visible d'un élève ; pile de test : migration modifiée = `pnpm db:test:reset` ; déclencheur sur une table effacée en cascade depuis `profiles`/`classes` → DEFINER ; toute migration qui vise `worksheet_tracks` doit être annulée d'abord dans les tests de reprise des versions de fiche ; seed riche : classer toute table neuve ; base de DEV locale : distribution « Essai titre » retouchée pour les essais (exclusion posée hors garde, groupe « Besoin d'aide » en autonome).
- **Worktree / branche** : `ubumaths-wt-groupes-eleves-progression` · `feat/groupes-eleves-progression`.

## 1. Origine

Le 2026-12-11, chantier `mon-travail` (journal `docs/wip/mon-travail-progress.md`, § 5 « Remise à plat ») : David veut **une seule distribution pour une fiche différenciée**. Aujourd'hui une distribution = une version + une déclinaison, pour des classes ou des élèves nommés ; plusieurs distributions sont donc nécessaires (et autant de pages « Progression »). Les groupes d'élèves étaient renvoyés à « un autre chantier » (D3, `docs/archive/wip/versions-fiches-progress.md`, 2026-12-03).

Avec l'option A de `mon-travail` (le lien d'une fiche citée pointe vers une distribution), le lien n'est juste pour tous que si la distribution porte les groupes.

## 2. Décisions de David (2026-12-11)

1. **Groupes de référence** rattachés à une classe (« Autonomes », « Besoin d'aide »), créés, renommés, modifiés à volonté. Plus tard, des groupes créés **automatiquement** d'après les résultats (séries, contrôles…) rempliront les mêmes groupes.
2. **Une distribution se règle groupe par groupe** : déclinaison et guidage par groupe ; les élèves hors groupe = « le reste de la classe », réglages par défaut ; un élève peut être déplacé d'un groupe à l'autre **dans cette distribution seulement**. Une distribution, une page « Progression ».
3. **La distribution recopie les groupes** : modifier un groupe de référence ne change pas les distributions passées. ⚠️ **Précisé par David (2026-12-11, après la phase 0)** : la recopie se **demande** ; par défaut, une distribution n'a **pas** de groupe.
4. Un élève n'est que dans **un** groupe par distribution ; un élève arrivé ensuite tombe dans « le reste de la classe » ; **le nom d'un groupe n'est jamais visible par un élève** (ni écran, ni PDF, ni adresse, ni réponse d'API).
5. Chantier à part, **avant la PR 2 de `mon-travail`**. Groupes automatiques : plus tard, sur ce socle.

## 3. État des lieux du code (2026-12-11)

- **Aucune table de groupes** aujourd'hui (ni groupe, ni étiquette d'élève). Tout est à créer.
- **Distribution d'une fiche** = `worksheet_assignments` : UNE version (`worksheet_version_id`), UNE déclinaison (`worksheet_track_id`), UN niveau de guidage (`guidance_level`), `individualized`, dates, consignes, corrigés. Destinataires : classes (`worksheet_assignment_classes`) et/ou élèves nommés (`worksheet_assignment_students`). Réglages par exercice : `worksheet_assignment_exercise_settings` (corrigé visible).
- **Historique** : `worksheet_assignment_history` (trigger) garde version + déclinaison successives ; un **ancien membre** lit celles du jour de son départ (ADR 0050, Q30). Le guidage n'est pas historisé.
- **Ce que lit l'élève** : tout passe par `student_assignment_view(s)` (SECURITY DEFINER, migration `20261204230956`), qui rend version + déclinaison ; les fonctions d'accès aux lignes (`student_has_worksheet_line_access`, `_section_access`, `student_can_report_worksheet_line`, `student_worksheet_line_labels`) s'appuient dessus. **C'est le point unique à faire dépendre de l'élève.** Le guidage, lui, est lu directement dans `worksheet_assignments` par les routes de l'élève (`api/student/worksheets/[assignmentId]`, `…/report`).
- **Côté prof, une seule déclinaison supposée** : page « Progression » (`…/assignments/[assignmentId]/progress`, colonnes = lignes de LA déclinaison), corrigés (`…/corrections`), aperçu « vue élève » (`…/preview`), numéros d'exercice (`display-number.ts`, déjà prêt pour plusieurs déclinaisons), publication dans un chapitre (`chapters-publication.ts`, crée une distribution sur la déclinaison principale), formulaire `WorksheetAssignmentForm.svelte`.
- **Les autres distributions** (exercice seul, contrôle, Python, Blocs) n'ont ni déclinaison ni guidage : rien à moduler par groupe.

## 4. Questions à David (2026-12-11)

- **Q1. Pour quels contenus ?** Les groupes de référence appartiennent à la classe, donc servent partout ; mais le réglage par groupe (déclinaison, guidage) n'existe que pour les **fiches**. Proposition : régler par groupe les fiches seulement ; pour les autres contenus, plus tard, « donner à un groupe » = cocher ses élèves.
- **Q2. Un élève dans plusieurs groupes de référence ?** Ex. « Besoin d'aide » et « Tiers-temps ». Proposition : non, un élève = un groupe de référence au plus par classe (sinon il faut une règle pour choisir son groupe dans la distribution).
- **Q3. Distribution à deux classes** (4eA et 4eB) : chaque classe apporte ses groupes ; « le reste » est-il un seul groupe commun aux deux classes ? Proposition : oui, un seul « reste ».
- **Q4. Élève déplacé d'un groupe à l'autre en cours de travail** : sa fiche change (les exercices absents de sa nouvelle déclinaison disparaissent pour lui, comme un changement de version, ADR 0050 point 5), avec confirmation. Proposition : oui.
- **Q5. Page « Progression »** : un seul tableau, colonnes = tous les exercices de toutes les déclinaisons ; une case grisée quand l'exercice n'est pas dans la fiche de l'élève ; un filtre par groupe. Proposition : oui.
- **Q6. Impression et corrigé** : une distribution à trois groupes imprime trois fiches (une par groupe) et trois corrigés. Proposition : oui, au choix du prof (un groupe ou tous).

## 5. Étude : une ou plusieurs classes par distribution (2026-12-11, demandée par David)

**Faits**

- Prod (lecture seule, 2026-12-11) : 12 distributions de fiches, **toutes à une seule classe**, aucune avec des élèves nommés. Les distributions à plusieurs classes, possibles depuis le 2025-12-12 (`worksheet_assignment_classes`), n'ont jamais servi.
- Les fiches sont le **seul** contenu qui accepte plusieurs classes : les sept autres distributions (`exercise_`, `evaluation_`, `python_exercise_`, `python_file_`, `python_notebook_`, `blockly_exercise_`, `riddle_assignments`) ont une colonne `class_id` (une classe ou un élève par ligne).
- La publication dans un chapitre crée **une distribution par classe** (`ensureWorksheetDistributed`, le chapitre appartient à une classe) ; le cahier de texte est celui d'une classe ; l'option A de `mon-travail` fait pointer le lien d'une fiche citée vers une distribution.
- Plusieurs classes touchent 13 fichiers de `src` (jonction), dont la page « Progression » (titre « 4eA, 4eB »), le PATCH (`class_ids`, 50 au plus), l'accès élève.

**Voie A — plusieurs classes par distribution (aujourd'hui)**

- Pour : un seul réglage et une seule page « Progression » pour une fiche donnée à trois classes ; comparaison des classes sur une page.
- Contre : les groupes de deux classes dans la même distribution ; « le reste » ambigu (Q3) ; une classe ajoutée après coup apporte ses groupes à ce moment-là (règle à écrire) ; le lien du cahier de la 4eA pointe vers une distribution que partage la 4eB : un réglage changé pour la 4eB change ce que voit la 4eA ; deux formes coexistent (publication de chapitre = une classe, formulaire = plusieurs) ; « Progression » demande un filtre par classe en plus du filtre par groupe.

**Voie B — une classe par distribution (+ élèves nommés hors classe)**

- Pour : les groupes sont ceux de LA classe, « le reste de la classe » dit vrai, Q3 disparaît ; même forme que le cahier de texte, les chapitres et les sept autres contenus ; une classe changée de réglage ne touche jamais une autre ; aucune donnée à reprendre (prod déjà à une classe).
- Contre : une fiche pour trois classes = trois distributions, trois pages « Progression » ; changer un réglage commun = le faire trois fois. Parade : le formulaire garde la case « plusieurs classes » et crée **une distribution par classe cochée**, mêmes réglages au départ ; ensuite chacune vit sa vie.
- Coût : contrainte d'unicité sur `worksheet_assignment_classes.assignment_id` (restriction, rien de perdu en prod), PATCH à un seul `class_id`, formulaire.

**Voie C — plusieurs classes, groupes seulement à une classe** : écartée en recommandation, deux règles à expliquer pour un cas jamais utilisé.

**Recommandation de Claude** : voie B avec la parade (formulaire à plusieurs classes → une distribution par classe). Décision à David.

**Décision de David (2026-12-11) : voie B**, avec le formulaire qui crée **une distribution par classe cochée** (mêmes réglages au départ, puis chacune vit sa vie). Q3 tombe.

**Décisions de David (2026-12-11)** : **oui** à Q1 (réglage par groupe pour les fiches seulement), Q2 (un élève = un groupe de référence au plus dans sa classe), Q4 (changement de groupe en cours = la fiche change, avec confirmation), Q5 (un tableau « Progression », cases grisées, filtre par groupe), Q6 (impression et corrigé : un groupe ou tous). **Une distribution vise UNE classe, jamais « une classe + des élèves nommés »** (David : des élèves de la classe y sont déjà ; d'autres élèves n'ont rien à y faire).

- **Q7 (posée)** : la distribution à des **élèves choisis**, sans classe (« Donner », CONTEXT.md ; ex. un élève hors classe, ou deux élèves de la 4eA seulement), reste-t-elle, à part ? Proposition : oui, une distribution = une classe **ou** des élèves choisis, jamais les deux ; sans groupes (un seul réglage).

**Q7 tranchée (David, 2026-12-11)** : une distribution = une classe **ou** des élèves choisis, jamais les deux ; à des élèves choisis, pas de groupes. Tout est consigné dans l'**[ADR 0054](../adr/0054-groupes-d-eleves-et-distribution-par-groupe.md)** et le terme **Groupe** de CONTEXT.md.

## 6. Phase 0 — comportements (proposés le 2026-12-11, à valider)

### A. Groupes de la classe (page « Classes », onglet de la classe, carte « Groupes »)

- **Nominal** : le prof crée « Autonomes », y coche des élèves actifs de la classe ; renomme ; retire un élève ; supprime un groupe (confirmation). Les distributions déjà créées ne bougent pas.
- **Limite** : élève coché dans « Autonomes » alors qu'il est dans « Besoin d'aide » → il change de groupe, message « Léa passe de Besoin d'aide à Autonomes ». Élève qui quitte la classe → il sort de ses groupes. Deux groupes du même nom dans une classe → refusé. Classe sans groupe → rien ne change nulle part.
- **Erreur** : nom vide ou trop long (40 caractères), plus de 12 groupes par classe, élève d'une autre classe → refus avec message.
- **Élève** : ne voit rien, nulle part.

### B. Distribuer une fiche (formulaire)

- **Deux modes** : « À une classe » (une ou plusieurs cochées) ou « À des élèves choisis » ; jamais les deux.
- **Une classe cochée** : un seul réglage (version, déclinaison, guidage) pour toute la classe, **aucun groupe par défaut**. Bouton « Différencier par groupes » : recopie les groupes de la classe ; chaque groupe a alors sa ligne (déclinaison, guidage ; par défaut ceux du reste de la classe), le prof les ajuste. _(Corrigé après la remarque de David, 2026-12-11.)_
- **Plusieurs classes cochées** : une distribution par classe, mêmes réglages, sans groupe. Message : « 3 distributions créées (4eA, 4eB, 4eC) ». Pour différencier, le prof ouvre une distribution et recopie les groupes.
- **Élèves choisis** : un seul réglage, pas de groupes.
- **Publication dans un chapitre** : crée la distribution de la classe comme aujourd'hui, **sans groupe**.
- **Modifier une distribution** : changer le réglage d'un groupe, déplacer un élève d'un groupe à l'autre (ou vers le reste). Si un élève concerné a déjà commencé : confirmation « 3 élèves ont commencé ; les exercices absents de leur nouvelle fiche disparaîtront pour eux ».
- **Erreur** : déclinaison d'une autre fiche, groupe d'une autre distribution, élève hors de la classe → 400.

### C. L'élève

- Il lit la fiche de **son** groupe (déclinaison, guidage) ; aucun nom de groupe ni de déclinaison nulle part (écran, PDF, adresse, réponse d'API).
- Arrivé dans la classe après la distribution → reste de la classe.
- **Ancien élève** (parti de la classe) : garde la fiche du jour de son départ, celle de son groupe (règle de l'ADR 0050, Q30, étendue aux groupes) — **Q8**.

### D. Le prof suit et imprime

- « Progression » : un tableau, colonnes = exercices de toutes les déclinaisons utilisées, case grisée « pas dans sa fiche », filtre par groupe, groupe de chaque élève affiché (vue prof).
- « Vue élève » (aperçu) : celle de l'élève choisi, donc de son groupe.
- Impression fiche / corrigé : menu « Reste de la classe / Autonomes / … / Tous les groupes » — **Q9**.

### Questions de phase 0

- **Q8. Ancien élève** : il garde la fiche de son groupe au jour de son départ, même si le prof change ensuite le réglage de ce groupe. Proposition : oui (même règle qu'aujourd'hui pour la version).
- **Q9. « Tous les groupes » à l'impression** : un PDF par groupe, le nom du groupe seulement dans le nom du fichier (jamais sur la feuille, que l'élève reçoit). Proposition : oui.
- **Q10. Recopier plus tard** : dans une distribution déjà créée, le bouton « Différencier par groupes » recopie les groupes actuels de la classe ; s'il y a déjà des groupes dans la distribution, il les remplace (confirmation). « Ne plus différencier » retire les groupes (tous les élèves au réglage du reste, confirmation si des élèves ont commencé). Proposition : oui.
- **Q11. Ajuster dans la distribution** : en plus de déplacer un élève et de régler chaque groupe, le prof peut-il **créer**, renommer ou supprimer un groupe dans la distribution seulement ? Proposition : oui (ajuster sans toucher aux groupes de la classe).
- **Question d'accès** : qui pourra lire quoi qu'il ne pouvait pas lire avant ? Proposition : **personne**. Les groupes (noms, membres) sont lus par le prof et l'admin seulement ; un élève ne lit aucune ligne de groupe ; il lit les exercices de sa déclinaison, qu'il recevrait aussi par une distribution à part aujourd'hui.

### Découpage proposé

1. **PR 1** : une distribution = une classe ou des élèves choisis (contrainte en base, formulaire « une distribution par classe cochée »).
2. **PR 2** : groupes de la classe (tables, RLS, carte « Groupes »).
3. **PR 3** : groupes dans la distribution (recopie, réglage par groupe, déplacement), lecture de l'élève par groupe (base + routes), ancien élève.
4. **PR 4** : « Progression », aperçu, impression et corrigé par groupe.

**Phase 0 validée par David (2026-12-11)** : tout le § 6 corrigé (aucun groupe par défaut), Q8 à Q11 oui, question d'accès : personne ne lit rien de nouveau (un élève ne lit aucune ligne de groupe). Découpage en 4 PR validé.

## 7. PR 2 — groupes de la classe (2026-12-11)

- **Base** (`20261211115426_groupes_de_la_classe.sql`) : `class_groups` + `class_group_members`, RLS prof/admin seuls (`is_teacher_or_admin`), élève et `anon` : aucune ligne. Règles en base : nom 1-40 sans espace en bord, unique casse ignorée (23505), 12 groupes au plus (GR001, verrou consultatif), un groupe par élève et par classe (clé primaire), élève actif seulement (GR002), départ de la classe (archivé, déplacé, retiré) = sortie des groupes. `set_class_group_members` (INVOKER) fixe la liste d'un groupe et rend les déplacés avec le nom du groupe quitté. Aucune fonction DEFINER.
- **Preuve rouge** : `tests/integration/groupes-de-la-classe.test.ts` sans la migration → 14 échecs (table absente) ; avec → 19/19.
- **Écran** : carte « Groupes » sous la liste des élèves de chaque onglet de classe (`ClassGroupsCard.svelte`), actions `createGroup` / `renameGroup` / `deleteGroup` / `setGroupMembers` (`src/lib/server/class-groups.ts`, tests unitaires). Vu dans Chromium (script Playwright, base locale) : création, doublon refusé (« Un groupe de ce nom existe déjà dans la classe. »), cocher, élève d'un autre groupe marqué « (Besoin d'aide) », déplacement (« Élève 06 passe de Besoin d'aide à Autonomes »), renommage, suppression avec confirmation, « Reste de la classe : N élèves ».
- **Choix sans question** : comptes masqués par le mode test gardés dans leur groupe quand le prof enregistre ; erreurs 400 des doublons visibles comme « Failed to load resource » dans la console (normal pour un `fail(400)`).
- **Revues (2026-12-11)** : `security-auditor` (Opus) — aucun finding bloquant ; notes : policies sur `is_teacher_or_admin` (plus larges que `is_class_teacher` si un 2e prof arrivait un jour ; prod : 1 prof + 1 admin), GR002 avant la RLS sans fuite (l'élève lit déjà ces adhésions), nettoyage INVOKER sans chemin silencieux (vérifié en prod). Tests ajoutés : archivage par le client de l'admin, élève qui s'ajoute par la fonction ou par écriture directe → refusé, rien écrit (22/22). `code-reviewer` (Sonnet) — aucun bloquant ; corrigés : la lecture des groupes n'en rend que les élèves **actifs** (une ligne orpheline d'une course départ/ajout aurait fait refuser tout le groupe en GR002) ; lecture des groupes illisible = carte masquée, plus d'erreur 500 sur toute la page. Laissés : plafond de 1000 lignes de PostgREST sur les membres (même limite que la liste des élèves de la page) ; compteurs sur les seuls comptes visibles en mode test (voulu).
- **CI rouge (#3861, 1er passage)** : `series-evaluations`, `saisie-observations-reecriture`, `invitations-cours-particuliers-orphelins` — « Database error deleting user ». Supprimer un compte (auth.users) efface ses adhésions en cascade sous le rôle `supabase_auth_admin`, sans droit sur `class_group_members` : le déclencheur INVOKER `class_member_quitte_ses_groupes` levait « permission denied ». Correction : seconde migration `20261211121641_groupes_depart_en_definer.sql` (fonction en DEFINER, propriétaire postgres, EXECUTE retiré ; pas de garde d'appelant, comme `cleanup_kanban_assignees_on_move`) plutôt que réécrire la première déjà jouée en local. Test ajouté (compte supprimé → sort du groupe), vu rouge puis vert. **Piège durable** : un déclencheur sur `class_members` (ou toute table effacée en cascade depuis `profiles`) tourne aussi sous `supabase_auth_admin`.

## 8. PR 3 — groupes dans la distribution (2026-12-11)

- **Base** (`20261211125342_groupes_de_la_distribution.sql`) : `worksheet_assignment_groups` (nom 1-40, unique casse ignorée, déclinaison NO ACTION, guidage, position) + `worksheet_assignment_group_members` (clé (distribution, élève) : un groupe par élève). RLS : `is_teacher_or_admin()` ET distribution visible ; élève et `anon` : aucune ligne. Règles en base : WG001 déclinaison d'une autre fiche, WG002 distribution sans classe (élèves choisis), WG003 plus de 12 groupes, WG004 élève non actif de la classe, WG005 distribution introuvable (verrou `for update` : un élève n'a pas l'UPDATE), WG006 plus de 200 élèves dans un groupe. `set_worksheet_assignment_groups(distribution, jsonb)` (INVOKER) remplace tous les groupes d'un geste (tout ou rien). La classe retirée de la distribution emporte ses groupes (déclencheur DEFINER, cascade possible sous `supabase_auth_admin`).
- **Lecture de l'élève** : `student_assignment_view(s)` rendent `guidance_level` ; déclinaison et guidage de SON groupe, sinon ceux de la distribution. Les routes de l'élève (copie, signalement) ne lisent plus `worksheet_assignments.guidance_level` ; `fetchCopyNumbering` prend celui de la vue.
- **Ancien élève (Q8)** : `worksheet_assignment_departure_groups`, écrite au départ (déclencheur DEFINER sur `class_members`, mêmes conditions que la sortie des groupes de la classe) : le réglage de son groupe dans chaque distribution de la classe, vide sans groupe. La version reste celle de l'historique (Q30). **Choix sans question** : un instantané complet (version comprise) contredisait le test des anciens membres, qui recule les dates après coup ; le réglage du groupe seul ne change rien pour un élève sans groupe.
- **Preuve rouge** : dans le test, rollback joué → Léa (groupe Soutien) lit A et B (Principale) ; migration rejouée → A seule.
- **API et formulaire** : `GET`/`PUT /api/worksheets/assignments/[assignmentId]/groups` (`{ groups, confirm, dry_run, rest_track_id }`, 409 `{ startedCount, message }`), `GET /api/classes/[classId]/groups` (recopie), `groups` au `POST` (une classe seulement, sinon 400). Formulaire : `AssignmentGroupsEditor.svelte` (logique pure `assignment-groups-draft.ts`), « Différencier par groupes » / « Ne plus différencier », reste de la classe compté. Vu dans Chromium (base locale) : recopie, création avec groupe Soutien, relecture et déplacement en modification, 2 classes → pas de groupes, retour à 1 classe → groupes vidés, fenêtre « Changer les groupes ? » (« Renoncer » : rien en base ; confirmer : titre et groupes écrits).
- **Revues (2026-12-11)** : `security-auditor` (Opus) — aucun bloquant ; corrigé : retrait de la classe par suppression de l'adhésion → l'élève sort aussi de ses groupes de distribution (déclencheur `class_members_supprime_garde_son_groupe`, sinon WG004 au prochain enregistrement) ; noté : policies sur `is_teacher_or_admin` plus larges que « créateur ou admin » (sans effet, un seul prof). `code-reviewer` (Opus) — aucun bloquant ; corrigés : classe changée en création → groupes vidés ; groupes VÉRIFIÉS (`dry_run`) avant le `PATCH` (renoncer n'écrit plus rien ; retrait de la classe ne contourne plus la confirmation) ; déclinaison du reste changée dans le même enregistrement (`rest_track_id`) ; « pas travaillé » ne compte plus comme commencé ; groupes illisibles = le reste s'enregistre, bouton « Réessayer » ; déclinaisons illisibles = bouton désactivé. Laissés : aperçu du prof par groupe (PR 4) ; un même exercice évalué dans une autre fiche compte comme commencé (une confirmation de trop, jamais une de moins).
- **Tests** : intégration 70/70 (groupes de la distribution, de la classe, anciens membres) ; serveur 94/94 ; `check:incremental` 0 ; `types:cliquet` tenu ; `lint:fast` propre.
- **CI (#3867)** : trois rouges successifs, corrigés : test de l'aperçu (comparait au guidage de l'affectation, l'API élève lit maintenant la vue) ; garde de la seed riche (3 tables neuves à classer, rangées « inventées ») ; tests de reprise des versions de fiche (le rollback de leurs migrations supprime `worksheet_tracks`, que mes tables visent : rollback des groupes d'abord, rejoués à la fin). Mergée le 2026-12-11.

## 9. PR 4 — suivre et imprimer par groupe (2026-12-11)

- **Migration de la PR 3** : `migration list --linked` le 2026-12-11 → `20261211125342` déjà en prod (poussée par le `db:migrate` d'une autre session avec les siennes). Rien à faire.
- **Règle commune** (`assignment-groups.ts`) : `groupOfStudent`, `findGroup` (`null` = reste, `undefined` = inconnu → 400), `withGroupSetting` (déclinaison et guidage du groupe, comme `student_assignment_view`). `readAssignmentGroups` rend aussi l'`id` du groupe.
- **Aperçu** : `studentId` → fiche de son groupe ; `group` → vue prof d'un groupe. Écran : « Fiche de : », « Fiche de son groupe : … », groupe à côté de la classe dans la liste, copie de référence (D6) prise dans la fiche montrée. **Impression** : case « Tous les groupes (un PDF par groupe) » ; fiche sans élève sautée ; nom du groupe dans le nom de fichier seulement (Q9). Copies par élève : passent par l'aperçu, donc par le groupe.
- **Corrigé de classe** : `group` (sinon groupe de `studentId`, sinon reste), nom du groupe dans `filename` ; « Corrigé de : » dans `CorrectionManager`. **Corrigés visibles par exercice** : lignes de toutes les déclinaisons employées (`fetchDistributionTrackLabels` + `mergeTrackLabels`).
- **Avancement** (`/progress`) : chaque élève compté sur SA fiche, colonne « Groupe », filtre par groupe ; en-tête « 2 groupes et le reste de la classe ».
- **Trouvé en route** : la carte « Déclinaisons » disait « Pas encore distribuée » pour une déclinaison employée par un groupe, et le refus de suppression ne nommait personne → `assignmentsByTrackFrom` (« 1SPE 2 (groupe Besoin d'aide) »). Test d'intégration vu rouge sans la jointure, vert avec.
- **⚠️ Écart à la phase 0 (Q5)** : la phase 0 disait « colonnes = exercices de toutes les déclinaisons, case grisée ». La page n'a **aucune** colonne par exercice (le § 3 se trompait : elle compte les exercices positionnés par élève). Fait : décompte sur la fiche de chaque élève + groupe + filtre. **Question à David** : faut-il ajouter une grille élève × exercice (cases grisées hors de sa fiche) ? Ce serait une PR à part.
- **Vu à l'écran** (Chromium, base locale, script Playwright `.captures/essai-groupes.ts`, distribution « Essai titre » de 1SPE 2) : données d'essai locales posées pour l'occasion (déclinaison Soutien sans l'exercice 9, groupe « Besoin d'aide » en guidage autonome). Avancement : Élève 17 (Besoin d'aide) 0/8, les autres 0/9. Aperçu : reste 9 exercices, « Besoin d'aide » 8, Élève 17 8 et « Fiche de son groupe : Besoin d'aide ». Impression « tous les groupes » : 3 PDF (`…_Reste_de_la_classe.pdf`, `…_Autonomes.pdf`, `…_Besoin_d_aide.pdf`). Corrigé : « Corrigé de : » présent, PDF du groupe ouvert (`group=` dans la requête). Carte « Déclinaisons » : « Soutien — Distribuée à : 1SPE 2 (groupe Besoin d'aide) ». 0 erreur de console.
- **Tests** : serveur 731/731 (fiches), client 91/91, intégration `versions-fiche-declinaisons-editeur` 14/14 ; `check:incremental` 0 ; `types:cliquet` tenu. Le test de `preview/+page.server` (groupes) a été écrit après le code (pas vu rouge).
- **Revues (2026-12-11)** : `security-auditor` (Opus) — aucun bloquant ni à corriger ; notes : test ajouté (élève + `group` → 404, aucun groupe lu : seule protection du nom dans `filename`) ; nom du groupe dans le nom de fichier = Q9, risque d'usage si le prof transmet le PDF aux élèves par voie numérique. `code-reviewer` — aucun bloquant ; corrigés : corrigé de classe avec `group` + `studentId` d'un autre groupe → 400 (et la liste des élèves de référence de `CorrectionManager` ne montre que ceux de la fiche choisie) ; fiche de groupe vide jamais comptée « terminée » ; « Seuls N PDF sur M » compte les seules fiches qui ont des élèves. Tests des deux correctifs vus rouges sans eux. Laissé : le réglage « corrigé visible » montre le numéro du reste de la classe pour une ligne commune (« 3 » où la fiche d'un groupe dirait peut-être autre chose).
