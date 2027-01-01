---
rubrique: sous-le-capot
couvre:
  - 'supabase/migrations/**'
  - src/lib/types/database-helpers.ts
  - src/lib/server/exercise-versions.ts
verifie: 2026-12-10
---

# La base de données

## En clair

### Ce que ça fait

La base de données, c'est **l'armoire où Chiphre range tout** : les comptes, les écoles et les
classes, ce que le prof prépare (modèles de questions, exercices, fiches, chapitres, évaluations),
ce que les élèves font (réponses, révisions, notes), et la vie sociale (messagerie, chat, marché,
jeux). Elle compte **256 tables**, rangées en dix-sept domaines, et se trouve **à Paris**,
parce qu'elle garde des données d'élèves mineurs.

**Chaque ligne de chaque table a sa règle de lecture et d'écriture.** Quand une page demande des
données, la base ne rend que les lignes que la personne connectée a le droit de voir, et refuse
d'écrire ailleurs. Les grandes règles :

- **Le prof voit tous les élèves**, ceux de ses classes comme ceux qui n'en ont pas. Pour lui, une
  classe est un **dossier** qui range les élèves, pas une barrière.
- **L'admin** (le compte que le prof rejoint par élévation) voit presque tout ce que voit le prof,
  plus l'exploitation : erreurs, tâches planifiées ; il modifie aussi les réglages du site (tout compte connecté les lit).
- **L'élève voit son propre travail**, et ce qu'on lui a donné : les fiches, exercices et
  évaluations de ses classes, les chapitres visibles. Il ne voit jamais le travail d'un autre.
- **L'école est la frontière entre élèves** : amis, chat, marché et classements ne mettent en
  relation que des élèves de la même école. Un élève d'une autre école n'existe pas pour lui.
- **Le visiteur non connecté** ne lit que le contenu public : les modèles de questions publiés
  (Automaths), les programmes officiels et l'arbre des notions, le glossaire, la liste des écoles, les exercices publics, les constructions publiées (par une opération dédiée), quelle énigme est celle du jour (pas son texte), les tables de référence du démineur, et ce que contiennent les liens de partage qu'on lui envoie (cours, cahier de texte, fiche).
- **Certaines données ne sont lisibles par personne depuis une page** : seul le serveur y touche.
  Par exemple les graines de tirage d'une évaluation notée (pour qu'un élève ne puisse pas reconstituer ses questions et leurs réponses), ou les compteurs anti-abus. D'autres se lisent mais ne
  s'écrivent que par le serveur : l'élève voit son Palotin, il ne peut pas le modifier lui-même.

**Quelques opérations passent outre ces règles**, parce qu'elles doivent croiser des données que la
personne ne voit pas (par exemple lister les camarades de sa classe, ou créer un chat entre deux amis). Un test fait la liste de toutes celles qu'un compte peut appeler, chacune relue avec sa protection notée (qui peut l'appeler, ou pourquoi elle ne montre rien de personnel), et échoue si une nouvelle n'a pas été relue.

**La base change par étapes écrites**, jamais à la main : chaque changement (une table, une colonne,
une règle d'accès) est un petit fichier ajouté au dépôt, joué dans l'ordre. Il y en a plus de mille
depuis juin 2026. Ces fichiers sont joués partout : sur la base de l'ordinateur, celle des tests et celle de la production ; seule la copie de départ n'a pas été rejouée en production.

Pour qui veut le détail : la **liste complète des tables** est générée à part
([base-de-donnees-tables.md](base-de-donnees-tables.md)) ; la suite de cette page dit qui lit quoi,
domaine par domaine.

### Comment s'en servir

**David** n'utilise pas la base directement : il la voit à travers les pages. Ce qu'on lui
demande :

- **Trancher la question d'accès** avant tout changement de règle : « qui pourra lire quoi, qu'il ne
  pouvait pas lire avant ? » (ou, quand on retire une règle, « qui ne pourra plus lire ce qu'il
  lisait ? »). Claude la pose en français, avec un exemple, jamais le code.
- **Donner son accord avant toute perte de données** (une table ou une colonne effacée) : Claude
  s'arrête et explique ce qui sera perdu.
- **Écrire en production lui-même** quand il le faut (corriger une ligne, ranger un contenu) : Claude
  ne lit la production qu'en lecture seule et prépare la commande, David la lance.

**Claude** écrit les changements, les essaie sur la base de son ordinateur puis sur une base de
tests où de vrais comptes fictifs (prof, élèves de deux écoles, visiteur) vérifient que chacun voit
ce qu'il doit voir, et rien de plus. Un changement qui ne fait qu'ajouter part en production au
moment du merge ; un changement qui efface attend que le code qui n'en a plus besoin soit déjà en
production.

### Les décisions et pourquoi

- **Un seul prof, l'école comme frontière** (ADR 0002, 2026-06-17) : Chiphre sert la classe de
  David, pas un établissement. La base refuse un second compte prof ; un test qui en crée deux casse.
- **La base est en Europe** (Paris) : données de mineurs, RGPD.
- **Les règles d'accès sont dans la base elle-même**, pas seulement dans les pages : une page mal
  écrite ne peut pas montrer à un élève ce que la base lui refuse.
- **Une évaluation notée est corrigée par le serveur** (ADR 0015, 2026-09-30) : l'élève reçoit l'énoncé, mais les réponses attendues, les graines de tirage et la correction ne quittent jamais le serveur, qui corrige ce que l'élève envoie.
- **Une nouvelle table est fermée au visiteur par défaut** (2026-10-01), après l'audit d'août 2026 :
  une page publique doit l'ouvrir exprès. Le même audit avait trouvé que les profils étaient
  lisibles sans compte ; c'est fermé depuis, ce qui a fait tomber Automaths une fois en production
  (une règle cherchait le rôle du visiteur dans les profils) et a donné la règle actuelle.
- **Les succès ne sont plus lisibles par un visiteur** (choix de David du 2026-12-13).
- **Un point du programme qu'un élève a travaillé, ou qu'une séance du cahier de texte cite, ne peut pas être effacé** (2026-11-28) : il faut d'abord rattacher ce travail à un autre point. Les points sont le pivot du suivi (ADR 0020).
- **La forme de la base se lit dans le dépôt, jamais dans la production** : le code et la base
  qu'il attend arrivent ensemble dans la même PR, et la CI vérifie qu'ils sont d'accord.

### Ce qu'on pourrait améliorer

Des écarts ouverts au registre, tous invisibles pour un élève qui ne cherche pas :

- un élève connecté peut appeler une opération qui compte, pour un point du programme, les modèles
  en brouillon et les élèves qui l'ont travaillé (T48) ;
- un élève qui connaît l'identifiant d'un modèle en brouillon peut y enregistrer une tentative (L221) ;
- un élève peut rattacher sa propre réussite d'exercice à une autre affectation et fausser les statistiques de celle-ci (L223) ;
- une table des fiches, vide et qu'aucun code n'utilise plus, attend d'être effacée (M4).

Et des limites connues :

- La liste de ce que lit un visiteur a été **relevée dans les règles**, pas mesurée en production.
- La base de l'ordinateur part d'une copie de départ qui n'est **pas exactement** la production pour
  la partie des comptes : après un travail sur la connexion, il faut vérifier la production à part.
- Le prof voit tous les élèves : si Chiphre accueillait un jour plusieurs profs, les règles « du prof
  de cet élève » seraient à réécrire (elles ignorent déjà l'élève qu'on leur donne).

## Principe

La base Supabase (Postgres, région **EU**, `eu-west-3`) porte tout l'état de Chiphre : comptes,
classes, contenus du professeur (questions, exercices, fiches, chapitres), traces de travail des
élèves (tentatives, révisions, évaluations), échanges sociaux (messagerie, marché, jeux). Elle
contient des **données d'élèves mineurs** : la Row Level Security (RLS) est la frontière qui compte.

- **Liste complète des tables, colonnes et liens** : [base-de-donnees-tables.md](base-de-donnees-tables.md)
  (générée depuis `src/lib/types/database.ts` par `scripts/generate-db-doc.ts`, `pnpm db:doc`).
- **Vocabulaire** (professeur, classe, école, fiche, « publier »…) : [CONTEXT.md](../../CONTEXT.md).
- **Écrire une migration, la pousser, régénérer les types** : [pratiques/base-de-donnees.md](../pratiques/base-de-donnees.md).

Ce document explique **qui lit quoi**, les tables pivots et les pièges ; ni colonnes ni SQL (les migrations font foi).

---

## 1. Le modèle d'accès

Rôles : `profiles.role` vaut `teacher`, `admin` ou `student` ; le visiteur sans session est le rôle
Postgres `anon` ; le serveur utilise le client `service_role` (`src/lib/server/serviceRoleClient.ts`),
qui **contourne la RLS**. Décision figée : [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md).

- **Un seul professeur.** Le trigger `trg_enforce_single_teacher` (fonction
  `enforce_single_teacher`, BEFORE INSERT OR UPDATE OF `role` sur `profiles`) refuse un second
  compte `teacher`. Un test qui crée deux professeurs casse.
- **Le professeur voit tous les élèves**, hors-classe compris. La **classe est un dossier**, pas une
  frontière d'accès pour lui. Le professeur rejoint le compte admin par élévation côté serveur
  (`src/lib/server/adminElevation.ts`, garde `requireAdmin` dans `src/lib/server/middleware/auth.ts`),
  et la plupart des aides RLS incluent l'admin.
- **L'école est la frontière sociale** : tout ce qui met des élèves en relation (amitiés, chat, marché,
  classements) est borné par l'école (`profiles.school_id`).
- **Un élève hors-classe** doit pouvoir tout faire avec le professeur : une aide RLS bornée à la
  classe, côté professeur, est un bug.

_Vérifié le 2026-12-08._

### Les fonctions d'aide RLS réellement utilisées

Toutes `SECURITY DEFINER` (elles lisent `profiles` / `class_members` sans repasser par leur RLS).

| Fonction                                                                                                      | Vrai quand…                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `is_teacher_or_admin()`                                                                                       | l'appelant a le rôle `teacher` ou `admin`. **Pivot** : la plus utilisée des policies.                                                                                                                                                                                             |
| `is_admin()`                                                                                                  | l'appelant a le rôle `admin` (et lui seul : le professeur n'y passe pas).                                                                                                                                                                                                         |
| `is_my_student(p_student_id)`                                                                                 | = `is_teacher_or_admin()`. Le paramètre est **ignoré** (réservé à un retour éventuel du cloisonnement).                                                                                                                                                                           |
| `is_teacher_of_student(p_student_id)`                                                                         | `is_teacher_or_admin()` **et** l'élève a au moins une ligne dans `class_members` (tout statut).                                                                                                                                                                                   |
| `is_class_teacher(p_class_id)` · `is_teacher_of_class(p_class_id)`                                            | = `is_teacher_or_admin()` ; la classe est ignorée (les policies « du professeur de la classe », par exemple sur `student_warnings`, valent donc aussi pour l'admin ; l'insertion d'un avertissement exige en plus que l'élève soit inscrit dans la classe, adhésion active, L82). |
| `is_class_member(p_class_id)`                                                                                 | l'appelant a une adhésion **active** dans cette classe (depuis `20260915400000`).                                                                                                                                                                                                 |
| `is_class_student(p_class_id)`                                                                                | idem (adhésion active seulement depuis `20260915220000`).                                                                                                                                                                                                                         |
| `is_classmate(p_class_id)`                                                                                    | adhésion active de l'appelant **et** classe active (`classes.is_active`).                                                                                                                                                                                                         |
| `my_school()`                                                                                                 | `school_id` de l'appelant (NULL s'il n'est rattaché à aucune école).                                                                                                                                                                                                              |
| `same_school(p_other)`                                                                                        | l'autre compte est dans la même école, non NULL, que l'appelant.                                                                                                                                                                                                                  |
| `is_friend(id)` · `are_classmates(id)` · `has_pending_request_from(id)` · `shares_tournament(id)`             | ouvrent la lecture d'un **profil** d'élève à un autre élève (ami, camarade, demande en attente, tournoi commun).                                                                                                                                                                  |
| `student_has_worksheet_access(id)` · `student_has_exercise_access(id)` · `had_class_access_to_assignment(id)` | accès élève **recalculé** depuis les affectations et `class_members` (§ Fiches).                                                                                                                                                                                                  |

_Vérifié le 2026-12-08._

### Le visiteur non connecté (`anon`)

- Depuis `20261001120000_droits_par_defaut_sans_anon`, une **nouvelle** table ne donne **aucun**
  droit à `anon` : une page publique exige un `GRANT` explicite **et** une policy `TO anon`. Les tables
  plus anciennes ont perdu les droits d'`anon` quand aucune policy ne le visait, ni lui ni `PUBLIC`
  (`20261001170000_anon_retrait_droits_herites`) ; les autres les gardent : seule la RLS les protège.
- Une policy **sans clause `TO`** s'applique à `PUBLIC`, donc aussi à `anon`.
- `anon` n'a **aucun** droit sur `profiles` (incident C2 de l'audit d'août 2026, migration
  `20260902094000_security_profiles_anon_read`). Une policy évaluée pour `anon` qui lit `profiles` fait
  donc échouer **toute** la requête (`permission denied for table profiles`), au lieu de rendre zéro
  ligne : c'est ainsi que `/automaths` a répondu 500 en production. Les policies qui interrogent
  `profiles` doivent être `TO authenticated`. Garde : `tests/integration/automaths-anon-templates-rls.test.ts`.
  Même échec quand une policy évaluée pour `anon` appelle une fonction qu'il ne peut plus exécuter
  (`permission denied for function …`, cf. `python_files` ci-dessous).

Ce qu'`anon` peut lire, d'après les policies des migrations (relevé statique, non mesuré en prod) :
les `question_templates` publiés (réponses comprises : `/automaths` génère dans le navigateur) ; tout
`curriculum_points`, `curriculum_point_automatismes`, `grade_predecessors`, `classification_nodes`,
`source_types` (contenu public des programmes, ADR 0020) et le rangement des exercices lisibles
(`exercise_classifications`) ; la liste des thèmes d'exercice (`exercise_theme_groups`,
`exercise_themes`, `exercise_theme_nodes`) et les thèmes des exercices lisibles
(`exercise_theme_links`, ADR 0058, `20261221130337`) ; les sujets d'examen (`exam_papers`, champ calculé
`exam_paper_label`, `20261221170522`) ; les points du programme des exercices lisibles
(`exercise_curriculum_points`) et leur niveau calculé (vue `exercise_levels`, ADR 0058,
`20261221210556`) ; les liens `question_template_points` des modèles **publiés** (recherche
du catalogue Automaths, `20261118204254` ; brouillons exclus, garde
`tests/integration/automaths-anon-points-rls.test.ts`) ; les lignes `is_public` de `exercises`, `python_exercises`, `blockly_exercises` ;
les versions (`exercise_versions`) des exercices publics ; les entrées
visibles du dictionnaire (`dictionary_entries`, glossaire public) ; les tables de référence du démineur
(`minesweeper_achievements`, `minesweeper_reference_times`, `minesweeper_tournament_3bv_reference`) ;
`parody_evaluations` et leurs `resource_tags`, `tags`, `schools`, `riddle_of_the_day`, les
`geometry_figures` publiques (ADR 0027, sans leurs tags). Les
constructions publiées ne sont pas lisibles dans la table : `anon` les lit par
`get_public_constructions()` / `get_public_construction(p_id)` (`SECURITY DEFINER`, colonnes
projetées, `20261209141211`), et les parties de `minesweeper_games`
à leur joueur. `python_files` garde une policy `public` « `is_public` », mais une autre de ses
policies appelle `is_file_assigned_to_student`, qu'`anon` ne peut plus exécuter : sa lecture par
`anon` échoue (`permission denied for function`) ; seules des routes authentifiées la lisent.
`achievements` n'est pas lisible par `anon` : ses deux policies sont `TO authenticated`
(`20261213094842`, écart L153, choix de David du 2026-12-13) ; un visiteur reçoit zéro ligne, sans
erreur (garde `tests/integration/achievements-anon-rls.test.ts`).

_Vérifié le 2026-12-08._

---

## 2. Les domaines

Mêmes titres que la liste générée. Les accès décrits ont été lus dans les policies.

### Établissement et personnes

Comptes, écoles, années scolaires, classes et inscriptions.

- `profiles` (1 ligne par compte, même `id` que `auth.users`, créée par `handle_new_user` via le
  trigger `on_auth_user_created`) → `schools` par `school_id`.
- `classes` → `schools`, `school_years` ; `class_members` (`class_id`, `student_id`, `status`,
  `left_at`, unique sur le couple) est la **source de vérité des inscriptions** — pas les tableaux
  `class_ids` de `profiles` / `pending_students`.
