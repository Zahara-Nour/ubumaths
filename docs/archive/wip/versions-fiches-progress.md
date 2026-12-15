# Chantier `versions-fiches` — historique d'une fiche et déclinaisons pour le travail différencié

## Reprendre ici

_Mis à jour le 2026-12-05 : **chantier clos** (David, « on clôture »)._

- **État** : découpage entier mergé (1a #3636, 1b #3638, 1c #3641, 2a #3644, correctif #3645,
  2b-1 #3647, 2b-2 #3654, 2c-1 #3656, 2c-2 #3659). Code de la 2b-2, 2c-1 et 2c-2 sur `main` ; en
  prod au prochain `deploy:prod` (sur demande de David).
- **Versé** : `docs/systeme/fiches-et-pdf.md` (versions, déclinaisons, affectations, ancien membre),
  `docs/systeme/base-de-donnees*.md` (tables), `CONTEXT.md` (Version de fiche, Déclinaison),
  ADR 0050 ; pièges des déclencheurs différés et du `and` PL/pgSQL dans
  `docs/pratiques/base-de-donnees.md`.
- **Reste, hors chantier** : L145 et L146 au registre des écarts (`docs/wip/ecarts-lots.md`).
- **Worktree / branche** : aucun.

## Origine

Demande de David le 2026-12-03, après lecture du chantier `versions-exercices` (ADR 0044) : celui-ci
ne versionne que les **exercices**, alors que David voulait aussi des versions de **fiche** pour
deux besoins. L'ADR 0044 avait écarté « des versions côte à côte pour des situations différentes »
(« David veut un historique ») : cadrage incomplet, rouvert ici.

1. **Historique** : une fiche distribuée sur papier doit rester identique en ligne pour cette classe,
   pendant que David prépare une version corrigée (coquilles, reformulations, exercices ajoutés,
   retirés, modifiés) pour la prochaine classe.
2. **Travail différencié** : des déclinaisons de la même fiche pour des groupes d'élèves, qui
   diffèrent par la **composition** (quels exercices), pas par l'exercice lui-même (le niveau de
   guidage, choisi à l'affectation, le fait déjà). Exemple : plus d'exercices pour les élèves
   autonomes « qui ont besoin d'être nourris ».

## Décisions de David (2026-12-03)

- **D1** Une coquille se corrige **sur place** dans la version distribuée : la référence en ligne
  est la version corrigée. Seule une vraie retouche passe par « Nouvelle version » (même règle que
  l'ADR 0044, point 3).
- **D2** Une affectation en cours **peut passer** à une version plus récente de la fiche (avec
  confirmation).
- **D3** Les **groupes d'élèves** dans une classe : **autre chantier**. Ici, une déclinaison
  s'affecte à une classe ou à des élèves nommés (`worksheet_assignment_students`, existe déjà).
- **D4** Déclinaisons = **une seule fiche** (option B), pas des fiches sœurs : un tronc commun,
  des exercices réservés à certaines déclinaisons, un historique commun.
- **D5** _(remplacée par D8)_ Numérotation **commune** : les exercices réservés à une déclinaison vont dans une section
  « Pour aller plus loin » à part ; les numéros du tronc commun sont les mêmes pour tous
  (correction collective au tableau).
- **D6** Le nom d'une déclinaison n'est **jamais visible par l'élève** (ni écran, ni PDF).
- **D7** Total de points imprimé (évaluations) : **le total des exercices de la déclinaison**,
  calculé ; un total fixé à la main pour la fiche reste prioritaire.

## Phase 0 — comportements attendus (à valider)

### A. Historique d'une fiche

Nominal

- A1. Toute fiche existante devient sa **v1** ; toute affectation existante pointe vers la v1. Rien
  ne change à l'écran.
- A2. « Nouvelle version » (avec une note facultative : « v2 : exercice 4 retiré après la 2de 3 »)
  recopie la **dernière** version : sections, exercices et leur ordre, version de chaque exercice,
  points, consignes, déclinaisons. On modifie la copie ; l'ancienne ne bouge pas.
- A3. Une **affectation pointe vers une version** de la fiche. Les élèves de la 2de 3, affectés en
  v1, voient la v1 (écran et PDF) même quand la v2 existe.
- A4. Une nouvelle affectation prend la **dernière** version par défaut ; un menu en choisit une
  autre (voir Q1).
- A5. Corriger une coquille dans une version (titre, consigne, points, ordre…) la corrige **sur
  place** pour toutes ses affectations (D1). Une coquille dans le **texte d'un exercice** se corrige
  dans l'exercice, comme aujourd'hui (ADR 0044).
- A6. Dans l'éditeur de fiche : un menu des versions (numéro, note, date, nombre d'affectations) ;
  on édite la version choisie ; un bandeau dit quelles affectations l'utilisent.
- A7. Dans la liste des affectations, chaque affectation dit sa version (« v1 · une version plus
  récente existe (v2) ») avec « Passer à la v2 » ; confirmation : « N élèves verront la nouvelle
  composition à leur prochaine ouverture » (D2).

Limites

- A8. Une fiche qui n'a jamais eu qu'une version n'affiche ni menu ni numéro (comme les exercices).
- A9. Dupliquer une fiche donne une fiche neuve en v1, à partir de la version affichée.
- A10. Passer une affectation de la v1 à la v2 quand un exercice de la v1 n'existe plus en v2 : ce
  qui était attaché à cet exercice dans l'affectation (correction visible par exercice, signalements
  d'erreur) reste lisible par le prof dans l'historique, mais l'élève ne voit plus l'exercice
  (voir Q2).
- A11. Une version utilisée par une affectation **ne se supprime pas** ; le refus nomme les
  affectations. La seule version d'une fiche ne se supprime pas.
- A12. La copie de l'élève (valeurs tirées, ordre mélangé) reste la même pour un exercice qui
  existe dans les deux versions quand l'affectation change de version.

Erreurs

- A13. Choisir pour une affectation la version d'une autre fiche, ou une version supprimée → refus
  (400).
- A14. Seul l'auteur de la fiche crée, modifie, supprime une version ou change la version d'une
  affectation.

### B. Déclinaisons

Nominal

- B1. Une fiche sans déclinaison marche exactement comme aujourd'hui.
- B2. « Ajouter une déclinaison » (nom choisi par le prof : « Autonomes », « Soutien »…) ; à la
  création, elle contient tous les exercices.
- B3. Chaque exercice est **dans toutes les déclinaisons** par défaut ; une pastille sur l'exercice
  permet de le réserver à certaines (cases à cocher).
- B4. _(Réécrit, D8.)_ Les exercices de la déclinaison principale sont numérotés 1, 2, 3… partout
  (trous dans une déclinaison qui en retire) ; un exercice en plus se place où le prof veut et
  s'écrit **3+**, **3++**… d'après l'exercice principal qui le précède ; il ne peut pas être le
  premier de la fiche.
- B5. Une affectation choisit **version puis déclinaison**, pour une classe ou des élèves nommés.
  Deux affectations le même jour, une par déclinaison, c'est le cas normal.
- B6. Aperçu, corrigé et PDF se font **par déclinaison** ; le prof choisit la déclinaison à
  regarder.
- B7. Les déclinaisons appartiennent à la fiche ; ce qu'elles contiennent appartient à chaque
  version (une v2 peut ajouter un exercice aux seuls « Autonomes »).
- B8. Total de points imprimé = total des exercices de la déclinaison, sauf total fixé à la main
  (D7).

Limites

- B9. Le nom de la déclinaison n'apparaît **jamais** pour l'élève (D6) : ni titre, ni PDF, ni
  adresse, ni réponse d'API.
- B10. Un élève ne reçoit **que** les exercices de sa déclinaison : un élève « Soutien » ne peut pas
  lire, même par l'API, les exercices réservés aux « Autonomes ».
- B11. Supprimer une déclinaison utilisée par une affectation → refus, qui nomme les affectations.
- B12. Un exercice décoché de toutes les déclinaisons → refus (« un exercice doit être dans au
  moins une déclinaison ; retirez-le de la fiche »).
- B13. Une affectation peut changer de déclinaison (même confirmation que A7).

Erreurs

- B14. Déclinaison d'une autre fiche → refus (400).
- B15. Nom vide, ou déjà pris dans la fiche → refus avec message.

## Questions ouvertes

- **Q1** Pendant que tu prépares la v2, tu affectes la fiche demain à une autre classe : elle doit
  prendre la v2 inachevée ? Reco : une version neuve est **en préparation** tant que tu ne l'as pas
  marquée « prête » ; une affectation prend la dernière version **prête** par défaut.
- **Q2** Affectation passée de v1 à v2 alors que des élèves avaient signalé une erreur sur un
  exercice retiré en v2 : reco A10 (le prof garde le signalement, l'élève ne voit plus l'exercice).
- **Q3** Une déclinaison peut-elle **changer l'ordre** des exercices du tronc commun ? Reco : non,
  le tronc commun a un ordre unique (D5) ; seuls les exercices « Pour aller plus loin » diffèrent.
- **Q4** Question d'accès (avant tout SQL) : **qui pourra lire quoi qu'il ne pouvait pas lire
  avant ?** Reco : personne. Un élève lit la version et la déclinaison de **son** affectation et
  rien d'autre ; aujourd'hui il lit toute la fiche, donc l'élève **perd** la lecture des exercices
  des autres déclinaisons (B10), et rien d'autre ne change.

## Validation (2026-12-03)

David : « je valide ». Q1 (version « en préparation » / « prête »), Q2 (l'élève ne voit plus
l'exercice retiré, le prof garde le signalement), Q4 (personne ne gagne de lecture, l'élève perd
celle des autres déclinaisons) : recos retenues. Q3 : l'ordre du tronc commun est le même pour
tous, mais David demande comment numéroter une évaluation dont une déclinaison a **moins**
d'exercices (élèves en difficulté) : D5 ne prévoyait que des exercices **en plus**.

- **Q5** Numérotation d'une déclinaison qui retire des exercices du tronc commun. Des numéros
  communs laisseraient des trous (1, 2, 3, 5) qui disent à l'élève qu'il a une fiche réduite,
  contre l'esprit de D6. Reco : **numérotation continue dans chaque déclinaison** (1 à N, tronc
  commun d'abord, puis « Pour aller plus loin ») ; quand une déclinaison ne fait qu'ajouter, les
  numéros du tronc commun restent ceux de tous (D5 tenu) ; le corrigé du prof donne la
  correspondance (« Soutien 4 = Standard 5 ») pour la correction collective.

- **Q5 tranchée** (David, 2026-12-03) : **numéros communs, trous acceptés** (1, 2, 3, 5) ; « les
  élèves qui ont une évaluation aménagée le savent ». D5 vaut donc dans tous les cas ; la reco de
  renumérotation continue est écartée.

- **D8** (David, 2026-12-03) : pas de section « Pour aller plus loin » imposée, un exercice en plus
  se place où le prof veut ; numérotation **3+, 3++…** (préférée à « bis », à « Défi 1 » et à un
  numéro unique avec trous chez le groupe principal). Règle écrite dans l'ADR 0050 point 10 :
  la déclinaison principale fixe les numéros.

- **D8 validée** (David, 2026-12-03, « je valide »), règle « un exercice en plus ne peut pas
  être le premier de la fiche » comprise.

## Découpage pressenti (à confirmer après la phase 0)

PR 1 historique (base, reprise en v1, affectation → version, éditeur, passer à une autre version) ;
PR 2 déclinaisons. Une ADR qui complète l'ADR 0044 et corrige son « Écarté ».

## Plan de la PR 1 (validé par David le 2026-12-03, « je valide »)

Relevé : sections et exercices de fiche lus à 49 endroits du code et par 8 fonctions SQL
(`get_worksheet_by_share_token`, `get_course_worksheet_by_share_token`,
`reorder_worksheet_exercises`, `reorder_worksheet_sections`, `calculate_worksheet_total_points`,
`student_has_exercise_access`, `get_my_error_reports`, `create_error_report_notification`). La copie
de l'élève est calculée sur l'id de la ligne (`worksheetExerciseSeed(row.id)`) et la section.
L'élève lit aujourd'hui toutes les lignes de la fiche (`student_has_worksheet_access`).

Modèle :

- table `worksheet_versions` (fiche, numéro, note, en préparation / prête) ;
- `worksheet_sections` et `worksheet_exercises` rattachées à une version, recopiées par
  « Nouvelle version » ;
- **référence fixe** (`line_id`) sur chaque ligne et section, = id actuel à la reprise, recopiée
  dans la nouvelle version ; la copie de l'élève est calculée sur elle (A12, aucune copie changée) ;
- `worksheet_assignments` → version ; reprise : chaque fiche = v1 prête, chaque affectation → v1 ;
- passer d'une version à une autre : une opération déplace les réglages « correction visible » vers
  la ligne de même référence ; les signalements restent sur la ligne de l'ancienne version (lus par
  le prof) ; une version citée par un signalement ne se supprime pas ;
