# Chantier « mon-travail » : le travail donné aux élèves

## Reprendre ici

_Mis à jour le 2026-12-14, après #4073 : chantier CLOS._

- **État** : clos. PR 1 à 11 mergées (fiches, Blocs, contrôles, exercices, exercices Python, séries, constructions). Décisions : ADR 0053 ; comportement : `docs/systeme/cours-et-chapitres.md`, `docs/systeme/messagerie-et-moderation.md` (« Mon travail »), `docs/systeme/ubumark.md` (liens des citations).
- **Reporté** : carnets Python (Q47, aucun en usage) · ⚠️ **citer les documents de chapitre dans le cahier (Q48) : futur chantier IMPORTANT** (David, 2026-12-14), voir § Clôture.
- **Worktree / branche** : aucun.

## 1. Origine

Ouvert le 2026-12-10 à la demande de David, pendant la phase 0 de `blockly-suites` (c) : « publier un exercice Blocs dans un chapitre le donne à la classe » soulevait la question de ce que veut dire « donner » et de ce que l'élève retrouve dans « Mon travail ».

Ce que veut David, à la place de l'élève (2026-12-10) :

> Je veux réfléchir le moins possible pour savoir quels sont les prochains devoirs à faire, les prochaines évaluations, les prochains travaux à rendre. Je peux aller chercher dans le cahier de texte, mais tout est dispersé. Le plus simple est que je retrouve tout dans « Mon travail ». J'y retrouve toutes mes échéances, mais en plus cette section pourrait m'aider à m'organiser chaque jour en me disant ce qu'il faut faire aujourd'hui, même si je n'ai pas maths le lendemain (s'avancer dans le travail, s'entraîner aux automatismes, commencer la prochaine évaluation à partir de son programme…).

## 2. État des lieux (vérifié dans le code le 2026-12-10)

- **« Mon travail »** (`/dashboard/student/work`, `getStudentWorkInbox` de `src/lib/server/student-inbox.ts`) n'est rempli que par la **distribution** (affectations), en cinq sources : contrôles (`assessment`), exercices (`exercise`), fiches (`worksheet`), exercices Python (`python`), exercices Blocs (`blockly`). Chaque carte : échéance, à faire / fait, en retard ; « fait » de la semaine écoulée gardé. L'accueil de l'élève montre les plus urgents (`InboxWidget`).
- **Travaux à faire du cahier de texte** (`journal_entry_homework`) : texte libre (ubumark) rattaché à une séance, avec une échéance (prochain cours par défaut, `resolveHomeworkItems`). Il peut citer une ressource (`[[exercice:…]]`…), qui sert à la couverture du programme. **Il ne crée aucune affectation et n'apparaît pas dans « Mon travail ».** Aucun lien entre un travail à faire et une affectation.
- **Publier dans un chapitre** (`setContentPublication`, `src/lib/server/chapters-publication.ts`) : la **fiche** est aussi **distribuée** (affectation à la classe, sans échéance ; ADR 0005) et arrive dans « Mon travail » ; dépublier garde l'affectation. Les **séries**, **exercices**, **documents** et **objectifs** publiés sont seulement disponibles dans le chapitre.
- **Donner hors chapitre** : « Donner » des exercices Blocs, distribution des fiches, contrôles assignés (`deadline`), exercices affectés, chacun avec sa page.
- `/dashboard/student/devoirs` : devoirs partagés de Google Classroom, **coupés** (`GOOGLE_CLASSROOM_ENABLED`).
- **Réflexion voisine** : `docs/wip/outils-organisation-idees.md` (2026-11-20, non validée), piste 1 « Ma semaine » (devoirs, contrôles à venir, cartes de révision dues), piste 2 « Préparer mon contrôle ».

**Complété le 2026-12-10 :**

- **Travaux à faire, côté élève** : seulement sur la page cahier de texte (`/dashboard/student/cahier-texte`, `getUpcomingHomework` de `src/lib/server/journal.ts`), liste « à venir » sur 14 jours et pastille de la plus proche échéance sur la séance. **Rien sur l'accueil, rien dans « Mon travail ».** Pas de « fait / pas fait ».
- **« Mon travail » a en fait sept sources**, pas cinq : s'ajoutent les carnets Python (`python_notebook`) et les fichiers Python (`python_file`). Échéance par source : contrôle `deadline` ; exercice `optional_deadline` ; fiche `closes_at` ; Python, Blocs et fichier Python `due_date` ; carnet Python aucune. « Fait » pour cinq sources ; carnet et fichier Python toujours « à faire ».
- **Rangement** : en retard (gardé 30 jours), cette semaine (7 jours), plus tard, sans échéance, fait cette semaine. L'accueil (`InboxWidget`, `maxItems=5`) lit la même boîte que `/dashboard/student/work`.
- **Côté prof** : aucune vue d'ensemble de ce qui est demandé à une classe (ni « charge de la semaine », ni ce que voit l'élève dans « Mon travail ») ; chaque affectation se suit depuis sa propre page, les travaux à faire depuis la séance du cahier de texte.

## 3. Questions pour David (posées le 2026-12-10, sans réponse)

- **Q1. Publier un contenu dans un chapitre, ça veut dire quoi ?** Le rendre disponible dans l'espace de l'élève ? En faire un travail à faire ? Ou deux gestes séparés ?
- **Q2. Qui remplit « Mon travail » ?** Le cahier de texte, c'est acquis. Garde-t-on aussi une distribution hors du cahier de texte ? Si oui, a-t-elle sa propre existence, ou crée-t-elle un travail à faire dans le cahier ?
- **Q3. Un travail à faire peut-il pointer vers une ressource suivie ?** Exemple : « Pour jeudi : fiche 3 » donnerait « fait / pas fait » et des résultats, pas seulement un lien.
- **Q4. « Mon travail » dit-il aussi quoi faire aujourd'hui ?** S'avancer, automatismes, préparer le prochain contrôle d'après son programme (rejoint « Ma semaine » et « Préparer mon contrôle »).

## 4. Réponses de David

- **Q1 → A (2026-12-10)** : publier dans un chapitre = **ranger**, rien de plus. Faire faire un contenu est un **second geste** (par exemple « Pour jeudi : fiche 3 » dans le cahier de texte). Conséquence à porter dans l'ADR : la fiche publiée cessera d'être distribuée d'office (ADR 0005 à amender) ; un exercice Blocs publié est seulement rangé dans le chapitre.
- **Q2 (2026-12-10)** : le travail donné à **toute la classe** passe **uniquement par le cahier de texte**. « Donner » reste pour un travail donné à **des élèves particuliers** ; il n'apparaît pas dans le cahier de texte (il ne concerne pas tout le monde). **Pour chaque élève, la référence est « Mon travail »**, qui réunit les deux. Reste ouvert (à poser plus tard) : le « Donner » à toute la classe d'aujourd'hui disparaît-il, ou devient-il un raccourci qui écrit dans le cahier ? Que deviennent les affectations de classe existantes ?
- **Q3 reformulée (2026-12-10)**, Q2 ayant acquis qu'une ligne du cahier qui cite une ressource suivie la met dans « Mon travail » avec fait / pas fait : que devient une ligne **en texte libre** (« Exercices 12 et 13 p. 45 du manuel ») ?
- **Q3 → A (2026-12-10)** : une ligne en texte libre apparaît dans « Mon travail », rangée comme les autres ; **l'élève coche lui-même « fait »** (coche non vérifiée : elle sert à s'organiser, pas à noter). Détails pour après l'ADR : durée de garde d'une ligne non cochée en retard (plus courte que 30 jours ?) ; le prof voit-il qui a coché ?
- **Q4 → A (2026-12-10)** : ce chantier se limite aux **échéances** (Q1–Q3). « Aujourd'hui » (quoi faire ce jour : dû au prochain cours, cartes de révision, automatisme, préparer le contrôle) est un **chantier suivant**, bâti sur ce socle ; l'ADR dit seulement que « Mon travail » l'accueillera.
- **Q5 → A (2026-12-10)** : depuis la page d'un contenu, le « Donner » à toute la classe devient **« Ajouter au cahier de texte »** (classe + échéance, la ligne s'écrit seule) ; « Donner » ne sert plus qu'à choisir des élèves.
- **Q5 bis posée (2026-12-10)** : à quelle séance le raccourci rattache-t-il la ligne ? Fait vérifié : l'élève ne voit les travaux à faire que des séances **publiées** (`getUpcomingHomework`, `entry.is_published`).
- **Q5 bis (2026-12-10)** : le raccourci rattache la ligne à la **séance du jour** (modifiable ; pas cours ce jour → dernière séance passée ; séance absente → créée). **Publication → C** : les **travaux à faire sont visibles même si la séance ne l'est pas** (dans « Mon travail » comme dans le cahier de texte) ; seul le contenu de la séance attend la publication. Conséquence : la ligne écrite par le raccourci est une **vraie ligne de la séance** ; en remplissant la séance, le prof la trouve déjà écrite, la modifie (échéance, texte) ou l'efface comme les autres, et « Mon travail » suit.
- **Q6 → A (2026-12-10)** : les travaux déjà donnés à toute une classe **restent en place** et s'éteignent à leur échéance ; les fiches données d'office par la publication **quittent « Mon travail »** et restent dans leur chapitre. Pas de conversion en lignes du cahier.
- **À dire dans l'ADR** : Q5 bis C modifie l'« exception voulue, le cahier de texte » d'ADR 0005 (2026-11-24) pour les seuls travaux à faire ; Q1 remplace « Publier une fiche la distribue » et « deux gardes » d'ADR 0005. Le masque des sujets d'évaluation cachés (`server/journal-assessments.ts`) continue de s'appliquer aux travaux visibles.
- **Q7 → A (2026-12-10, « je te suis » sur la recommandation A)** : la ligne **donne l'accès** au contenu cité à tous les élèves de la classe (arrivés après compris), même non publié ni donné ; ligne effacée → le contenu quitte « Mon travail », l'élève garde son travail et ses résultats ; ni autre classe ni lien de consultation.
- **ADR 0053 écrit le 2026-12-10** à partir de Q1–Q7.

## 5. Mise en œuvre

**Découpage validé par David le 2026-12-10**, dans cet ordre :

1. Les travaux à faire du cahier arrivent dans « Mon travail », visibles même si la séance n'est pas publiée ; ligne en texte libre cochée par l'élève (migration : la coche).
2. Une ligne qui cite un contenu donne l'accès et suit le « fait » (RLS, intégration, `security-auditor`).
3. Raccourci « Ajouter au cahier de texte » sur les pages des contenus ; « Donner » réservé aux élèves choisis.
4. Publier ne donne plus : les fiches distribuées d'office quittent « Mon travail ».

**Détails de l'ADR 0053 tranchés le 2026-12-10** (recommandations validées par David) :

