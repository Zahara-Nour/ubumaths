# Chantier `course-chevaux` — le Grand Prix de Phynances

## Reprendre ici

_Mis à jour le 2026-12-10, après #3845. Chantier CLOS._

- **État** : PR 1 (#3830), 2 (#3836), 3 (#3840), 4 (#3842, effacement nocturne) et #3845 (échec de l'effacement visible) mergées ; migrations appliquées en prod, la dernière (`20261210123758`) le 2026-12-10 sur go explicite de David ; doc versée dans `docs/systeme/grand-prix.md`. Rien n'est déployé par ce chantier (`deploy:prod` = David). · **Prochaine action** : aucune. · **En attente de David** : rien. · **Worktree / branche** : aucun.

## Ce qui est décidé

- Forme de série, règles du jeu : [ADR 0051](../adr/0051-grand-prix-sixieme-forme-de-serie.md).
- Correction serveur, traces, qui rejoint, effacement, question d'accès :
  [ADR 0052](../adr/0052-grand-prix-correction-serveur-course-ephemere.md).
- Maquette validée par David le 2026-12-10 : https://claude.ai/artifact/XC24FVrjSXRivAUMYJrkCT
- Origine : proposition 10 de [inspiration-progress.md](../wip/inspiration-progress.md).
- **Appareil de l'élève (David, 2026-12-10)** : **aucune piste ni suivi de course** (ni barres, ni
  compteur de foulées) : la course se suit au tableau. Il montre seulement : son écurie (lettre,
  casaque) et son nom de course, la question, juste ou faux tout de suite, le trébuchement avec la
  bonne réponse et le compte à rebours, puis un **bilan personnel de fin** (foulées apportées, bonnes
  réponses), visible de lui seul. Maquette mise à jour.

## Phase 0 de la PR 2 — serveur (validée par David le 2026-12-10)

Deux formes de course : **écuries** (2 à 6, lignes 3/5/8 par cavalier en moyenne) et
**individuelle** (2 à 8 cavaliers, lignes 5/10/15). Cf. ADR 0051 § Complément.

1. **Lancer (prof)** : série, une de SES classes, forme, écuries (2-6), longueur. Questions tirées
   une fois (cartes de cours retirées), écuries vides, code, état « lobby ». Classe qui a déjà une
   course non finie → renvoi vers elle, rien de créé (index unique). Série sans question
   corrigeable → refus. Classe d'un autre, élève, réglages hors bornes → refus / 400.
2. **Rejoindre (élève)** : code + membre ACTIF de la classe ; écuries : l'écurie la moins remplie
   (hasard à égalité) ; individuelle : son propre couloir, 8 au plus (9ᵉ → « La course est
   complète ») ; nom de course tiré sans doublon ; annonce sans prénom. Déjà inscrit qui recharge →
   sa place. Mauvais code, autre classe, course finie ou partie (« La course est partie, tu
   courras la prochaine ») → refus ; le prof n'est jamais cavalier.