- `pending_students` : élèves importés avant leur première connexion (géré par l'admin seul).
- `friendships`, `parental_consents`, `student_warnings`.

Accès :

- **Élève** : lit son profil, ses adhésions, ses classes, et les adhésions des classes **actives** où
  il est actif (`is_classmate`). Il lit le profil d'un autre élève seulement s'il est ami, camarade,
  demandeur d'amitié en attente ou co-participant d'un tournoi (ce dernier cas : consentement parental
  valide requis). **Un écran d'élève ne lit jamais `from('profiles')` pour un autre que soi** : il
  passe par `get_peer_profiles(ids)` (prénom, nom, avatar, rôle ; `src/lib/utils/peer-profiles.ts`),
  `search_peer_profiles(texte)` (recherche d'amis : même école et même niveau) ou
  `get_trade_offered_cards(échange)` (cartes offertes par l'autre), migration `20261231220828`, test
  `tests/integration/fiches-entre-eleves.test.ts`. Il modifie son profil sans pouvoir
  changer son `role`, son `status` ni son `school_id`, ni augmenter ses `gidouilles` ou son `bonus`,
  ni toucher à son avatar (voir « Avatar » ci-dessous), à `is_test`, à son niveau (`grade`), à
  `class_ids`, à ses cartes VIP ni aux champs de consentement
  (triggers `guard_profile_reserved_fields`, `guard_profile_consent_fields`, 42501). Il demande une amitié **dans son
  école seulement** (`same_school`).
- **Cours datés** (`class_lessons`, cours particuliers) : l'élève lit ceux de ses classes
  **actives**, sauf ceux sautés pour vacances (`skipped`) ; le professeur et l'admin lisent et
  écrivent ; personne d'autre.
- **Vacances des cours particuliers** (`20261227113212`) : l'élève lit le nom et les dates de celles
  de ses classes **actives** (`class_holidays`), jamais l'académie choisie
  (`class_holiday_settings`, professeur et admin seulement).
- **Lien d'agenda du professeur** (`lesson_calendar_links`, `20261227145745`) : il lit les dates de
  son lien, jamais l'empreinte (droits par colonne), et le crée ou le remplace par
  `replace_lesson_calendar_link` (prof et admin). `get_lesson_calendar` rend les cours au détenteur
  du lien : `service_role` seul. Rien pour l'élève ni le visiteur.
- **Agendas personnels du professeur** (`busy_calendars`, `20261227154225`) : il lit le nom et la date
  d'ajout des siens, jamais `url` (droits par colonne), les ajoute par `add_busy_calendar` (cinq au
  plus) et les retire. Le lien est lu par `service_role` seul. Rien pour un autre compte.
- **Fuseau de l'élève** (`classes.time_zone`, `20261227142337`) : lu avec la classe, réglé par le
  professeur et l'admin seulement ; `Europe/Paris` au départ. Les cours restent à l'heure de Paris.
- **Calendrier de l'école** (`school_years`, `school_holidays`, `academic_periods`, `class_schedules`) :
  l'élève lit l'emploi du temps de ses classes et les années, périodes et **vacances** de **son**
  école (`profiles.school_id`) ; les vacances depuis `20261215170547` (« Aujourd'hui » de « Mon
  travail » en a besoin pour situer le prochain cours, Q8 du chantier `aujourd-hui`). Jamais le
  calendrier d'une autre école. Le professeur et l'admin lisent celui de toutes les écoles
  (`20260913140000`) ; seul l'admin écrit les vacances. Le visiteur anonyme n'a aucun droit sur
  `school_holidays` (`20261219060937`). _Vérifié le 2026-12-19._
- **Professeur / admin** : lit et gère classes et adhésions, lit tous les profils d'élèves, les
  amitiés (et peut les supprimer), les consentements parentaux (que seul le serveur crée,
  modifie et supprime, `20261222151115`).
- **Création de profil** : par le serveur seulement (policy passée `TO service_role`, `20261001200000`).

**Avatar** (migration `20261106164739`, boutique d'avatars) : `profiles.avatar_url` est l'image
affichée partout, sauf une photo Google (écartée à l'affichage depuis le 2026-12-28 ; liens des élèves effacés par `20261228130154`, ceux de l'audit des comptes supprimés par `20261228163946`) ; `google_avatar_url` garde la photo Google (recopiée par le trigger
`keep_google_avatar_url_trg` quand une photo `https://lh3.googleusercontent.com/…` arrive dans
`avatar_url` sans avatar porté, et par `handle_new_user`, qui n'accepte que ces adresses) ;
`worn_avatar` est la clé de l'avatar de la boutique porté (clé composée vers `student_avatars` du
même élève, SET NULL). **Personne n'écrit ces trois colonnes par l'API**, ni l'élève, ni le prof,
ni l'admin : trigger `guard_profile_avatar_fields_trg` (42501 quand `current_user` est
`authenticated` ou `anon`), en plus de la policy d'auto-modification. Seuls le serveur
(`service_role`, ex. `/auth/callback`) et les fonctions de la boutique les écrivent. Test :
`tests/integration/boutique-avatars.test.ts`.

**Sortie d'une classe** : retirer un élève l'**archive** (`status = 'archived'`), il n'y a plus de
DELETE (`src/routes/api/admin/remove-from-class`). Le trigger `trg_class_members_left_at` pose
`left_at` au passage en `archived` (une fois, sans pouvoir être repoussé) et le remet à NULL en cas de
réintégration. `left_at` NULL = départ inconnu (les adhésions archivées avant 2026-09-13) : ne jamais
le remplacer par un `coalesce`. L'élève archivé relit ce qu'il a reçu, ne reçoit plus rien. Test :
`tests/integration/archived-member-stops-receiving.test.ts`.

**Élèves actifs, pour les mesures** (migration `20261112144816`) : `active_student_ids()` rend les
élèves réels (`is_test` faux) membres `active` d'au moins une classe — la définition d'« élève actif »
de [CONTEXT.md](../../CONTEXT.md#les-personnes-et-les-frontières). Toute mesure sur les élèves part
de là (`where student_id in (select student_id from public.active_student_ids())`), jamais de
`profiles` entier : il mêle les comptes des années passées (adhésions archivées au passage
d'année), les élèves hors-classe et les élèves de test. `security invoker`, exécution réservée à `service_role` (scripts serveur) et à `supabase_read_only_user` (l'outil Supabase en lecture seule, qui lit déjà toutes les tables ; migration `20261112154105`) — 42501 pour `anon` et `authenticated`. Test : `tests/integration/eleves-actifs.test.ts`.

**Notes de cours** (migration `20261228112949`, ADR 0061) : `class_note_folders` (une classe ↔ un
dossier Google Drive, unique dans les deux sens) et `class_note_hidden_files` (notes masquées,
effacées avec l'association). Lues et écrites par le prof et l'admin seulement ; l'élève passe par le
serveur, qui vérifie son inscription active. Les PDF ne sont pas en base. Test :
`tests/integration/notes-de-cours-dossiers.test.ts`. Voir
[cours-et-chapitres.md § Notes de cours](cours-et-chapitres.md#notes-de-cours-google-drive).

**Cours particuliers** (migration `20261124224822`, chantier `invitation-cours-particulier`) :
`schools.is_private_lessons` marque l'école des cours particuliers (Akadada), une seule au plus
(index unique partiel). `private_lesson_invitations` : invitation d'un élève par un lien envoyé au
parent (prénom, adresse du parent, niveau — même liste que `classes_grade_check` —, échéance de
7 jours, classe existante choisie ou null — `target_class_id`, migration `20261227094748` —, envoi du lien actuel, au plus 5 envois, annulation, réservation `claimed_at` pendant la
création du compte, utilisation, compte et classe créés, posés seulement une fois utilisée). Compte
de l'élève effacé : l'invitation part avec lui (`on delete cascade`). Lue par le prof et l'admin (`is_teacher_or_admin`), jamais l'empreinte du
lien (droits par colonne) ; **aucune écriture par un compte connecté** : le serveur l'écrit en
`service_role`. Le lien est stocké **haché** (sha256). `get_private_lesson_invitation(p_token)`,
`service_role` seul, rend prénom, niveau, école et échéance d'une invitation encore valable, `null`
dans tous les autres cas. Test : `tests/integration/invitations-cours-particuliers.test.ts`.
`class_name` (migration `20261227131312`) : nom de la classe neuve, choisi par l'admin, lu par le
serveur seul. Passage d'un compte existant (migration `20261227123721`) : `transfer_student_id` (une demande ouverte
par élève, index unique partiel) et `student_email`, fermée aux comptes connectés et effacée à
l'accord ou à l'annulation. `apply_private_lesson_transfer`, `service_role` seul, fait le passage en une
transaction ; `get_private_lesson_invitation` rend aussi `is_transfer`. Test :
`tests/integration/passage-cours-particulier.test.ts`.
Une invitation finie (utilisée, annulée, expirée) est **effacée 30 jours après sa fin** par le
cron Vercel quotidien `api/cron/invitations-cours-particulier` (décision 8) ; écrans et écritures du
serveur : [comptes-classes-ecoles.md § Admin : cours particuliers](comptes-classes-ecoles.md#admin--cours-particuliers).

**Adresse personnelle d'un élève** (migration `20261227102615`, chantier `parcours-inscription`) :
`student_emails`, une ligne par élève : adresse confirmée (unique) et demande en attente (échéance,
envoi, `pending_taken` quand elle sert à un autre compte, `confirm_attempts` : identifiants essayés
sur la page du lien, 5 au plus). Lue par le prof, l'admin et l'élève
lui-même, jamais l'empreinte du lien (droits par colonne), ni `email_sent_at`, `pending_taken` et
`confirm_attempts`, lues par le serveur pour la fiche ; aucune écriture par un compte connecté.
`resolve_student_login_email` et `student_email_is_taken` : `service_role` seul. Effacée avec le compte ;
demande jamais confirmée effacée 30 jours après son échéance. Test :
`tests/integration/adresse-personnelle-eleve.test.ts` ; usage : [auth.md](auth.md#ladresse-personnelle-de-lélève).

**Groupes de la classe** (ADR 0054, migration `20261211115426`, chantier `groupes-eleves`) :
`class_groups` (nom de 1 à 40 caractères sans espace en bord, unique dans la classe casse
ignorée, 12 au plus par classe → `GR001`) et `class_group_members` (clé primaire
`(class_id, student_id)` : **un groupe au plus par élève et par classe** ; clé composite
`(group_id, class_id)` vers le groupe, qui interdit un groupe d'une classe avec la classe d'une
autre). Seul un élève **actif** de la classe entre dans un groupe (`GR002`, déclencheur
`class_group_members_eleve_actif`) ; un élève archivé, déplacé ou retiré de la classe **sort de ses
groupes** (déclencheurs `class_members_quitte_ses_groupes` et `…_supprime_…` sur `class_members`).
`set_class_group_members(p_group_id, p_student_ids)` fixe d'un geste les élèves d'un groupe : ceux
d'un autre groupe de la classe en changent ; la fonction rend les déplacés et le nom du groupe
quitté (tout ou rien ; `GR003` groupe introuvable, `GR004` plus de 200 élèves). Tout en
`security invoker`, **sauf** le nettoyage au départ (`class_member_quitte_ses_groupes`, DEFINER
depuis `20261211121641`) : la suppression d'un compte efface ses adhésions en cascade sous le rôle
`supabase_auth_admin`, sans droit sur les groupes ; en INVOKER, toute suppression de compte d'un
élève en groupe échouait. Accès : **professeur et admin seulement** (`is_teacher_or_admin`) ; **un élève
ne lit aucune ligne**, pas même la sienne (le nom d'un groupe ne lui est jamais visible) ; `anon`
rien. Écran : carte « Groupes » de la page Classes
([comptes-classes-ecoles.md § Professeur](comptes-classes-ecoles.md#professeur)). Test :
`tests/integration/groupes-de-la-classe.test.ts`. La recopie dans une distribution de fiche :
§ Fiches, « Groupes d'une distribution ».

**Import d'élèves** : deux ordres possibles, à toujours considérer. Import puis connexion : la ligne
`pending_students` est activée à la première connexion (`handle_new_user` crée profil et
adhésions), puis effacée par le trigger `purge_pending_student_on_activation_trg`. Connexion avant import : il faut insérer
directement dans `class_members`.

Code : `src/lib/server/students.ts`, `src/lib/server/auth.ts`, `src/lib/server/middleware/auth.ts`,
`src/routes/(protected)/dashboard/admin/import-students`, `src/routes/api/consent`. Auth et
consentement : [auth.md](auth.md), [conformite/](conformite/README.md).

_Vérifié le 2026-12-08._

### Programme et suivi par compétences

Deux référentiels, deux usages (la famille A, ex-`skills`, n'existe plus :
[ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md)).

|            | Arbre des contenus du programme                                               | Compétences mathématiques                                                 |
| ---------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Hiérarchie | `classification_nodes` (branche > notion > sous-notion) → `curriculum_points` | `math_competences` → `math_competence_subdimensions` → `observables`      |
| Saisie     | `skill_attempts.template_id` (réussite automatique)                           | `skill_attempts.observable_id` + `code` `plus`/`minus` (jugement du prof) |
| Cache      | `student_point_state`                                                         | `student_observable_state` → `student_competence_level`                   |

- **`curriculum_points` est le grain unique** : couverture du programme, tagging des ressources et
  acquisition de l'élève s'y accrochent. `code` (`1SPE-201`, `6-101`), posé par la migration qui crée le point, est le seul
  identifiant lisible et stable d'un environnement à l'autre. Un point se retire par `archived_at`, pas
  par DELETE : l'application n'expose plus de suppression (C5 étape 3) ; seuls le libellé et
  l'archivage d'un point se modifient (PATCH `/api/teacher/curriculum/points/[pointId]`).
  `curriculum_point_reference_counts` (DEFINER) reste en base pour les blocs de suppression de
  point qu'une migration écrirait (aucun ne l'appelle aujourd'hui hors rollback commenté) :
  réservée au client service et à `postgres` depuis `20261221111352` (T48), elle compte aussi les
  Bêtes d'élève (`student_beasts`, clé `student_beasts`, L229), dont le lien au point est
  vidé (SET NULL) à la suppression.
- **Arbre et programme (ADR 0019, 0020)** : `classification_nodes` (branche > notion > sous-notion),
  `source_types`, `exercise_classifications`, `grade_predecessors` (parcours, `grade_ancestors()`), et
  sur `curriculum_points` les colonnes `node_id` (obligatoire), `grade`, `rubrique` ; `rang` est ignoré.
  L'ancienne génération (thème → objectif → point, `curriculum_themes`, `curriculum_objectives`,
  `objective_id`) est supprimée par `20261022080000_suppression_ancien_programme` (C5, étape 4) ; copie
  figée dans [docs/archive/arbre-notions/ancien-programme/](../archive/arbre-notions/ancien-programme/README.md).
  Noms anglais des nœuds ([ADR 0043](../adr/0043-noms-anglais-des-noeuds-de-l-arbre.md)) :
  `classification_nodes.translations` (`{"en": {"name": "…"}}`, `{}` par défaut, nom non vide de 200 caractères au plus, forme vérifiée par
  `classification_nodes_translations_shape`), écrits par l'admin, lus par tous ; les deux fonctions
  des liens de partage de fiche (`get_worksheet_by_share_token`,
  `get_course_worksheet_by_share_token`) rendent `classifications[].translations`. Les 637 nœuds actifs ont leur nom
  anglais depuis `20261124204132` (migration de données, nœuds retrouvés par leur chemin
  « Branche > Notion > Sous-notion », les identifiants différant d'une base à l'autre) ; les
  nœuds archivés n'en ont pas. Un nœud créé ensuite naît sans nom anglais (`{}`), sauf si sa
  migration le donne (ainsi `20261127110709`).
- **Régime d'acquisition** (`regime_acquisition`) : `fluence` = ≥ 5 réussites et ≥ 3 sur les 5
  derniers résultats ; `diversite` = ≥ 2 modèles distincts réussis et aucun échec sur les 3 derniers.
  Un **résultat** = la dernière réponse du jour (Paris) à un modèle, et il faut dans les deux cas des
  réussites sur **deux jours** (`success_days`, migration `20261223105745`,
  [ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)) : un modèle refait dix fois le même soir compte une fois.
  **À remédier** (`needs_remediation`) se lit autrement : point non acquis et au moins 2 échecs parmi les 3
  ou 5 dernières **réponses**, chacune comptée, sauf un échec rattrapé le même jour (dernière réponse du jour
  juste, même modèle). Les cartes de cours ne comptent pas.
- **`curriculum_point_automatismes`** : un point « automatisme » l'est **pour un niveau** (liste
  publiée par un programme), pas dans l'absolu.
- **`skill_attempts` est la source unique des faits**, immuable (aucune policy UPDATE hors admin ;
  DELETE : l'admin, et le prof pour les seules observations `teacher` d'une tâche,
  `skill_attempts_delete_teacher_task`, L39). Sa date (`created_at`) est posée par la base pour toute
  écriture faite avec le jeton d'un utilisateur (`trg_skill_attempts_set_date`). Un CHECK impose le XOR entre les deux régimes. Le
  trigger `trg_skill_attempts_after_insert` recalcule les caches (`update_student_point_state`,
  `update_student_observable_state` → `update_student_competence_level`) ;
  `trg_skill_attempts_after_delete` (par requête) recalcule ceux des observations effacées. Les
  caches ne s'écrivent que par ces triggers (l'admin garde une policy ALL, inutilisée par le code).
- **Saisie d'une tâche** (`20261128135334`) : `save_evaluation_task_grid(p_task_id, p_rows)`,
  `security invoker`, efface puis réécrit en une transaction la grille de la tâche des seuls élèves
  de `p_rows` (un élève archivé depuis garde ses observations), 5 000 lignes au plus, codes `plus` /
  `minus` ; elle lève si une de ces lignes n'a pas pu être effacée (refus RLS), au lieu de doubler
  la grille. Seul chemin d'écriture de la page de saisie. Le trigger de suppression ne recalcule
  pas le cache d'un élève supprimé (cascade d'un compte : ses caches partent avec lui).
- **Contenu d'une trace** ([ADR 0038](../adr/0038-contenu-d-une-trace.md), `20261111092522`) :
  colonnes facultatives `place` (lieu : `flash_cards`, `typing`, `mock_test`, `number_race`, `review`,
  `evaluation`, `descente`, `grand_prix`, `czar`, `recreation`), `response_ms`, `allotted_ms`, `end_reason` (`validated` / `timeout`), `seed`,
  `answer_parts` (une chaîne par case) et `part_verdicts` (juste / faux par case). Bornes **et**
  cohérence par lieu en CHECK, parce que l'élève insère ses traces directement par PostgREST :
  50 cases, 2 000 caractères par case et 10 000 en tout (`trace_answer_parts_valid`), durées 0-24 h ; durées et fin
  seulement en `mock_test` / `number_race` / `evaluation` ; réponse seulement en `typing` /
  `mock_test` / `number_race` / `descente` (`20261224004420`), avec autant de verdicts que de cases ; sans lieu, aucune de ces
  colonnes (anciennes traces). Mêmes lecteurs que le reste de la ligne : l'élève, le professeur.
  Une trace `evaluation` (contrôle), `descente` (combat de la Descente de la Vistule),
  `grand_prix` (Grand Prix de Phynances, ni durée ni réponse), `czar` (Bataille contre le Czar,
  idem) ou `recreation` (Comptes de Mère Ubu, Épures d'Achras, Péages d'Empoche-les-Bains, idem) est **écrite par le serveur seulement** : la policy `skill_attempts_insert_own_student` la
  refuse à l'élève (`place not in ('evaluation', 'descente', 'grand_prix', 'czar', 'recreation')`,
  `20261111111212`, `20261118060323`, `20261210055258`, `20261213113628` puis `20261223182011`) ; ses traces sans
  lieu restent acceptées.
  **Répondu en QCM** (`20261121234509`, idée 4 du chantier `idees-format`) : `answered_as_choice`,
  faux par défaut, vrai quand l'élève a répondu en QCM à une case que le prof a mise « en QCM » ;
  CHECK : seulement en `source = 'auto'` et en `typing` / `mock_test` / `number_race` /
  `evaluation`, ou en révision (lieu `review` : « Lancer en QCM », `source = 'student_self'`,
  `20261217094730`, puis aussi `auto`, `20261227150032` : le site corrige).
  **Purge de fin d'année** (L6, `20261111224115`) : chaque dimanche (tâche pg_cron
  `rgpd-retention-cleanup`, hors migrations : non vérifié le 2026-12-08), `purge_trace_answers()`
  (appelée par `run_cleanup_expired_data`, exécutable par `service_role` seul) remet `answer_parts` et `part_verdicts` à
  NULL pour les traces créées avant le 1er août de l'année scolaire en cours (minuit, heure de
  Paris, `trace_answers_cutoff`) ; seule mise à jour de la ligne après son insertion.
- **Régularité comptée en base** (`20261112210248`) : `class_regularity_weeks(p_class_id,
p_first_day, p_min_traces)` rend, par élève `active` de la classe et par semaine (lundi), le
  nombre de jours de Paris à au moins `p_min_traces` traces autonomes (`auto`/`srs`/`student_self`,
  hors lieu `evaluation`, sans lieu compté) depuis `p_first_day`. `security invoker` : la RLS de
  l'appelant s'applique (le professeur compte ce qu'il lit déjà, un élève ses seules traces) ;
  exécution à `authenticated`, 42501 pour `anon`. Sert la grille de régularité du professeur
  ([analytique-prof.md](analytique-prof.md), widget C). Test :
  `tests/integration/regularite-comptee-en-base.test.ts`.
- **Taux de réussite compté en base** (`20261114173810`) : `class_template_success(p_class_id,
p_first_day)` rend, par élève `active` de la classe et par modèle (`template_id` non NULL), les
  réponses prouvées faites et justes (sources `auto`/`teacher`, contrôles compris) et les réponses
  déclarées faites (`srs`/`student_self`), depuis `p_first_day` (jour de Paris). `security invoker`
  (RLS de l'appelant), exécution à `authenticated`, 42501 pour `anon`. Sert le widget « Taux de
  réussite » de l'analytique ([analytique-prof.md](analytique-prof.md)), qui la lit par pages
  (`max_rows`) ; tests : `tests/integration/taux-par-point-compte-en-base.test.ts`.
- **Position d'affichage** : `curriculum_points.display_order` est fixé par la migration qui crée le
  point (ordre du BO) ; les triggers `*_place_last` et les fonctions `reorder_curriculum_*` ont été
  supprimés par `20261022080000` (C5, étape 4).

Accès : arbre et compétences lisibles par tout compte connecté (et une partie par `anon`, § 1) ;
points (`curriculum_points`) et `curriculum_point_automatismes` écrits par le professeur / admin ;
compétences, `classification_nodes`, `source_types` et `grade_predecessors` écrits par l'admin.
L'élève lit **ses** tentatives et **ses** caches ; le professeur ceux de tous les élèves
(`is_my_student`). L'élève insère ses tentatives `auto`/`srs`/`student_self` (jamais au lieu `evaluation` ni
`descente`) ; le professeur insère les `teacher`.

Code : `src/lib/server/curriculum.ts`, `src/lib/server/programme-tree.ts` (arbre branche > notion >
points d'un niveau), `src/lib/server/curriculum-coverage.ts`,
`src/lib/server/competences/`, `src/lib/server/stats/`, `src/routes/api/teacher/curriculum`,
`src/routes/(protected)/dashboard/teacher/programme`. Types : `SkillAttempt` (discriminé, à préférer à
`Tables<'skill_attempts'>`) dans `src/lib/types/database-helpers.ts`, `MissingForNext` dans
`src/lib/types/skills.ts`.

_Vérifié le 2026-12-08._

### Questions et exercices

- `question_templates` : le modèle de question (énoncé paramétré, `variations`, cases, correction),
  rangé dans l'arbre des notions par `classification_node_id`. Les anciens `theme` / `domain` /
  `subdomain` et l'index unique `idx_question_templates_unique_category` ont été supprimés par
  `20261104224856` ([ADR 0035](../adr/0035-une-serie-enregistre-des-modeles.md)). Le sens « produit » de `AB` (matrices), jadis déduit du thème `Graphes et matrices`, est
  déclaré dans `shared.capitalPairs` : l'éditeur l'écrit, `20261104165734` l'a posé sur les modèles
  existants de ce thème. `question_template_points` le tague aux points du programme (**RESTRICT** côté point : pivot de
  l'acquisition) ; `anon` en lit les liens des modèles publiés (`20261118204254`).
- `question_template_reviews` (depuis `20261029150000`) : le verdict de relecture d'un modèle
  (`valide` / `a_revoir` + commentaire), un par modèle, posé depuis `/dev/modeles`. **Admin seul** en
  lecture comme en écriture (`is_admin()`), anon refusé (42501) ; auteur et date posés par un trigger
  (sauf en service_role, pour la reprise des verdicts des artefacts) ; CASCADE avec le modèle.
- `series` : composition de questions (`items` : une ligne par modèle, nombre, durée), verrouillée dès qu'un élève a
  commencé ; `notion_node_id` et `series_type` facultatifs (bloc « Je vérifie que j'ai compris »
  d'un chapitre, `20261201090117`), puis `group_name` et `part_name` (texte libre, 80 caractères au
  plus, jamais vide, `20261201105031`), tous hors du verrou : [evaluations.md](evaluations.md).
  ⚠️ Le verrou (`series_lock_guard`) compare une **liste** de colonnes (`title`, `description`,
  `grade`, `items`, `created_by`) : une future colonne de contenu ajoutée à `series` restera
  modifiable sur une série verrouillée tant qu'on ne l'y ajoute pas.
  `chapter_series.form` : `flash`, `interactive` ou `typing` (Saisie, même migration).
- `series_assignments` (migration `20261225104653`) : une série donnée à **un élève** (échéance et
  consigne facultatives), une fois par élève. Lue par le prof (`is_teacher()`, l'admin **non**) et par
  l'élève concerné. Écrite par le prof à son nom, pour **sa** série, à un élève actif d'une de ses
  classes. Clé NO ACTION vers `series` : une série donnée ne se supprime pas.
- `series_assignment_runs` : chaque passage **terminé** d'une série donnée (justes, total, modèles
  ratés). **Écrit par le serveur seul** (client service) ; lu par l'élève (les siens) et le prof ; effacé
  avec le don. `get_my_series_assignments()` (SECURITY DEFINER, sans paramètre) rend à l'élève connecté
  le titre de ses séries : `series` lui reste fermée.
- `exercises` (+ `exercise_curriculum_points`, `exercise_classifications`, `exercise_theme_links`) ; `exercise_assignments`
  (à un élève ou une classe), `exercise_completions`, `student_exercise_mastery` (auto-évaluation
  maîtrisé / à revoir).
  - Images : bucket public `exercise-images` : tout le monde lit, seul le prof dépose, remplace et
    retire les siennes (`20261225075851`, règles de la prod).
  - `exercise_completions` : une ligne par (exercice, élève). `get_assignment_completion_stats`
    (page « Donner ») compte les élèves ciblés par exercice, et non par `assignment_id` : un
    « terminé » posé avant l'affectation compte (V285, `20261219063914`) ; affectation `public` :
    seuls les marquages rattachés à elle. `assignment_id` ne peut viser qu'une affectation du même
    exercice qui vise l'élève (lui, une de ses classes, ou publique) : déclencheur SECURITY DEFINER
    `check_completion_assignment_targets_student`, 23514 sinon, quand le rattachement, l'exercice ou l'élève de la ligne change (L223,
    `20261219162941`).
  - `exercises.search_text` : colonne générée, titre et source repliés par `search_fold`
    (minuscules, sans accents ; IMMUTABLE, translittération à la main comme `tag_slug`), cherchée
    par `ilike` depuis la banque (L222, `20261219162725`).
  - Thèmes d'exercice (ADR 0058, `20261221130337`) : `exercise_theme_groups` et `exercise_themes`
    (liste fermée, écrite par l'admin), `exercise_theme_links` (thèmes choisis, policies calquées sur
    `exercise_classifications`, trigger `exercise_theme_links_active_theme` qui refuse un thème
    archivé en 23514), `exercise_theme_nodes` (correspondance dépliée, une ligne par nœud). Détail
    dans [exercices.md](exercices.md#modèle-de-données). _Vérifié le 2026-12-21._
  - Sujets d'examen (ADR 0058, `20261221170522`) : `exam_papers` (créés par le prof ou l'admin,
    corrigés et supprimés par l'admin) ; `exercises.exam_paper_id` + `exam_exercise_number` ;
    **`exercises.source` écrite par la base** quand l'exercice a un sujet (trigger
    `exercises_exam_source`, et `exam_papers_rewrite_sources` en SECURITY DEFINER quand l'admin
    corrige un sujet). Détail dans [exercices.md](exercices.md#modèle-de-données). _Vérifié le
    2026-12-21._
  - `exercises.search_indexed` (« Afficher sur Google », depuis `20261016100000`) : case distincte de
    `is_public`, fausse par défaut ; elle décide seule si un exercice public entre dans le sitemap
    (`src/lib/server/sitemap-exercises.ts`) et perd sa balise `noindex`
    (`src/routes/(public)/exercice/[slug]/+page.server.ts`, qui la garde aussi pour une ouverture
    par jeton). CHECK `exercises_search_indexed_requires_public` (23514) : un exercice privé ne peut
    pas être affiché sur Google, et dépublier exige de décocher Google dans la même mise à jour. La
    colonne suit les droits de la ligne (aucune policy ni GRANT propre).
  - `exercises.translations` (titre en anglais, depuis `20261125055853`) : `{"en": {"title": …}}`,
    NULL = français seulement ; même forme que `worksheets.translations`. Suit les droits de la
    ligne (personne ne gagne d'accès, David, 2026-11-25) ; aucun CHECK, la lecture
    (`asRowTranslations`) écarte une forme inattendue.
  - `exercises.category` et `exercises.format` ([ADR 0058](../adr/0058-classement-des-exercices.md),
    `20261221094543`, `20261221121912`) : catégorie `technique`, `application`, `synthese`,
    `recherche`, seules valeurs du CHECK `exercises_category_check` (23514) ; les lignes
    `automatisme` (ancien nom de `technique`) ont été renommées, `updated_at` gardé. Un ancien
    export ou une sauvegarde JSON en `automatisme` se convertit à la lecture (`fromFormerCategory`) ;
    un vieux dump SQL rejoué tel quel serait refusé.
    `format` : `classic` (défaut), `mcq`, `true_false`, CHECK `exercises_format_check` (23514), posé
    exprès, jamais déduit d'un bloc `choix`. Suit les droits de la ligne (aucune policy neuve) ;
    `save_exercise_with_version` l'écrit comme toute colonne d'identité.
    La lecture par jeton de partage ne rend pas `format` : un exercice ouvert par jeton se lit
    `classic` (sans effet tant que la page publique n'affiche pas le format).
    Test : `tests/integration/exercices-categorie-format.test.ts`. _Vérifié le 2026-12-21._
  - Niveau calculé ([ADR 0058](../adr/0058-classement-des-exercices.md), `20261221210556`,
    `20261222171436`) : vue
    `exercise_levels` (`security_invoker`), calculée à la lecture, jamais stockée — le premier niveau
    du parcours (`grade_predecessors`) où tous les points de l'exercice sont vus, programmes parallèles
    lus chacun de son côté, à défaut tous ses nœuds (points de leur descendance) ; colonnes `basis`, `computed_grades`, `unlinked_node_ids`,
    `extra_grades`. `exercises.extra_grades` (« possible aussi en… », `{}` par défaut, CHECK
    `exercises_extra_grades_valid`) suit les droits de la ligne. La migration ajoute au parcours
    `T_EXP ← T_SPE` (la ligne `T_EXP ← 1_SPE` reste) et la policy « Read curriculum points of
    readable exercises » sur `exercise_curriculum_points` (anon + authenticated, même clause que
    les rangements ; écriture inchangée, prof et admin). Mesure locale : 0,4 ms pour un exercice,
    36 ms pour 459. Détail : [exercices.md](exercices.md). Test :
    `tests/integration/exercices-niveau-calcule.test.ts`. _Vérifié le 2026-12-21._
  - Hors programme ([ADR 0058](../adr/0058-classement-des-exercices.md), `20261224070502`) :
    `exercises.off_programme` (suit les droits de la ligne ; CHECK
    `exercises_off_programme_requires_grade` : un niveau dans `extra_grades`) ;
    `exercise_off_programme_notes`, la note du prof, une policy unique : l'auteur de l'exercice et
    l'admin, rien pour `anon`. Déclencheurs `SECURITY DEFINER` gardés prof ou admin :
    `exercises_off_programme_guard` (case refusée s'il reste des points) et
    `exercise_curriculum_points_refuse_off_programme` (point refusé si la case est cochée), sous le
    même verrou consultatif. `exercise_levels` rend `off_programme`, sans niveau calculé. Test :
    `tests/integration/exercices-hors-programme.test.ts`. _Vérifié le 2026-12-24._
  - Recherche filtrée ([ADR 0058](../adr/0058-classement-des-exercices.md) point 9,
    `20261221221812`, `20261222150345`, `20261224070502`) : fonction `search_exercise_bank(...)` (SECURITY INVOKER, `search_path` vide,
    `authenticated` et `service_role` seulement) qui reçoit tous les filtres de la banque (notion avec
    descendance, thèmes OU par groupe et ET entre groupes, niveau affiché lu dans `exercise_levels`,
    catégorie, format, tags, source, année et centre du sujet, correction, classe à qui l'exercice n'est pas encore donné, mots du titre, de la source
    et des énoncés de la dernière version) et rend les identifiants de la page avec le total
    (`count(*) over ()`) ; bornée même par un appel direct (20 nœuds, 20 thèmes, 20 tags, 200
    caractères ; un nœud ou un thème inconnu est ignoré). Sous la RLS de l'appelant : elle ne rend rien qu'il ne lise déjà. Mesure
    locale : 4 ms sans filtre, ~50 ms avec niveau ou recherche dans l'énoncé (459 exercices).
    Test : `tests/integration/exercices-filtres.test.ts`. _Vérifié le 2026-12-22._
- `exercise_versions` (ADR 0044, `20261125163605`) : les versions successives d'un exercice
  (`number` ≥ 1, unique par exercice ; `note` facultative, 1 à 500 caractères). Elles portent le
  **contenu** (`variations`, `shared`, `generic_functions`, mêmes CHECK que sur `exercises`) ; la
  ligne d'`exercises` garde la fiche d'identité. Hors fiche, on lit la dernière (plus grand
  numéro) ; dans une fiche, celle de `worksheet_exercises.exercise_version_id`. Le code lit et
  écrit le contenu par `src/lib/server/exercise-versions.ts`, sauf la sauvegarde et la restauration
  admin (`src/lib/server/admin/exercise-backup.ts`) et la lecture des variations dans le traitement
  d'un signalement (`api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]`). Reprise : chaque exercice
  existant est devenu sa v1. Les anciennes colonnes de contenu d'`exercises` sont supprimées
  (`20261126221127`, PR 4, destructive : réconciliées avant, 428 exercices sur 428 identiques à
  leur v1), avec cinq fonctions mortes qui les lisaient (`get_my|teacher|all_exercise_assignments`,
  `exercise_has_multiple_variations`, `exercise_variation_count`). `exercises.variables`, vide, est
  partie ensuite avec `is_exercise_parameterized` (`20261225070839`). `get_shared_exercise`
  rend un objet explicite : la fiche d'identité, le niveau calculé, les thèmes et le contenu de la
  dernière version.
  Accès (`20261222131834`) : une version porte la correction, elle se lit donc **moins** que son
  exercice : par tous si l'exercice est public, par son auteur, et par l'élève à qui il est donné
  **seul** (`student_has_direct_exercise_access`). ⚠️ L'élève qui n'a l'exercice que par une fiche lit
  sa fiche d'identité, jamais sa version : zéro ligne, sans erreur. Le serveur la lit pour lui
  (`worksheets/line-contents.ts`). Elle s'écrit par le prof auteur. Test :
  `tests/integration/corrections-fiches-base.test.ts`. Fonctions (`20261125183550`, PR 2, toutes avec les droits de l'appelant) :
  `latest_exercise_versions(ids)` rend la dernière version de chaque exercice (une ligne par
  exercice, jamais tronquée par la limite de lignes de PostgREST) ; `create_exercise_version`
  (« Nouvelle version ») recopie la dernière au numéro suivant (`created_by` = l'appelant, ou, sans
  compte connecté, l'auteur de la version recopiée) ; `save_exercise_with_version` écrit ensemble la
  fiche d'identité (clés = colonnes d'`exercises`, inconnue ou interdite → 22023) et le contenu
  d'une version, tout ou rien. Déclencheur `exercise_versions_touch_exercise` : toute écriture
  d'une version remet à jour `exercises.updated_at` (y compris une restauration ou un script).
  Tests : `tests/integration/versions-exercices.test.ts`,
  `tests/integration/versions-exercices-lectures.test.ts`,
  `tests/integration/versions-exercices-editeur.test.ts`,
  `tests/integration/versions-exercices-sauvegarde.test.ts`.
- `migration_images` : reste de l'import des questions TinyMath, terminé ; aucun code ne la lit. `migration_tracking`, `migration_edits` et la vue `migration_review_tree` ont été supprimées le 2026-10-29 (migration `20261029203000`) ; leur contenu est exporté dans `data/import-tinymath/`.

Accès : les modèles **publiés** sont lisibles par tous les élèves (et `anon`), les autres par le
professeur ; l'écriture des modèles est admin. Un exercice est lu par son auteur, par un élève qui y a
accès (`student_has_exercise_access` : par une ligne de fiche de sa déclinaison (`student_has_worksheet_line_access`, `20261204063208`) ou, depuis `20261126091954`,
par une affectation hors fiche active posée par l'auteur, à lui ou à une classe dont il est membre
actif ; détail dans [exercices.md](exercices.md#accès-rls-et-gardes)) ou par tous s'il est `is_public`. L'élève lit et écrit **ses**
complétions (écriture gardée par `student_has_exercise_access(id, élève)`, même règle d'affectation
depuis `20261213092758`) et sa maîtrise ; depuis `20261012120000`, le professeur lit la maîtrise des élèves inscrits
dans une de ses classes, adhésion archivée comprise (`is_teacher_of_student`). Un exercice privé partagé par lien se lit par la RPC
`SECURITY DEFINER` `get_shared_exercise` (`20261224121005` ; jeton exact, actif, non expiré), qui met à jour
`last_accessed_at` et incrémente `exercise_share_tokens.access_count` (depuis `20261016100900`). Les séries : auteur, admin, et élève à qui elle est
affectée par une évaluation qu'il peut lire ou par un `chapter_series` publié d'un chapitre visible
de sa classe active (`student_can_read_series`).

Code : `src/lib/questions/`, `src/lib/exercises/`, `src/lib/server/` (`exercises.ts`, `series.ts`,
`exercise-assignments.ts`), `src/routes/api/questions`, `src/routes/api/exercises`.

_Vérifié le 2026-12-08._

### Chapitres et cahier de texte

« Mon cours » : les chapitres de chaque classe, et le cahier de texte des séances.

- `class_chapters` (par classe, `is_visible`) → `chapter_sections` et les contenus
  `chapter_documents`, `chapter_exercises`, `chapter_worksheets`, `chapter_checklist_items`,
  `chapter_series`, `chapter_blockly_exercises`, `chapter_decks`.
- Un objectif (`chapter_checklist_items`) porte son groupe (`group_name`) et ses deux listes de
  modèles de questions, `practice_template_ids` (« m'entraîner ») et `test_template_ids` (« me
  tester »), 50 au plus, sans clé étrangère comme `series.items` (`20261227124450`). Recopiés du
  modèle de chapitre vers ses chapitres reliés ; lus par l'élève avec l'objectif publié ; absents du
  lien de consultation.
- `chapter_templates` (+ `chapter_template_instantiations`) : modèles réutilisables. L'ancien
  système « snapshot + versions » (`chapter_template_versions`, `content_snapshot`, numéros de
  version) est supprimé depuis `20261016103800` (ADR 0029, étape 5B).
- `chapter_template_points` ([ADR 0055](../adr/0055-points-du-programme-d-un-modele-de-chapitre.md),
  `20261212122048`) : points du programme qu'un modèle de chapitre traite (clé `(template_id,
point_id)`, CASCADE des deux côtés). RLS : l'auteur du modèle et l'admin ; ni élève, ni anonyme ; pas
  d'UPDATE (retirer puis recréer). Balisage seulement, rien dans le suivi du programme. Compté par
  `curriculum_point_reference_counts` (clé `chapter_templates`). Les 14 modèles de Terminale spé sont
  remplis par `20261212122229` (répartition validée, 326 points).
- **Contenu possédé par un modèle** ([ADR 0029](../adr/0029-le-modele-possede-son-contenu-le-chapitre-le-relie.md),
  migration `20261016103300`) : `chapter_sections` et les cinq tables de contenu
  ci-dessus (sauf `chapter_decks`) acceptent une ligne de **modèle** (`template_id`, `chapter_id`
  vide) ou de **chapitre** — exactement un des deux. Une ligne de chapitre peut être une **ligne de
  lien** (`source_id` → la ligne du modèle) : son contenu est recopié par déclencheur
  (`modele_lien_remplir`, `modele_recopier`), ne se retouche pas (`modele_lien_garde`) ; publication,
  section, ordre et `hidden` restent au chapitre. Ajouter au modèle crée les liens
  (`modele_ajout_diffuse`), `retired_at` retire sans ôter ce qui est publié (`modele_retrait`),
  `source_id` en `RESTRICT` sur les cinq tables de contenu interdit de supprimer un élément ou un
  modèle encore relié (sur `chapter_sections`, `SET NULL` : la section de chapitre se détache). Lier :
  `link_chapter_to_template` (SECURITY INVOKER). Fichiers : `chapter-documents/templates/<id>/…`,
  règles de stockage professeur seulement.
  Une section de chapitre se masque (`chapter_sections.hidden`, chapitre seulement) :
  `section_masquee_propage` masque et dépublie son contenu, ou le réaffiche non publié ; un lien
  qui naît dans une section masquée naît masqué (migration `20261016103600`).
- `class_journal_entries` → `journal_entry_points` (couverture du programme : `source` `manual` ou `auto`),
  `journal_entry_homework`, `class_journal_share_tokens`. Un élève lit `journal_entry_points` des
  séances **publiées et passées** de ses classes **actives**, comme la séance elle-même ;
  `journal_entry_points` sert au « Vu en classe » du travail libre (migration `20261130202122`).
  Il lit `journal_entry_homework` des séances **publiées et passées** seulement ; les travaux des
  séances **non publiées** du jour ou passées ne lui arrivent que par `get_my_journal_homework`
  (sujets cachés retirés en SQL, migration `20261210150845`,
  [ADR 0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md)).
- `journal_homework_completions` (`20261210150845`) : coche « Fait » d'un élève sur un travail à faire,
  clé (travail, élève), supprimée avec la ligne. L'élève lit et retire **la sienne** (même parti de la
  classe), et ne la pose que sur une ligne de son « Mon travail » (`student_can_check_journal_homework`) ;
  INSERT limité à `homework_id`, `student_id`. Le prof n'en lit que le **nombre**, sur les élèves actifs
  arrivés au plus tard à l'échéance (`get_journal_homework_completion_counts`, prof/admin).
  « Mon travail » lit `get_my_journal_homework(p_since)` (DEFINER, appelant seul : classes actives,
  membre actif, dû depuis son arrivée, sujets cachés retirés du texte).
  `set_journal_entry_homework` garde les identifiants : `id` d'une ligne de la séance → mise à jour
  (coches gardées), sans `id` ou `id` étranger → ligne neuve, ligne absente → supprimée.
  `set_journal_entry_homework_checked(p_entry_id, p_items, p_expected_ids)` (`20261219061129`,
  L192, INVOKER, prof/admin sinon `42501`) : verrou consultatif par séance, puis refus `40001`
  (rien d'écrit) si les lignes de la séance ne sont plus `p_expected_ids`, sinon appelle
  `set_journal_entry_homework`. Les raccourcis « Ajouter au cahier de texte » l'utilisent ;
  l'éditeur de la séance garde `set_journal_entry_homework` (sans verrou ni vérification : un
  enregistrement de l'éditeur qui change le texte d'une ligne pendant un raccourci reste écrasable,
  mêmes identifiants). `delete_journal_entry_if_empty(p_entry_id)` (même migration, INVOKER,
  prof/admin) : sous le même verrou, efface la séance seulement si elle ne porte aucun travail
  (séance créée par un raccourci qui échoue).
- `journal_homework_worksheets` (`20261212071817`, mon-travail PR 2) : pour une ligne et une fiche
  que son texte cite, la **distribution retenue** (`assignment_id`, une distribution de la classe de
  la séance, `null` si la fiche n'est pas encore ouverte ou si la distribution est supprimée) et les
  **exercices désignés** (`exercise_ids`, `null` = toute la fiche). Écrite par
  `set_journal_entry_homework` (clé `worksheets` de chaque ligne, 20 au plus) ; garde
  `journal_homework_worksheets_garde` : appelant prof/admin, fiche citée par le texte, distribution
  de cette fiche et de cette classe, exercices de cette fiche (sinon `22023`). Policy prof/admin
  seule : l'élève ne la lit pas. Il passe par `get_my_journal_homework_worksheets(ids[])` (DEFINER,
  500 au plus, même visibilité que la coche) : pour chaque fiche citée par le **texte** de ses
  lignes (une ligne écrite avant la migration n'a pas de lien), la distribution retenue, à défaut la
  plus récente distribution active de sa classe, et les exercices désignés ; sujets cachés retirés.
  Test : `tests/integration/mon-travail-fiche-citee.test.ts`.
- `class_journal_entries.assessment_worksheet_ids` (`20261209000829`) : fiches citées dans un
  encadré Évaluation (sujets), 50 au plus, écrites par l'application avec le texte. Fonctions
  internes, sans droit pour `anon` ni `authenticated` : `journal_session_end_at` (fin du cours ;
  `infinity` pour un cours particulier annulé ou sauté que rien ne suit, `20261228050538`),
  `assessment_release_at`, `unreleased_assessment_worksheets`, `strip_worksheet_references`,
  `cited_worksheet_ids`, `worksheet_reader_payload` (ce que lit un lecteur d'une fiche, partagé par
  les deux fonctions qui suivent). `SECURITY DEFINER` pour `authenticated` :
  `hidden_assessment_worksheets` (parmi des identifiants donnés et cités dans les séances visibles de
  l'appelant, les sujets encore cachés) et
  `get_assessment_worksheet_for_student` (sujet passé, cité dans une séance publiée d'une classe
  active de l'appelant). `get_worksheet_by_share_token` refuse un sujet caché et rend
  `correction_visible` ; `get_class_journal_by_share_token` retire les sujets cachés du texte.
- `is_unreleased_assessment_worksheet(uuid)` (`20261213093307`, `SECURITY DEFINER`, prof/admin
  par `is_teacher_or_admin()`, sinon 42501) : vrai si la fiche est un sujet pas encore passé
  (`assessment_release_at` > maintenant), booléen seul, ni date ni classe (L188, accès tranché par
  David le 2026-12-13). Lue avant toute ouverture d'une fiche à une classe depuis le cahier.

**Publier au fur et à mesure** ([ADR 0005](../adr/0005-publication-par-element-acces-herite-de-la-classe.md)) :
chaque contenu de chapitre a sa colonne `published_at`. Les policies élève testent
`published_at <= now()`, **jamais** `is not null` (`null <= now()` est faux). Publier = le `now()` de la base : le
trigger `published_at_horloge_base` (`20261001100000`) l'impose à chaque UPDATE qui pose une nouvelle date ; il n'existe pas
de publication programmée. « Publier » a trois sens dans la base — voir [CONTEXT.md](../../CONTEXT.md).

Accès : le professeur gère tout. L'élève lit un contenu si le chapitre est visible, s'il est **actif**
dans la classe (`is_class_student`) et si le contenu est publié. `chapter_worksheets` exige en plus
`student_has_worksheet_access` : retirer l'une des deux gardes rouvrirait un canal de distribution
parallèle. `chapter_blockly_exercises` (`20261213135909`) ne lit que la ligne : l'exercice
lui-même s'ouvre par l'affectation à la classe que crée la publication (`blockly_exercises`), et le
prof ne range que **ses** exercices (WITH CHECK, chapitre comme modèle). L'élève lit les séances publiées et passées des classes dont il est membre **actif**, avec leurs
devoirs et leur couverture (`journal_entry_points`, `20261130202122`).

**Lecture par lien, sans compte** : le cahier (`class_journal_share_tokens`) et le cours
(`class_course_share_tokens`, [ADR 0025](../adr/0025-cours-lisible-par-lien-sans-compte.md)) ont
chacun leur jeton, un seul actif par classe. `anon` ne lit aucune de ces tables : il passe par des
fonctions `SECURITY DEFINER` qui refont les gardes élève. Pour le cours :
`get_class_course_by_share_token` (plan, documents sans chemin, checklists, séries avec leur type,
notion, nom de groupe et partie, fiches publiées
**et** distribuées à la classe) et `get_course_worksheet_by_share_token` (avec, comme
`get_worksheet_by_share_token`, le style de la fiche, la mise en page d'un style de son auteur et
les lignes des cadres de réponse de chaque exercice, mais ni énoncé, ni formules, ni correction :
`without_exercise_content`, `20261223083932`) ;
`get_course_document_by_share_token`, qui rend le chemin du fichier, est réservée au `service_role`.

**Carnet de liaison** ([ADR 0040](../adr/0040-carnet-de-liaison-lien-par-parent.md), migration
`20261116133453`) : la page d'**un** parent sur **un** élève, sans compte. `class_carnet_settings`
(activation et seuils par classe ; pas de ligne = désactivé), `parent_contacts` (deux adresses
actives au plus, trigger `UBP01` ; une adresse refusée est effacée, son empreinte reste et interdit la
ressaisie ; une adresse **retirée** par le professeur, état `removed`, migration `20261116204753`,
est effacée aussi, ses liens révoqués par trigger, et seul le professeur la ressaisit), `parent_carnet_links` (un lien actif par adresse, stocké **haché**), `student_carnet_opt_outs`
(partage coupé : un trigger révoque les liens), `parent_notifications` (courriels envoyés ; l'élève lit
les siens). Le professeur lit adresses et état des liens, **jamais les colonnes `*_hash`** (droits par
colonne) ; ni `anon` ni l'élève n'écrivent rien. Les fonctions qui reçoivent un lien
(`get_carnet_by_token`, `confirm_parent_contact`, `refuse_parent_contact`, `set_parent_emails_stopped`,
`issue_parent_carnet_link`) sont réservées au `service_role` et rendent la même réponse quelle que soit
la cause d'un échec ; l'élève lit son carnet par `get_my_carnet`. Le contenu (`carnet_payload`,
interne) suit la règle du jour actif de `class_regularity_weeks` : la changer aux deux endroits.
Migration `20261116215952` (courriels d'exception, PR 4 du chantier) : `parent_exception_episodes`
(une exception en cours par parent, signalée une fois ; **service role seul**, aucune policy),
`parent_notifications.access_token_hash` (jeton propre à chaque courriel, haché : il ouvre le carnet
et arrête les courriels tant que l'adresse a un lien actif ; colonne illisible par les comptes) et
`parent_contacts.orphaned_since` (élève sans classe active : adresses effacées après 90 jours par
`carnet_erase_orphan_contacts`). Fonctions du cron, toutes au `service_role` :
`carnet_current_exceptions`, `carnet_sync_exception_episodes`, `carnet_exception_plan`,
`carnet_quarterly_plan`, `carnet_erase_orphan_contacts` ; internes : `carnet_school_year`,
`carnet_is_holiday`, `carnet_contact_by_token`. Une évaluation sans échéance non faite reste dans le
carnet si elle date de l'année en cours (Q27). Migration `20261117113154` : `carnet_payload` et
`carnet_current_exceptions` comptent depuis l'**arrivée** de l'élève dans une classe au carnet
(`class_members.joined_at`, Q43), pas seulement depuis la rentrée. Migration `20261117222600` :
la régularité de `carnet_payload` court depuis la semaine de la rentrée (53 semaines au plus ; 5
sans année scolaire connue), les évaluations restent sur 5 semaines. Migration `20261205145217`
(D39) : pour la régularité et l'inactivité, une adhésion archivée quittée depuis la rentrée
(`class_members.left_at`) compte dans l'arrivée : un changement de classe ne remet rien à zéro.
Migration `20261227142337` : chaque classe de cours particuliers du carnet porte `private_lessons`
(fuseau, 200 prochains cours au plus, 50 vacances au plus ; ni cours sauté, ni académie), `null`
pour les autres classes. Migration `20261117134539` :
`carnet_erase_old_notifications` (cron, `service_role` seul) efface les lignes de
`parent_notifications` de plus d'un an (Q42).

`reconcileAutoCoverage()` (`src/lib/server/curriculum-coverage.ts`) recalcule les lignes `auto` de
`journal_entry_points` depuis les références `[[…]]` citées dans le texte de la
séance et ses travaux à faire, sans toucher aux lignes `manual` : la couverture
s'allume quand le contenu est tagué après coup. Une évaluation se résout en points par les
modèles de sa série, en TypeScript.

Documents : plafond de **25 Mo** tenu à deux endroits qui doivent bouger ensemble (bucket
`file_size_limit` et CHECK `valid_file_size` de `chapter_documents`) ; le fichier va directement du
navigateur au storage, le serveur choisit le chemin. Test : `tests/integration/chapter-documents-size-limit.test.ts`.

Code : `src/lib/server/` (`chapters.ts`, `chapters-publication.ts`, `chapter-templates.ts`, `journal.ts`),
`src/routes/api/teacher`. Tests : `chapter-publication-rls`, `chapter-worksheet-publish-distributes`.

_Vérifié le 2026-12-13._

### Fiches

- `worksheets` (`status` : `draft`, `published`, `archived`) → `worksheet_versions` → `worksheet_sections`,
  `worksheet_exercises`.
- **Versions d'une fiche** ([ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md),
  `20261203192014`) : `worksheet_versions` (numéro, note du prof, `status` `preparing` / `ready`).
  Sections et lignes appartiennent à une version (`worksheet_version_id`, clé composée
  `(worksheet_id, worksheet_version_id)` : une version de LEUR fiche ; une ligne se range dans une
  section de SA version ; positions uniques par version). Chaque section et chaque ligne porte une
  **référence fixe** `line_id`, recopiée d'une version à l'autre : la copie de l'élève (valeurs
  tirées, ordre mélangé) est calculée sur elle, pas sur l'id (égale à l'id pour toute ligne d'avant
  les versions et toute ligne neuve). `worksheet_assignments.worksheet_version_id` : la version que
  voient ses élèves (NO ACTION : une version utilisée ne se supprime pas). Reprise : chaque fiche =
  sa v1 prête. Valeurs posées par la base : fiche neuve = v1 prête ; ligne ou section sans version =
  celle de sa section, sinon la dernière ; affectation sans version = dernière **prête**
  (`latest_ready_worksheet_version`). Le code les passe toujours explicitement
  (`src/lib/server/worksheets/worksheet-version.ts` : l'éditeur lit la version affichée, `?version=`,
  sinon la dernière ; le cahier de textes et les liens de partage la dernière prête ; une affectation
  la sienne). **Éditeur** (PR 1b, `20261203221052`) : `create_worksheet_version` (invoker) recopie la
  dernière version (sections, lignes, `line_id`, total) en préparation, refus `VF001` si la dernière
  est en préparation ; déclencheurs : la seule version (`VF002`) ou une version dont une ligne est
  citée par un signalement (`VF003`, la cascade l'effacerait) ne se supprime pas, sauf avec la fiche
  entière ; une version prête utilisée par une affectation ne redevient pas « en préparation »
  (`VF004`), ni si une autre version est déjà en préparation (`VF001`) ; numéro et fiche fixes (`VF005`). **Total fixé à la main** porté par la version
  (`worksheet_versions.total_points`, Q6) ; `worksheets.total_points`, plus lu, est recopié dans la
  v1 à la création (`worksheet_first_version` ; `POST /api/worksheets` l'écrit encore) et dans la
  dernière version par un déclencheur s'il change ; l'élève lit le total de la
  version de SON affectation par `student_worksheet_version_total_points` (SECURITY DEFINER, garde
  `student_has_worksheet_version_access`). Gardes en SECURITY DEFINER : elles voient toutes les
  affectations et tous les signalements, y compris ceux que la RLS cache au prof. Réordonner
  (`reorder_worksheet_exercises` / `_sections`) : brouillon, ou lignes d'une version en préparation.
  **Affectations** (PR 1c, `20261204055137`, déclencheurs invoker) : une affectation ne désigne
  qu'une version **prête** de sa fiche, à la création comme au changement (`VF006`) ; au changement
  de version, les réglages « correction visible » (`worksheet_assignment_exercise_settings`) sont
  recopiés sur la ligne de même `line_id` (`20261223213441`) : la version quittée garde les siens,
  qu'un ancien membre lit encore (une correction masquée le reste pour lui, L242) ; un exercice
  absent de la nouvelle version n'y a pas de réglage et reprend le défaut s'il revient ensuite
  (Q14) ; les signalements restent sur la ligne de l'ancienne version. `line_id` et
  `worksheet_version_id` d'une ligne ou d'une section ne changent plus après création (`VF007`).
  Une version prête d'une fiche publiée garde sa **composition** (`20261204133101`) : ni ajout, ni
  retrait, ni déplacement (position, section), ni remplacement par un autre exercice
  (`exercise_id`) hors brouillon (`VF012`, déclencheur
  `worksheet_exercises_composition_guard`, SECURITY DEFINER, même règle que
  `isWorksheetVersionEditable` par `worksheet_version_editable`) ; une section d'une version prête
  qui contient un exercice ne se supprime donc pas. Restent permis : points, consigne et autres
  coquilles, le passage à une autre version de l'exercice (ADR 0044), et les cascades (fiche ou
  version supprimées). Seuls les comptes connectés (`anon`, `authenticated`) sont gardés : le rôle
  service et les migrations (scripts de contenu qui écrivent des fiches publiées) ne le sont pas.
- **Lecture des lignes et sections** (`Users can view worksheet exercises` / `… sections`,
  dernière définition `20261218061845`) : l'auteur de la fiche, l'admin, l'élève (la version et la
  déclinaison de son affectation). La branche « fiche publiée d'un prof du même établissement » est
  retirée (M68) : morte depuis la fin du partage entre profs (`20260618093000`), la policy de
  `worksheets` ne montrant au prof que ses fiches.
  Test : `tests/integration/versions-fiche-lignes-figees.test.ts`.
  Un **exercice cité par une version prête d'une fiche publiée ne se supprime pas** (écart L144,
  `20261205104313`, déclencheur `exercises_guard_cited_by_ready_version`, SECURITY DEFINER, BEFORE
  DELETE sur `exercises`) : `VF014`, refus pour toute fiche, archivée ou jamais distribuée comprise ;
  le détail ne porte que les identifiants des fiches de l'auteur de l'exercice, que
  `deleteExercise` traduit en `ExerciseInWorksheetError` (409 qui nomme les fiches). Il verrouille
  fiches puis versions citantes (`for no key update`, dans l'ordre de VF012) : une publication en cours passe
  avant. Fiche au brouillon ou version en préparation : la suppression passe avec sa cascade. Rôle
  service (suppression d'un compte élève, scripts) : pas gardé. Test :
  `tests/integration/fiches-exercice-cite-et-affectations.test.ts`.
  `VF004` et `VF006` prennent le même verrou consultatif sur la fiche (`20261204101645`) :
  « passer à la v2 » et « repasser la v2 en préparation » écrits en même temps passent l'un après
  l'autre, la seconde écriture est refusée.
  **Accès** : l'élève
  ne lit que les lignes et sections de la version de SON affectation
  (`student_has_worksheet_line_access` / `_section_access`, la première aussi dans
  `student_has_exercise_access` ; voir Déclinaisons) ; une version
  se lit par le prof et l'admin qui lisent la fiche, jamais par un élève (la note peut nommer une
  classe) ni `anon`, et s'écrit par l'auteur ou l'admin. Test :
  `tests/integration/versions-fiche-socle.test.ts` (reprise et rollback, valeurs par défaut, clés,
  accès, lien de partage, routes), `tests/integration/versions-fiche-editeur.test.ts` (recopie,
  gardes, total, routes de l'éditeur et des versions).
- **Déclinaisons d'une fiche** ([ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md)
  points 8 à 13, PR 2a, `20261204063208`) : `worksheet_tracks` (fiche, `is_main`, `name`,
  `position`). Une **principale** par fiche, sans nom (« Principale » à l'écran), créée avec la
  fiche (déclencheur `worksheets_main_track` ; reprise : une par fiche) ; ni supprimée, ni changée
  de rôle ou de fiche (`VF008`), sauf avec la fiche entière. Les autres ont un nom unique dans la
  fiche, casse ignorée (1 à 60 caractères). Une ligne est dans **toutes** les déclinaisons sauf
  celles de `worksheet_exercise_track_exclusions` (ligne, déclinaison ; clés composées : une
  déclinaison de la fiche de la ligne) : le contenu d'une déclinaison appartient à la version, et
  `create_worksheet_version` recopie les exclusions sur les copies des lignes. Une ligne exclue de
  toutes les déclinaisons est refusée (`VF009`), comme la suppression d'une déclinaison qui en
  laisserait une sans déclinaison (`VF010`). `worksheet_assignments.worksheet_track_id` : la
  déclinaison de ses élèves (clé composée, NO ACTION : une déclinaison utilisée ne se supprime pas ;
  défaut par déclencheur : la principale ; le code la passe explicitement,
  `src/lib/server/worksheets/worksheet-track.ts`). **Accès** : déclinaisons et exclusions se lisent
  par le prof et l'admin qui lisent la fiche (aujourd'hui l'auteur et l'admin ; le nom peut nommer
  un élève), jamais par un élève ;
  l'élève ne lit que les lignes de la version **et** de la déclinaison de son affectation
  (`student_has_worksheet_line_access`, aussi dans `student_has_exercise_access`), et une section
  seulement si elle est vide ou si l'une de ses lignes lui est lisible
  (`student_has_worksheet_section_access`) ; les liens de partage montrent la principale. Test :
  `tests/integration/versions-fiche-declinaisons.test.ts`. **PR 2b-1** (`20261204110232`) :
  ajouter ou retirer une exclusion d'une version prête hors brouillon est refusé (`VF011`,
  `worksheet_line_version_editable`, même règle que `isWorksheetVersionEditable`), sauf en cascade
  (ligne, déclinaison ou fiche supprimée). **Numéros d'une déclinaison**
  (`worksheet_track_line_labels(version, déclinaison)`, droits de l'appelant) : les lignes de la
  version dans la déclinaison, avec leur numéro affiché — la principale numérotée partout (trous
  chez une déclinaison qui en retire), un exercice en plus « 3+ », « 3++ » d'après le dernier
  exercice principal qui le précède, compté parmi les exercices en plus de CETTE déclinaison (Q27) ;
  ordre de `groupExercisesForDisplay`. L'élève reçoit ceux de sa copie par
  `student_worksheet_line_labels(affectation)` (SECURITY DEFINER, affectation atteinte ; ni nom ni
  ligne exclue). Test : `tests/integration/versions-fiche-declinaisons-2b1.test.ts`. **PR 2b-2**
  (`20261204155155`) : une version commence par un exercice de la principale (pas de « + » en
  tête, Q26) ; déclencheurs **différés** (fin de transaction : `reorder_worksheet_exercises` passe par
  des positions provisoires) sur l'exclusion ajoutée, la ligne ajoutée, déplacée ou supprimée, la
  section déplacée ou supprimée → `VF013` (`worksheet_head_guard`,
  `worksheet_version_starts_in_main`). Seuls `anon` et `authenticated` sont gardés, et le filtre est
  dans le `WHEN` de chaque déclencheur : un événement différé en attente empêcherait une migration
  d'écrire une ligne puis de modifier la table dans la même transaction. Test :
  `tests/integration/versions-fiche-declinaisons-tete.test.ts`.
- **L'ancien membre garde sa version** (ADR 0050 Q30, PR 2c-1, `20261204230956`) :
  `worksheet_assignment_history` (affectation, version, déclinaison, `valid_from`) garde les versions
  et déclinaisons successives d'une affectation, écrites par le déclencheur
  `worksheet_assignments_history` (création : `valid_from = '-infinity'` ; puis une ligne par
  changement ; reprise : la version et la déclinaison actuelles, depuis toujours). Aucune policy :
  ni le prof ni l'élève ne la lisent. `student_assignment_view(affectation)` (DEFINER, au plus une
  ligne) dit ce que `auth.uid()` lit : élève d'une classe active visée ou élève nommé, la version et
  la déclinaison **actuelles** ; de même pour un élève resté inscrit dans une classe fermée (Q34), sous les
  conditions de `student_former_departures` ; sinon ancien membre parti (`student_former_departures`, mêmes conditions
  que `had_class_access_to_assignment`, qui devient « il y en a une »), celles du jour de son
  **dernier départ** (`left_at`) ; départ inconnu : les premières. Les prédicats élève (`student_has_worksheet_version_access`, `_line_access`,
  `_section_access`, `student_can_report_worksheet_line`, `student_worksheet_line_labels`) passent par
  elle ; les routes élève lisent la version par `student_assignment_views(affectations[])` (500 au
  plus) ; seule la création d'une
  conversation du tuteur (`POST /api/tutor/conversations`, ancien membre compris) lit
  `worksheet_assignments.worksheet_version_id` ; « Mon travail » passe par `student_assignment_views`
  (version et déclinaison de l'élève, mon-travail PR 2, 2026-12-12). Une version ou une déclinaison
  supprimée emporte ses lignes d'historique (l'ancien membre parti avec elle ne lit plus rien par l'affectation : jamais une version d'après son départ).
  Test : `tests/integration/versions-fiche-ancien-membre.test.ts`.
- **Catégorie et notions d'une fiche** ([ADR 0041](../adr/0041-categorie-et-notions-d-une-fiche.md),
  `20261119173341`, `20261224013847`, `20261224122645`) : `worksheets.category` (`technical_practice`, `applications`, `classics`, `automatisms`,
  `review`, `going_further` ; NULL hors `type = 'worksheet'`, CHECK 23514) et `worksheet_classifications` (fiche →
  notion ou sous-notion, `position` = ordre d'impression ; FK RESTRICT : un nœud cité ne se supprime
  pas). Lecture quand on lit la fiche (RLS de `worksheets`), écriture par l'auteur ou l'admin, anon
  rien. Autant de notions qu'on veut, pour toute fiche : la garde « au plus une notion
  sauf `review` / `automatisms` » est retirée par `20261119222741` (ADR 0041 amendé). Les deux fonctions de partage rendent
  `category` et `classifications`. **Titre** (`20261119182829`) : `worksheets.title` toujours
  rempli ; `worksheets.custom_title` (vrai par défaut) dit s'il est libre (imprimé tel quel) ou
  composé par l'éditeur (« Suites · Entraînement technique », recomposé par le PDF) ; les liens de
  partage le rendent. Tests : `tests/integration/categorie-notions-fiche.test.ts`.
  **Écriture en une transaction** (`20261128003004`, écart L86) : `save_worksheet_classification(p_worksheet_id,
p_fields, p_notions)`, `security invoker` (droits et RLS de l'appelant, accès inchangé ; `authenticated`
  seulement) : notions retirées, colonnes `type` / `category` / `custom_title` / `title` de la fiche (autre
  clé → 22023), notions écrites avec leur position ; un refus RLS, même silencieux, lève 42501 et annule
  tout ; rend la fiche. Seul appelant : `applyClassification` (route `PUT /api/worksheets/[id]`). Tests :
  `tests/integration/enregistrer-notions-fiche-d-un-coup.test.ts`.
- `worksheet_assignments` (distribution) → `worksheet_assignment_classes`,
  `worksheet_assignment_students`, `worksheet_assignment_exercise_settings`.
  **Une classe ou des élèves choisis** (ADR 0054, `20261211111719`) : index unique
  `worksheet_assignment_classes_une_classe` (une classe au plus par distribution, 23505) et
  déclencheur `worksheet_assignment_classe_ou_eleves` (SECURITY INVOKER : un élève qui écrit lui-même n'apprend rien, verrou sur la
  distribution, `DG001` si une classe et des élèves se rencontrent). Test :
  `tests/integration/distribution-une-classe.test.ts`. _Vérifié le 2026-12-12._
  Créer une affectation : l'auteur de la fiche ou l'admin seulement (policy INSERT, écart L146,
  `20261205104313`). La policy UPDATE laisse l'auteur changer `worksheet_id` : la clé étrangère
  composite (version de la même fiche) et la garde de version `VF006` ferment ce chemin.
  Les réglages « correction visible » se lisent par l'élève qui lit l'affectation, ancien membre
  compris (`can_read_assignment`, écart L145). Test :
  `tests/integration/fiches-exercice-cite-et-affectations.test.ts`.
  `worksheet_assignments.guidance_level` : **niveau de guidage** des exercices pour cette
  affectation (`guided` par défaut, `intermediate`, `autonomous`) — [ADR 0023](../adr/0023-copie-d-une-fiche-niveau-de-guidage-par-affectation.md).
  L'élève visé lit celui de sa propre affectation, jamais celui d'un autre groupe (test :
  `tests/integration/worksheet-assignment-guidance-level.test.ts`).
  **Groupes d'une distribution** (ADR 0054 points 6-9, `20261211125342`) :
  `worksheet_assignment_groups` (distribution, nom 1-40 unique casse ignorée, déclinaison — FK NO
  ACTION : une déclinaison utilisée par un groupe ne se supprime pas —, guidage, position) et
  `worksheet_assignment_group_members` (clé `(assignment_id, student_id)` : un groupe par élève et par
  distribution). Règles en base (déclencheurs INVOKER) : `WG001` déclinaison d'une autre fiche,
  `WG002` distribution sans classe (élèves choisis), `WG003` plus de 12 groupes, `WG004` élève non
  actif de la classe. `set_worksheet_assignment_groups(distribution, jsonb)` (INVOKER) remplace tous
  les groupes d'un geste, tout ou rien (`WG005` distribution introuvable ou non modifiable, `WG006`
  plus de 200 élèves dans un groupe). La classe retirée de la distribution emporte ses groupes
  (`worksheet_assignment_class_retire_les_groupes`, DEFINER : cascade possible sous
  `supabase_auth_admin`). Accès : professeur et admin, sur une distribution qu'ils voient ; **un élève
  ne lit aucune ligne de groupe**. Ce que lit l'élève : `student_assignment_view(s)` rend aussi
  `guidance_level` ; déclinaison et guidage de **son** groupe, sinon ceux de la distribution (le
  reste de la classe) ; ni nom ni identifiant de groupe. **Ancien élève** (Q8) : au départ
  (`class_members_garde_son_groupe`, DEFINER), `worksheet_assignment_departure_groups` note le réglage
  de son groupe dans chaque distribution de la classe (vide sans groupe), puis il sort de ces groupes ;
  il garde la version de l'historique (Q30) et la déclinaison et le guidage de son groupe au départ.
  Aucune policy sur cette table. Test : `tests/integration/groupes-de-la-distribution.test.ts`.
  _Vérifié le 2026-12-11._
- `worksheet_error_reports` (signalement d'un élève sur un exercice de fiche) : l'élève le crée en
  attente, seulement sur une ligne de la version et de la déclinaison de l'affectation citée
  (`student_can_report_worksheet_line`, SECURITY DEFINER ; lisible par une autre de ses affectations
  ne suffit pas ; `20261204101645`, test `tests/integration/versions-fiche-correctifs.test.ts`), et n'en change que la description (pas d'affectation, d'exercice, d'auteur, de variation ni de graine) ; `status`, `reviewed_by`, `reviewed_at` et `response` sont
  au prof et à l'admin (déclencheur `guard_worksheet_error_report_teacher_fields`,
  `20261016101700`, test `tests/integration/signalement-fiche-champs-du-prof.test.ts`).
- `worksheet_exercises.exercise_version_id` (ADR 0044, `20261125163605`) : la version de
  l'exercice que la fiche utilise, obligatoire. Clé composée `(exercise_id, exercise_version_id)`
  vers `exercise_versions (exercise_id, id)`, en NO ACTION : une ligne ne pointe pas la version d'un
  autre exercice, une version utilisée par une fiche ne se supprime pas, supprimer l'exercice emporte
  ses versions et ses lignes. Une ligne neuve prend la dernière version ; dupliquer la fiche garde
  les versions. L'auteur de la fiche (ou l'admin) change la version d'une ligne (brouillon ou publiée, jamais
  archivée) par `PUT /api/worksheets/[id]/exercises/[exerciseId]/version` (id de la ligne) (`setLineVersion`) : aucune
  migration, la policy « Teachers can manage own worksheet exercises » le permettait déjà ; test
  `tests/integration/versions-exercices-fiche.test.ts`. Les liens de partage d'une fiche (`get_worksheet_by_share_token`,
  `get_course_worksheet_by_share_token`) suivent cette version, sans rendre son contenu (sauf sujet
  d'évaluation passée, par le lien du cahier) ;
  `get_shared_exercise` et `get_student_exercises` (hors fiche) celui de la dernière.
- `worksheet_exercises.answer_frame_lines` (ADR 0030 lot 4, `20261016103900`) : nombre de lignes
  des cadres de réponse choisi par le prof pour cet exercice dans cette fiche,
  `{ "questions": [int|null, …], "exercise": int|null }` ; `null` (colonne ou case) = estimation
  automatique, `0` = pas de cadre. CHECK : objet sans autre clé, ≤ 200 questions, entiers 0 à 40,
  plus une seconde CHECK `worksheet_exercises_answer_frame_lines_max25` (`20261016104000`) qui
  plafonne à 25 lignes (20 cm). La colonne suit les policies de la ligne (prof auteur et admin en
  écriture, élève destinataire en lecture) ; depuis `20261016104000`, les deux RPC qui servent une
  fiche par lien de partage (`get_worksheet_by_share_token`, `get_course_worksheet_by_share_token`)
  la rendent pour chaque exercice, pour que le PDF du visiteur ait les cadres du prof (tests
  `tests/integration/cadres-lignes-par-question.test.ts`, `cadres-lignes-partage.test.ts`).
- `worksheet_instances` : vide (non vérifié le 2026-12-08), plus lue ni écrite par aucun code (la copie est recalculée,
  ADR 0023) ; suppression prévue.
- `worksheet_styles` (ADR 0028, `20261016103200`) : style de mise en page d'une fiche, propriétaire
  vide = fourni par Chiphre (Typst dans le code ; 13 styles, le 13ᵉ « 2 colonnes - paysage » ajouté par
  `20261016104100`, avec sa ligne dans `worksheet_templates`). La fiche désigne son style par
  `worksheets.style_id` seul ; l'ancienne `worksheets.template_id`, recopiée dans `style_id` (#1529),
  est retirée (`20261019221542`). Lus par le prof et l'admin (ceux de Chiphre et les
  leurs), modifiés par leur propriétaire ou l'admin ; **aucun accès élève ni `anon`**. Une clé
  étrangère se vérifie hors RLS : deux déclencheurs refusent qu'un gabarit rejoigne un style qui
  n'est pas celui de son auteur, ou qu'une fiche prenne le style d'un autre que Chiphre ou son auteur
  (test `tests/integration/styles-de-fiche.test.ts`).
- `student_print_settings` (`20261016104200`) : **taille du texte** des PDF de fiche d'un élève
  (`text_size` : `normal` 10 pt, `large` 14 pt, `x_large` 18 pt ; pas de ligne = normale), pour
  les élèves malvoyants, et **lecture facilitée** (`easy_reading`, `20261119182535` : PDF en
  Luciole et Luciole Math ; `false` par défaut), pour les élèves dys. Une ligne par élève (`student_id` clé primaire, compte `student`
  seulement). L'élève lit et modifie la sienne ; le prof et l'admin, celle de tout élève
  (`is_my_student`) ; personne d'autre. ⚠️ Volontairement **hors de `profiles`** : un ami lit la
  ligne `profiles` entière, et ce réglage révèle un trouble de la vue (test :
  `tests/integration/taille-texte-fiches-eleve.test.ts`, dont le témoin vérifie que l'ami lit
  bien le profil).

**L'accès est hérité, jamais distribué** : `student_has_worksheet_access` part de
`worksheet_assignments`, passe par `worksheet_assignment_classes` / `worksheet_assignment_students`
et rejoint `class_members` **à chaque lecture**. Un élève inscrit après la publication reçoit donc la
fiche sans qu'aucune ligne soit écrite pour lui. Le jour où quelqu'un matérialiserait la distribution
(une ligne par élève au moment de publier), les élèves arrivés après perdraient leurs fiches sans que
le professeur le voie. Test : `tests/integration/eleve-inscrit-apres-publication.test.ts`.

Accès : l'auteur et l'admin gèrent ; l'élève lit une affectation `active`, disponible
(`available_from`), s'il est dans une classe ciblée, ciblé individuellement, ou s'il **avait** accès
avant son départ ou dans une classe fermée (`had_class_access_to_assignment`, par
`student_former_departures`, borné par `left_at`). Il lit ses propres
instances.

Code : `src/lib/server/worksheets/`, `src/lib/worksheets/`, `src/routes/api/worksheets`. Rédaction
des fiches : [pratiques/fiches-exercices.md](../pratiques/fiches-exercices.md).

_Vérifié le 2026-12-08._

### Évaluations

- `evaluations` (une série, une `form`, `status`) → `evaluation_assignments` (à une classe ou un
  élève, une fois chacun : index uniques partiels, `20261213203607`) ; `evaluation_attempt_questions` : questions tirées et corrigées **côté serveur**
  ([ADR 0015](../adr/0015-evaluation-notee-correction-serveur.md)) — aucun droit pour `anon` ni
  `authenticated`, `service_role` seul. Chaque question désigne son modèle (`template_id`) ;
  l'ancienne `category_key` a été supprimée par `20261104224856_automaths_fin_ancienne_forme`
  ([ADR 0035](../adr/0035-une-serie-enregistre-des-modeles.md)).
- `series.items` et `test_sessions.items` (jsonb, ex-`categories`, renommées par
  `20261104224856_automaths_fin_ancienne_forme`) : lignes `{templateId, quantity, delay}`, plus
  `variations` et `choiceVariations` facultatives (`seriesItemSchema`, `src/lib/validation/series.ts`)
  ([ADR 0035](../adr/0035-une-serie-enregistre-des-modeles.md)), au moins une par série
  (`series_items_non_empty`). Les anciennes lignes `{category: {theme, domain, subdomain, level}, …}`
  ont été converties par `20261104204345_series_lignes_par_modele` ; `src/lib/server/series-lines.ts`
  ne lit que la forme par modèle.
- `question_templates` n'a plus de thème / domaine / sous-domaine (`20261104224856`) : un modèle est
  rangé par `classification_node_id` dans l'arbre des notions ; dans la vue `resources`, son
  sous-titre est son chemin dans l'arbre (« branche · notion · sous-notion »).
- Vue `resources` (catalogue du sélecteur `[[`, `security_invoker`) : un exercice y a pour sous-titre
  ses thèmes et pour niveaux son niveau calculé plus « possible aussi en… » (`20261224121005`) ; depuis
  `20261208180909_resources_series`, une branche `kind = 'series'` lit `series` (titre,
  description, `ARRAY[grade]`, auteur) — aucun accès nouveau, la RLS de `series` s'applique à
  l'appelant. Une série utilisée par un contrôle y figure deux fois (`series` et `assessment`).
  `20261213084723_resources_blocs` (mon-travail PR 4) ajoute en fin de vue une branche
  `kind = 'blockly_exercise'` qui lit `blockly_exercises` (titre, niveau en sous-titre, auteur,
  `is_public` ; archivé → `status = 'archive'`) : aucun accès nouveau, la RLS de la table s'applique
  à l'appelant (prof : les siens et les publics ; élève : les publics et ceux qu'on lui a donnés ;
  jamais les solutions ni les cas cachés). La vue compte onze branches.
- `get_series_items_for_launch(p_series_id)` (`20261208194742`, SECURITY DEFINER, anon et
  authenticated) : la **composition** (`items`) d'une série par son identifiant, clés d'une ligne
  PROJETÉES par la fonction (`templateId`, `quantity`, `delay`, `variations`, `choiceVariations`), rien d'autre (ni
  titre, ni description, ni auteur), pour le lien `/automaths/serie/<id>`. Accès voulu (décision 17
  du chantier `cahier-de-texte`) : toute série se lance par son lien ; la table `series` reste
  fermée, personne ne liste les séries.
- `test_sessions` / `test_answers` : passages de séries. Une policy RESTRICTIVE interdit à un
  compte connecté d'écrire une séance de contrôle (`evaluation_id`, note, points) : c'est le serveur
  qui les écrit.
- `evaluation_tasks` / `evaluation_task_perimeter` : tâches évaluées par compétences (observables).
- `parody_evaluations` : les « presques-évaluations », publiques. Leurs PDF sont dans le bucket public
  `parody-evaluations` : tout le monde lit, le prof dépose, le propriétaire du fichier le remplace et
  le retire (`20261224181132`, règles de la prod ; preuve :
  `tests/integration/presques-evaluations-stockage.test.ts`).

Accès : le professeur auteur gère ses évaluations ; l'élève lit une évaluation publiée ou archivée
qui lui est affectée (`student_can_read_evaluation`, archivée lisible depuis `20261205072436`) ; il lit ses sessions, le professeur celles de tous les
élèves.

Code : `src/lib/server/` (`evaluations.ts`, `evaluation-attempts.ts`, `test-mode.ts`), `src/routes/api/evaluations`, `src/routes/api/tests`.

_Vérifié le 2026-12-13._

### Dictionnaire (mots mathématiques)

Les mots mathématiques et leurs définitions par niveau (ADR 0022) : `dictionary_entries`, et
`dictionary_entry_versions` pour l'historique des modifications du prof (`is_teacher()`, l'admin
jusqu'à l'écart D43, migration `20261205155549`). Code : `src/lib/dictionary/`,
chargement serveur `src/lib/server/dictionary/load.ts` ; affichage : glossaire public et mots
cliquables (`src/lib/dictionary/`). Chaque entrée a une adresse fixe `slug` (`/glossaire/<slug>`),
posée à la création et figée par le trigger `dictionary_entries_slug` (droits de l'appelant) :
détail dans [dictionnaire.md](dictionnaire.md). Les thèmes (`tags`) s'écrivent comme on les lit
(`opérations`, `calcul littéral`), migration `20261219202810` (V314), qui accentue aussi les
noms des modèles système de `whiteboard_templates` (V302).

_Vérifié le 2026-12-08._

### Révisions (SRS)

Répétition espacée FSRS greffée sur les modèles de questions. Détail : [srs.md](srs.md).

- `srs_decks` (paquet ; `is_auto_managed` = le paquet « Programme », un par élève ; `is_assigned` +
  `source_deck_id` = copie assignée par le professeur) → `srs_deck_sections`, `srs_cards`.
- `srs_card_stats` : état FSRS par élève et carte, calculé en TypeScript (`src/lib/srs/fsrs.ts`).
- `srs_deck_assignments`, `srs_review_sessions`, `srs_anti_fraud_flags` ([srs.md](srs.md), § anti-triche).
- Statistiques d'un paquet : RPC `get_deck_stats` (SECURITY DEFINER, son compte ou prof / admin, paquet
  lisible par l'appelant) ; « En cours » = `learning` + `relearning` depuis `20261115221544` (avant :
  `learning` seul).
- Badges des points du programme pour l'élève connecté : RPC `my_point_badges(p_point_ids)`
  (`security invoker`, ne lit que les cartes de `auth.uid()`, 5 000 points au plus, refusée à
  `anon` ; migration `20261218162629`). Copie SQL de la règle `templateToBadge` + `worstBadge`
  ([srs.md](srs.md)), prouvée identique par `tests/integration/badges-en-une-demande.test.ts`.
- Modèles publiés d'une liste de points : RPC `published_point_templates(p_point_ids)` (`security
invoker`, objet jsonb, 5 000 points au plus, refusée à `anon` ; migration `20261229155013`). Lue par
  la Chatterie ([mathoux.md](mathoux.md#coût)), prouvée par
  `tests/integration/modeles-publies-des-points.test.ts`.

Accès : l'élève gère ses paquets **non assignés et non automatiques** ; il ne crée ni ne transforme un
paquet assigné, automatique ou copié (policies RESTRICTIVE `srs_decks_paquets_serveur_*`) — ces
paquets passent par le client service (`ensureProgrammeDeck`, `src/lib/server/srs/programme-deck.ts`,
et `src/routes/api/srs/decks/[id]/assign`). La carte d'un paquet Programme est posée par la fonction
`srs_ensure_programme_card` (`service_role` seul, migration `20261213110924`), seulement si elle manque. `srs_card_stats` : l'élève **lit** sa mémoire, le
professeur celle de ses élèves (`is_my_student`, migration `20261021173000`, pour les siestes de la
[Chatterie vue par le prof](mathoux.md#vue-du-professeur) ; avant, seulement des élèves à qui il
avait assigné un paquet) ; **seul le serveur écrit**
(`upsertCardStats`, `src/lib/server/srs/fsrs-actions.ts`).

Une révision écrit FSRS d'abord, puis `skill_attempts` : si FSRS échoue, rien n'est enregistré. Code :
`src/lib/server/srs/`, `src/routes/api/srs`, `src/routes/api/skill-attempts`.

_Vérifié le 2026-12-08._

### Python

Exercices, fichiers et carnets Python, exécutés dans le navigateur (Pyodide). Détail : [python/](python/README.md).

- `python_exercises` → `python_exercise_assignments`, `python_exercise_submissions`,
  `python_exercise_mastery` ; `python_files` (+ affectations) ; `python_notebooks` →
  `python_notebook_assignments`, `python_notebook_checkpoint_runs`.
- `python_submission_server_verdicts` (verdicts de la re-vérification serveur, abandonnée par
  l'[ADR 0010](../adr/0010-pas-de-reverification-serveur-python.md)) : vide et inerte, **supprimée**
  avec `run_flag_stale_python_rechecks` (migration `20261016103000`).

Accès : l'élève lit et soumet ses propres soumissions, le professeur lit celles de tous les élèves.
`python_exercise_mastery` n'a aucune policy d'écriture : seul le déclencheur
`update_python_mastery_on_submission` (SECURITY DEFINER depuis `20261209224228`) l'écrit, pour l'élève
de la soumission.
Un carnet est lu par son auteur, par l'élève à qui il est assigné (`is_notebook_assigned_to_student`,
adhésion active), par le professeur (carnets publics, et carnets des élèves inscrits dans une classe,
`is_teacher_of_student`), par l'admin (tous) ; seuls le professeur et l'admin rendent un carnet public
ou modèle (policies RESTRICTIVE `python_notebooks_public_par_le_prof_*`, `is_teacher_or_admin()`,
`20261004213000`).

Code : `src/routes/api/python-exercises`, `src/routes/api/python-notebooks`, `src/routes/(protected)/python-notebook`.

_Vérifié le 2026-12-08._

### Blocs (exercices de programmation)

Exercices Blocs (chantier `blockly-playground`, migration `20261209152903`). Détail :
[blockly.md](blockly.md#exercices-blocs).

- `blockly_exercises` : titre, consigne, niveau (`ecole`, `college`, `lycee`), programme de départ
  (`starter`, état Blockly, blocs figés compris). **Public** : lisible par tous, `anon` compris ;
  sinon l'auteur seul. Seul un prof crée, modifie, supprime, et seulement ce qui est à lui.
  `archived_at` (migration `20261210055917`) : archivé par l'auteur, hors des listes ; la lecture
  ne change pas, seule l'écriture d'une affectation le refuse.
- `blockly_exercise_solutions` (1-1, `ON DELETE CASCADE`) : solution et configuration (cas cachés
  compris, affichages attendus, exigences) : **l'auteur seul**, ni l'élève, ni `anon`, ni l'admin
  (décision de David, 2026-12-09). Le serveur la lit par le client service pour « Vérifier » et
  pour les cas visibles, seulement pour un exercice déjà lu sous la RLS de la personne ; à
  l'inverse de `python_exercises.solution_code`, lisible en base pour un exercice public.
- `save_blockly_exercise` (SECURITY INVOKER) : écrit l'exercice et sa solution dans une seule
  transaction, sous la RLS de l'appelant (création si `p_id` absent ; `P0002` si l'exercice
  n'est pas à lui) ; `EXECUTE` refusé à `anon`.
- `blockly_exercise_assignments` (étape 3, migration `20261209183516`) : un exercice donné à une
  classe **ou** à un élève (date limite, nombre d'essais 1 à 100, facultatifs), une fois par
  classe ou par élève. Lu par le prof (`is_teacher()`, l'admin **non**) et par l'élève concerné :
  à son nom, ou classe où il est **actif** (l'archivé perd ce qui a été donné à la classe).
  Écrit par le prof à son nom, pour un exercice à lui ou public **non archivé**, à une classe ou
  à un élève inscrit ; retiré par celui qui l'a fait.
- `blockly_exercise_attempts` : chaque « Vérifier » d'un exercice donné (programme, verdict tel
  que l'élève l'a reçu, réussi, en retard, `updated_at` de l'exercice vérifié). **Écrit par le
  serveur seul** (client service, après sa vérification) : aucune personne connectée n'a
  `INSERT`, `UPDATE` ni `DELETE`. Lu par l'élève (les siens, même sorti de la classe) et par le
  prof ; ni l'admin ni `anon`. Numéro unique par (affectation, élève) : deux envois simultanés ne
  dépassent pas le nombre d'essais.
- L'élève lit l'exercice **non public** qu'on lui a donné (policy `select_assigned`, prédicat
  SECURITY DEFINER `is_blockly_exercise_assigned_to_me` : un sous-select direct bouclait avec la
  policy d'écriture des affectations) ; jamais sa solution.
- `blockly_exercise_attempt_totals(exercise_id)` (SECURITY INVOKER, migration `20261209195740`) :
  par élève, nombre d'essais, au moins un réussi, date du dernier, sous la RLS de l'appelant
  (tableau des résultats du prof : relire les essais un à un était coupé à 1 000 lignes).
- **Suppressions** : un exercice donné, ou qui a des essais, ne se supprime pas (clés NO ACTION) ;
  retirer une affectation garde les essais (`assignment_id` à NULL).

Gardes : `tests/integration/blocs-exercices-rls.test.ts` et `blocs-affectations-rls.test.ts`
(tables), `blocs-exercices-routes.test.ts` et `blocs-affectations-routes.test.ts` (routes, aucun
cas caché ne sort, essais bornés). Code : `src/lib/server/blockly-exercises.ts`,
`src/lib/server/blockly-exercise-assignments.ts`, `src/routes/api/blockly-exercises`.

_Vérifié le 2026-12-10._

### Messagerie, notifications, modération

Deux systèmes distincts, à ne pas confondre :

- **Chat** : `conversations` → `conversation_participants`, `messages` (+ `message_reactions`,
  `message_attachments`, `message_reports`). Un chat à deux naît par `create_1on1_chat`, qui exige une
  amitié acceptée (une amitié ne se demande plus que dans son école). Canal temps réel **privé** `chat-<conversation_id>`, réservé
  aux participants (policies sur `realtime.messages`, [realtime.md](realtime.md)).
- **Messagerie** (style courriel) : `private_messages` → `message_inbox` (un destinataire, un dossier
  `user_folders`), `message_drafts`, `message_attachments_v2`.
- `notifications` (+ `notification_reads`), `moderation_logs`, `user_restrictions`. Le serveur
  seul écrit une notification ; prof et admin ne font que lire (`20261225141639`, L268).

Accès : on lit les messages des conversations dont on est participant, et ceux qu'on a envoyés ou
reçus ; le professeur lit la messagerie pour la modérer et supprime (logiquement) les messages des
chats de classe ; l'admin lit tout. Le fil d'un message du chat ne s'ouvre au modérateur que si ce
message est signalé, et le prof ne supprime depuis un signalement qu'un message d'élève
(`20261213092758`, T39). Hors participation, prof et admin ne lisent directement que les chats de
groupe, jamais une conversation à deux entre élèves, et le prof ne supprime ou ne marque qu'un
message d'élève, partout (`20261213112931`, T41 et T42). Le professeur ne modifie que des profils d'élèves, et ne lit pas
`audit_logs`, réservé à l'admin (même migration, T40 et L174). Un message que son destinataire a supprimé ne lui est plus ouvert,
ni seul ni dans un fil (`20261128161241`). Un message que son expéditeur a supprimé ne quitte que ses
envoyés et son fil : le destinataire le garde (`20261204224351`).

Écriture (`20261016101500`, `20261016101600`) : un message envoyé ne se réécrit plus. Les
rôles de l'API ne peuvent modifier que `private_messages.deleted_by_sender` et
`message_inbox.read_at` / `deleted` (droits par colonne) ; statut, dossier et étoile passent
par des fonctions SECURITY DEFINER. Une réponse ne s'accroche qu'à un message envoyé ou reçu,
dans un fil dont on a envoyé ou reçu le premier message ; `message_search_index` n'est écrit que
par son trigger (`20261128161241`). Chat : même règle, un compte connecté ne change que
`deleted_at`, `is_reported` (dans un seul sens), `is_flagged` et `flag_reason` (trigger
`guard_message_reecriture`, `20261125145621`). Détail : [messagerie-et-moderation.md](messagerie-et-moderation.md).

Pièces jointes du chat (`20261225075851`) : bucket **privé** `chat-attachments`, chemin
`<conversation>/<message>/<fichier>`. Le prof et l'admin déposent, les participants de la
conversation lisent, chacun retire ses propres fichiers, et le créateur d'un groupe en retire aussi ceux
déposés par l'autre (L258). Aucun écran ne retire de fichier aujourd'hui. Preuve :
`tests/integration/regles-de-stockage.test.ts`.

Pièces jointes de la messagerie (`20261016101300`) : bucket **privé** `message-attachments`
(10 Mo, comme la contrainte `file_size` de la table ; JPEG, PNG, WebP, HEIC/HEIF, PDF), **sans policy sur `storage.objects`** : seul le client
service y dépose et en signe les liens, après avoir vérifié l'accès avec la RLS de
`message_attachments_v2` (expéditeur, destinataires non supprimés, admin). Le chemin enregistré
a la forme exacte que le serveur produit (`messages/<message>/<uuid>-<nom>`, `20261016101400`) ; 3 par message, limite tenue par le serveur (`src/lib/server/message-attachments.ts`, 409). La purge des messages
(3 ans) et le retrait d'une pièce jointe effacent la ligne, pas le fichier :
`list_orphan_message_attachment_files` (service_role seul) liste les fichiers sans ligne, vieux de
plus d'un jour, que le cron du dimanche retire.

Code : `src/lib/stores/chat.svelte.ts`, `src/lib/server/student-inbox.ts`, `src/lib/server/notifications.ts`,
`src/routes/api/chat`, `src/routes/api/messages`, `src/routes/api/moderation`.

_Vérifié le 2026-12-08._

### Marché (échanges entre élèves)

Annonces et échanges de cartes VIP et de gidouilles. `marketplace_listings` → `marketplace_proposals`
→ `marketplace_trades` (+ `marketplace_locked_cards`, `marketplace_trade_offers`,
`marketplace_chat_messages`, `marketplace_config`).

- **Borné à l'école** : un élève voit les annonces actives de `my_school()` ; une proposition ne vise
  qu'une annonce active de son école ; un échange direct se fait entre amis de la même école (policy
  RESTRICTIVE `marketplace_trades_insert_friend_rules`, qui vérifie l'ami par `is_student_friend`).
- **La base garde l'échange** : `execute_trade` refuse tant que les quatre drapeaux (validations et
  confirmations des deux parties) ne sont pas vrais ; le trigger `guard_marketplace_trade_update_trg`
  fige ce qu'un élève ne doit pas toucher (sa seule moitié d'offre, délai de confirmation de 5 minutes
  posé par la base) ; aucun élève ne supprime un échange (`marketplace_trades_delete_never`). Le
  vendeur ne peut que refuser une proposition ; l'acceptation passe par `accept_proposal_atomic`, qui
  refuse un `p_user_id` différent de l'appelant (sauf le client service, pour l'acceptation
  automatique).
- **Une annonce se publie dans l'école de son auteur** (règle d'insertion, `my_school()`).
- **On n'offre que ses cartes** : à la création d'une annonce ou d'une proposition, le trigger
  `guard_marketplace_offered_cards_trg` refuse une carte absente de la collection de l'élève ou déjà
  utilisée (test `marche-cartes-possedees`). La route le vérifie aussi, avec un message clair.
- Le professeur lit les annonces, propositions et échanges de tous les élèves ; il n'entre pas sur le
  canal temps réel d'un échange (`trade:<id>`, participants seuls).

Tests : `marketplace-trades-garde`, `echanges-delai-confirmation`, `realtime-trade-prive` (dans
`tests/integration/`). Code : `src/lib/server/marketplace/`, `src/routes/api/marketplace`,
`src/lib/stores/tradeRealtime.svelte.ts`.

_Vérifié le 2026-12-08._

### Jeux, défis et récompenses

Jeux (démineur, 2048, Mathémo, Comptes de Mère Ubu, Épures d'Achras, Péages d'Empoche-les-Bains, combats), énigmes, succès, compagnons et économie (gidouilles, cartes
VIP, récompenses hebdomadaires). Détail : [jeux-et-economie.md](jeux-et-economie.md),
[buddy-palotins.md](buddy-palotins.md). Pivots : `minesweeper_games`, `riddles` → `riddle_attempts`,
`achievements` → `student_achievements`, `student_buddies`, `reward_events`, `gidouilles_activity`.
Les journaux des gains (`gidouilles_activity`, `reward_events`, `vip_cards_activity`) ne s'écrivent
que par le serveur (fonctions et triggers SECURITY DEFINER, client service) : `authenticated` n'y a
que SELECT (`20261226183612`, D65).
`student_buddies` (le Palotin) et `srs_review_sessions` (séances de révision, qui portent le
forfait du Palotin) ne s'écrivent que par le serveur (client service) : l'élève n'y a plus que la
lecture (migration `20261017090100`, qui ajoute aussi les colonnes de la Constance Royale
hebdomadaire `constance_week_start` et `constance_days_this_week`, 0 à 7). Depuis la migration
`20261208091309`, tout profil élève reçoit sa ligne à la création, Palotin tiré au hasard, par le
trigger `assign_default_palotin` (SECURITY DEFINER, AFTER INSERT ON `profiles`) ; `chosen_at` (vide
= tiré, pas choisi) et `choice_reminder_dismissed_at` (bandeau fermé) se lisent comme le reste de la
ligne.
`student_mathoux` (migration `20261017090200`) est la mémoire des Mathoux de la Chatterie : par
élève et par notion de l'arbre, le meilleur stade atteint (`chaton`, `matou`, `grand_matou`, qui
ne redescend jamais), les niveaux étoilés (`starred_grades`, codes de grade, 20 au plus) et la
sieste écrite par le dernier calcul (`asleep`, faux par défaut, migration `20261021200000` : sert à
annoncer le réveil ; lue et écrite comme le reste de la ligne). Lecture
calquée sur `student_buddies` (l'élève les siennes, prof et admin tout) ; aucune policy d'écriture
et `authenticated` n'a que SELECT : seul le serveur écrit (client service), `anon` n'a aucun droit.
Cascade depuis `profiles` (effacement RGPD), RESTRICT vers `classification_nodes`. Piège d'écriture :
un lot d'insertions où une ligne omet `starred_grades` y envoie NULL (union des clés de PostgREST) —
passer `defaultToNull: false` ou toujours fournir la colonne. Test :
`tests/integration/mathoux-memoire.test.ts`. Gidouilles des étapes (migration `20261024210000`) :
`rewarded_stage` (NULL : rien payé) et `rewarded_grades` retiennent ce qui a été payé, lus comme
le reste de la ligne ; `pay_mathou_milestones` (SECURITY DEFINER, EXECUTE à `service_role` seul,
garde `auth.role()`) verrouille les lignes de l'élève, verse l'écart (naissance 3, matou 5, grand
matou 10, étoile 5) sur `profiles.gidouilles` avec une ligne `gidouilles_activity` par étape
(libellé « Chatterie : … »), 20 au plus sur 24 heures glissantes (migration `20261024230000`,
verrou de la ligne `profiles` de l'élève), et ne fait jamais redescendre le payé. Test : `tests/integration/mathoux-gidouilles-etapes.test.ts`.
Décorations de panse (migration `20261024235000`) : `student_mathou_decorations` garde les
décorations achetées (une ligne par élève et par clé du catalogue : `heart`, `star`, `gidouille`,
`cockade`, `medal`, `coat_of_arms` ; prix payé), lues comme `student_mathoux` (l'élève les
siennes, prof et admin tout), `authenticated` en SELECT seul, cascade depuis `profiles`.
`student_mathoux.decoration` dit celle que porte le Mathou (NULL : aucune) ; la base garantit
qu'elle est achetée par CET élève (clé composée `(student_id, decoration)`, SET NULL à
l'effacement) et portée par un seul de ses Mathoux (index unique partiel). Écriture par deux
fonctions SECURITY DEFINER (EXECUTE à `service_role` seul, garde `auth.role()`, verrou de la
ligne `profiles`) : `buy_mathou_decoration` (solde vérifié, débit, achat, pose sur le Mathou
choisi, ligne `gidouilles_activity` négative « Chatterie : cocarde achetée », hors plafond des
étapes ; rend `{ok, balance}` ou `{ok: false, reason, missing?}`) et `set_mathou_decoration`
(pose en déplaçant, remplace, ou retire avec NULL ; gratuit). Les prix font foi dans
`mathou_decoration_catalog`. Test : `tests/integration/mathoux-decorations.test.ts`.
Colliers (migration `20261025160000`) : des décorations du même catalogue et de la même table
d'achats (`bell`, `bow_tie`, `leather`, `order_chain`), à l'emplacement « cou »
(`mathou_decoration_slot` : `belly` ou `neck`, puis `eyes` et `head` ci-dessous, `service_role` seul). Le Mathou porte une
décoration par emplacement : `student_mathoux.decoration` (panse) et `student_mathoux.collar`
(cou), chacune bornée à ses clés par un CHECK, achetée par CET élève (clé composée, SET NULL) et
portée par un seul Mathou (index unique partiel). `buy_mathou_decoration` pose à l'emplacement de
la clé ; `set_mathou_decoration` refuse un collier ; `set_mathou_collar` pose, déplace, remplace
ou retire le collier (mêmes gardes). Test : `tests/integration/mathoux-colliers.test.ts`.
Lunettes et chapeaux (migration `20261026000100`) : même catalogue, même table d'achats, deux
emplacements de plus, « yeux » (`eyes` : `round_glasses`, `sunglasses`, `monocle`, `pince_nez`,
`spiral_glasses`) et « tête » (`head` : `bowler`, `beret`, `boater`, `top_hat`, `pointed_hat`),
portés dans `student_mathoux.glasses` et `student_mathoux.hat` avec les mêmes garanties que
`collar` (CHECK par emplacement, clé composée en SET NULL, index unique partiel).
`buy_mathou_decoration` pose aux quatre emplacements ; `set_mathou_glasses` et `set_mathou_hat`
posent, déplacent, remplacent ou retirent (mêmes gardes) ; les autres poses refusent ces clés. Test :
`tests/integration/mathoux-lunettes-chapeaux.test.ts`.
Boutique d'avatars (migration `20261106164739`) : `avatar_catalog` (clé, famille, nom, prix,
`image_path` forcé sous `/avatars/….webp`, fenêtre de vente `available_from` / `available_until`
pour les séries de l'Almanach, `active`) est lisible par tout compte connecté, écrite par le
serveur seul ; `student_avatars` (achats : `avatar_key`, `price_paid`, `purchased_at`) est lisible
par **l'élève seul** (ni prof ni admin, décision de David du 2026-11-06), cascade depuis
`profiles`. Deux fonctions `service_role` seul, qui verrouillent la ligne `profiles` :
`buy_avatar` (refus `unknown_avatar`, `already_owned`, `not_on_sale`, `insufficient_funds` +
`missing` ; débit et ligne « Avatar : <nom> acheté » au journal ; n'équipe pas) et
`set_worn_avatar` (porte un avatar possédé, même hors vente ou retiré : `avatar_url` = son image ;
NULL : la photo Google revient ; refus `not_owned`). Changer `image_path` met à jour les porteurs
(trigger `sync_worn_avatar_image_trg`). Test : `tests/integration/boutique-avatars.test.ts`.
La Descente de la Vistule, jeu de combats (migration `20261118060323`, chantier `navadra`) :
`student_beasts` garde les Bêtes imprévues de l'élève (clé du bestiaire du code, `kind`
`ordinary` / `big` / `tutorial` avec un seul tutoriel par élève, Province sensible, point du
programme qui l'a fait naître en SET NULL, points de vie, arrivée, départ prévu `leaves_at` — NULL :
reste jusqu'à sa défaite —, défaite et gidouilles versées) ; le carnet de voyage est la liste de ses
Bêtes vaincues. `student_combat_moves` garde les coups et sorts gagnés en maîtrisant une notion
(clé du code, notion en RESTRICT, annonce) ; les coups de départ ne sont pas écrits. Les deux sont
lisibles par **l'élève seul** (ni prof ni admin, décision de David du 2026-11-18), écrites par le
serveur seul, cascade depuis `profiles`. `record_beast_victory` (`service_role` seul, verrou de la
ligne `profiles` puis de la Bête) refuse une Bête d'un autre élève (`P0002`), déjà vaincue ou repartie
(`55000`), marque la défaite et verse 1 (ordinaire), 3 (grosse Bête) ou 0 (tutoriel), **4 au plus
sur 24 heures glissantes**, coupé au plafond, libellé « Descente : victoire contre … ». Les réponses
en combat sont des traces au lieu `descente`, que la policy d'insertion de l'élève refuse ; le
prof (source `teacher`) et l'admin peuvent en écrire, comme pour `evaluation` (leurs policies ne
filtrent pas le lieu). Les deux tables figurent dans l'export RGPD (`src/routes/api/account/export/+server.ts`). Test : `tests/integration/descente-fondations.test.ts`.
Les Épures d'Achras (migration `20261223215719`, chantier `epures-achras`) : le type de jeu `epures` seul, mêmes liste
blanche, contraintes et libellés. Épure du jour (migration `20261224015157`) : `epures_daily_wins` garde les épures du
jour gagnées (élève, `played_on` = date de Paris, une ligne par jour), avec les mêmes accès que `comptes_daily_wins`
(élève seul en lecture, serveur seul en écriture, `anon` sans droit, export RGPD) ; `epures_school_leaderboard` rend
le classement de l'école, comme `comptes_school_leaderboard`. Test : `tests/integration/epures-achras.test.ts`.
Les Péages d'Empoche-les-Bains (migration `20261227083736`, chantier `peages`) : le type de jeu `peages` (liste blanche,
contraintes, libellés), et `peages_daily_wins`, les jours où l'élève a réussi le Péage ou l'Écluse du jour (une ligne par
jour, sans dire lequel des deux), avec les mêmes accès que `epures_daily_wins`. `peages_school_leaderboard` rend le
classement de l'école, même forme. Test : `tests/integration/peages-recreation.test.ts`.

Les Comptes de Mère Ubu, jeu de récréation (migration `20261219210445`, chantier `comptes-mere-ubu`) :
type de jeu `comptes` de `record_game_reward` (liste blanche de `credit_daily_game_reward`,
contraintes de `daily_game_rewards` et `weekly_best_rewards`, libellés « Comptes de Mère Ubu : … »
du journal et du message de fin de semaine). `comptes_daily_wins` garde les Comptes du jour
réussis (élève, `played_on` = date de Paris, une ligne par jour) : lisible par **l'élève seul**
(policy SELECT sur `auth.uid()`), écrite par le serveur seul (client service, aucune policy
d'écriture, `authenticated` en SELECT seul, `anon` sans droit), cascade depuis `profiles`, dans
l'export RGPD. La même migration ferme une course de `credit_daily_game_reward` (tous les jeux) :
verrou consultatif par élève, jeu et jour avant de chercher la première victoire du jour. Le
classement se lit, comme celui des énigmes, par tout compte connecté de l'école (prof compris).
Test : `tests/integration/comptes-mere-ubu.test.ts`.
Validation d'énigme à la main (migration `20261221111400`, L216) : `validate_riddle_attempt` lit
la tentative en `FOR UPDATE` ; une seconde validation simultanée de la même tentative attend la
première, puis ne la trouve plus en attente et échoue. Aucun droit ni policy changé. Test :
`tests/integration/enigme-validee-a-la-main.test.ts`.
Cache-cache (migration `20261220112436`, chantier `qui-est-ce`, lot 6) : type de jeu `cache_cache`
de `record_game_reward`, ajouté aux mêmes endroits que `comptes` (liste blanche, deux contraintes,
libellés « Cache-cache : … »). Aucune table ni policy : un duel gagné garde son identifiant dans
`daily_game_rewards.game_id`, relu par le serveur pour dire au gagnant ce qu'il a reçu. Test :
`tests/integration/cache-cache-gidouilles.test.ts`.
`student_last_visits` (migration `20261021210000`) garde le jour UTC du dernier passage de l'élève
(dernière page vue hors API, `studentPresenceHandle`) et, depuis la migration `20261022100000`, le
jour du retour à fêter (`welcome_back_on`), pour le Palotin triste après une longue absence. Lisible
par **personne** d'autre que le serveur (décision de David du 2026-10-21) : RLS sans aucune policy,
aucun droit pour `anon` ni `authenticated` ; le serveur n'en transmet que « triste oui/non », sauf à l'élève lui-même dans son export RGPD.
`welcome_back_on` et `week_celebrated_on` (dernière semaine fêtée, `20261112131750`) sont écrites
par le serveur (client service) ; le jour du passage ne s'écrit que par
`record_student_visit(p_student_id, p_today)` (SECURITY INVOKER, `service_role` seul), qui
enregistre le jour et rend le jour du passage précédent (NULL au premier) ; atomique (deux
chargements simultanés ne rendent l'ancien jour qu'une fois), le jour ne recule jamais. Cascade
depuis `profiles`. Test : `tests/integration/palotin-dernier-passage.test.ts`.

Images des cartes VIP : bucket public `vip-card-images` : tout le monde lit, seul l'admin dépose,
remplace et retire (`20261225075851`, règles de la prod).

Le solde vit dans `profiles.gidouilles` / `vip_cards`. L'élève lit ses propres traces, le professeur
celles de tous les élèves ; les classements passent par `game_leaderboard`, borné à l'école
et fermé, comme `minesweeper_scoped_leaderboard`, à un élève sans consentement parental valide (`20261227105214`) ; tournois : vue
`minesweeper_tournament_standings`, même règle, nom réservé au prof et à l'admin (`20261228060220`)
(énigmes : `riddle_school_leaderboard` : rang, identifiant, prénom, gidouilles et nombre d'énigmes réussies, des
seuls élèves de l'école qui ont tenté une énigme, migration `20261015090800` ; Comptes du jour :
`comptes_school_leaderboard` : rang, prénom, nombre de Comptes du jour réussis dans le mois de
Paris et `is_me`, sans identifiant, des élèves de l'école hors comptes de test, migration
`20261219210445` ; épures du jour : `epures_school_leaderboard`, même forme, migration `20261224015157` ; jours réussis aux Péages :
`peages_school_leaderboard`, même forme, migration `20261227083736`). Aucun de ces quatre classements d'école
ne rend de ligne à un élève sans consentement parental valide (`has_full_access`, migrations
`20261227095315` et `20261227102045`).
Une tentative d'énigme ne se crée que par le serveur (`submit_riddle_attempt` via le client
service ; plus de policy d'insertion pour l'élève ; le prof la valide, l'admin garde tous les droits) et `riddle_progress` est fermée à anon et
`authenticated` (migration `20261016090200`). Le classement des succès (`get_achievement_leaderboard`), appelé par
aucun code, est fermé à tout compte connecté (migration `20261227102509`). Réponse attendue et correction d'une énigme :
`riddle_solutions`, lisible et modifiable par l'auteur de l'énigme et l'admin seulement
(migration `20261016100500`, test `tests/integration/enigmes-solutions-a-part.test.ts`) ; le
code ne lit et n'écrit plus qu'elle (`src/lib/server/riddle-solutions.ts`, client service pour
l'élève). `riddles` ne porte plus ni `answer` ni `correction` : colonnes, déclencheur de
recopie et sa fonction supprimés (`20261016100800`) ; la migration
refait la réconciliation et s'annule si une énigme n'a pas sa solution identique.
`mathemo_scores`, `minesweeper_student_achievements`, `minesweeper_player_stats`,
`marketplace_listing_views`, `game_2048_scores` : lecture par soi seul, prof et admin compris
(migration `20261015090600`, test `tests/integration/lectures-ouvertes-fermees.test.ts` ;
`game_2048_scores` : migration `20261015090300`, test
`tests/integration/frontiere-ecole-2048-multijoueur.test.ts`).
Code : `src/lib/server/games/`, `src/lib/server/achievements/`, `src/routes/api/games`,
`src/routes/api/riddles`, `src/routes/api/rewards`.

**Grand Prix de Phynances** (ADR 0051, 0052 ; migration `20261210044659`, test
`tests/integration/grand-prix-base.test.ts`) : `grand_prix_races` (course lancée par le prof pour
une classe, code de 4 signes unique parmi les courses non finies) → `grand_prix_teams` (écuries,
foulées, ligne d'arrivée) et `grand_prix_riders` (élève, écurie, nom de course, bilan) ;
`grand_prix_questions` (modèle + graine) : service_role seul, comme `evaluation_attempt_questions`.
Lecture seule : le prof de la course lit tout ; un cavalier lit sa course, ses écuries et **sa
seule ligne** de cavalier (elle relie un élève à son nom de course) ; ni l'admin ni `anon`. Aucune
écriture client : tout passe par le serveur. `teacher_id` est recopié sur écuries et cavaliers
(clé composée `(race_id, teacher_id)`) pour que leurs policies ne relisent pas la course, sans
quoi les policies se liraient en boucle. Tables éphémères : effacées chaque nuit par
`purge_grand_prix_races()` (courses finies depuis plus de 2 h, jamais finies créées depuis plus de
4 h ; étape 4 de `run_cleanup_all`, migration `20261210123758` ; run noté `failed` si elle échoue,
`20261210140238` ; `partial` si une autre étape de la nuit échoue, `20261221111602`, écart L219 ; test
`grand-prix-effacement.test.ts`, [grand-prix.md](grand-prix.md#effacement-nocturne)), CASCADE
depuis la course, l'élève, le prof ou la classe.

Serveur (PR 2, migration `20261210055258`, tests `tests/integration/grand-prix-serveur.test.ts` et
`grand-prix-parcours.test.ts`) : deux formes, `format` = `teams` (écuries, 2 à 6) ou `solo`
(individuelle, un couloir = une « écurie » d'un seul cavalier, 8 au plus) ; **une seule course non
finie par classe** (index unique `grand_prix_races_one_open_per_class`) ; instance figée de chaque
question (`grand_prix_questions.instance`, service_role seul). Quatre fonctions **réservées à
service_role**, appelées par `src/lib/server/grand-prix/race.ts` après vérification de
l'utilisateur : `grand_prix_join` (membre actif de la classe, course au lobby, écurie la moins
remplie ou couloir libre, premier nom de course libre), `grand_prix_start` (écuries vides retirées,
lignes figées), `grand_prix_answer` (verdict du serveur : foulée ou trébuchement, idempotente par
`next_position`) et `grand_prix_stop` (gagne la plus grande part de piste parcourue). Chacune
verrouille la ligne de la course (`for update`) : foulées sans perte, un seul vainqueur.

Écrans (PR 3, migration `20261210113936`) : `grand_prix_questions.correct_count` / `wrong_count`
comptent les réponses justes et fausses de chaque question, tous cavaliers et tous tours confondus,
sans nom ; `grand_prix_answer` les incrémente sous le même verrou. La table reste service_role
seul : le serveur les montre au seul prof de la course finie (« questions difficiles »). Question
d'accès tranchée par David le 2026-12-10 : le prof lit des nombres par question, jamais qui a
répondu quoi ; effacés avec la course.

Signalements (chantier `grand-prix`, PR B, migration `20261212081440`, test
`tests/integration/grand-prix-signalements.test.ts`) : `grand_prix_flags` (course, question tirée,
élève) dit qui a signalé quelle question, **service_role seul**, effacée avec la course.
`grand_prix_flag` (service_role seul, verrou de la course) l'écrit, saute la question en cours
(ni juste ni fausse ; au premier signalement de l'élève seulement) et tient **un rapport `bug_reports` par question tirée**
(`grand_prix_questions.bug_report_id`, `on delete set null`), catégorie `content`, dont l'**auteur
est le prof de la course**, jamais l'élève : le rapport porte graine et réponse attendue d'une
question qui revient au tour suivant, et l'auteur relit ses rapports. Aucun élève nommé : le titre
et `session_context.flagCount` disent combien l'ont signalée. Le rapport survit à l'effacement de
la course (aucune clé vers elle). Question d'accès tranchée par David le 2026-12-12.

Réponse en deux appels (chantier `grand-prix-requetes`, migration `20261213113034`, test
`tests/integration/grand-prix-reponse-deux-appels.test.ts`) : `grand_prix_answer_context`
(lecture seule, `security invoker`, **service_role seul**) rend le rang du cavalier, la course et
la question à corriger (course partie et rang du cavalier seulement ; pas cavalier → `not_found`,
rien de la course) ; `grand_prix_answer` rend en plus la question suivante, et à l'arrivée le
classement des écuries et les compteurs du cavalier. Personne ne lit rien de plus : le serveur
lisait déjà ces lignes une à une (accès tranché par David le 2026-12-13).

**Bataille contre le Czar** (ADR 0056 ; chantier `boss`, migration `20261213113628`, tests
`tests/integration/czar-base.test.ts` et `czar-serveur.test.ts`) : `czar_battles` (bataille lancée
par le prof pour une classe, code de 4 signes unique parmi les batailles non finies, PV et fin du
sablier fixés au départ, issue `victory` / `defeat`) → `czar_fighters` (élève inscrit et son bilan :
coups, erreurs, attente) ; `czar_questions` (modèle, graine, instance figée, réussite sans nom,
rapport de bug) et `czar_flags` (qui a signalé quelle question) : service_role seul. Lecture seule :
le prof de la bataille lit sa bataille, **aucune ligne de `czar_fighters`** (pas de coups par
élève ; « qui a rejoint » lui vient du serveur) ; un inscrit lit sa bataille et **sa seule ligne** ;
ni l'admin ni `anon`. Aucune écriture client. Question d'accès tranchée par David le 2026-12-13.

Fonctions **réservées à service_role**, chacune sous le verrou de la bataille (`czar_lock_settled`,
qui termine d'abord en défaite une bataille au sablier vide depuis plus de 2 s) : `czar_join`
(membre actif, au lobby **ou en cours**, PV inchangés), `czar_start` (un inscrit suffit ; PV =
`hits_per_student` × inscrits ; fin = départ + `duration_seconds`), `czar_answer` (juste : −1 PV,
victoire à 0 ; faux : aucun PV rendu, attente `wait_seconds` ; idempotente par `next_position`),
`czar_stop` (défaite), `czar_flag` (règles du Grand Prix : question en cours sautée, un rapport
par question au nom du prof) et `czar_settle` (relecture de l'état). Abandonner = supprimer la
bataille (CASCADE). Tables éphémères : effacées chaque nuit par `purge_czar_battles()` (batailles
finies depuis plus de 2 h, jamais finies créées depuis plus de 4 h ; étape 5 de `run_cleanup_all`,
run noté `failed` si elle échoue ; migration `20261213172204`, test `czar-effacement.test.ts`,
[bataille-czar.md](bataille-czar.md#effacement-nocturne)).

**Une seule partie ouverte par classe, tous jeux confondus** (décision de David du 2026-12-13) :
un index unique partiel par table, et le trigger `class_game_one_open_per_class` (avant insertion,
sur `czar_battles` **et** `grand_prix_races`) qui prend un verrou consultatif sur la classe,
termine d'abord les batailles de la classe au sablier vide (une bataille que personne n'a relue ne
bloque pas la classe), puis refuse (`23P01`) une partie quand l'autre jeu en a une non finie dans
la classe. Le même trigger refuse (`23514`) une bataille dont le lanceur n'a pas le rôle de prof.

**Cache-cache (ex-Polonais masqué), duel par lien** (chantier `qui-est-ce`, décisions D8 et D12 à D19 du
2026-12-19 ; migration `20261219143731`, tests `tests/integration/polonais-duel-base.test.ts`) :
`polonais_duels` (la partie : école du créateur, pack `integers_2_99` par défaut, `fractions`
depuis `20261219183851` (lot 4c, une carte de fractions = son rang 0 à 161) ou `figures` depuis
`20261220075041` (lot 5c, une figure = son rang dans le catalogue) ou `courbes` depuis
`20261221080554` (lot 7c, une courbe = son rang dans le catalogue), grille de 24 cartes, tour, phase, question en
attente, échanges, issue, `version` incrémentée à chaque coup, invitation valable 1 h par
`expires_at`, `last_move_at`) → `polonais_duel_players` (joueur 0 = le créateur, joueur 1 = celui
qui ouvre le lien, et sa trappe) ; `polonais_duel_secrets` (le Polonais de chaque joueur) :
**service_role seul, prof et admin compris**. Lecture seule : un joueur lit sa partie et **sa
seule ligne** de joueur (jamais la trappe de l'autre) ; le prof et l'admin lisent toutes les
parties et toutes les trappes ; personne d'autre. Aucune écriture client.
La garde `polonais_duel_player_guard` (avant insertion d'un joueur, même par le serveur, verrou
consultatif par élève) refuse un compte qui n'est pas élève (`polonais_not_student`), un élève
d'une autre école ou sans école (`polonais_other_school`, ADR 0002), une invitation commencée ou
expirée (`polonais_invitation_closed`), une seconde invitation ouverte (`polonais_one_invitation`)
et une 4e partie en cours (`polonais_too_many_duels`), comptée pour l'élève **et**, quand il rejoint, pour le créateur. L'arrivée du joueur 1 démarre la partie dans la même transaction (`polonais_duel_start_on_join`) ; l'élève, la partie, la place et l'école d'une ligne ne changent plus ensuite, même par le serveur (`polonais_duel_identity_frozen`). Fonctions réservées à service_role :
`polonais_duels_settle(ids)` termine les parties sans coup depuis 5 minutes (perd celui qui devait
jouer ; la garde l'appelle avant de compter) et `polonais_duels_purge()` efface les parties finies
depuis 30 jours et les invitations expirées, chaque nuit : étape 6 de `run_cleanup_all`, migration
`20261219155650` ; run noté `failed` si elle échoue. Question d'accès tranchée par David le
2026-12-19. Le serveur du duel : [jeux-et-economie.md](jeux-et-economie.md#le-polonais-masqué).

_Vérifié le 2026-12-19._

### Google Classroom

Synchronisation avec Google Classroom : `google_integrations` (jeton du professeur, lu par lui seul et
l'admin) → `google_classroom_courses`, `_coursework`, `_materials`, `_topics` ; `shared_coursework` /
`shared_materials` exposent aux élèves ce qui est partagé. Code : `src/lib/server/google/`, `src/routes/api/google`.
La table de liaison classe ↔ cours `class_google_classroom_links`, vide et lue nulle part, est
supprimée (M11, migration `20261103170936`).

_Vérifié le 2026-12-08._

### Outils du professeur (kanban, tableau blanc, constructions, figures, liens courts)

- **Kanban** : `kanban_boards` → `kanban_columns` → `kanban_cards`. Tableau personnel
  (`class_id` NULL, privé à son propriétaire) ou de classe (lisible par les membres, qui gèrent les
  cartes ; colonnes et tableau restent au propriétaire). Aides `can_access_kanban_board` /
  `_column`. Code : `src/lib/server/kanban.ts`, `src/routes/api/organisation/kanban`. Test :
  `tests/integration/kanban-rls.test.ts`.
- `constructions` : le prof (rôle `teacher`, `is_teacher()`, admin exclu) les lit toutes, les crée,
  les modifie et les efface (`20261024120100` ; plus de colonne `author_id` depuis
  `20261024183700`) ; les constructions `is_public` sont lisibles par tout compte connecté, et
  sans compte par `get_public_constructions()` / `get_public_construction(p_id)` (`SECURITY
DEFINER`, publiées seules, ni `format` ni `is_public`, `20261209141211` ; la liste rend aussi
  niveau, groupe et rang, `20261209171930` ; test
  `tests/integration/constructions-lecture-publique.test.ts`). Contenu livré par migration :
  25 constructions classiques en **brouillon** (`20261209175744`, générée depuis
  `src/lib/constructions-library/classiques.ts`, rejouable, aucune policy changée), puis
  **publiées** d'un coup (`20261209211248`, qui dépublie aussi deux anciennes constructions
  converties : « Symétrie axiale au compas », « Segment avec marque » ; seule `is_public` change).
  Lot 2 : 13 constructions en brouillon (`20261210054755`), retouche du script de 5 constructions
  du lot 1 (`20261210054756`, `update` gardé par le script d'avant : un script modifié par le prof
  n'est pas écrasé) et publication des 13 (`20261210054757`) ; aucune policy changée.
  Lot 4 : retouche du script de ses 5 pages à arcs (rosace, ogive, trilobe, Reuleaux, entrelacs),
  zones coloriées (`20261211154811`, même garde ; à jouer après le `deploy:prod` qui livre `zone`) ;
  aucune policy changée.
  `whiteboard_templates` : modèles publics (système compris), ou de leur auteur ; le prof gère
  ses modèles non système, l'admin tous.
- **Figures géométriques** (ADR 0027) : `geometry_figures`, scripts du DSL `geometry-core`, distinctes
  des `constructions` animées. Publique (`is_public`) = lisible par tous, `anon` compris ; privée =
  l'auteur seul. Prof et admin créent ; chacun ne modifie et ne supprime **que ses** figures (l'admin
  ne touche pas à celles du prof). Niveaux `grades` (contrôle `is_valid_grade_array`), tags par
  `resource_tags` (type `geometry_figure`), effacés avec la figure par le trigger
  `geometry_figures_drop_tags` (SECURITY DEFINER gardé : la suppression d'un compte y arrive en
  cascade sous `supabase_auth_admin`, sans droit sur `resource_tags`). `UPDATE` accordé colonne par
  colonne : ni `id`, ni `author_id`. Test : `tests/integration/figures-geometriques.test.ts`.

**Liens courts des QR codes** (`short_links`, `20261019170000`) : un code de 8 caractères vers un
chemin **interne** du site, en ASCII imprimable (jamais un autre domaine : la contrainte refuse un début `//`,
`\`, les espaces, les caractères de contrôle et l'Unicode). RLS sans policy et aucun droit direct : un prof ou l'admin crée par
`create_short_link` (même cible → même code, unicité sur l'empreinte `target_hash`), et quiconque a
le code, `anon` compris, lit la cible par `resolve_short_link`. Personne ne liste la table. Les liens
n'expirent pas : un QR imprimé ne se reprend pas. Phase 0 : `docs/archive/wip/liens-courts-phase0.md`.

_Vérifié le 2026-12-08._

### Tuteur et recherche documentaire (RAG)

`tutor_conversations` → `tutor_messages` : l'élève lit et écrit ses conversations, le professeur lit
celles de tous les élèves. ⚠️ Droit de lecture **par colonne** (`20261222131834`) :
`exercise_correction` ne se lit par aucun compte (`42501`, `select('*')` compris), et une colonne
ajoutée demande son `grant select (colonne)`. Même règle pour `worksheet_instances.instance_data`.
`rag_documents` → `rag_chunks` : documents du professeur ou du système
(`teacher_id` NULL). Code : `src/lib/server/tutor/`, `src/lib/server/rag/`, `src/routes/api/tutor`.

_Vérifié le 2026-12-08._

### Exploitation (journaux, configuration, cache)

`app_config` (drapeaux, lisible par tout compte, écrit par l'admin), `error_logs` /
`error_occurrences` (`src/lib/server/errorMonitoring.ts`), `bug_reports`, `background_job_runs`
(tâches planifiées, lues par l'admin), `rate_limits` (`service_role` seul, via la RPC
`check_and_increment_rate_limit` de `src/lib/server/rateLimiter.ts` ; le tuteur lit la table et
passe par la RPC `increment_rate_limit`, `src/lib/server/tutor/tutor-rate-limiter.ts`), `server_cache`.
`bug_reports` (`20261126060048`) : l'auteur d'un rapport n'écrit que ce que l'écran lui propose.
À la création par un compte connecté, le rapport naît « en attente », daté de maintenant, sans
capture, sans note, signature ni date de résolution : toute autre valeur est refusée par une
erreur (`guard_bug_report_creation_trg`). Tant que le rapport est en attente, son auteur ne
change que le titre, la description et la capture, dont le chemin doit être rangé
`<auteur>/<rapport>/<fichier>` ; `screenshot_url` ne peut qu'être vidée ; toute autre colonne
changée, d'aujourd'hui ou ajoutée plus tard, est refusée (`guard_bug_report_reecriture_trg`, liste
blanche). Une fois le rapport pris en charge, la RLS refuse en silence toute modification à l'auteur, qui le lit toujours. L'admin
garde tous ses droits de traitement ; le serveur (`service_role`) garde la main. Les règles du
stockage des captures (bucket `bug-report-screenshots`, `20261126060050`) sont celles de la prod :
l'auteur lit, dépose, remplace et efface dans son dossier `<son id>/…`, l'admin gère tout,
personne d'autre n'y accède ; le bucket lui-même est créé par `supabase/seed.sql`.
Preuve : `tests/integration/rapports-de-bug-non-reecrits.test.ts`. La description est facultative,
vide si l'auteur n'a rien écrit (`20261223071735`, 5 000 caractères au plus ; preuve :
`tests/integration/signalement-phrase-facultative.test.ts`).
Conservation (`20261218235423`, écart D48) : `list_expired_bug_reports(p_limit)` (serveur seul,
`SECURITY INVOKER`, 1000 lignes au plus) rend les rapports traités depuis plus de 90 jours
(`resolved_at`) ou créés il y a plus d'un an, avec **tous les fichiers de leur dossier**
`<auteur>/<rapport>/` du bucket des captures, lus dans `storage.objects` (`storage_paths` :
ancienne capture restée, dépôts directs de l'élève) ; la tâche Vercel hebdomadaire
`/api/cron/bug-reports-retention` retire ces fichiers puis efface la ligne (le SQL ne peut pas
toucher au stockage). `grand_prix_questions.bug_report_id` et `czar_questions.bug_report_id`
passent à NULL (`ON DELETE SET NULL`) ; aucune autre clé étrangère ne vise `bug_reports`.
`background_job_runs` : statut `running`, `success`, `partial` (au moins une étape en échec, une
au moins réussie ; `20261218235423`), `failed` ou `timeout` ; passages gardés **1 an** par
`run_cleanup_expired_data`.
`web_vital_samples` (`20261121205833`) : mesures de performance des visiteurs (LCP, FCP, TTFB, INP,
CLS, et depuis `20261220161251` `NAV`, temps d'un changement de page, une mesure par visite au plus), **anonymes** : heure arrondie à l'heure, identifiant de ligne tiré au hasard (pas de
compteur, qui garderait l'ordre des envois), page sous la forme de son identifiant de route
(`/(public)/cours/[token]` ; chaque segment est un mot en minuscules, un groupe `(…)` ou un
paramètre `[…]`, et un début d'UUID est refusé : un filet, la liste des routes connues étant
tenue par le serveur), indicateur, valeur, type d'appareil ; aucune colonne de compte, d'adresse
ni de navigateur. Le serveur (`service_role`) ajoute des lignes
et ne peut ni les dater ni les modifier ; **l'admin seul les lit** parmi les comptes, en plus du serveur (policy
`admin_view_web_vital_samples`) ; personne d'autre n'y touche. `purge_web_vital_samples()`
(appelée par `run_cleanup_expired_data`, serveur seul) efface les lignes de plus de **90 jours**.
Preuve : `tests/integration/mesures-web-vitals.test.ts`.
`account_deletion_audit` (RLS sans policy : client service seul) trace chaque suppression de
compte, par l'élève, depuis la page Users (`requested_by`, `20261226105420`, la personne qui a
cliqué ; nul = l'élève ou la purge)
ou par la purge de conservation ; `cleanup_result.storage_paths` liste ses
fichiers, et `storage_removed_at` (`20261016101000`) dit s'ils ont été retirés du storage
(nul = à retirer). `delete_user_account` ne rend, pour les pièces jointes de messages privés, que
les chemins rangés chez l'élève (`20261016101200`) : il en écrit lui-même le chemin. Pour les
captures de rapport de bug, il rend **tout le dossier `<élève>/`** du bucket
`bug-report-screenshots`, lu dans `storage.objects` (`20261128162608`, écart T34) : l'élève y
dépose aussi, par l'API du stockage, des fichiers qu'aucun rapport ne nomme.
`delete_user_account` vide aussi (`20261218235423`, écart D50) `old_values`, `new_values`,
`ip_address` et `user_agent` des lignes d'`audit_logs` de l'élève (même définition que la policy
« Users can view audit logs for their own data », plus ses lignes d'exercices par `record_id`),
avant ses effacements ; date, action, table, auteur et ligne visée restent. Depuis
`20261221111602` (écarts L218, L220), ce vidage est la fonction `minimize_account_audit_logs`
(serveur seul) : la route de suppression la rejoue après `auth.admin.deleteUser`, pour une ligne
écrite par l'élève entre les deux ; `delete_user_account` remet aussi à NULL
`profiles.status_changed_by` quand il vaut l'élève, et vide les lignes d'audit de ces profils qui
copient son identifiant. Index d'`audit_logs` : `user_id`, `(table_name, record_id)`, et
`student_id` des valeurs (partiels), un par branche du vidage. La purge du dimanche
efface `account_deletion_audit` à **1 an** (`cleanup_account_deletion_audit`), sauf les lignes à
`storage_removed_at` nul dont `cleanup_result.storage_paths` nomme encore des fichiers ; celles-ci
perdent leur IP et leur navigateur (écart L217).
Preuve : `tests/integration/purges-conformite.test.ts`, `purges-conformite-suite.test.ts`.
Ce qui nomme l'élève chez les autres (`20261226115638`) : `gidouilles_activity.counterpart_id` et
`reward_events.counterpart_id` (partenaire d'un échange, `ON DELETE SET NULL`),
`notifications.about_user_id` (élève cité, `ON DELETE CASCADE`), et le déclencheur
`trg_delete_own_notifications` de `profiles` pour les notifications adressées à lui seul.
Les lignes d'avant sont réécrites par `20261226125645`. Le déclencheur
`trg_strip_deleted_profile_traces` (`20261226134357`) retire l'identifiant du compte effacé des
`metadata` des récompenses des autres (`traded_to`, `received_from`, `partner_id`, `removed_by`) et de ses traces de suppression en échec sans
fichier à retirer (`account_deletion_files_pending`).
`parental_consent_proofs` (RLS sans policy, le serveur lit et n'écrit pas) : preuve minimale d'un
accord parental donné (date de suppression au jour près), écrite par `trg_keep_parental_consent_proof` à l'effacement du profil,
purgée à 1 an par `cleanup_account_deletion_audit`.
Les traces de suppression d'avant sont réduites à la même forme par `20261226164145`.
Preuve : `tests/integration/suppression-trace-preuve.test.ts`, `suppression-traces-en-base.test.ts`.
Preuve : `tests/integration/suppression-traces-echanges.test.ts`, `echanges-anciens-noms.test.ts`.

_Vérifié le 2026-12-08._

---

## 3. Fonctions `SECURITY DEFINER`

Une fonction `SECURITY DEFINER` s'exécute avec les droits de `postgres` : **la RLS ne la protège
pas.** Si un élève peut l'appeler en RPC, seule une garde dans son corps l'empêche de lire ou
d'écrire le compte d'un autre.

- **Garde d'appelant obligatoire** : comparer le paramètre utilisateur à `auth.uid()`, ou réserver la
  fonction au professeur (`assert_teacher_or_admin()`), ou à soi / au professeur
  (`assert_can_read_student(p_student_id)`, migration `20261003130000_rpc_lot1_donnees_mineurs` ;
  elle laisse passer un appel sans session, celui du serveur).
  Ces deux gardes lèvent `42501` et ne sont exécutables que par `service_role` : seules les fonctions
  DEFINER les appellent. Sinon : `REVOKE EXECUTE … FROM PUBLIC, anon, authenticated` (révoquer à
  `anon` seul ne suffit pas, `anon` hérite de `PUBLIC`).
- **Réservée au serveur, en deux temps** : quand une fonction ne doit plus être appelée que par une
  route (client service), on pose d'abord la garde et on livre la route ; le `REVOKE … FROM
authenticated` ne part qu'après le `deploy:prod` qui livre la route (sinon la prod casse
  entre les deux). Exemple : `submit_riddle_attempt`, `record_game_reward`,
  `upsert_mathemo_score` (`20261016100700`, après v0.25.0). Un appel imbriqué par une autre
  fonction DEFINER garde son droit (droits du propriétaire).
- **Fonction interne, sans garde d'appelant** : quand deux appelants aux gardes différentes
  partagent un même cœur, ce cœur vit dans une fonction qu'**aucun** rôle d'API n'exécute
  (`REVOKE ALL … FROM PUBLIC, anon, authenticated, service_role` : Supabase donne EXECUTE aux trois
  sur toute fonction neuve), et chaque appelant garde sa garde. Exemple : `credit_daily_game_reward`
  (`20261218233308`, L203), appelée par `record_game_reward` (client service ou l'élève) et
  `validate_riddle_attempt` (prof).
- **`search_path` terminé par `pg_temp`**.
- **Garde-fou** : toute fonction DEFINER non-trigger exécutable par `authenticated` ou `anon` doit
  figurer, avec la garde **lue** dans son corps, dans
  `tests/integration/fixtures/fonctions-definer-verifiees.ts`. Le test
  `tests/integration/garde-fonctions-security-definer.test.ts` (`pnpm test:definer-guard`) échoue
  sinon. Ne jamais y ajouter une fonction sans avoir lu son corps. Mode d'emploi :
  [rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md#nouvelle-fonction-security-definer--le-garde-fou-q145).
- **Tester avec un vrai compte** : la plupart des RPC sortent tôt quand `auth.uid()` est NULL. Un
  test sans session passe pour une mauvaise raison.

_Vérifié le 2026-12-08._

---

## 4. Pièges

- **La RLS échoue en silence** (zéro ligne, pas d'erreur ; écriture refusée sans erreur ; jointure
  `!inner` qui efface la ligne parente ; policies permissives combinées en OU). Tout est dans
  [rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md) : à lire avant d'écrire **ou de
  retirer** une policy.
- **`pnpm db:types` génère depuis les migrations du dépôt**, jamais depuis la prod : migration,
  `pnpm db:types` et code qui l'appelle dans la même PR ; la CI régénère et compare. Ne
  jamais éditer `database.ts` ; les alias vont dans `src/lib/types/database-helpers.ts`.
- **Le baseline local ≠ la prod pour le schéma `auth`.** `20260616220000_baseline_schema.sql` crée
  le trigger `on_auth_user_created` sur `auth.users`, mais le baseline n'est jamais appliqué à la prod :
  ce trigger y manquait (aucun profil créé pour un nouveau compte) jusqu'à
  `20260826100000_recreate_on_auth_user_created_trigger`. Après un travail sur l'auth, vérifier en
  lecture seule les triggers de `auth.users` en prod.
- **GoTrue écrit `app_metadata` APRÈS l'INSERT** d'un compte (UPDATE dans la même transaction) :
  un trigger BEFORE INSERT sur `auth.users` ne voit pas les `app_metadata` posées par
  `auth.admin.createUser`. Pour les lire, un trigger de contrainte `deferrable initially deferred`
  qui relit la ligne au commit (`guard_child_account_domain_trg`, 2026-10-21).
- **`jsonb` réordonne les clés.** Relire une colonne `jsonb` et la comparer par `JSON.stringify` à ce
  qu'on a envoyé échoue dès qu'une clé est ajoutée, alors que l'écriture a réussi : comparer une
  sérialisation à clés triées.
- **Une colonne masquée ne se fait pas par `REVOKE` de colonne** : un rôle sans SELECT au niveau
  table reçoit `42501` sur un `select('*')`, ce qui casse PostgREST. Pour cacher des données à l'élève,
  une table annexe sans policy élève (c'était le choix de `python_submission_server_verdicts`, supprimée
  depuis).
- **Supprimer un point de `curriculum_points` qu'un élève a travaillé ou qu'une séance couvre est
  REFUSÉ** (`student_point_state` et `journal_entry_points` en NO ACTION, migration
  `20261128072151`, L112) : rattacher d'abord ce travail à un autre point, ou archiver. Un point
  tagué par un modèle l'est aussi (`question_template_points` en RESTRICT, `20260829100000`).
  Exercices, automatismes et drapeaux anti-triche suivent en CASCADE ; une Bête de la Descente
  garde sa ligne (SET NULL).
- **Deux générations de seeds du programme.** Les anciens (`20260621160000_seed_curriculum_6e`,
  `20260830090000_seed_curriculum_1re_spe`… : thème → objectif → point) ne laissent plus rien :
  `20261022080000_suppression_ancien_programme` efface leurs tables et leurs points (C5, étape 4).
  Seuls restent les points des nouveaux (`202610*_seed_curriculum_points_*`, points rattachés à
  l'arbre, ADR 0020, codes `6-101`…), qui lèvent une exception si le compte n'y est pas. Leur
  rollback (un `delete`) devient **destructif** dès qu'un élève ou un modèle s'accroche à ces points.

_Vérifié le 2026-12-08._

---

## 5. Migrations

Workflow, additif / destructif, `db:migrate`, tests d'intégration : [pratiques/base-de-donnees.md](../pratiques/base-de-donnees.md).
Le schéma part du baseline `20260616220000_baseline_schema.sql` (anciennes migrations : `supabase/migrations_archive/`).

_Vérifié le 2026-12-08._

---

Revérifiée en entier le 2026-12-08 (`verifie:`).