- Ligne **sans échéance** non cochée : quitte « Mon travail » **14 jours après sa séance** (A ; B impossible sans emploi du temps, C déborderait). `NO_DEADLINE_KEEP_DAYS`, mention « provisoire » retirée (#3848).

- Le prof voit **le nombre** d'élèves qui ont coché une ligne en texte libre (« 18 / 27 »), **pas les noms**, pour commencer.
- Une ligne en texte libre non cochée reste « en retard » **7 jours** (30 pour les affectations).

**PR 1, questions tranchées le 2026-12-10** :

- **Séances futures → A** : un travail à faire n'apparaît qu'**à partir de la date de sa séance**, publiée ou non. Raison retenue : une séance préparée d'avance est un **brouillon** qui peut changer. Ce n'est pas « révéler un contrôle » : le masque des sujets d'évaluation (`20261209000829`) les cache déjà quelle que soit la date. Corriger le commentaire de la policy `20260910110000` en ce sens.
- **Accès validés par David** : les élèves d'une classe (membres actifs) lisent les travaux à faire des séances **non publiées** de leur classe, **du jour ou passées**, pas le contenu de ces séances ; chaque élève lit et écrit **sa seule** coche ; le prof lit le **nombre** de coches d'une ligne, sans les noms ; personne d'autre (ni autre classe, ni lien de consultation, ni camarade).

### PR 1 — comportements validés par David (2026-12-10)

Nominal :

1. Une ligne du cahier de texte apparaît dans « Mon travail » (et dans les 5 premiers de l'accueil) dès la date de sa séance, publiée ou non, rangée par son échéance : en retard, cette semaine, plus tard ; sans échéance (classe sans emploi du temps) → « Sans échéance ».
2. La carte montre le texte de la ligne (formules comprises, sans pastilles de programme, sujets cachés masqués), la classe, « Cahier de texte » comme origine, et une case « Fait ».
3. L'élève coche « Fait » : la carte passe dans « Fait cette semaine » et y reste 7 jours. Il peut décocher : elle revient à sa place.
4. Le prof voit, à côté de chaque ligne de la séance, « 18 / 27 » (élèves actifs de la classe qui ont coché), sans noms.
5. La page Cahier de texte de l'élève montre aussi, dans son encadré « Travail à faire », les travaux des séances non publiées du jour ou passées ; ceux-là s'affichent **sans lien** (la séance n'est pas lisible). « Mon travail » = la page `/dashboard/student/work` ET l'encadré de l'accueil (même liste, 5 premiers).
6. Dans la PR 1, **toute** ligne se coche, même celle qui cite un contenu ; la PR 2 décidera du « fait » suivi des lignes qui citent (et des lignes mixtes, texte + contenu).

Limites :

7. Séance future : rien n'apparaît avant sa date, ni dans « Mon travail » ni dans le cahier de l'élève.
8. Ligne non cochée dont l'échéance est passée : « en retard » pendant 7 jours, puis elle disparaît.
9. Élève arrivé dans la classe après l'échéance d'une ligne : il ne la voit pas (pas de « en retard » pour un travail donné avant son arrivée).
10. Élève sorti de la classe (archivé) : les lignes de cette classe quittent son « Mon travail », comme les affectations aujourd'hui.
11. Le prof modifie le texte ou l'échéance d'une ligne : la carte suit, la coche reste. Il efface la ligne : la carte et les coches disparaissent ; le compte du prof aussi.
12. Ligne réduite à des pastilles de programme (rien à faire pour l'élève) : n'apparaît pas.
13. Le lien de consultation (sans compte) ne change pas : séances publiées seulement.

Erreurs :

14. Échec de l'enregistrement de la coche : message « La coche n'a pas été enregistrée », la case revient à son état.
15. Coche d'une ligne qui n'est pas d'une de ses classes (requête forgée) : refusée, rien n'est écrit.

### PR 1 — plan technique (2026-12-10, choix de Claude dans le cadre validé)

- ⚠️ **Piège trouvé** : `set_journal_entry_homework` efface puis recrée toutes les lignes à chaque enregistrement de la séance, donc **les identifiants changent et les coches seraient perdues** (contraire au comportement 11). → la fonction garde les identifiants : chaque ligne envoyée porte son `id` s'il existe ; mise à jour des lignes connues de la séance, insertion des neuves, suppression des absentes. L'éditeur du prof garde l'`id` de chaque ligne.
- Table `journal_homework_completions` (ligne, élève, date de la coche), clé (ligne, élève). Élève : lit, pose, retire **sa** coche, sur une ligne lisible de sa classe active. Prof : aucune lecture directe.
- Policy « Students read homework of visible entries » : retirer `e.is_published`, garder la date et l'appartenance ; commentaire corrigé (raison : brouillon, pas le contrôle).
- Les séances non publiées restent illisibles à l'élève (`class_journal_entries`) : un `!inner` sur elles ferait disparaître les lignes en silence. → fonction `SECURITY DEFINER` gardée par `auth.uid()` qui rend les travaux visibles de l'élève appelant (classes actives, séance ≤ aujourd'hui, échéance ≥ date d'arrivée), avec classe, date de séance, séance publiée ou non, coche.
- Compte du prof : fonction `SECURITY DEFINER` gardée par `is_teacher_or_admin()`, rend par ligne d'une séance le nombre de coches et le nombre d'élèves actifs.
- « Mon travail » : nouvelle source `homework` ; en retard 7 jours ; fait 7 jours ; texte via `homeworkForReader` + masque des sujets cachés.
- Coche : point d'API avec Zod (UUID), `.select()` vérifié (RLS silencieuse).

### PR 1 — fait (2026-12-10)

- Migration `20261210150845_mon_travail_coches_cahier.sql` : table `journal_homework_completions` ; `set_journal_entry_homework` garde les id ; `get_my_journal_homework` (DEFINER, seul chemin vers les travaux des séances non publiées, sujets cachés retirés en SQL) ; `student_can_check_journal_homework` ; `get_journal_homework_completion_counts` (prof, nombres seuls ; dénominateur = élèves actifs arrivés au plus tard à l'échéance). **Lecture directe de `journal_entry_homework` inchangée** (séances publiées) : choix de sécurité pour ne pas exposer le texte brut des brouillons.
- Choix pris dans le code : échéance comptée jusqu'à la fin du jour (UTC, comme le reste du cahier : entre 0 h et 1 h/2 h à Paris, une ligne de la veille n'est pas encore « en retard ») ; élève arrivé après la séance ne voit pas une ligne sans échéance de cette séance ; la carte de « Mon travail » n'est pas un lien ; l'accueil montre aussi les lignes sans échéance du cahier (après les urgentes).
- Défaut ancien signalé par l'audit, non corrigé : un libellé de référence contenant `]` échappe au masque des sujets cachés (`strip_worksheet_references`, `20261209000829`).

### PR 2 — phase 0 (posée le 2026-12-10, sans réponse)

**Faits vérifiés** : en prod, 2 travaux à faire en tout, chacun = une fiche citée seule. Aujourd'hui une fiche s'ouvre pour l'élève seulement par une distribution (`student_has_worksheet_access`) ; le chapitre n'y suffit pas ; seul le sujet d'évaluation passé s'ouvre par la citation (`get_assessment_worksheet_for_student`, séance publiée). « Fait » d'une fiche = tous ses exercices positionnés (`student_exercise_mastery`, sans lien avec la distribution). Les autres types : exercice (`exercise_completions`), Python (soumission), contrôle (tentative liée à une affectation, impossible sans), série (lancement ouvert à tous, aucun « fait »), carnet, construction, chapitre, document (pas de « fait »). Lien élève `[[assessment:…]]` probablement cassé (le registre envoie l'id de l'évaluation, la page attend une assignation ; non testé).

**Questions** (détail dans le message à David) : Q8 types couverts (reco : fiches et exercices de fiche seulement) ; Q9 « fait » d'une fiche citée (reco : exercices désignés positionnés) ; Q10 ligne mixte (reco : automatique si la ligne ne fait que citer, sinon case + avancement) ; Q11 corrigé ouvert par la ligne (reco : non) ; Q12 fiche à la fois citée et distribuée (reco : une seule carte, celle du cahier).

**Remise à plat des fiches (2026-12-10/11, avec David)** — remplace la phase 0 ci-dessus (Q8–Q12 abandonnées) :

- Vocabulaire rappelé : **type** (de la fiche) ≠ **forme** (contenu du PDF, choisie à la demande) ; **version** et **déclinaison** fixées par la distribution.
- **Décision de David : séparer « ouvrir » et « mettre dans Mon travail ».** Publier dans un chapitre crée une distribution qui **ouvre** la fiche, **sans** la mettre dans « Mon travail ». Un travail à faire qui cite la fiche la met dans « Mon travail » avec son échéance. « Donner » à des élèves choisis fait les deux. ⚠️ Revient sur ADR 0053 Q1 (« publier = ranger ») : ADR à réécrire.
- **Décision de David : flux 1.** La citation ne crée jamais de distribution ; l'éditeur signale les élèves sans accès et propose « l'ouvrir à la classe » (un clic). Même chose pour « Ajouter au cahier de texte ».
- Échéance d'une fiche : ne ferme pas l'accès, n'ouvre pas le corrigé (mode `after_due` déclaré mais non traité par `correction-release.ts`) ; sert au rangement de « Mon travail ».
- **Demande de David : une seule distribution pour une fiche différenciée** (groupes avec réglages différents). Vérifié : impossible aujourd'hui, une distribution = une version + une déclinaison ; « groupes d'élèves » = autre chantier (D3 de `versions-fiches`, 2026-12-03). Question en cours : lien vers la distribution ou vers la fiche.
- **Décision de David (2026-12-11) : option A, le lien d'une fiche citée pointe vers la DISTRIBUTION** (pas vers la fiche). Groupes : David veut des **groupes de référence** (non figés) **modulés par distribution** ; plus tard, groupes créés automatiquement d'après les résultats (séries, contrôles). Recommandation de Claude posée, sans réponse.
- **Groupes validés par David (2026-12-11)** : (1) groupes de référence rattachés à une classe, modifiables, remplis plus tard aussi automatiquement ; (2) une distribution se règle groupe par groupe (déclinaison, guidage), « reste de la classe » = défaut, élève déplaçable dans cette distribution seulement ; (3) la distribution recopie les groupes à sa création ; (4) un élève = un groupe par distribution, arrivant = reste de la classe, nom de groupe jamais visible des élèves ; (5) chantier à part `groupes-eleves`, avant la PR 2.
- **ADR 0053 réécrit le 2026-12-11** d'après cette remise à plat (titre : « … publier ouvre ») ; ADR 0005, CONTEXT.md et index suivis.
- **Recommandations validées par David (2026-12-11)**, consignées dans l'ADR 0053 (« Fiche citée ») : « l'ouvrir à la classe » = distribution seule (réglages de la publication), sans chapitre ; la ligne retient sa distribution (une seule → d'office, sinon choix du prof, la plus récente proposée) ; « fait » automatique si la ligne ne fait que citer (exercices de la déclinaison de l'élève positionnés), coche de l'élève + avancement si la ligne est mixte ; élève sans accès → carte sans lien « Pas encore ouverte par ton professeur » ; « publier = ouvrir » validé comme principe, chaque type confirmé à son tour.

### PR 2 (fiche citée) — phase 0 (posée le 2026-12-11)

**Faits vérifiés** : la référence d'une fiche est `[[worksheet:<id>]]` ; le lien élève (`/dashboard/student/worksheets/fiche/[id]`) prend aujourd'hui la distribution active la plus récente qu'il atteint. Le « fait » d'une fiche dans « Mon travail » (`fetchWorksheetItems`) compte **tous les exercices de la version**, sans la déclinaison de l'élève (contraire à `student-assignment-view.ts` depuis l'ADR 0054) : un élève dont la déclinaison a moins d'exercices n'atteint jamais « fait ». Prod : 12 distributions de fiches, toutes à une classe, **aucune échéance**, aucune publiée par un chapitre (toutes par « Donner ») ; les 2 travaux à faire citent des fiches non distribuées à la classe (septembre, échus). Aucune marque d'origine sur une distribution.

**Comportements proposés** : nominal 1–7, limites 8–13, erreurs 14–15 (message à David du 2026-12-11).

**Questions** : Q13 les distributions à une classe quittent-elles « Mon travail » dès la PR 2 (les 12 de prod, sans échéance, y resteraient sinon pour toujours) ; Q14 exercice d'une fiche cité (« exercice 3 de la fiche ») : « fait » = cet exercice positionné ; Q15 découpage révisé.

**Validé par David (2026-12-11)** : comportements 1–15 ; Q13 → oui, les distributions à une classe quittent « Mon travail » dès la PR 2 et restent ouvertes ; Q14 → « fait » = l'exercice cité positionné ; Q15 → découpage : PR 2 = fiche citée (dont « fait » par déclinaison), PR 3 = raccourci « Ajouter au cahier de texte » + « Donner » aux élèves choisis, puis les autres types un par un.

**Question d'accès (PR 2) tranchée par David le 2026-12-11** : l'élève apprend seulement quelle distribution de sa classe retient une ligne qu'il voit déjà, et si elle lui est ouverte ; la fiche reste derrière les droits d'aujourd'hui ; le prof lit un nombre de plus par ligne (élèves dont la fiche est faite), sans noms ; personne d'autre ne gagne rien ; le prof relie une ligne à une distribution de SA classe et ouvre une fiche à la classe depuis le cahier (pouvoir déjà existant).

### PR 2 — plan technique (2026-12-12, choix de Claude dans le cadre validé)

- Table `journal_homework_worksheets` (ligne, fiche citée, distribution retenue ou NULL, exercices désignés ou NULL = toute la fiche) ; clé (ligne, fiche). Prof : lecture ; écriture seulement par `set_journal_entry_homework` (liens réécrits à chaque enregistrement). Garde en base (trigger) : distribution de la CLASSE de la séance et de la MÊME fiche, fiche citée dans le texte de la ligne, exercices de cette fiche (point 15).
- Le serveur calcule les liens à l'enregistrement : références `[[worksheet:…]]` du texte ; sélection `#3,5-7` résolue en exercices (`resolveExercisesAtDisplayNumbers`, numéros de la fiche telle que le prof la voit) ; distribution = choix du prof (s'il est une distribution de la classe), sinon la plus récente de la classe, sinon NULL.
- Élève : `get_my_journal_homework_worksheets(ids)` (DEFINER, `auth.uid()`, lignes visibles seulement, sujets cachés exclus) rend la distribution retenue, à défaut la plus récente active de la classe (fiche ouverte après l'écriture de la ligne). Ouverte ou non : `student_assignment_views` (inchangé).
- « Ne fait que citer » (TS, pur) : le texte privé des références et pastilles n'a plus ni lettre ni chiffre, et toutes les références sont des fiches. Sinon coche (PR 1).
- « Fait » : exercices de SA fiche (version + déclinaison de son groupe), ou exercices désignés qui y sont ; tous positionnés. « Mon travail » : les distributions à une classe n'y entrent plus (Q13) ; celles aux élèves choisis comptent par déclinaison (défaut corrigé).
- Lien : `?ligne=<id>` sur la route élève d'une fiche citée ; la route prend la distribution de la ligne ; sinon « Pas encore ouverte par ton professeur ».
- Prof : compte « fait » des lignes automatiques calculé par le serveur (membres actifs arrivés au plus tard à l'échéance, groupes de la distribution), logique de la page « Progression » extraite et partagée. Éditeur : état de chaque fiche citée (ouverte / choix de la distribution / « L'ouvrir à la classe »), point d'API qui distribue à la classe (logique de `ensureWorksheetDistributed`, sans chapitre).

### PR 2 — fait (2026-12-12)

- Migration `20261212071817_mon_travail_fiche_citee.sql` : table `journal_homework_worksheets`, garde `journal_homework_worksheets_garde`, `set_journal_entry_homework` (clé `worksheets`), `get_my_journal_homework_worksheets` (DEFINER). Écarts au plan : les fiches citées viennent du **texte** de la ligne (une ligne d'avant la migration n'a pas de lien, vu à l'écran) ; la distribution retenue n'est rendue que si elle vise encore la classe ; le repli ne prend jamais une distribution future (audit). Preuves rouges : 17/17 sans migration ; 2 rouges sans le correctif du repli ; 1 rouge sans la condition des sujets cachés.
- Lien élève : pas de `?ligne=`, le lecteur ubumark porte `worksheetLinks` (adresse de la distribution retenue, ou `null` = texte). Compte du prof : calculé dans `countAutoDoneStudents` (pas d'extraction de la page « Progression »), lecture des positionnements par pages de 1 000.
- À l'enregistrement, une ligne sans choix envoyé garde la distribution déjà retenue (revue : lecture en échec au chargement).
- Non fait, signalé : repli sans les groupes ; copie vide ; `open-worksheet` ne refuse pas un sujet d'évaluation (pouvoir déjà donné par la publication, bouton seulement sous un travail à faire).
- Docs : `base-de-donnees.md`, `cours-et-chapitres.md` (+ `couvre:` des routes `api/teacher/journal`), `messagerie-et-moderation.md`, `ubumark.md`.

### PR 3 — phase 0 (posée le 2026-12-12)

**Faits vérifiés** : la page d'une fiche (`/dashboard/teacher/contenu/worksheets/[id]`, onglet « Assignations », `WorksheetAssignmentForm`) distribue « À une classe » ou « À des élèves choisis ». Depuis la PR 2, la distribution à une classe **ouvre** la fiche sans la mettre dans « Mon travail » ; celle aux élèves choisis fait les deux. Le champ « Visible jusqu'au » (`closes_at`) sert d'échéance dans « Mon travail ». Les autres contenus (Blocs, Python, exercices, contrôles) n'ont pas encore de « fait » par le cahier : ils viendront un par un.

**Comportements proposés** :

Nominal :

1. Sur la page d'une fiche prête (pas un brouillon), un bouton « Ajouter au cahier de texte » ouvre un petit formulaire : classe, échéance, séance, texte de la ligne.
2. Séance : celle du jour par défaut (pas cours ce jour d'après l'emploi du temps → dernier cours passé ; classe sans emploi du temps → aujourd'hui), modifiable. Séance absente → créée, non publiée, vide.
3. Échéance : prochain cours par défaut ; avec emploi du temps, seulement un jour de cours (règle du cahier).
4. Texte : prérempli avec la fiche seule (« fait » automatique). Le prof peut ajouter du texte (« faire les ex. 1 à 3 ») : la ligne devient mixte (case à cocher + avancement), comme dans le cahier.
5. La ligne s'ajoute **à la fin** des travaux à faire de la séance ; les lignes déjà écrites ne bougent pas (coches gardées).
6. Distribution : la classe en a une → prise d'office ; plusieurs → choix, la plus récente proposée ; aucune → case « L'ouvrir à la classe » cochée d'office (distribution seule, réglages de la publication).
7. Après l'ajout : message « Ajouté au cahier de texte du 12/12 (3e B) » avec un lien vers la séance.
8. Le formulaire de distribution renomme ses deux modes : « Ouvrir à une classe » (la fiche s'ouvre, rien dans « Mon travail », renvoi vers « Ajouter au cahier de texte ») et « Donner à des élèves choisis ».

Limites :

9. Fiche déjà citée dans un travail à faire de cette classe dont l'échéance n'est pas passée : avertissement (« déjà au cahier pour le 15/12 »), l'ajout reste possible.
10. Séance choisie dans le futur : la ligne n'apparaît aux élèves qu'à cette date (règle de la PR 1).
11. Classe sans emploi du temps : échéance obligatoire (pas de « prochain cours » à calculer).
12. Sujet d'évaluation : pas de bouton (il ne se donne pas en travail à faire).

Erreurs :

13. Échec de l'écriture : « La ligne n'a pas été ajoutée », rien n'est écrit (ni séance créée, ni distribution).
14. Échéance qui n'est pas un jour de cours, classe qui n'est pas au prof (requête forgée) : refus, rien n'est écrit.

**Questions** : Q16 la PR 3 ne couvre que les fiches (reco : oui ; les autres types avec leur propre « fait ») ; Q17 le point 8, renommer les deux modes sans rien retirer (reco : oui ; la distribution à une classe reste l'outil des versions, déclinaisons et groupes) ; Q18 le point 13, « rien n'est écrit » même la distribution (reco : oui, tout ou rien).

**Question d'accès** : aucun accès nouveau. Le prof écrit dans le cahier de SA classe et ouvre une fiche à SA classe, deux pouvoirs qu'il a déjà ; l'élève voit la ligne comme toute ligne du cahier (PR 1 et 2).

**Validé par David (2026-12-12)** : comportements 1–14 ; Q16 → fiches seulement ; Q17 → les deux modes renommés, rien retiré ; Q18 → tout ou rien, distribution comprise.

### PR 3 — plan technique (2026-12-12, choix de Claude dans le cadre validé)

- Pas de migration : le prof écrit par `set_journal_entry_homework` (liste entière, id gardés) et distribue par `distributeWorksheetToClass`, deux chemins existants.
- `src/lib/server/journal-add-worksheet.ts` : `readAddWorksheetForm` (séance par défaut, échéances proposées, distributions de la classe, lignes non échues qui citent déjà la fiche) et `addWorksheetToJournal` (écriture).
- Séance par défaut : fonction pure `lastSessionOnOrBefore` (`utils/class-sessions.ts`) : aujourd'hui si jour de cours hors vacances, sinon le dernier jour de cours des 30 jours passés ; sans emploi du temps, aujourd'hui.
- Texte : `<p>[[worksheet:<id>|<titre>]]</p>` + `<p>texte en plus</p>` échappé (titre débarrassé de `[`, `]`, `|`).
- Échéance jugée par `resolveHomeworkItems` sur la seule ligne neuve (les anciennes ne sont pas rejugées : un emploi du temps changé ne doit pas bloquer l'ajout) ; vide sans emploi du temps → refus (point 11).
- Ordre, pour le tout ou rien (une distribution activée ne se supprime plus par l'API) : séance (créée si absente) → liste réécrite, ligne neuve à la fin → distribution si « L'ouvrir à la classe » → réécriture pour retenir la distribution neuve. Échec de la liste : séance créée effacée. Échec de la distribution : liste d'avant remise, séance créée effacée. Échec de la dernière réécriture : rien d'annulé (le repli de lecture prend la distribution neuve), journalisé.
- API `api/teacher/journal/add-worksheet` : GET (formulaire) et POST (écriture), Zod, prof/admin, classe active relue sous RLS ; fiche brouillon, `assessment` ou `exam` → refus.
- UI : bouton « Ajouter au cahier de texte » dans l'en-tête de la page de la fiche (prête, ni `assessment` ni `exam`), dialogue `AddWorksheetToJournalDialog` ; modes du formulaire de distribution renommés.
- Tests : intégration (`tests/integration/mon-travail-raccourci.test.ts`, client prof connecté) pour nominal, tout ou rien, refus ; unitaires pour les fonctions pures.

### PR 3 — fait (2026-12-12)

- `src/lib/server/journal-add-worksheet.ts` (`readAddWorksheetForm`, `addWorksheetToJournal`), API `api/teacher/journal/add-worksheet` (GET/POST), dialogue `AddWorksheetToJournalDialog` (porte son bouton, pas de `$effect`), texte `src/lib/journal/worksheet-line.ts` (ubumark, pas HTML : `<p>` compterait comme du texte pour `isCitationOnly`), `lastSessionOnOrBefore`. Seule une fiche **publiée** a le bouton (ni `assessment` ni `exam`).
- Correctif partagé (revue) : `distributeWorksheetToClass` supprime son brouillon si l'activation échoue (avant : brouillon laissé, rattaché à la classe). Double échec (distribution puis remise de la liste) : message qui dit que la ligne est écrite.
- Accepté, non traité : écrasement concurrent de la liste (lecture puis réécriture) ; ligne visible un instant sur une séance publiée avant l'échec de la distribution.
- Audit : A1 → **L188** au registre (sujet d'un encadré Évaluation ouvrable à une autre classe, chemin déjà ouvert par `open-worksheet`, migration nécessaire, 0 cas en prod).
- Preuves : 16 tests d'intégration (`tests/integration/mon-travail-raccourci.test.ts`) ; tout ou rien rouge sans le retour arrière (2) et sans le correctif du brouillon (1). Rendu vu à l'écran (Chromium, base locale) : dialogue, séance proposée (jeudi pour un samedi), ajout en fin de séance, « Ouverte à la classe », modes renommés.
- Docs : `cours-et-chapitres.md`, `fiches-et-pdf.md`.

### PR 4 (Blocs) — phase 0 (posée le 2026-12-12)

**Faits vérifiés** :

- Un exercice Blocs ne se **cite pas** dans le cahier de texte (aucun type `blockly` dans `RESOURCE_KINDS`) et ne se **publie pas** dans un chapitre (`ChapterContentType` sans Blocs ; c'est le (c) en pause de `blockly-suites`).
- Il s'ouvre à l'élève s'il est **public** (tout le monde, sans compte) ou **donné** (affectation à une classe ou à un élève, une seule par classe ou par élève). Pas de version ni de déclinaison : le lien est toujours `/blocs/exercices/<id>`.
- « Fait » = un essai réussi, acquis pour de bon. **Un essai n'est enregistré que sur un exercice donné** : un exercice public cité sans affectation ne serait jamais « fait » et le prof n'en verrait aucun résultat.
- L'affectation porte une date limite (marque les essais « en retard ») et un nombre d'essais, comptés par affectation.
- « Mon travail » montre aujourd'hui toutes les affectations Blocs, à la classe comme aux élèves.
- Prod : 0 exercice, 0 affectation, 0 essai : aucune transition à prévoir.

**Questions** (message à David du 2026-12-12) : Q19 ouvrir à la classe = affectation à la classe, même pour un exercice public ; Q20 l'affectation à une classe quitte « Mon travail » (comme les fiches) ; Q21 date limite seulement pour « Donner à des élèves choisis » ; Q22 publier dans un chapitre = ouvrir (reprend (c) de `blockly-suites`, PR à part) ; Q23 découpage.

**Validé par David (2026-12-13)** : comportements 1–13 ; Q19 → ouvrir à la classe = affectation à la classe, même pour un exercice public ; Q20 → l'affectation à une classe quitte « Mon travail » ; Q21 → date limite seulement pour « Donner à des élèves choisis » ; Q22 → publier dans un chapitre = ouvrir (PR à part, `blockly-suites` (c)) ; Q23 → découpage : PR 4 = citation, « fait », « L'ouvrir à la classe », raccourci, modes renommés. Question d'accès validée (titre d'un exercice cité visible dans une ligne déjà visible ; nombre de réussites par ligne pour le prof ; migration du catalogue).

### PR 4 — plan technique (2026-12-13, choix de Claude dans le cadre validé)

- **Citation** : type `blockly_exercise` (`RESOURCE_KINDS`, registre → `/blocs/exercices/<id>` pour tous les rôles, analyseur ubumark, préfixe `blocs:`). Migration : branche `blockly_exercise` ajoutée à la vue `resources` (security_invoker : l'auteur, et tout exercice public ; archivé → `status = 'archive'`).
- **Pas de table de liens** : une classe a au plus une affectation par exercice, rien à retenir. Tout se lit dans le texte de la ligne (`citedBlocklyExercises`).
- **« Ne fait que citer »** (`isCitationOnly`) : fiches et/ou exercices Blocs, rien d'autre. « Fait » automatique = fiches faites ET chaque exercice Blocs réussi (un essai réussi, pour de bon).
- **Élève** (`journal-homework-blockly.ts`) : ouvert = affectation à la classe de la ligne, ou à son nom (lues sous sa RLS) ; sinon lien inerte + « Pas encore ouvert par ton professeur ». Carte : `citedBlocks` (liens, ouverts, réussis / total).
- **« Mon travail »** : les affectations Blocs à une classe n'y entrent plus (Q20) ; celles à son nom restent.
- **Prof** : compte « fait » des lignes automatiques = élèves (mêmes règles que les fiches) dont fiches ET Blocs sont faits. Éditeur : `CitedBlocks` sous la ligne (ouvert / pas encore ouvert + « L'ouvrir à la classe » / archivé), API `cited-blocks` (lecture) et `open-blockly` (affectation à la classe sans date ni nombre d'essais, idempotente ; exercice archivé ou d'un autre non public → refus).
- **Raccourci** : `journal-add-blockly.ts` (aides communes reprises de `journal-add-worksheet.ts`) ; ordre : séance → liste → affectation ; échec de l'affectation → liste remise, séance créée effacée.
- **« Donner »** : modes « Ouvrir à une classe » (nombre d'essais, sans date) et « Donner à des élèves choisis » (date, essais) ; `affectationSchema` refuse une date limite avec une classe (400).

### PR 5 (Blocs dans un chapitre) — phase 0 (posée le 2026-12-13)

Reprend `blockly-suites` (c) (`docs/archive/wip/blockly-suites-progress.md` § 2), relu à la lumière de l'ADR 0053 : publier = **ouvrir**, jamais mettre dans « Mon travail ».

**Point 4 du découpage recompté** : fait. `fetchWorksheetItems` (`student-inbox.ts`) ne lit que les distributions nommées par élève (`worksheet_assignment_students`) : les fiches distribuées par la publication ont quitté « Mon travail » (#3886, Q13). Les affectations Blocs à une classe n'y entrent plus (#3959, Q20).

**Faits vérifiés** :

- Cinq types de contenu de chapitre (`ChapterContentType`), une table chacun (`chapter_documents`, `chapter_exercises`, `chapter_checklist_items`, `chapter_worksheets`, `chapter_series`) ; un sixième = une table neuve, sur le modèle de `chapter_series` (section, ordre, `published_at`, trigger d'horloge, unique par chapitre).
- Publier une fiche crée sa distribution **avant** d'écrire `published_at` (`setContentPublication`) ; dépublier garde la distribution.
- « Faire un modèle » (`chapter-template-copy.ts`) et le lien de consultation du cours (`course-share-tokens.ts`) parcourent chaque type : un sixième doit y être traité ou écarté exprès.
- « L'ouvrir à la classe » existe depuis #3959 (`open-blockly` : affectation à la classe sans date ni nombre d'essais, idempotente ; archivé ou exercice d'un autre non public → refus).

**Comportements proposés** :

1. **Ajouter** : dans un chapitre, « Ajouter » → « Exercice Blocs », choisi parmi **ses** exercices non archivés. La ligne arrive « Préparé », rangée en section comme les autres.
2. **Publier** : ouvre l'exercice à la classe du chapitre (même geste que « L'ouvrir à la classe », affectation créée si elle manque), même pour un exercice public (Q19). Rien dans « Mon travail ».
3. **Élève** : dans le chapitre, une carte avec le titre, lien vers `/blocs/exercices/<id>`, et « Réussi » s'il l'a réussi.
4. **Dépublier** : retire la carte du chapitre ; l'exercice reste ouvert, les essais restent. Pour le fermer : « Retirer » sur la page de l'exercice.
5. **Limites** : même exercice deux fois dans un chapitre → refusé ; exercice archivé après coup → la ligne reste, marquée « Archivé », ne peut plus être publiée (déjà publiée : reste ouverte) ; exercice supprimé → la ligne disparaît.
6. **Erreur** : l'ouverture échoue → rien n'est publié, message « L'exercice n'a pas pu être ouvert à la classe ».

**Questions** : Q24 dépublier ferme-t-il l'exercice ; Q25 un exercice Blocs entre-t-il dans un modèle de chapitre ; Q26 apparaît-il dans le lien de consultation du cours ; Q27 question d'accès (celle de `blockly-suites` (c), relue).

**Validé par David (2026-12-13)** : comportements 1–6 ; Q24 → dépublier ne ferme pas l'exercice (affectation et essais gardés, « Retirer » pour fermer) ; Q25 → A, un exercice Blocs entre dans un modèle de chapitre comme une fiche ; Q26 → absent du lien de consultation du cours pour commencer ; Q27 → question d'accès validée (élèves actifs de la classe : titre, consigne, programme de départ des exercices Blocs publiés d'un chapitre visible ; jamais solution ni cas cachés ; personne d'autre).

### PR 5 — plan technique (2026-12-13, choix de Claude dans le cadre validé)

- **Table** `chapter_blockly_exercises` (migration `20261213135909`), calquée sur `chapter_series` : chapitre OU modèle, section, ordre, `published_at`, masque, `source_id` / `retired_at`, mêmes triggers des modèles ; `section_masquee_propage` et `link_chapter_to_template` reprennent la table. RLS : prof sur ses chapitres, WITH CHECK = SES exercices (chapitre comme modèle) ; élève actif, chapitre visible, ligne publiée ; anon rien.
- **Module** `chapter-blockly.ts` : ranger, retirer, `openChapterBlocklyRow` (appelé par `setContentPublication` avant `published_at`, réutilise `openBlocklyToClass`), lectures prof et élève (« Réussi », exercice illisible = carte absente).
- **Écrans** : « Ajouter » → « Exercice Blocs » (chapitre et modèle) ; plan : « Publier et ouvrir », badge « Archivé » sans bouton de publication ; élève : ligne « BLOCS » avec « Réussi ». « Faire un modèle » copie les lignes Blocs. Lien du cours : rien (Q26).

### PR 5 — fait (2026-12-13)

- Tests : intégration `chapitre-exercices-blocs` (24, dont « Faire un modèle »), unitaires `chapters-publication`, `chapter-plan`, `ChapterSectionsEditor-blocs`. Rouge sans la migration par construction (table absente).
- Vu à l'écran (`pnpm voir`, décor fictif posé en base de dev sur le chapitre « Géométrie repérée (essai) » de 1SPE 1 : `b10a` publié, « Double de n » préparé, `b10c` archivé) : plan prof correct, élève ne voit que le publié, avec « Réussi » ; 0 erreur de console. Non vu : le clic « Publier et ouvrir » (couvert par l'intégration).

### PR 5 — audit de sécurité (2026-12-13)

**Aucun finding bloquant** : la migration donne exactement l'accès de Q27 ; plus stricte que `chapter_series` (contrôle d'auteur aussi sur les lignes de modèle). Prod lue en lecture seule : `section_masquee_propage` et `link_chapter_to_template` y sont identiques à 103600 / 103800, rien d'écrasé.

- **Corrigé** : le rollback renvoyait à `20261016103300` pour `link_chapter_to_template` (corps périmé, colonnes de version supprimées) → renvoi à `20261016103800` § 2.
- **À faire** : 3 tests d'intégration de plus sur la table : élève à l'adhésion non active ne lit rien ; ligne programmée (`published_at` futur) invisible ; `delete` par l'élève = 0 ligne.
- **N1, à traiter** : publier une ligne masquée crée l'affectation puis échoue sur la contrainte `masque_non_publie` (exercice ouvert sans être publié). Refuser tôt si `hidden` dans `openChapterBlocklyRow` (même ordre pour la fiche, hors périmètre).
- Notes sans action : N2 (changer l'exercice d'une ligne de modèle ne l'ouvre pas, aucun chemin de code ne le fait) ; N3 (actions sans contrôle chapitre ∈ classe, comme les cinq autres types, mono-prof) ; N4 (privilèges TRIGGER/REFERENCES par défaut, comme `chapter_series`).

### PR 5 — revue de code (2026-12-13, `code-reviewer` opus)

Verdict : à corriger. `check:incremental` 0 erreur.

- **R1 (important)** : un exercice archivé DÉJÀ ouvert à la classe se republie (`openBlocklyToClass` rend `ok` dès qu'une affectation existe, avant de regarder `archived_at`) ; seul l'écran l'empêche. → `openChapterBlocklyRow` lit `archived_at` et `hidden` (N1 de l'audit) et refuse avant d'ouvrir ; test : publier, retirer, archiver, republier → `published_at` reste vide.
- **R2 (important)** : l'aperçu « Voir comme un élève » du modèle (`templates/[templateId]/apercu`, `listTemplateContent`, `template-preview.ts`) n'affiche pas les exercices Blocs.
- **R3** : `countTemplateContent` / `TemplateContentCounts` ignorent les Blocs (modèle tout-Blocs affiché à 0).
- **R4** : `listAvailableBlocklyExercises` rend `[]` sur panne → « Aucun exercice à ajouter » ; rendre une erreur (500), comme `enrichTemplateContent`.
- **R5** : = N1 ; et `setPublication` passe le message Postgres brut pour `blockly` → message dédié.
- **R6** : « Faire un modèle » copie aussi un exercice archivé (`chapter-template-copy.ts`) ; badge « Archivé » absent dans l'éditeur du modèle (`!isTemplate`).
- **R7 (question pour David)** : archivé mais encore publié, la ligne montre « Retirer » sans « Archivé » (test `ChapterSectionsEditor-blocs` l'asserte). Le point 5 dit « la ligne reste, marquée Archivé » : badge aussi quand publiée ?
- Hors périmètre : les suggestions du cahier (`journal-resource-suggestions.ts`) ne proposent pas les Blocs d'un chapitre.

**R7 tranché par David (2026-12-13, « je te suis »)** : une ligne d'exercice archivé ENCORE publiée porte aussi le badge « Archivé », à côté de « Visible par les élèves » et « Retirer ».

### PR 5 — corrections (2026-12-13)

- **R1 + N1** : `openChapterBlocklyRow` lit `archived_at` et `hidden` et refuse AVANT d'ouvrir (erreur typée `ChapterBlocklyError`) ; tests : publier, dépublier, archiver, republier → rien ; ligne masquée → aucune affectation.
- **R2** : `TemplateContent.blockly` (`listTemplateContent`) ; l'aperçu « Voir comme un élève » montre les exercices Blocs non archivés (ligne « BLOCS »), lien vers `/blocs/exercices/<id>` avec retour à l'aperçu (`templatePreviewReturn` sur cette page) ; panne → « exercices Blocs » signalés.
- **R3** : `blocklyCount` dans `TemplateContentCounts` / `TemplateSummary` ; affiché sur la page du modèle, la liste des modèles et « Créer depuis un modèle » ; `chapterHasTemplateContent` compte les Blocs.
- **R4** : `listAvailableBlocklyExercises` rend `{ data, error }` ; panne → 500 (chapitre et modèle).
- **R5** : l'action `setPublication` ne montre plus que les messages de `ChapterBlocklyError`, jamais le message brut de Postgres.
- **R6** : « Faire un modèle » n'emporte pas un exercice archivé ; badge « Archivé » aussi dans l'éditeur du modèle.
- **R7** : badge « Archivé » aussi sur une ligne publiée (test adapté).
- **Audit** : 3 tests (adhésion archivée, ligne programmée, `delete` élève) ; `published-at-horloge-base` couvre `blockly`.

### Défauts signalés — revus le 2026-12-13

- **Libellé contenant `]`** (audit PR 1) : pas une fuite. Le rendu (`markdown-parser.ts`), la détection des sujets (`citedWorksheetIds`) et le masque (`strip_worksheet_references`, `stripWorksheetReferences`) ont la même grammaire (`[^\]]+`) : `[[worksheet:<id>|A]B]]` n'est reconnu par aucun, donc ni lien ni sujet, juste le texte que le prof a tapé et voit tel quel. L'éditeur et les raccourcis retirent `[`, `]`, `|` des titres. Rien à corriger.
- **Lien élève `[[assessment:…]]`** : confirmé cassé. `registry.ts` envoie l'id de l'évaluation vers `/dashboard/student/assessments/[id]/results`, qui attend l'id de l'ASSIGNATION → toujours « Contrôle introuvable ». Prod : 0 séance, 0 travail à faire qui cite un contrôle. **David (2026-12-13, « je suis tes recos »)** : réparé dans la PR des contrôles, pas à part.

### PR 6 (contrôles) — phase 0 (posée le 2026-12-13)

**Faits vérifiés** :

- Un contrôle = une série donnée sous une forme (Contrôle blanc ou Course aux nombres), noté, tentatives enregistrées (`evaluations`, `evaluation_assignments`, `test_sessions.evaluation_id`). Il se donne à une classe ou à des élèves choisis (`assignEvaluation`), une fois publié. L'**échéance est celle du contrôle** (`evaluations.deadline`), la même pour tous ses destinataires.
- Aujourd'hui, un contrôle donné, **à la classe comme à l'élève**, entre dans « Mon travail » (`fetchAssessmentItems`) : lien `/automaths/test?assignment=<assignation>`, ou résultats s'il est fini.
- Il ne se publie pas dans un chapitre (`ChapterContentType` sans contrôle). Il se cite dans le cahier (`[[assessment:<id de l'évaluation>|…]]`, vue `resources` sur `evaluations` ; le commentaire « ancien assessment » de `registry.ts` est périmé).
- Prod : **1 contrôle** publié, **jamais donné** ; aucune citation.

**Questions** (message à David du 2026-12-13) : Q28 contrôle donné à la classe : reste dans « Mon travail » (reco : oui, exception aux fiches et Blocs) ; Q29 ligne qui cite un contrôle déjà donné : une seule carte (reco : oui, celle du contrôle, échéance du contrôle) ; Q30 « fait » (reco : au moins une tentative terminée ; ligne mixte = coche) ; Q31 contrôle cité non donné : « Le donner à la classe » dans l'éditeur, carte élève sans lien (reco : oui, comme les fiches) ; Q32 raccourci « Ajouter au cahier de texte » sur la page du contrôle (reco : oui) ; Q33 publication dans un chapitre (reco : non, pas dans cette PR).

**Validé par David (2026-12-13, « je valide »)** : comportements 1–5 ; Q28 → oui, un contrôle donné à la classe reste dans « Mon travail » ; Q29 → une seule carte, celle du contrôle (échéance du contrôle) ; Q30 → « fait » = au moins une tentative terminée, ligne mixte = coche ; Q31 → « Le donner à la classe » dans l'éditeur, ligne sans lien pour l'élève ; Q32 → raccourci « Ajouter au cahier de texte » ; Q33 → pas de publication dans un chapitre. Question d'accès validée (l'élève apprend si le contrôle cité dans une ligne qu'il voit lui est donné ; le prof lit un nombre de plus par ligne ; personne d'autre).

### PR 6 — plan technique (2026-12-13, choix de Claude dans le cadre validé)

- **Calqué sur les Blocs (PR 4, #3959)** : pas de table de liens, pas de migration prévue ; tout se lit dans le texte de la ligne (`citedAssessments`). La citation `[[assessment:<id de l'évaluation>|…]]` existe déjà (vue `resources` sur `evaluations`).
- **Donné** à l'élève = une assignation du contrôle à la classe de la ligne ou à son nom (lue sous sa RLS), contrôle publié ou archivé (jamais brouillon). Lien : celui de « Mon travail » (`/automaths/test?assignment=…`, résultats s'il est fini et sans reprise) ; sinon texte + « Pas encore donné par ton professeur ».
- **Lien réparé** : la route élève statique de `assessment` (`registry.ts`) disparaît (elle était fausse) ; le lecteur ubumark reçoit les liens des contrôles cités par le contexte des liens internes, comme les Blocs.
- **« Ne fait que citer »** : `assessment` rejoint les types suivis. « Fait » d'un contrôle = au moins une tentative terminée (`test_sessions.completed_at`).
- **Une seule carte (Q29)** : une ligne qui ne fait que citer des contrôles, tous donnés à l'élève, ne fait pas de carte à part dans « Mon travail » (la carte du contrôle suffit). Une ligne mixte garde sa carte cochable.
- **Prof** : compte « fait » des lignes automatiques étendu aux contrôles ; éditeur : état de chaque contrôle cité (donné / pas encore donné + « Le donner à la classe » / brouillon → refus) ; API de lecture et `give-assessment` (assignation à la classe par `assignEvaluation`, idempotente).
- **Raccourci** : « Ajouter au cahier de texte » sur la page du contrôle (séance → ligne → assignation ; échec → retour arrière), comme `journal-add-blockly.ts`.

### PR 6 — fait (2026-12-13)

- **Code** : `journal-homework-assessments.ts` (élève : donné / fait / lien ; prof : état par classe, couples élève × contrôle faits, `giveAssessmentToClass`), `journal-add-assessment.ts` (raccourci), `student-inbox.ts` (une seule carte, `citedAssessments`), `countAutoDoneStudents` (contrôles), `homework-citations.ts` (`citedAssessments`, `assessment` suivi), `registry.ts` (lien élève par `assessmentLinks`, plus de route statique fausse) + contexte des liens internes, `HomeworkItemCard`, éditeur (`CitedAssessments`, `cited-assessments`, `give-assessment`), `AddAssessmentToJournalDialog` + `add-assessment`, bouton sur `EvaluationCard`.
- **Tests** : unitaires (`homework-citations`, `worksheet-line`, `student-inbox`, `journal-homework-assessments`, `HomeworkItemCard`, `registry`, API `cited-assessments` / `give-assessment`) ; intégration `mon-travail-controles` (17, sous RLS réelle ; mutation vérifiée : la suppression de la règle « une seule carte » et du compte « faits » fait tomber 3 tests).
- **Écarts au plan** :
  - `registry.ts` : la route élève est une **fonction** (`assessmentLinks` du lecteur, sinon `null`) et non `student: null` ; l'unique différence est que le test « route existe » du registre l'écarte (`NEEDS_READER_CONTEXT`), un test dédié couvre le lien. Effet identique : jamais de lien sans contexte.
  - « Donné » à l'élève : lu sous sa RLS (`evaluation_assignments`, contrôle publié ou archivé) ; la carte du contrôle de « Mon travail » ne montrant que les **publiés**, la suppression de la carte de la ligne (Q29) exige donné ET publié (`cardsShown`) : un contrôle donné puis archivé laisse la carte de la ligne.
  - Notification des élèves (comme `[id]/assign`) quand le contrôle vient d'être donné, depuis `give-assessment` et `add-assessment` ; aucune quand il l'était déjà.
  - Le raccourci vit sur la **carte** du contrôle (`EvaluationCard`, publié seulement), pas sur une page par contrôle (il n'y a que `edit` / `assign` / `results`). Un contrôle archivé n'a pas le bouton (il ne se donne plus) ; l'API accepte de citer un archivé déjà donné.
  - Mono-professeur : « autre professeur » = l'admin dans les tests ; sous RLS, le contrôle d'un autre est invisible (404 en pratique, 403 dans le code pour le cas visible).
  - Le prof lit les séances de ses élèves par `test_sessions_select_teacher` (migration `20260928140000`) : pas de migration.
- **Rouge avant vert** : le code a été écrit avant les tests (pas de preuve rouge d'origine) ; la sensibilité des tests d'intégration a été vérifiée par mutation du code.
- **Docs mises à jour** : `cours-et-chapitres.md`, `messagerie-et-moderation.md`, `ubumark.md`, `evaluations.md`.
- **Rendu vu à l'écran** (`pnpm voir`, décor fictif en base de dev, 2026-12-13) : éditeur du prof (« Pas encore donné à la classe » + « Le donner à la classe ») ; « Mon travail » de l'élève avant (deux lignes sans lien, « Pas encore donné par ton professeur ») et après assignation à la classe (ligne qui ne fait que citer disparue, carte du contrôle présente, ligne mixte avec lien et case « Fait ») ; 0 erreur de console.

### PR 6 — revues (2026-12-13)

- **`security-auditor`** : aucun bloquant ; accès conforme à la question validée. Non bloquants : retour arrière du raccourci non testé (→ corrigé, ci-dessous) ; le titre d'un contrôle non donné est dans le texte de la ligne (écrit par le prof, comme à la main) et le masque des sujets cachés ne retire que les fiches, pas les contrôles (déjà le cas sur `main` : à voir seulement si un « contrôle surprise » doit rester secret) ; le 403 dit qu'un contrôle existe (prof et admin seulement, sans effet en mono-prof).
- **`code-reviewer` (opus)** : aucun bloquant ni important. Mineurs : (1) **limite connue** : rien n'empêche en base deux assignations du même contrôle à la même classe (pas d'unicité sur `evaluation_assignments (evaluation_id, class_id)`, déjà vrai par `[id]/assign`) : deux clics rapprochés depuis deux onglets → deux cartes ; index unique = migration, à poser à David ; (2) **choix conforme au plan** : un contrôle donné à un élève par une AUTRE de ses classes reste « Pas encore donné » sur la ligne de la classe A ; (3) exception imprévue de l'assignation → pas de retour arrière → **corrigé** : `try/catch` dans `journal-add-assessment.ts`, même chemin que le refus ; 2 tests d'intégration (séance créée effacée ; séance existante, liste d'avant remise), rouges sans le correctif, verts avec (19/19).

### PR 7 (suite des contrôles) — décidé par David le 2026-12-13 (« je suis tes recos »)

- **(a) Unicité** : un même contrôle ne se donne qu'une fois à une classe, et qu'une fois à un élève : deux index uniques partiels sur `evaluation_assignments` (`(evaluation_id, class_id)` où classe, `(evaluation_id, student_id)` où élève). Additive ; prod : 0 assignation, 0 doublon ; base locale : 0 doublon. Question d'accès : personne ne gagne ni ne perd de lecture, seule une écriture en double est refusée. Doublon → `assignEvaluation` lève 409 « déjà donné » ; « Le donner à la classe » et le raccourci le prennent pour « déjà donné » (course entre deux onglets).
- **(b) Contrôle sans date limite** : la ligne qui ne fait que le citer **reste** dans « Mon travail » (sa date, le lien) ; elle ne s'efface derrière la carte du contrôle que si le contrôle a sa propre date limite (retouche de Q29).
- **(c) Contrôle surprise** : non, pas maintenant (le masque sert aux sujets sur papier ; un contrôle en ligne n'est visible qu'une fois donné).
- **(d) Type suivant** : les exercices, après cette PR.

### PR 7 — fait (2026-12-13)

- Migration `20261213203607_evaluation_assignments_unicite.sql` (deux index uniques partiels, rollback en commentaire) ; `assignEvaluation` : 23505 → 409 « Ce contrôle est déjà donné à cette classe ou à cet élève » ; `giveAssessmentToClass` : 409 → `created: false`. La page d'assignation montre déjà les classes données (`is_assigned`) : le 409 n'arrive que par une course.
- `readStudentHomeworkAssessments` lit `deadline` ; `cardsShown` exige publié ET daté.
- Tests : 3 unitaires et 4 d'intégration, rouges avant (les 3 d'unicité rouges sans la migration), verts après ; intégration `mon-travail-controles` 23/23.
- Docs : `evaluations.md`, `messagerie-et-moderation.md`, `cours-et-chapitres.md`, `base-de-donnees.md`.
- Revues (`code-reviewer` sonnet, `security-auditor`) : aucun bloquant ; migration sans risque en prod (0 ligne), 409 sans oracle (propriétaire et admin seuls), `deadline` déjà lisible par l'élève. Mineurs faits : message du 409 « rien n'a été enregistré, recharge la page » (un seul INSERT : une cible en double refuse tout) ; trace `warn` du doublon ; la page d'assignation recharge ses données après un échec.

### PR 8 (exercices) — phase 0 (posée le 2026-12-13)

**Faits vérifiés** :

- Un exercice (`exercises`, dernière version hors fiche, ADR 0044) s'ouvre à l'élève s'il est **public**, **donné** (`exercise_assignments` active, posée par l'auteur, à l'élève ou à une classe dont il est membre actif) ou **dans une fiche qui lui est ouverte**. Page élève : `/dashboard/student/exercises/<id>`, avec « Afficher la solution » **toujours disponible** et un bouton « Marquer comme complété » (`exercise_completions.completed_at`) : le seul « fait » d'un exercice est **déclaré par l'élève**.
- Aujourd'hui un exercice donné, **à la classe comme à l'élève**, entre dans « Mon travail » (`fetchExerciseItems`, échéance `optional_deadline`, la même page d'assignation pour les deux, « Assigner à N classe(s) » avec date facultative).
- Il se cite déjà dans le cahier (`[[exercise:<id>|…]]`, lien élève `/dashboard/student/exercises/<id>`) mais n'est pas suivi (pas de « fait », pas d'accès donné par la ligne).
- **Défaut** : un exercice **publié dans un chapitre** y a un lien pour l'élève, mais la publication n'ouvre rien (`student_has_exercise_access` ignore les chapitres) → « Accès refusé » sauf exercice public ou déjà donné.
- Le prof lit déjà les « complété » de ses élèves (`exercise_completions_select_teacher`) : pas de migration prévue.
- Prod : 456 exercices (11 publics), **0 affectation, 0 « complété », 0 ligne de chapitre, 0 citation** : aucune transition à prévoir.

**Comportements proposés** (calqués sur les Blocs, PR 4 et 5) :

1. **Citer** : une ligne du cahier qui cite un exercice le suit ; carte dans « Mon travail » avec lien s'il est ouvert à l'élève, sinon texte + « Pas encore ouvert par ton professeur ».
2. **« Fait »** : ligne qui ne fait que citer (exercices, fiches, Blocs, contrôles) → « fait » quand l'élève a marqué chaque exercice « complété » ; ligne mixte → sa coche.
3. **Éditeur du cahier** : sous la ligne, état de chaque exercice cité (ouvert / pas encore ouvert + « L'ouvrir à la classe ») ; compte « fait » de la ligne pour le prof.
4. **Raccourci** « Ajouter au cahier de texte » sur la page de l'exercice ; la page d'assignation ne garde que « Donner à des élèves choisis » (avec date).
5. **Publier dans un chapitre** = ouvrir à la classe (affectation sans date) ; dépublier ne ferme pas (« Retirer » sur la page d'assignation).
6. **Limites** : exercice public d'un autre (admin) → déjà ouvert à tous, pas de bouton ; exercice d'un autre non public → ne se cite pas (absent du catalogue).

**Questions** (message à David du 2026-12-13) : Q34 « fait » = « complété » déclaré par l'élève ; Q35 ouvrir à la classe = affectation à la classe sans date, même pour son exercice public ; Q36 l'affectation à une classe quitte « Mon travail » (comme fiches et Blocs, pas comme les contrôles) ; Q37 publier dans un chapitre = ouvrir, dans cette PR (corrige le lien refusé) ; Q38 question d'accès.

**Validé par David (2026-12-14, « oui »)** : comportements 1–6 ; Q34 → « fait » = « complété » déclaré par l'élève, ligne mixte = coche ; Q35 → « L'ouvrir à la classe » = affectation à la classe sans date, même pour son exercice public ; Q36 → l'affectation à une classe quitte « Mon travail » ; Q37 → publier dans un chapitre = ouvrir, dans cette PR, dépublier ne ferme pas ; Q38 → question d'accès validée (élèves actifs de la classe : énoncé et solution des exercices ouverts par une ligne ou un chapitre ; le prof lit un nombre de plus par ligne ; personne d'autre).

### PR 8 — plan technique (2026-12-14, choix de Claude dans le cadre validé)

- **Calqué sur les Blocs (PR 4 et 5)** : pas de table de liens ni de migration ; tout se lit dans le texte de la ligne (`citedExercises`). Les index uniques `(exercice, classe)` et `(exercice, élève)` existent déjà sur `exercise_assignments`.
- **Ouvert** à l'élève = ce que dit `student_has_exercise_access(exercice, élève)` (public, ou affectation active posée par l'auteur, à lui ou à une de ses classes actives), appelée sous sa session : le lien de la carte ne ment jamais.
- **« Ouvrir à la classe »** (`openExerciseToClass`) : exercice du prof (sinon 404) ; affectation de classe existante active → rien ; inactive → réactivée ; absente → créée sans date. Exercice public d'un autre : état « public », pas de bouton.
- **« Fait »** : `exercise_completions.completed_at` non nul (l'élève peut le défaire : la ligne redevient « à faire »). `exercise` rejoint les types suivis de `isCitationOnly`.
- **« Mon travail »** : `fetchExerciseItems` ne garde que les affectations à l'élève (Q36) ; une ligne qui ne fait que citer des contrôles ET des exercices garde sa carte.
- **Prof** : compte « fait » des lignes automatiques étendu aux exercices ; éditeur : `CitedExercises` + API `cited-exercises` et `open-exercise`.
- **Raccourci** : « Ajouter au cahier de texte » sur la page de l'exercice (`journal-add-exercise.ts`, séance → ligne → ouverture, retour arrière sur échec) ; page d'assignation : onglet « Classes » retiré, « Donner à des élèves choisis » seul.
- **Chapitre** : `setContentPublication` ouvre l'exercice à la classe avant `published_at` (exercice d'un autre non public → refus ; public d'un autre → rien à ouvrir).

### PR 8 — fait (2026-12-14)

- **Code** : `journal-homework-exercises.ts` (élève : ouvert selon `student_has_exercise_access`, « complété », lien ; prof : état par classe, couples élève × exercice complétés, `openExerciseToClass`), `journal-add-exercise.ts` (raccourci), `student-inbox.ts` (affectations `student` seules, Q36 ; lignes qui citent un exercice), `countAutoDoneStudents` (exercices), `homework-citations.ts` (`citedExercises`, `exercise` suivi), `worksheet-line.ts` (`exerciseLineContent`), `registry.ts` + contexte des liens (`exerciseLinks`), `HomeworkItemCard`, éditeur (`CitedExercises`, API `cited-exercises` / `open-exercise`), `AddExerciseToJournalDialog` + API `add-exercise`, bouton sur la page de l'exercice, page « Donner » sans onglet « Classes », `chapters-publication.ts` (`openChapterExerciseRow`, `ChapterExerciseOpenError`), « Publier et ouvrir » (`PublicationToggle`). `readStudentExerciseAccess` (lève sur panne) à côté de `studentHasAccess`.
- **Tests** : unitaires (`homework-citations`, `worksheet-line`, `registry`, `student-inbox`, `chapters-publication`, `HomeworkItemCard`, API `cited-exercises` / `open-exercise`) ; intégration `mon-travail-exercices` (19, sous RLS réelle). Code écrit avant les tests : sensibilité vérifiée par mutation (exercice retiré des types suivis, ouverture à la publication coupée, filtre `student` de « Mon travail » retiré, compte du prof sans les exercices : 7 tests tombent, 1 pour le compte seul).
- **Écarts au plan** : aucun. Le titre d'un exercice cité reste dans le texte de la ligne (écrit par le prof), comme pour les autres types.
- **Rendu vu à l'écran** (`pnpm voir`, Chromium, décor fictif en base de dev : exercices « Fractions (essai) ouvert » `e8e80000-…-0000000000e1` donné à 1SPE 1 et « Équations (essai) pas ouvert » `…e2`, séance du 2026-12-14) : « Mon travail » d'Élève 01 (ligne sans lien + « Pas encore ouvert par ton professeur » ; ligne mixte avec lien, « Exercice fait » et case) ; éditeur du prof (« Ouvert à la classe », « Pas encore ouvert à la classe » + bouton, compte « 1 / 6 ») ; page de l'exercice (« Ajouter au cahier de texte », « Donner à des élèves ») ; page « Donner » (élèves seulement). 0 erreur de console. Clic sur « L'ouvrir à la classe » non joué à l'écran (API et fonction couvertes par les tests).
- **Défaut vu, d'avant cette PR (hors périmètre)** : la page « Donner » d'un exercice affiche « 0/N terminé » même quand des élèves l'ont complété : `get_assignment_completion_stats` compte les `exercise_completions` par `assignment_id`, que `markExerciseAsComplete` laisse toujours vide. Prod : 0 affectation, invisible aujourd'hui.

### PR 8 — audit de sécurité (2026-12-14)

- **Aucun bloquant ; question d'accès respectée** (élèves actifs : exercices du prof ouverts par une ligne ou un chapitre ; prof : un nombre par ligne ; personne d'autre ; personne ne perd d'accès). Exercice privé d'un autre : la garde serveur refuse (404) et une affectation posée hors auteur n'ouvre rien (`student_has_exercise_access`). `ilike` sur un UUID validé : pas d'injection. Même 404 pour privé et inexistant.
- **Corrigé — 1** : affectation de la classe posée par un autre compte (admin), invisible au prof : l'insertion butait sur l'index unique et répondait « ouvert » à tort. Sur 23505, `openExerciseToClass` relit l'affectation active ; invisible → 500. Test d'intégration ajouté (20/20).
- **Notés, voulus** : dépublier ne ferme rien (Q37) ; publier une ligne d'un chapitre non visible ouvre déjà l'exercice (comme les Blocs) ; les affectations de classe ne font plus de carte, l'accès reste (prod : 0 affectation).

### PR 8 — revue de code (2026-12-14, `code-reviewer` opus)

- Aucun bloquant. **Corrigé — important** : rouvrir une affectation de classe désactivée gardait sa vieille date et ses notes (contraire à Q35) ; la réactivation les remet à vide. Décor du test à la forme réelle (date passée + notes), rouge sans le correctif, vert avec.
- **Corrigés — mineurs** : publier refusé (exercice privé d'un autre, classe inactive) dit le motif ; test de carte « ligne mixte » cite bien deux exercices.
- **Notés sans action** : un appel `student_has_exercise_access` par exercice cité (N allers-retours, même repli que les Blocs) ; retour arrière du raccourci non testé (comme les Blocs).
- **Défauts d'avant, à inscrire au registre des écarts** : (a) deux raccourcis simultanés sur la même séance : `writeList` réécrit la liste lue avant, la ligne du premier disparaît (code commun fiches / Blocs / contrôles / exercices) ; (b) `exercise_completions` sans unicité `(exercise_id, student_id)` et `markExerciseAsComplete` lit puis insère : un doublon né d'une course ferait échouer les marquages suivants (`maybeSingle`) ; (c) le compteur « terminé » de la page « Donner » (cf. « PR 8 — fait »). → **Inscrits le 2026-12-14 : L192, L193, V285.**

### PR 9 (exercices Python) — phase 0 (posée le 2026-12-14)

**Faits vérifiés** :

- Un exercice Python (`python_exercises`) s'ouvre à l'élève s'il est **public** (tout le monde, même sans compte) ou **donné** (`python_exercise_assignments`, à une classe dont il est membre actif ou à lui). Page : `/python-exercises/<id>`.
- Il se **cite déjà** dans le cahier (`python_exercise` est au catalogue, 36 lignes en prod) mais n'est pas suivi.
- L'élève peut **rendre un essai sur un exercice public sans affectation** (`python_exercise_submissions_insert_public`, `assignment_id` vide) : contrairement aux Blocs, le « fait » marche sans rien ouvrir. Chaque essai porte `is_correct`.
- **Aucun écran ne donne un exercice Python** : l'API `POST /api/python-exercises/<id>/assign` existe (classe ou élève, date, nombre d'essais), aucune page ne l'appelle. Pas d'index unique `(exercice, classe)` ni `(exercice, élève)`, pas de colonne « active » (retirer = effacer la ligne).
- « Mon travail » montre aujourd'hui les affectations Python, à la classe comme à l'élève, et les dit « faites » dès **un essai quelconque**, réussi ou non.
- Pas de type Python dans les chapitres (`ChapterContentType`).
- Prod : **36 exercices, tous publics**, tous d'un prof ; 0 affectation, 0 essai, 0 citation : aucune transition à prévoir.

**Comportements proposés** (calqués sur Blocs et exercices) :

1. **Citer** : une ligne qui cite un exercice Python le suit ; carte dans « Mon travail » avec lien.
2. **« Fait »** = un essai **réussi** (`is_correct`), acquis pour de bon ; ligne qui ne fait que citer des contenus suivis → « fait » quand tous le sont ; ligne mixte → sa coche.
3. **Éditeur du cahier** : compte « fait » de la ligne pour le prof, comme les autres types.
4. **Raccourci** « Ajouter au cahier de texte » sur la page de l'exercice.
5. **« Mon travail »** : « fait » d'une affectation = essai réussi (au lieu d'un essai quelconque) ; l'affectation à une classe quitte « Mon travail » (comme Q36).
6. **Hors de cette PR** : « Donner à des élèves choisis » (aucun écran aujourd'hui) et chapitres (table neuve).

**Questions** (message à David du 2026-12-14) : Q39 « fait » = essai réussi ; Q40 exercice Python privé cité (aucun en prod) ; Q41 « Donner » et chapitres hors de cette PR ; Q42 question d'accès.

**Validé par David (2026-12-14, « je suis tes recos »)** : comportements 1–6 ; Q39 → A, « fait » = un essai réussi, acquis pour de bon (« Mon travail » corrigé de même pour les affectations) ; Q40 → A, exercice privé cité = titre + « Pas encore ouvert par ton professeur », pas de bouton ni de migration ; Q41 → A, « Donner à des élèves choisis » et chapitres hors de la PR ; Q42 → question d'accès validée (personne ne lit rien de neuf ; le prof lit un nombre de plus par ligne).

### PR 9 — fait (2026-12-14)

- **Code** : `journal-homework-python.ts` (élève : ouvert = exercice lisible sous sa RLS, réussi = essai `is_correct`, lien ; prof : `readSolvedPythonPairs`), `journal-add-python.ts` + API `add-python-exercise` + `AddPythonExerciseToJournalDialog` (bouton sur `/python-exercises/<id>` pour tout prof ; dialogue qui prévient si l'exercice n'est ni public ni donné à la classe), `homework-citations.ts` (`citedPythonExercises`, `python_exercise` suivi), `worksheet-line.ts` (`pythonExerciseLineContent`), `registry.ts` + contexte des liens (`pythonLinks`), `HomeworkItemCard` (« Exercice Python réussi », « Pas encore ouvert »), `student-inbox.ts` (lignes qui citent Python ; `fetchPythonItems` : affectations à son nom seules, « fait » = premier essai réussi), `countAutoDoneStudents` (Python). Aucune migration.
- **Tests** : unitaires (`homework-citations`, `worksheet-line`, `registry`, `student-inbox`, `HomeworkItemCard`) ; intégration `mon-travail-python` (10, sous RLS réelle, dont un essai juste rendu par l'élève sans affectation). Code écrit avant les tests : sensibilité vérifiée par mutation (filtre `is_correct` retiré, affectations de classe remises dans « Mon travail » : 2 tests tombent).
- **Écarts au plan** : aucun.
- **Rendu vu à l'écran** (`pnpm voir`, Chromium, décor fictif en base de dev : séance du 2026-12-14 de 1SPE 1, ligne « Alerte chlore » (public) et ligne « Tri à bulles (essai) privé » `e9e90000-…-0000000000f2` + « à finir ») : « Mon travail » d'Élève 01 (ligne privée sans lien + « Pas encore ouvert par ton professeur » + case ; ligne publique avec lien, sans case, « à faire » après un essai faux, rangée dans « Fait cette semaine » après un essai juste) ; éditeur du prof (« 1 / 4 » sur la ligne automatique) ; page de l'exercice (bouton « Ajouter au cahier de texte »). 0 erreur de console. Dialogue du raccourci non ouvert à l'écran (module couvert par l'intégration).
- **Défaut vu, d'avant cette PR (hors périmètre)** : sur `/python-exercises/<id>`, le prof voit sous « Mes tentatives précédentes » les essais de ses élèves : `GET /api/python-exercises/<id>/my-submissions` ne filtre pas par `student_id` (la RLS du prof rend ceux de ses élèves).

### PR 9 — revues (2026-12-14)

- **`security-auditor` (opus)** : aucun bloquant, question d'accès respectée (le prof lit un nombre par ligne, déjà calculable ; l'élève, ses seuls essais et les exercices qu'il lit déjà). Noté : « fait » repose sur `is_correct`, que l'élève peut forger (faille connue, verdict serveur réservé au prof, `20260827120000`) ; titre d'un exercice privé cité lisible dans la ligne (voulu, Q40).
- **`code-reviewer` (opus)** : aucun bloquant. **Corrigés — mineurs** : lecture des essais réussis de l'élève paginée (plusieurs essais justes par exercice possibles) ; formulaire du raccourci → 404 pour un exercice illisible (au lieu de « pas ouvert »), test d'intégration ajouté.
- **CI** : la garde L42 (`erreurs-500.test.ts`) a pris pour une fuite le `json({…}, { status: 404 })` placé dans le `try` avant un `catch` qui journalise `e.message` (sa regex court jusqu'au `status: 500`) ; le 404 sorti du `try` (dd39c4d).

### PR 10 (séries) — phase 0 (posée le 2026-12-14)

Type choisi par Claude à la demande de David (« choisis pour moi ») : les séries sont le contenu que les élèves font le plus, et le site sait déjà mesurer leur avancement.

**Faits vérifiés** :

- Une série se **lance par son lien** (`/automaths/serie/<id>`, décision 17 de `cahier-de-texte`), ouverte à tous, même sans compte (`get_series_items_for_launch`) : **rien à ouvrir**, aucune question d'accès sur le contenu.
- Elle se **cite déjà** dans le cahier (`series` au catalogue des ressources) mais n'est pas suivie.
- Aucune trace d'une « partie de série » : les réponses (`skill_attempts`) portent le **modèle**, pas la série (`source` = `auto` ou `student_self`). L'avancement se lit par modèle, comme le bloc « Je vérifie que j'ai compris » (`series-mastery.ts`, `ChapterCheckBlock`) : « 3 / 5 modèles réussis », un modèle n'y étant réussi qu'après **deux jours** justes.
- Le prof lit déjà les réponses de ses élèves (`skill_attempts_select_teacher`) : compte « fait » possible sans migration.
- Prod : 946 séries, 116 publiées dans des chapitres, **0 ligne du cahier qui cite une série** : aucune transition.

**Comportements proposés** (calqués sur les types précédents) :

1. **Citer** : une ligne qui cite une série la suit ; carte dans « Mon travail » avec le lien de lancement et l'avancement « 2 / 5 modèles ».
2. **« Fait »** (Q43) : chaque modèle de la série a une réponse juste **depuis le jour de la séance** ; ligne qui ne fait que citer → automatique ; ligne mixte → coche.
3. **Éditeur du cahier** : compte « fait » de la ligne pour le prof.
4. **Raccourci** « Ajouter au cahier de texte » sur la page de la série (prof).
5. **Chapitre** : rien ne change (publier = ranger ; la série se lance déjà par son lien).
6. **Limites** : série modifiée après la citation → on juge sa composition du jour ; série supprimée → titre + « Série introuvable », coche pour s'en sortir.

**Questions** (message à David du 2026-12-14) : Q43 règle du « fait » ; Q44 réponse juste donnée ailleurs (révision, autre série) compte-t-elle ; Q45 question d'accès.

**Validé par David (2026-12-14, « je valide »)** : comportements 1–6 ; Q43 → A, « fait » = chaque modèle réussi au moins une fois depuis le jour de la séance (pas la règle des deux jours du chapitre) ; Q44 → une réponse juste donnée ailleurs compte ; Q45 → question d'accès validée (personne ne lit rien de neuf ; le prof lit un nombre de plus par ligne).

### PR 10 — fait (2026-12-14)

- **Code** : `journal-homework-series.ts` (`seriesProgress` pure, jour de Paris ; `readSeriesTemplates` par `get_series_items_for_launch` ; `readStudentHomeworkSeries` ; `readSeriesDoneStudents` pour le prof), `journal-add-series.ts` + API `add-series` + `AddSeriesToJournalDialog` (bouton sur la page de modification de **sa** série), `homework-citations.ts` (`citedSeries`, `series` suivi), `worksheet-line.ts` (`seriesLineContent`), `student-inbox.ts` (`citedSeries` ; série introuvable → `automatic` faux, la case revient), `countAutoDoneStudents` (séries ; ligne d'une série introuvable absente → coches), `HomeworkItemCard` (« k / n modèles réussis », « Série faite », « Série introuvable »). Aucune migration.
- **Tests** : unitaires (`journal-homework-series`, `homework-citations`, `worksheet-line`, `HomeworkItemCard`) ; intégration `mon-travail-series` (11, sous RLS réelle). Sensibilité par mutation : `series` retiré des types suivis → 4 tests tombent ; filtre du jour de Paris retiré → le test unitaire de la frontière tombe.
- **Rendu vu à l'écran** (`pnpm voir`, Chromium, décor fictif en base de dev : séance du 2026-12-14 de 1SPE 1, lignes `e5e50000-…-0000000000a1` (série « Croissance exponentielle (essai) », 3 modèles) et `…a2` (série effacée `…ff`), réponses justes d'Élève 01) : « Mon travail » (« 1 / 3 modèles réussis », puis rangée dans « Fait cette semaine » ; « Série introuvable » + case) ; cahier du prof (« 1 / 4 » sur la ligne de la série, « 0 / 4 » de coches sur la série effacée) ; page de la série (bouton « Ajouter au cahier de texte »). 0 erreur de console. Dialogue non ouvert à l'écran (module couvert par l'intégration).
- **`security-auditor` (opus)** : aucun bloquant, rien à corriger ; question d'accès tenue.
- **`code-reviewer` (opus)** : aucun bloquant ni important. **Corrigés — mineurs** : libellé de la carte « k / n modèles faits » (pas « réussis » : Mon cours appelle « réussi » un modèle juste deux jours) ; test d'une ligne qui cite deux séries dont une effacée ; nom du test « point 1 ». **Notés sans action** : `series` devient un type suivi, une ligne qui ne cite que des séries passe automatique (prod : 0 ligne de ce genre, rien ne bascule) ; série gardée dont un modèle serait retiré : automatique mais jamais faisable, pas « introuvable » (cas exotique, à traiter sur cas réel) ; pas de test de panne de la RPC (même repli que les autres types).

### PR 11 (carnets, constructions, documents) — phase 0 (posée le 2026-12-14)

**Faits vérifiés** (code + prod en lecture seule) :

- **Carnets Python** (`python_notebooks`) : l'élève n'en lit un que s'il est **donné à sa classe** (`is_notebook_assigned_to_student`) ; un carnet « public » n'est lisible que des profs. « Fait » mesurable (`python_notebook_checkpoint_runs.succeeded_at` par cellule de contrôle). Prod : **2 carnets, 0 public, 0 donné, 0 essai, 0 citation**. Le suivre exigerait une migration (la ligne doit ouvrir le carnet, Q7).
- **Constructions** (`constructions`) : page ouverte à tous (`/constructions/<id>`), brouillon → 404 ; aucune trace de l'élève (rien qui dise « vue » ou « faite »). Prod : 92, dont 86 publiques ; 0 citation. Aujourd'hui une ligne qui la cite n'est pas automatique (type non suivi) : elle arrive déjà dans « Mon travail » avec la **coche** de l'élève et le lien.
- **Documents** : le type `document` citable = les documents de l'assistant (`rag_documents`), **sans page** (référence inerte). Prod : **0**. Les documents de chapitre (`chapter_documents`, 45 dont 18 publiés, PDF / Drive) **ne se citent pas** du tout.
- Prod : 2 lignes du cahier en tout ; aucune ne cite ces trois types : aucune transition.

**Proposition** (cas réels d'abord) :

1. **Constructions** : rien à suivre (aucune trace) ; la coche de l'élève reste la règle. Seul ajout possible : le raccourci « Ajouter au cahier de texte » sur la page d'une construction (prof). Brouillon cité → titre sans lien, comme un exercice Python privé.
2. **Carnets** : reportés (aucun en usage, migration d'accès sans cas réel).
3. **Documents de l'assistant** : rien (aucun, pas de page).

**Questions** (message à David du 2026-12-14) : Q46 raccourci sur les constructions, ou clore les types ici ; Q47 carnets reportés ; Q48 citer les documents de chapitre (PDF) dans le cahier, sujet neuf ; libellé « modèles faits » (PR 10) toujours en attente.

**Validé par David (2026-12-14, « je valide »)** : Q46 → A ; Q47 → carnets reportés ; libellé « k / n modèles faits » (PR 10) gardé. Q48 (citer les documents de chapitre) sans recommandation → **laissée de côté, à reposer** (rien ne change).

### PR 11 (constructions) — comportements

1. **Raccourci** « Ajouter au cahier de texte » sur `/constructions/<id>`, pour le prof (`canAuthor`), même dialogue que les autres types (classe, séance du jour, échéance, texte en plus, lignes qui citent déjà). Construction en **brouillon** : permis, le dialogue prévient « les élèves ne la verront qu'une fois publiée ».
2. **« Mon travail »** : la ligne garde la **coche** de l'élève (construction non suivie : aucune trace de l'élève). Construction publiée → lien ; brouillon ou effacée → titre sans lien + « Pas encore disponible ».
3. **Cahier du prof** : rien de neuf (compte des coches, comme une ligne en texte libre).
4. **Question d'accès** : personne ne lit rien de neuf (l'élève passe par `get_public_construction`, qui ne rend que les publiées) ; aucune migration.

### PR 11 — fait (2026-12-14)

- **Code** : `journal-add-construction.ts` + API `add-construction` + `AddConstructionToJournalDialog` (bouton sur `/constructions/<id>` sous `canAuthor` ; brouillon → avertissement), `journal-homework-constructions.ts` (élève : `get_public_constructions`, une lecture), `homework-citations.ts` (`citedConstructions`, hors `TRACKED_KINDS`), `worksheet-line.ts` (`constructionLineContent`), `registry.ts` + contexte des liens (`constructionLinks`, passé aussi par `InternalLink`), `student-inbox.ts`, `HomeworkItemCard` (« Pas encore disponible »). Aucune migration.
- **Tests** : unitaires (`homework-citations`, `worksheet-line`, `registry`, `student-inbox`, `HomeworkItemCard`) ; intégration `mon-travail-constructions` (8, RLS réelle).
- **Rendu vu à l'écran** (`pnpm voir`, Chromium, décor ci-dessus) : « Mon travail » d'Élève 01 (publiée = lien + case ; brouillon = titre inerte + « Pas encore disponible » + case) ; page d'un brouillon côté prof (bouton aligné avec Modifier / Supprimer après retouche : il faisait passer « Supprimer » à la ligne). 0 erreur de console. Dialogue non ouvert à l'écran (module couvert par l'intégration).
- **`security-auditor` (opus)** : aucun finding bloquant ; noté faible : ailleurs que dans « Mon travail », un brouillon cité garde un lien qui mène à une 404 (rien de révélé de plus que la ligne).
- **`code-reviewer`** : aucun bloquant ni important. **Corrigés — mineurs** : le test « ne lit pas les constructions » vérifie l'absence d'appel ; test « classe d'un autre » renommé « classe inexistante » (mono-professeur) ; le brouillon vérifie le texte de la ligne écrite. **Notés** : repli en panne de lecture = lien générique (comme Python), réalignement prettier d'un tableau de `cours-et-chapitres.md`.

### PR 11 — mergée (#4073, 2026-12-14)

## Clôture (2026-12-14)

- Chantier clos par David (« je valide »), après #4073. Le durable est déjà dans `docs/systeme/` (mis à jour PR par PR) et dans l'ADR 0053.
- **Futur chantier IMPORTANT** (David : « important à faire ») : **citer les documents de chapitre (PDF, Drive) dans le cahier de texte**. `chapter_documents` (45 en prod, 18 publiés) n'est pas au catalogue des ressources ; le type `document` citable = `rag_documents` (0, sans page). À faire : type au catalogue (migration de la vue de recherche), adresse (stockage ou Drive), question d'accès (une ligne qui cite un document non publié l'ouvre-t-elle ? règle Q7), coche de l'élève, raccourci sur le document. Modèle : PR 11 (constructions).
- Reportés aussi : carnets Python (2 en prod, aucun donné ni ouvert ; suivre exigerait une migration d'accès).