3. **Départ (prof)** : lignes figées (longueur × cavaliers de l'écurie ; individuelle : longueur),
   écuries vides retirées, moins de 2 cavaliers → refus, annonce du départ.
4. **Répondre (élève)** : corrigée par le serveur ; juste → +1 foulée annoncée ; faux →
   trébuchement (bonne réponse + question suivante) ; chaque réponse enregistrée tout de suite
   (séance par cavalier, forme « Grand Prix ») et comptée pour les révisions ; ni gidouille ni XP.
   Double envoi → compté une fois ; réponse pendant le trébuchement → refus ; deux réponses
   simultanées → deux foulées. Course pas partie / finie, mauvais rang → refus, rien d'écrit.
   Questions épuisées → **tour suivant** (mêmes modèles, autres nombres, les mêmes pour tous).
5. **Arrivée** : première écurie (ou cavalier) à sa ligne, **un seul vainqueur** ; course finie,
   séances closes, annonce du classement (part de piste parcourue) ; bilan (foulées, bonnes
   réponses, place) sur l'appareil de l'élève seul, aucun rang pendant la course. Réponse après la
   ligne → refusée, non comptée.
6. **Arrêter la course (prof)** : arrivée immédiate, gagne la plus grande part de piste parcourue.
7. **Abandonner (prof)** : au lobby comme en course ; annonce, séances closes (réponses gardées),
   course effacée ; la classe peut relancer. Personne d'autre que son prof.

## Phase 0 de la PR 3 — écrans (validée par David le 2026-12-10)

1. **Lancer (prof)** : 6ᵉ carte « Grand Prix » dans la fenêtre « Lancer » de « Mes séries » seulement
   (ni panier public, ni contrôles) ; classe (une des siennes), forme, écuries (2-6), longueur ;
   modèles de la série, cartes de cours retirées signalées ; individuelle et classe > 8 élèves →
   avertissement et renvoi aux écuries ; classe déjà en course → cette course ; refus serveur montré.
2. **Tableau projeté** (page du prof, plein écran) : lobby (code, QR, adresse, colonnes des écuries
   avec les noms de course, compteur, « Donner le départ » dès 2 cavaliers, « Abandonner ») ; course
   (3-2-1, piste, casaques, foulées/ligne, commentaire, « Arrêter la course ») ; arrivée
   (photo-finish, podium, « Voir les questions et corrections », « Nouvelle course ») ; jamais un
   prénom ; page rechargée → reprend l'état.
3. **Téléphone de l'élève** : adresse **`chiph.re/grand-prix`** (QR = adresse + code rempli), aucune
   entrée de menu ; nom de course + écurie, « Attends le départ… » ; question, juste/faux, « +1
   foulée », trébuchement (bonne réponse + 3 s) ; ni piste ni rang ; bilan de fin (place, foulées,
   bonnes réponses) ; refus en clair ; page rechargée → reprend.
4. **Abandon** → « Course annulée par ton prof » sur tous les écrans.
5. **Questions et corrections pour le prof** après la course : nouvel accès en lecture, prof de la
   course seul (revue de sécurité).
6. **Idée de David (2026-12-10)** : à la fin, revenir sur les questions **les moins réussies**.
   Il faut compter, par question de la course, les réponses justes et fausses (sans nom) →
   migration additive. **Question d'accès tranchée par David le 2026-12-10** : le prof de la course
   lit, par question, le nombre de réponses justes et fausses de sa classe (sans nom), jusqu'à
   l'effacement de la course ; élèves et autres : rien de plus. Écran : « Revenir sur les questions
   difficiles » après le podium, de la moins réussie à la plus réussie (« 4 justes sur 11 »),
   correction au clic, question tirée moins de 2 fois non classée.

## Existant à réutiliser (relevé le 2026-12-10)

- Questions tirées et corrigées par le serveur : `src/lib/server/evaluation-attempts.ts`
  (`drawSeriesQuestions`, `toPublicQuestion`, graines gardées côté serveur, verdict serveur, SRS).
- Temps réel : canaux privés + policies de `realtime.messages` (chat, troc) ;
  `docs/systeme/realtime.md`.
- Démineur en match : `src/lib/stores/multiplayer.svelte.ts` (canal public, postgres_changes).

## Architecture (validée par David le 2026-12-10)

- **A — avancée des écuries : le serveur l'annonce lui-même** après avoir corrigé une réponse, sur un
  canal privé de la course (ex. « Sinusborg : 18 foulées »), sans prénom ni réponse ; aucun élève ne
  peut y émettre. Écarté : chaque écran relit les positions en base à chaque bonne réponse (trop de
  lectures à 26 élèves).
- **B — effacement : chaque nuit**, des courses finies depuis plus de 2 h. Écarté : une heure après
  l'arrivée.
- **C — une seule course ouverte par classe** (David, 2026-12-10) : « Lancer » sur une classe qui a
  déjà une course non finie ramène à cette course ; « Abandonner cette course » l'efface tout de
  suite. Tenu aussi par la base (index unique, migration de la PR 2).
- **D — courses jamais finies effacées chaque nuit, créées depuis plus de 4 h** (David,
  2026-12-10). Écarté : 12 h (une course abandonnée l'après-midi survivrait une nuit de plus).
- **Découpage, une PR chacune** : (1) base : course, écuries, noms de course, droits, canal privé ;
  (2) serveur : lancer, rejoindre, répondre (correction serveur, trace, révisions), arrivée ;
  (3) écrans : bouton « Grand Prix » parmi les formes de série, tableau projeté, page de l'élève ;
  (4) effacement nocturne, doc système, vérifications à l'écran.

## Historique

### 2026-12-10 — ouverture

Phase 0 (session `course-chevaux`), maquette complète publiée et validée, ADR 0051 et 0052 sur `main`.

### 2026-12-10 — PR 1 (base)

- Quatre tables : `grand_prix_races` (course : prof, classe, série, code, écuries, longueur,
  état), `grand_prix_teams` (avancée, ligne d'arrivée figée au départ), `grand_prix_riders` (élève,
  écurie, nom de course, prochaine question, bilan, fin du trébuchement), `grand_prix_questions`
  (modèle + graine, service_role seul).
- Droits : lecture seule ; le prof de la course voit tout, un cavalier voit sa course, ses écuries
  et SA ligne. Aucune écriture client. Pas d'admin (moins de données lues sur des mineurs).
- Canal `grand-prix:<id>` : recevoir pour le prof et les cavaliers, aucune policy d'émission.
- Code de 4 signes (sans I, O, 0, 1), unique parmi les courses non finies.
- Revues : schéma lu sans faille d'accès (jointures embarquées, comptage, filtres, présence sondés
  par l'audit). Corrigé : CHECK vainqueur seulement à l'arrivée, arrivée après le départ ; index
  `created_at` pour effacer aussi les courses jamais finies ; tests durcis (refus = `CHANNEL_ERROR`,
  témoins du geste d'émission, anon strictement `42501`, questions + modèle `NO ACTION`, canal public
  de même nom). Reporté en PR 2 : fonction atomique de réponse ; vérifications serveur (prof, membre
  actif, `team_index < team_count`, ligne d'arrivée figée au départ).
- Mergée (#3830), migrée en prod le 2026-12-10 (seule migration en attente, vérifié).

### 2026-12-10 — phase 0 de la PR 2

Comportements validés (section ci-dessus) ; course individuelle ajoutée (8 au plus, lignes 5/10/15,
aucun rang sur l'appareil pendant la course) ; ADR 0051 complétée. Question d'accès : personne ne
gagne de lecture (fonctions service_role seules, index sans lecture, forme « Grand Prix » des
séances lue comme les autres formes).

### 2026-12-10 — PR 2 (serveur)

- Migration `20261210055258` : `format` (`teams` / `solo`, 8 couloirs), index « une course non finie
  par classe », instance figée des questions, lieu de trace `grand_prix` (écrit par le serveur seul),
  fonctions `grand_prix_join`, `_start`, `_answer`, `_stop` réservées à service_role, chacune sous
  verrou de la course (foulées sans perte, un seul vainqueur).
- Module `src/lib/server/grand-prix/race.ts`, annonces `announce.ts` (REST Realtime, privé), règles
  partagées `src/lib/grand-prix/rules.ts`, 7 routes. Tests : `grand-prix-serveur.test.ts` (15, rouges
  sans la migration), `grand-prix-parcours.test.ts` (8, vrai modèle, vraie correction), unitaires.
- **Écart avec ma phase 0, à signaler à David** : pas de `test_sessions` par cavalier. Depuis l'ADR
  0038, seules les évaluations écrivent des séances ; les autres formes de série laissent une trace
  par réponse (`skill_attempts`) et une révision. Le Grand Prix fait pareil (ADR 0052 point 2 :
  « comme dans les autres formes ») : trace `grand_prix`, sans durée (aucune durée allouée, CHECK)
  ni réponse tapée.
- Mergée (#3836), migrée en prod le 2026-12-10 (`--include-all` : horodatée avant une migration
  déjà poussée ; seule en attente, vérifié par `--dry-run`).
- Revues : `security-auditor` sans finding bloquant ; `code-reviewer` : abandon annoncé APRÈS
  l'effacement, test de bouclage des tours ajouté, 120 questions tirées au lancement (un cavalier
  très rapide revoit les mêmes nombres au-delà), refus clair si plus aucun nom libre, rollback
  signalé destructif (traces `grand_prix`). Notés : un élève retiré de la classe en pleine course
  continue (membre vérifié à l'inscription, ADR 0052 point 3) ; correction montrée après une erreur
  = réponse connue au tour suivant (accepté en phase 0).

### 2026-12-10 — PR 3 (écrans)

- Migration `20261210113936` : `grand_prix_questions.correct_count` / `wrong_count` (réussite par
  question, sans nom), incrémentés par `grand_prix_answer` (`create or replace`, même verrou).
  Tests d'intégration rouges sans elle (`grand-prix-parcours.test.ts`), verts avec.
- Serveur : `readRaceBoard` (tableau, jamais `student_id`), `readRaceQuestions` (course finie, prof
  seul) ; routes `GET /api/grand-prix/[id]` et `/questions`.
- Écrans : carte « Grand Prix » de `TestModeDialog` (prof seulement), `GrandPrixLaunchDialog`,
  tableau `/dashboard/teacher/grand-prix/[id]` (attente, piste, photo-finish, podium, questions
  difficiles), élève `/grand-prix` et `/grand-prix/[id]`. Règles pures `src/lib/grand-prix/display.ts`.
- Piège : `app.css` force la taille des `p`, `li`, `h1-h6` dans `main` (`!important`) → texte de
  taille propre dans un `div` ou un `span`.
- À l'écran : `e2e/verifs/grand-prix.spec.ts` (course par écuries entière, trébuchement tapé,
  questions difficiles, bilan ; course individuelle), vert sur `ordi-chrome`. Décor : classe
  « Grand Prix verifs » (eleve28, eleve29) et série du même nom, gardées en base locale.
- Choix d'écran à signaler à David : après le trébuchement, la correction reste affichée et
  l'élève repart par « Repartir » (le compte à rebours ne passe pas seul à la question suivante,
  pour qu'il ait le temps de lire) ; le dialogue de lancement ne liste pas les modèles de la série
  (titre seul).
- Revues : `security-auditor` (Opus) sans constat bloquant (2 faibles, aucune correction) ;
  `code-reviewer` (Opus) : 3 importants corrigés (carte de question rouverte après tout refus,
  relecture de l'état toutes les 12 s et au retour du réseau, relecture en retard ignorée si elle
  ferait reculer le statut ou la question) et 4 mineurs corrigés (arrivée par sa propre réponse
  sans seconde requête, canal raté retiré du cache, minuteurs du tableau annulés au démontage,
  annonces aux lecteurs d'écran par zone permanente).
- #3840 mergée (CI verte), `db:migrate` : seule `20261210113936` en attente, appliquée.
- Choix d'écran validés par David le 2026-12-10 : « Repartir » après le trébuchement (le compte à
  rebours est la pénalité, la correction se lit sans limite) ; titre seul dans la fenêtre de
  lancement (pas de liste des modèles).

### 2026-12-10 — phase 0 de la PR 4 (validée par David le 2026-12-10)

- Pas de nouveau cron : étape 4 de `run_cleanup_all()` (pg_cron `cleanup-all`, 2 h UTC), une étape
  en échec n'arrête pas les autres. `purge_grand_prix_races()` SECURITY DEFINER, serveur seul.
- Effacées : finies depuis plus de 2 h ; jamais finies (lobby, en cours) créées depuis plus de 4 h.
  Écuries, cavaliers, questions par cascade ; traces et révisions gardées.
- Question d'accès en miroir : le lendemain, le prof ne lit plus tableau, podium, questions
  difficiles ; l'élève plus son bilan. Écrans déjà prêts (404 « Course introuvable », retour à
  « Rejoindre »).
- Ouvert : go de David pour merger et `db:migrate` (migration destructive dans la durée).

### 2026-12-10 — PR 4 (effacement nocturne)

- Migration `20261210123758_grand_prix_effacement_nocturne.sql` ; test
  `tests/integration/grand-prix-effacement.test.ts` (vraie course jouée puis vieillie, 5 courses
  posées aux seuils, refus élève/prof `42501`, traces gardées, passage par `cleanup-all` et ses
  métadonnées) : rouge sans la migration (`PGRST202`), vert avec.
- Doc versée : `docs/systeme/grand-prix.md` § Effacement nocturne, `serveur.md` § 3,
  `base-de-donnees.md` § Grand Prix.
- Revues : `security-auditor` (Opus) sans finding bloquant ni important (droits, cascades bornées
  aux 4 tables, ordre des verrous avec `grand_prix_answer`, corps de `run_cleanup_all` en prod =
  baseline, 0 course en prod) ; corrigé : rollback en SQL complet. `code-reviewer` : doc précisée
  (job `success` même si l'étape 4 échoue, seul `grand_prix_success` le dit ; délais réels jusqu'à
  ~26 h / ~28 h), test du job sans comparaison d'horloges, `afterAll` gardé. Non fait : preuve
  qu'une étape en échec n'arrête pas les autres (bloc d'exception par étape, lu).
- À proposer à David plus tard : surveiller `grand_prix_success` dans le bilan de nuit.
- #3842 mergée (CI verte, 21 contrôles) sur go de David ; `db:migrate` : une migration plus récente
  d'une autre session déjà en prod → `db push --dry-run --include-all` (seule `20261210123758`),
  puis `--include-all`. Vérifié en prod (lecture) : deux fonctions SECURITY DEFINER,
  `search_path = public, pg_temp`, ni `anon` ni `authenticated` ; `run_cleanup_all` appelle
  `purge_grand_prix_races`. Journal archivé, chantier clos.

### 2026-12-10 — #3845 (échec de l'effacement visible)

- La tâche de nuit locale ne lit pas la prod : l'idée « surveiller dans le bilan de nuit » ne
  tenait pas. Option retenue par David (recommandée) : `run_cleanup_all` noté `failed`, avec
  `error_message`, si l'étape 4 échoue (migration `20261210140238`) ; visible sur
  `/dashboard/admin/cron`. Test rouge sans (`success`), vert avec ; revues sans finding bloquant.
- Mergée, `db:migrate` (seule en attente, `--include-all` après `--dry-run`), vérifiée en prod.