- l'élève ne lit que les lignes de la version de son affectation (Q4).

Décisions :

- **Q6** Suivent la version : sections, exercices, consignes, points, **total fixé à la main**.
  Communs à toutes les versions : titre, description, style, notions, réglages d'impression
  (calculatrice, date de rendu, mélange), statut de rédaction.
- **Q7** Lien de partage public : dernière version prête au moment de l'ouverture. Chapitre publié :
  dernière version prête au moment de la publication (comme toute affectation).
- **Q8** Trois PR : **1a** socle invisible (base, reprise, lecture élève limitée, toutes les lectures
  et écritures filtrées par version ; rien ne change à l'écran) ; **1b** éditeur (nouvelle version,
  note, prête, menu, bandeau, suppression, duplication de la version affichée) ; **1c** affectations
  (choisir la version, « Passer à la v2 » avec confirmation).

## Reporté de la 1a (revues du 2026-12-03)

Latents tant qu'aucune v2 n'existe (seule la 1b en crée) :

- **1b** — PATCH/DELETE d'une ligne (`worksheet-line-access.ts`) et d'une section
  (`sections/[sectionId]/+server.ts`), contrôle de section de `exercises/[exerciseId]` : filtrer sur
  `editedWorksheetVersionId` (sinon l'éditeur modifie une ligne de la v1 que voient des affectations).
- **1b** — compte d'exercices de la liste des fiches (`api/worksheets/+server.ts`) et
  `active_assignments` de `listVersionsWithUsage` (`exercise-versions.ts`) : par version.
- **1b** — total fixé à la main porté par la version.
- **1b** — `display-number.ts` et `exercise-number/[number]` : distinguer « aucune version prête » d'une
  panne de lecture (aujourd'hui `null` dans les deux cas).
- **1c** — par PostgREST direct, l'auteur peut faire pointer son affectation vers une version en
  préparation, ou réécrire `line_id` : sa fiche seulement, aucun accès en jeu ; à fermer avec le
  changement de version d'une affectation.
- **Hors chantier, défaut antérieur** — la policy « Teachers can create assignments » ne vérifie pas
  que la fiche est à l'appelant (migration à part : `exists(… w.created_by = auth.uid() or is_admin())`) ; inscrit au registre : **L146** (2026-12-05).

## Plan de la PR 1b (2026-12-03)

Questions posées à David, réponse « je te suis » aux trois recos :

- **Q9 (accès)** : personne ne gagne de lecture. Le total fixé à la main passe de la fiche à la
  version (Q6) ; l'élève lit celui de la version de SON affectation, par une fonction qui vérifie
  l'affectation ; les versions (note comprise) restent illisibles pour lui.
- **Q10** : une seule version en préparation à la fois ; « Nouvelle version » est refusée tant que
  la dernière est en préparation (« La v3 est encore en préparation »).
- **Q11** : une version prête peut redevenir « en préparation » tant qu'aucune affectation ne
  l'utilise.

Conséquence de Q1 (relevée en codant, à dire à David) : aujourd'hui seul un **brouillon** se
modifie. Une version **en préparation** se modifie même quand la fiche est publiée (sinon on ne
pourrait plus affecter la v1 pendant la préparation de la v2) ; une version prête suit la règle
d'avant (brouillon seulement).

Étapes :

1. **Gardes** (tests rouges d'abord) : chaque écriture de l'éditeur vise la version affichée
   (`?version=<id>`, sinon la dernière) ; une ligne ou une section d'une autre version → 404 ;
   compte d'exercices de la liste des fiches et affectations des versions d'exercice comptés par
   version ; `display-number` distingue « aucune version prête » d'une panne.
2. **Migration** : `worksheet_versions.total_points` (recopié de la fiche) ;
   `create_worksheet_version` (recopie de la dernière, références fixes gardées, refus si la
   dernière est en préparation) ; suppression refusée si un signalement cite une ligne de la
   version ; retour « en préparation » refusé si une affectation l'utilise ; total lu par la
   version dans les liens de partage et pour l'élève.
3. **API** `/api/worksheets/[id]/versions` (GET, POST) et `/versions/[versionId]` (PATCH note et
   état, DELETE), sur le modèle de `/api/exercises/[id]/versions`.
4. **Éditeur** : menu (à partir de deux versions), bandeau, boutons ; `?version=N` dans l'adresse ;
   duplication de la version affichée.

## Journal de la 1b (2026-12-03)

- Migration `20261203221052` : `worksheet_versions.total_points` (recopié ; `worksheets.total_points`
  plus lu, recopié dans la dernière version par déclencheur tant que du code d'avant l'écrit) ;
  `create_worksheet_version` (invoker, verrou sur la fiche, VF001) ; gardes VF002 (seule version),
  VF003 (signalement), VF004 (Q11), VF005 (numéro fixe), contournées par la suppression de la fiche
  entière ; `student_worksheet_version_total_points` (DEFINER, liste blanche) ; liens de partage :
  total de la dernière version prête. Test `tests/integration/versions-fiche-editeur.test.ts` (22).
- Le test de la 1a joue désormais le rollback 1b avant le sien, et remet son décor (v2 utilisée par
  l'affectation B) en mode `replica`, la garde Q11 l'interdisant.
- Mono-professeur : pas d'« autre prof » possible dans les tests (l'invariant refuse un 2e compte).
- Reportés de la 1a faits : lignes et sections filtrées par la version affichée ; compte d'exercices
  de la liste = dernière version ; affectations en cours d'une version d'exercice comptées par version
  de fiche ; `readLatestReadyWorksheetVersionId` distingue « aucune prête » d'une panne
  (`exercise-number` : 404 / 500 ; couverture du programme : exception au lieu de faux « introuvables »).
- Relevé en codant : `CorrectionManager` lisait les exercices de la dernière version pour une
  affectation ; il lit ceux de la version de l'affectation.
- Restent pour la 1c : choisir la version d'une affectation, « Passer à la v2 », et fermer l'écriture
  directe (PostgREST) d'une affectation vers une version en préparation ou de `line_id`.
- Revues (2026-12-03) : audit de sécurité sans bloquant ; gardes passées en SECURITY DEFINER (elles
  ne voyaient pas les affectations de l'admin). Revue de code : réordonner une version en
  préparation d'une fiche publiée échouait (fonctions SQL « brouillon seulement ») → réécrites ;
  Q10 contrôlée aussi au retour en préparation (VF001) ; une seule version en préparation garde la
  barre complète ; le PUT de la fiche rend toujours le total de la version, et l'écrit en premier.
- #3638 mergée le 2026-12-04 ; CI d'abord rouge : 8 fichiers de tests d'intégration appelaient les
  routes sans `url`. `db:migrate` le 2026-12-04 (preuve rouge : 22 tests rouges sans la migration).

## Q12 — total fixé à la main d'une version prête utilisée (tranchée le 2026-12-04)

David suit la recommandation : le total suit la règle du contenu. Il ne se modifie que dans un
brouillon ou une version en préparation (`assertWorksheetVersionEditable` dans le PUT de la fiche,
quand `total_points` est envoyé), et plus sur une version prête qu'une affectation utilise. Raison :
le total sert à calculer la note ; le changer après coup changerait les notes déjà rendues. Pour
corriger un total faux sur une fiche affectée : une v2, puis « Passer à la v2 » (1c). À coder en tête
de la 1c, avec un test.

## Plan de la PR 1c (2026-12-04, questions posées à David)

Relevé : une affectation porte `worksheet_version_id` (défaut : dernière prête, par déclencheur ;
le POST la fixe déjà). Se rattachent à une ligne de fiche : `worksheet_assignment_exercise_settings`
(correction visible, par ligne) et `worksheet_error_reports` ; le tuteur cite l'exercice
(`exercises.id`), pas la ligne. La copie de l'élève se calcule sur `line_id` : A12 tient seul.
Aujourd'hui, par PostgREST direct, l'auteur peut aussi déplacer une ligne d'une version à l'autre
(`worksheet_version_id` d'une ligne ou d'une section, pas seulement `line_id`).

Étapes :

0. **Q12** : PUT de la fiche, `total_points` refusé (409) sur une version prête utilisée ; test.
1. **Migration** : une affectation ne désigne qu'une version **prête** (insert et update) ; au
   changement de version, un déclencheur déplace les réglages « correction visible » vers la ligne
   de même `line_id` (quel que soit le chemin d'écriture) ; `line_id` et `worksheet_version_id`
   d'une ligne ou d'une section fixés après création.
2. **API** : GET des affectations avec le numéro de version et la dernière prête ; PATCH accepte
   `worksheet_version_id` (même fiche, prête, sinon 400).
3. **Écran** : menu de version dans le formulaire d'affectation ; badge « v1 · une version plus
   récente existe (v2) » et « Passer à la v2 » (confirmation, nombre d'élèves) dans la liste ;
   « Dupliquer » sur la version affichée.

**Validé par David le 2026-12-04 (« je valide »)** : accès (personne ne gagne de lecture ; l'auteur
perd trois écritures directes), Q13 (menu à la création et à la modification, versions prêtes
seulement, bouton « Passer à la vN » dans la liste avec confirmation), Q14 (réglage de correction
d'un exercice absent de la nouvelle version effacé ; signalements gardés), Q15 (« Dupliquer cette
version » dans le menu des versions de l'éditeur ; la liste garde la dernière).

## Journal de la 1c (2026-12-04)

- Migration `20261204055137` (déclencheurs invoker) : VF006 (affectation → version prête de sa
  fiche, création et changement), réglages de correction déplacés par `line_id` au changement de
  version (Q14 : effacé si l'exercice n'existe plus), VF007 (`line_id` et version d'une ligne ou
  d'une section fixes). Test `tests/integration/versions-fiche-affectations.test.ts` (11) ; preuve
  rouge sans la migration : 10 rouges (le 11e, signalement gardé, tenait déjà).
- Tests 1a et 1b : rollbacks enchaînés (1c d'abord) ; décor 1a « affectation B sur la v2 en
  préparation » posé en mode `replica` ; contrainte d'unicité de `line_id` prouvée par insertion.
- Q12 fait (PUT de la fiche : `assertWorksheetVersionEditable` quand `total_points` est envoyé, 400).
- Écran : menu de version du formulaire (création et modification, confirmation au changement),
  badge « v1 » et « Passer à la v2 » dans la liste, « Dupliquer cette version » dans la barre.
  Vérifié à l'écran (Playwright, prof local) : bascule v1 → v2 puis retour par le formulaire, bandeau
  de l'éditeur à jour, copie de la v1 à 9 exercices quand la v2 en a 8 ; aucune erreur de console.
- Revues (2026-12-04). Code : un signalement fait avant un changement de version se numérotait 0
  côté prof → `fetchCopyNumbering` numérote une ligne d'une autre version par sa référence fixe dans
  la version actuelle, sinon dans sa version d'origine (test rouge puis vert). Notés sans correctif :
  course « Passer à la v2 » contre « repasser en préparation » (deux onglets du même auteur ; VF004
  et VF006 ne verrouillent pas la version) ; PATCH qui écrit classes et élèves avant un refus VF006
  de course ; VF007 ne ferme que l'UPDATE (supprimer puis réinsérer une ligne reste possible à
  l'auteur, sans gain de lecture) ; Q12 tenue par la route seule (l'auteur peut écrire le total par
  PostgREST direct). Sécurité : aucun bloquant ; test ajouté : l'admin change la version de
  l'affectation d'un prof, les réglages suivent. À dire à David : un ancien membre de classe passé
  en v2 lit les lignes de la v2 (il lisait toute la fiche avant la 1a).
- #3641 mergée le 2026-12-04 ; `db:migrate` le 2026-12-04 (seule migration en attente), contrôle en
  lecture : 4 déclencheurs, 0 affectation sur une version non prête.

## Plan de la PR 2 — déclinaisons (2026-12-04, questions posées à David)

Relevé : la 1a filtre déjà toutes les lectures par version (`student_has_worksheet_version_access`
dans la RLS des lignes et des sections ; les routes élève lisent avec le client de l'élève, donc
sous RLS). La numérotation (`exercise-numbering.ts`, `copyDisplayNumbers`, `display-number.ts`, PDF
`document/numbering.ts`, page élève, `exercise-number/[number]`, liens `[[exos:fiche#3]]`) rend un
**nombre** : « 3+ » demande un libellé. Le mélange des exercices d'une copie se calcule à partir des
lignes reçues (graine par section, `line_id`) : filtrer par déclinaison avant le mélange suffit.
`variant_*` et « variation » sont déjà pris dans le code : identifiant anglais proposé **`track`**.

Modèle proposé :

- `worksheet_tracks` (fiche, nom, `is_main`, position) : la **principale** est une ligne sans nom,
  créée pour chaque fiche (reprise + déclencheur) ; une seule par fiche, jamais supprimée.
  Lecture : prof qui lit la fiche, comme les versions (le nom peut nommer un élève) ; jamais l'élève.
- `worksheet_exercise_track_exclusions` (ligne de fiche, déclinaison) : une ligne est dans **toutes**
  les déclinaisons sauf celles où elle est exclue. B2 et B3 sans rien écrire ; « 3+ » = exclu de la
  principale. B12 (exclu de toutes) refusé par la base. Recopiées par `create_worksheet_version`
  (contenu par version, B7).
- `worksheet_assignments.worksheet_track_id` non nul, défaut la principale ; reprise : toutes les
  affectations → principale. Clé composée (même fiche, B14).
- RLS élève des lignes : version de son affectation **et** ligne non exclue de la déclinaison de
  cette affectation (B10) ; idem `student_has_exercise_access`, total élève
  (`student_worksheet_version_total_points` → par déclinaison, B8/D7).
- Numérotation : un libellé par ligne (`3`, `3+`, `3++`) calculé sur l'ordre de la version et la
  principale (ADR 0050 point 10) ; un « + » avant le premier exercice principal est refusé.
- Lien de partage public et chapitre publié : la principale.

Découpage proposé (comme la PR 1) : **2a** socle invisible (base, reprise, RLS élève, totaux,
libellés de numérotation ; rien ne change à l'écran) · **2b** éditeur (ajouter, renommer,
supprimer une déclinaison ; pastille « réservé à » sur l'exercice ; aperçu, corrigé et PDF par
déclinaison) · **2c** affectations (choisir version puis déclinaison, changer avec confirmation,
badge dans la liste).

Questions :

- **Q16 accès** : qui pourra lire quoi qu'il ne pouvait pas lire avant ? Reco : personne. Les profs
  de l'école qui lisent une fiche publiée liront les **noms** de ses déclinaisons (comme la note
  d'une version) ; l'élève ne lit jamais un nom (il voit un identifiant opaque sur son
  affectation) et **perd** les lignes des autres déclinaisons (Q4).
- **Q17** Une section dont tous les exercices sont réservés à une autre déclinaison : reco, elle
  n'apparaît pas pour l'élève (ni écran ni PDF), et la base ne la lui rend pas non plus (son titre
  pourrait dire « Pour les autonomes »).
- **Q18** Fiche aux exercices **mélangés** : l'ordre change d'une copie à l'autre, donc « 3+ » ne
  veut plus rien dire. Reco : numérotation continue de la copie (1 à N, sans trou ni « + »), comme
  aujourd'hui.
- **Q19** Réserver un exercice à une déclinaison change une composition : même règle que le reste
  (brouillon ou version en préparation seulement) ; sur une fiche déjà distribuée, une v2. Créer,
  renommer une déclinaison : à tout moment (rien ne change pour un élève). Reco : oui.
- **Q20** Nom affiché au prof pour la principale : reco « Principale », non modifiable.
- **Q21** Liens `[[exos:fiche#3]]` : reco, ils ne visent que les numéros de la principale (pas
  « 3+ »).

**Validé par David le 2026-12-04 (« je valide tes recos »)** : Q16 (personne ne gagne de lecture ;
les profs de l'école lisent les noms des déclinaisons d'une fiche publiée ; l'élève perd les lignes
des autres déclinaisons), Q17 (section vide pour l'élève : ni affichée ni rendue par la base), Q18
(fiche mélangée : numérotation continue de la copie, sans trou ni « + »), Q19 (réserver un exercice
= brouillon ou version en préparation ; créer, renommer à tout moment), Q20 (« Principale », non
modifiable), Q21 (liens `[[exos:fiche#N]]` : numéros de la principale seulement). Découpage 2a / 2b /
2c retenu.

## Journal de la 2a (2026-12-04)

- Migration `20261204063208_declinaisons_fiche_socle` : `worksheet_tracks` (principale `is_main`
  sans nom, créée avec la fiche ; VF008), `worksheet_exercise_track_exclusions` (une ligne est
  dans toutes les déclinaisons sauf exclusion ; B12 : VF009 à l'exclusion, VF010 à la suppression
  d'une déclinaison ; verrou sur la fiche contre deux écritures en même temps),
  `worksheet_assignments.worksheet_track_id` (principale par défaut et à la reprise ; clé composée
  B14, NO ACTION B11). RLS élève : `student_has_worksheet_line_access`,
  `student_has_worksheet_section_access` (Q17), `student_reaches_worksheet_assignment` ;
  `student_has_exercise_access` par ligne ; `create_worksheet_version` recopie les exclusions ;
  liens de partage : la principale. Code : `mainWorksheetTrackId` (POST d'affectation, publication
  d'un chapitre). Identifiant anglais : `track`.
- Test `tests/integration/versions-fiche-declinaisons.test.ts` (18) ; preuve rouge sans la
  migration : 16 rouges sur 16 (avant le test du verrou et celui d'un autre compte) ; verrous
  retirés : le test de concurrence rouge. Suites 1a et 1b : rollback de la 2a en premier, rejouée
  en dernier ; décor `replica` de la 1a : principale donnée à la main. Intégration complète verte
  (652 fichiers).
- Revues. Code : course entre deux exclusions (ou exclusion et suppression) → verrou sur la fiche
  (test rouge puis vert). Noté sans correctif : aucune garde de base ne fige les exclusions d'une
  version prête (Q19 tenue par la route, en 2b, comme les lignes en 1b). Sécurité : aucun bloquant ;
  liste blanche des fonctions SECURITY DEFINER complétée ; en-tête et doc corrigés (noms et
  exclusions lus par l'auteur et l'admin seulement : la RLS de `worksheets` ne montre pas la fiche
  d'un collègue) ; test « un autre compte n'écrit rien » (mono-professeur : l'élève). Notés :
  **F1** (antérieur, élargi) un élève qui connaît l'UUID d'une ligne exclue peut y poser un
  signalement et lire sa position par `get_my_error_reports` (aucun contenu) ; correctif possible :
  `student_has_worksheet_line_access(worksheet_exercise_id)` dans la policy INSERT des signalements
  (question d'accès en miroir à poser à David). **F2** un élève dans deux affectations de la même
  version (classe sur la principale, lui nommé sur « Soutien ») lit l'union : voulu.
- #3644 mergée le 2026-12-04 ; `db:migrate` le 2026-12-04 (seule migration en attente), contrôle
  en lecture : 54 fiches, 54 principales, 0 exclusion, 12 affectations sur la principale.

## Défauts restants et recos (2026-12-04, validées par David : « je valide »)

- **F1** : corriger (policy INSERT des signalements). Question en miroir posée.
- **Exclusions d'une version prête** non figées en base : garde de base en tête de la 2b.
- **Course 1c** (deux onglets : « Passer à la v2 » / « repasser en préparation ») : verrou sur la
  fiche, comme en 2a.
- À laisser : ancien membre passé en v2 lit la v2 (lisait toute la fiche avant la 1a) ; F2 (voulu).
- Remarque : migrations 1a à 2a en prod sans le code ; `deploy:prod` quand David le décide.

## Journal des correctifs d'avant la 2b (2026-12-04)

- Worktree `ubumaths-wt-versions-fiches-correctifs`, branche `fix/versions-fiches-correctifs`.
- Migration `20261204101645_versions_fiche_correctifs` : **F1** (policy INSERT des signalements +
  `student_can_report_worksheet_line(affectation, ligne)`, prédicat DEFINER : version ET déclinaison
  de l'affectation CITÉE ; d'abord `student_has_worksheet_line_access`, qui acceptait une ligne
  lisible par une autre affectation : relevé par les deux revues, corrigé, preuve rouge faite) ; **course 1c** fermée par un verrou consultatif commun
  (`pg_advisory_xact_lock`, clé `worksheet_version_status:<fiche>`) dans VF004 et VF006. Verrou
  consultatif plutôt que de ligne : VF006 est invoker, un `for update` sur `worksheets` passerait
  par la RLS de modification de l'appelant (fiche non modifiable → pas verrouillée, sans erreur).
- Test `tests/integration/versions-fiche-correctifs.test.ts` (7) ; preuve rouge sans la migration :
  6 rouges sur 7 (le signalement existant resté lisible tenait déjà). Rollback inséré en tête des
  chaînes 1a, 1b, 2a (la policy dépend d'une fonction de la 2a), rejoué en dernier. Piège : le
  garde-fou des rollbacks refuse une ligne `-- end;` (contrôle de transaction) → `-- end $$;`.
- Suites `versions-fiche-*` + signalements : 94/94 ; 7 autres suites qui touchent les signalements :
  601/601.
- Revues. Code : aucun bug ; test de course renforcé (la seconde écriture attend le verrou,
  `pg_stat_activity`). Sécurité : aucun bloquant ; F1 relié à l'affectation citée (ci-dessus), route
  du signalement : refus RLS → 404. Suites concernées + garde DEFINER : 693/693.
- #3645 mergée le 2026-12-04 ; `db:migrate` le 2026-12-04 (seule migration en attente), contrôle
  en lecture : policy à jour, 2 gardes avec verrou, fonction présente, 9 signalements intacts.

## Plan de la PR 2b — éditeur des déclinaisons (2026-12-04, questions posées à David)

Relevé : la 2a n'a fait que la base. La numérotation rend toujours un **nombre** continu calculé sur
les lignes reçues (`exercise-numbering.ts` et ses appelants : page élève, PDF `document/numbering.ts`,
`worksheet-copy.ts`, `worksheet-outline.ts`, `display-number.ts` des signalements,
`exercise-number/[number]`). Le jour où une exclusion existe, l'élève « Soutien » lirait 1, 2, 3, 4
au lieu de 1, 2, 3, 5, et l'exercice en plus serait numéroté 4 au lieu de « 3+ » : il ne connaît
pas la principale (il ne lit pas les exclusions). Côté prof, l'aperçu, les copies, le corrigé et la
progression d'une affectation lisent toutes les lignes de la version (client du prof) : un « 3+ »
réservé aux Autonomes apparaîtrait dans la principale. Le total élève (`student_worksheet_version_total_points`)
est le total fixé à la main ; sinon calculé sur les lignes reçues, donc déjà par déclinaison (D7 tenu).

Découpage proposé :

- **2b-1, invisible** (rien ne change tant qu'aucune exclusion n'existe ; 0 en prod) :
  1. garde de base : exclusions d'une version prête figées hors brouillon (Q19 en base), suppression
     d'une déclinaison non utilisée permise (ses exclusions partent avec elle) ;
  2. numérotation à libellés (`3`, `3+`, `3++`) calculée sur la principale, pour une déclinaison
     donnée ; fiche mélangée : continue (Q18) ;
  3. élève : libellés de SA copie par une fonction DEFINER (ni nom, ni ligne exclue) ;
  4. prof : aperçu, copies, corrigé, progression, numéros des signalements d'une affectation
     filtrés par sa déclinaison ;
  5. liens `[[exos:fiche#N]]` : numéro de la principale ; absent de la déclinaison de l'élève →
     comme un numéro introuvable aujourd'hui.
- **2b-2, éditeur** : API des déclinaisons (créer, renommer, supprimer) et des exclusions ; carte
  « Déclinaisons » ; pastille « réservé à » sur l'exercice ; choix de la déclinaison dans l'onglet PDF.

Questions (Q22 à Q26) : voir le message à David du 2026-12-04.

**Validé par David le 2026-12-04 (« je te suis »)** : Q22 (personne ne gagne de lecture ; l'élève
reçoit les numéros de SA copie, ni nom ni ligne exclue ; l'auteur perd l'écriture directe des
exclusions d'une version prête hors brouillon), Q23 (2b-1 invisible, puis 2b-2 éditeur), Q24
(bouton « Ajouter une déclinaison » sous la barre des versions, carte « Déclinaisons » dès qu'il en
existe une, menu de déclinaison dans l'onglet PDF ; liste des exercices toujours entière), Q25
(pastille seulement avec une déclinaison nommée ; « Toutes » / « Réservé à : … », cases à cocher
Principale comprise), Q26 (un geste qui mettrait un « + » en tête est refusé, avec message).

## Journal de la 2b-1 (2026-12-04)

- Worktree `ubumaths-wt-versions-fiches-2b1`, branche `feat/versions-fiches-2b1`.
- Migration `20261204110232_declinaisons_fiche_2b1` : **garde Q19 en base** (VF011) ; ajout et
  retrait d'une exclusion refusés sur une version prête hors brouillon
  (`worksheet_line_version_editable`, même règle que `isWorksheetVersionEditable`) ; les cascades
  passent (ligne, déclinaison, fiche supprimées) ; « Nouvelle version » recopie toujours.
- Test `tests/integration/versions-fiche-declinaisons-2b1.test.ts` (6) ; preuve rouge sans la
  migration (rollback joué dans la pile de test) : les 2 tests VF011 rouges, puis verts une fois
  rejouée. Décors des tests 2a et correctifs : exclusions écrites au brouillon, puis publication ;
  tests 2a qui changent des exclusions : fiche repassée au brouillon. Rollback de la 2b-1 en tête
  des chaînes 1a, 1b, 2a, rejouée en dernier.

- **Q27** (posée le 2026-12-04) : un « + » se compte-t-il dans la fiche entière ou dans chaque
  déclinaison ? Exemple : 3 (principale), A (Autonomes seuls), B (Soutien seuls). Fiche entière :
  A = 3+, B = 3++ partout (Soutien voit 1, 2, 3, 3++). Par déclinaison : A = 3+ chez les
  Autonomes, B = 3+ chez Soutien (deux « 3+ » différents). Reco : fiche entière.
- **Q27 tranchée** (David, 2026-12-04) : **dans chaque déclinaison** (reco écartée). A = 3+ chez
  les Autonomes, B = 3+ chez Soutien ; un « + » suit le dernier exercice principal qui le précède
  dans la fiche (présent ou non dans la déclinaison), et se compte parmi les exercices en plus de
  CETTE déclinaison.
- Numérotation : `worksheet_track_line_labels` (SQL, ordre de `groupExercisesForDisplay`, test qui
  compare) ; `student_worksheet_line_labels` (DEFINER, garde `student_reaches_worksheet_assignment`).
  TS : `track-labels.ts` (`keepTrackLines`, `withTrackLabels`), `display_label` sur les lignes ;
  copie mélangée sans numéro (Q18). Routes filtrées : API élève, aperçu, corrigé, progression,
  corrections visibles, signalements (`exercise_position` devient texte, `null` = inconnu),
  `exercise-number` (principale), lien élève vers un exercice (affectation dont la copie contient
  la ligne). Simulacre `track-labels-mock.ts` pour les tests de routes ; `declinaison.test.ts`
  (vraie exclusion, vrai « 1+ », rouge sans le champ du schéma).
- Revues : `security-auditor` aucun bloquant ; `code-reviewer` prêt. Corrigés : borne Zod des
  numéros (« 3+++… » long), cas élève (affectation terminée, pas encore ouverte), repli sur le
  numéro d'avant pour une ligne sortie de la déclinaison, test de route réel, lien élève.
- **Q28** (soulevée par l'audit, 2026-12-04) : une fiche publiée repassée au brouillon rend les
  exclusions de sa version prête modifiables (Q19 dit « hors brouillon ») ; ses élèves verraient la
  copie changer. Garder (règle Q19 telle quelle) ou figer dès qu'une affectation existe ?
- **Mergée** (#3647, 2026-12-04) ; un test d'intégration des signalements attendait un nombre
  (corrigé) ; `db:migrate` joué (seule migration en attente).

## Composition d'une version prête figée en base (2026-12-04)

- Défauts restants après la 2b-1 (revues) et recos validées par David (« je valide ») : point 1
  (lignes d'une version prête non figées en base) en petite PR ; point 2 (test du lien élève) au
  début de la 2b-2 ; point 3 (ancien membre) à la prochaine migration ; point 4 (lectures des
  signalements) à mesurer. **Q28 tranchée** : on garde la règle (brouillon = modifiable).
- Question d'accès validée : personne ne gagne d'accès ; l'auteur perd l'ajout, le retrait et le
  déplacement directs d'un exercice d'une version prête hors brouillon.
- Relevé avant d'écrire : D1/A5 (coquilles sur place) tenues aujourd'hui par le brouillon seul (les
  routes refusent toute modification d'une version prête hors brouillon) ; le passage d'un exercice
  à une autre de ses versions (ADR 0044) est permis sur une fiche publiée → laissé permis ; points
  et consigne laissés permis en base.
- Migration `20261204133101` (VF012) ; test (10) : reprise (rollback puis rejeu), refus
  ajout/retrait/déplacement/section supprimée, coquilles et version d'exercice permises, v2 en
  préparation et brouillon permis, cascades (fiche, version prête inutilisée, exercice supprimé).
  Le test a trouvé deux trous de la première écriture : suppression d'une fiche (lignes avant
  versions) et d'un exercice (cascade) refusées.
- Revues (code Opus + sécurité Opus), sans bloquant ; corrigé : remplacer l'exercice d'une ligne
  (`exercise_id`) refusé comme retrait + ajout ; verrou `for no key update` sur la fiche (comme
  VF011) ; cascade « exercice supprimé » jouée par l'auteur connecté. Non retenus : suppression
  d'un exercice cité par une version distribuée (défaut d'avant, chantier à part si David le
  veut) ; garde d'appelant avant la détection de cascade (aucun chemin réel).
- Première suite complète : 59 rouges, la garde refusait aussi les écritures sans rôle connecté
  (décors, et surtout `scripts/create-*.ts` / `update-*.ts` par le rôle service sur des fiches
  publiées) → garde limitée à `anon`/`authenticated`, conforme à la question d'accès (« l'auteur
  perd… »), cas de test ajouté. Reprise du socle : rollback de `20261204133101` ajouté en tête.
- Suite complète : 9180 verts ; 14 rouges (4 fichiers hors chantier) dus aux données laissées par
  les suites interrompues → verts après `db:test:reset` (57/57). Test de la garde : 12 cas.
- **Mergée** (#3650, 2026-12-04), `db:migrate` joué (seule migration en attente). Défaut d'avant
  laissé hors PR : L144 au registre.

## Journal de la 2b-2 (2026-12-04)

- Worktree `ubumaths-wt-versions-fiches-declinaisons`, branche `feat/versions-fiches-declinaisons`.
- Point 2 des défauts de la 2b-1 : test du lien élève
  (`dashboard/student/worksheets/exercice/[id]/__tests__/page.server.test.ts`, 4) : la distribution
  dont la copie ne contient pas la ligne est sautée, la plus récente gagne, aucune → 404, la base est
  interrogée pour la ligne visée. Preuve rouge : sans le contrôle de la copie, 3 rouges.
- Relevé : la base de la 2a suffit à l'éditeur (l'auteur crée, renomme, supprime une déclinaison et
  pose ses exclusions sous la RLS ; VF008 à VF011 tiennent les refus). Seul trou : Q26 (« + » en
  tête) n'est tenu nulle part ; un « + » en tête s'écrit « + » (préfixe vide) dans
  `worksheet_track_line_labels`. Gestes qui le produisent : retirer le 1er exercice de la principale,
  monter un exercice réservé en tête, déplacer une section, supprimer le 1er exercice.
- **Q29** (posée le 2026-12-04) : où tenir Q26 ? Reco : garde en base (déclencheur différé, refus
  VF013, un seul message pour tous les gestes ; les réordonnancements passent déjà par une fonction,
  donc une seule transaction). Question d'accès : personne ne gagne de lecture ; l'auteur perd le
  droit de faire commencer une fiche par un exercice absent de la principale. Autre voie : contrôle
  dans chaque route (4 ou 5 routes, sans migration). Si migration : le « point 3 (ancien membre) »
  validé pour la prochaine migration doit y entrer, mais son correctif n'est pas écrit dans le
  journal → à redemander.
- **Q29 tranchée** (David, 2026-12-04, « je te suis ») : garde en base (VF013). Point 3 (ancien
  membre) : sans réponse, **non tranché**, laissé de côté (rien ne change pour lui).
- Migration `20261204155155_declinaisons_fiche_tete` (VF013) : déclencheurs différés (fin de
  transaction) sur exclusion ajoutée, ligne ajoutée / déplacée / supprimée, section déplacée /
  supprimée ; filtre `anon`/`authenticated` dans le `WHEN` de chaque déclencheur. Piège trouvé par
  `versions-exercices.test.ts` : sans ce `WHEN`, un événement différé en attente faisait échouer
  une migration qui écrit une ligne puis modifie la table (« pending trigger events »). Test
  `versions-fiche-declinaisons-tete.test.ts` (14) ; preuve rouge (rollback joué dans la pile de
  test) : les 6 gestes refusés passent sans la migration. Chaînes de reprise 2a, 1b, socle : son
  rollback en premier, rejouée en dernier.
- Routes : `api/worksheets/[id]/tracks` (GET, POST), `tracks/[trackId]` (PATCH, DELETE),
  `exercises/[exerciseId]/tracks` (PUT) ; module `server/worksheets/worksheet-tracks.ts` (refus
  lisibles) ; VF013 → 409 dans les réordonnancements, la modification et la suppression d'un
  exercice ou d'une section. Supprimer une section sort ses exercices un par un, du dernier au
  premier (la tête de la section reste en place jusqu'au bout : jamais de « + » en tête en cours
  de route ; test par la route, preuve rouge avec l'ancien ordre). Test
  `versions-fiche-declinaisons-editeur.test.ts` (12, auteur connecté).
- Écran : carte « Déclinaisons » (`WorksheetTracksCard`), pastille et cases (`LineTracksControl`),
  numéros de la base dans la liste (`editorLineLabel` : la principale, sinon la première
  déclinaison qui contient l'exercice — choix de Claude, non posé à David), menu « Déclinaison à
  imprimer » de l'onglet PDF (Principale par défaut). Module pur `worksheets/worksheet-tracks.ts`
  (7 tests). Vu à l'écran (`pnpm voir --compte prof`, fiche d'essai locale) : carte, numéros
  1, 2, 2+, 3, pastilles. Gestes joués par `e2e/verifs/declinaisons-fiche.spec.ts` (vert, Chrome) :
  ajouter une déclinaison, réserver un exercice par ses cases (« 2+ »), refus du « + » en tête avec
  son message, menu « Déclinaison à imprimer ».
- Revues (2026-12-04) : sécurité sans bloquant. Corrigé : garde d'appelant prof/admin dans
  `worksheet_head_guard` + déclaration au garde-fou (d) ; cascade d'un exercice supprimé non
  refusée (test) ; routes des déclinaisons refusent une fiche archivée (409) ; plafond de 20
  déclinaisons à la création ; doublons refusés ; numéros relus après glisser-déposer et
  suppression ; suppression de section du dernier au premier. Accepté et commenté : cases d'une
  pastille perdues si la ligne disparaît menu ouvert. Non fait : fusion `withTrackLabels` /
  `linesOfTrack` (essayée, cassait `copy-numbering`, gardée à part). Piège : PL/pgSQL n'évalue
  pas un `and` dans l'ordre (`v_row.exercise_id` inconnu sur une exclusion).
- **Validé par David** (2026-12-04, « je valide ») : numéro d'un exercice réservé dans la liste de
  l'éditeur = celui de la 1re déclinaison qui le contient (A, B réservé, C → 1, 1+, 2).
- **Point 3 validé par David** (2026-12-04, « je valide ») : un ancien membre d'une classe ne lit
  que la version de sa propre copie, jamais celle où l'affectation est passée ensuite (Léa, partie
  de la 2de 3, garde la v1). Migration en tête de la 2c ; question d'accès en miroir à poser
  (« qui ne pourra plus lire ce qu'il lisait ? » : l'ancien membre, la nouvelle version).

## Plan de la PR 2c — affectations (2026-12-04, questions posées à David)

- Worktree `ubumaths-wt-versions-fiches-affectations`, branche `feat/versions-fiches-affectations`.
- Relevé : une affectation porte déjà `worksheet_track_id` (principale par défaut, 2a) ; le
  formulaire a le menu de version et sa confirmation (1c) ; la liste a le badge « v1 » et « Passer à
  la v2 ». Un ancien membre lit l'affectation par `had_class_access_to_assignment` (borné par
  `left_at`) et donc la version et la déclinaison **actuelles** de l'affectation. Aucune trace
  n'existe de la version qu'avait l'affectation à une date donnée (la copie `worksheet_instances`
  est par fiche, pas par version) : le point 3 demande d'en garder une.
- Étapes : (1) migration point 3 ; (2) API : POST et PATCH acceptent `worksheet_track_id` (même
  fiche, sinon 400), GET rend la déclinaison ; (3) écran : menu « Déclinaison », confirmation,
  badge dans la liste.
- Questions Q30 à Q33 : voir le message à David du 2026-12-04.

**Validé par David le 2026-12-04 (« je valide »)** : Q30 (historique des versions et déclinaisons
d'une affectation ; l'ancien membre relit celles du jour de son départ, la première si la date est
inconnue ; il perd la lecture de la nouvelle version ou déclinaison, ne gagne que celle de son
départ), Q31 (menu « Déclinaison » sous la version, dès une déclinaison nommée, Principale par
défaut ; une seule confirmation au changement), Q32 (badge « v2 · Soutien », rien pour la
Principale), Q33 (avertissement dans le formulaire pour un élève nommé qui reçoit déjà la fiche par
sa classe ; aucune règle nouvelle).

## Journal de la 2c-1 (2026-12-04)

- Découpage (annoncé à David) : **2c-1** invisible (point 3 / Q30 en base et routes élève) puis
  **2c-2** écran (Q31 à Q33).
- Migration `20261204230956_versions_fiche_ancien_membre` : `worksheet_assignment_history`
  (déclencheur, `clock_timestamp`, `'-infinity'` à la création et à la reprise, aucune policy),
  `student_former_departures` (conditions de `had_class_access_to_assignment`, qui devient
  « il y en a une »), `student_assignment_view` / `student_assignment_views` ; prédicats élève
  réécrits (version, ligne, section, signalement, numéros). Routes élève (copie, liste, signalement,
  lien vers un exercice) et numérotation élève (`display-number.ts`) lisent la vue, jamais la colonne.
- Test `tests/integration/versions-fiche-ancien-membre.test.ts` (22). Preuve rouge : rollback joué
  dans la pile de test, 8 rouges et 8 sautés (décor), et dans le test de reprise Léa lit la v2 sans
  la migration. Suites liées : 46 fichiers, 1 114 tests verts ; garde DEFINER verte.
- Revues. Sécurité : aucun bloquant ; corrigé : après suppression de la version ou de la déclinaison
  du départ, l'ancien membre relisait une version d'après son départ → plus aucune vue (test rouge
  avec l'ancien tri) ; `clock_timestamp`. Code : corrigé, numéros des signalements d'un ancien
  membre (`fetchCopyNumbering` élève sur sa vue, test) ; tests ajoutés (trois versions, deux départs,
  ancien membre et nommé). Hors PR : **L145** (antérieur) un ancien membre ne lit aucune exception
  « correction visible ». À trancher : **Q34**.
- **Q34** (posée le 2026-12-04) : un élève resté inscrit dans une classe que l'admin **ferme** est
  traité en ancien membre ; sa date de départ est inconnue, donc il relirait la **première** version.
  Exemple : la 2de 3 passe en v2 en mars, la classe est fermée en juin : toute la classe relirait la
  v1, sans ses réponses de la v2. Avant la 2c-1, elle relisait la v2. Reco : classe fermée et élève
  pas parti → la version et la déclinaison **actuelles** ; « première version » réservée aux
  adhésions archivées sans date.
- **Q34 tranchée** (David, 2026-12-04, « je te suis ») : classe fermée, élève resté inscrit → la
  version et la déclinaison actuelles (`student_former_departures.departed`, rang 1 de la vue).
- **Mergée** (#3656, 2026-12-04) après deux correctifs de CI (table à classer dans le seed ; migration
  réhorodatée `20261204230956`, une migration de la messagerie l'ayant dépassée). `db:migrate` le
  2026-12-05 (seule migration en attente) ; contrôle en lecture : 12 affectations, 12 lignes
  d'historique, déclencheur et 3 fonctions présents.

## Journal de la 2c-2 (2026-12-05)

- Aucune migration. API : `worksheet_track_id` au POST (défaut : la principale) et au PATCH ;
  `assertAssignableWorksheetTrack` (déclinaison de la fiche, sinon 400, avant toute écriture) ;
  ligne rendue vérifiée (RLS silencieuse). Test `versions-fiche-affectations-declinaison.test.ts`
  (6) : preuve rouge avant le code (5 rouges : la route ignorait la clé, 200 au lieu de 400).
- Écran : menu « Déclinaison » (Q31), confirmation unique dont le titre dit ce qui change, badge
  « v2 · Soutien » (Q32), avertissement Q33 (affectation **active** seulement : la liste élève ne
  montre que celles-là ; élèves des classes servies lus à la demande). Module pur
  `worksheets/assignment-track.ts` (10 tests). Gestes joués par
  `e2e/verifs/affectations-declinaison.spec.ts` (vert, Chrome) ; captures vues.
- Revues (2026-12-05). Code : aucun bloquant ; corrigé : une lecture des élèves en échec est
  retentée au prochain élève nommé. Sécurité : aucun bloquant ; ajouté : PATCH refusé avec
  `class_ids` → classes intactes (test). Noté : course « déclinaison supprimée entre contrôle et
  écriture » au PATCH (classes déjà écrites, 500), comme pour les versions, sans enjeu d'accès.
  Accès : le prof (ou l'admin) choisit une déclinaison de SA fiche ; personne ne gagne ni ne perd.
- CI : `guidance-level.test.ts` (mock) rendait une affectation sans `worksheet_track_id`, refusée
  par la vérification de la ligne rendue → mock complété. Tests serveur `src/routes/api/worksheets`
  joués en entier (77). Intégration shard 2 : port 54322 déjà pris sur le runner, job relancé.
