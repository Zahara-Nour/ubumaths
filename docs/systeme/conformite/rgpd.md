---
rubrique: rgpd
couvre:
  - src/lib/utils/consent.ts
  - src/lib/utils/work-data.ts
  - src/lib/server/validation/account.ts
  - 'src/lib/server/email/**'
  - 'src/lib/components/account/**'
  - 'src/routes/api/account/**'
  - src/lib/server/deleted-account-files.ts
  - src/lib/server/account-deletion.ts
  - 'src/routes/api/cron/deleted-account-files/**'
  - 'src/routes/(public)/legal/**'
  - 'supabase/migrations/*_security_rgpd_erasure.sql'
  - 'supabase/migrations/*_suppression_compte_art17.sql'
  - 'supabase/migrations/*_purges_conformite.sql'
  - src/lib/server/bug-reports-retention.ts
  - 'src/routes/api/cron/bug-reports-retention/**'
verifie: 2026-12-08
---

# L'audit RGPD de janvier 2026

> ⚠️ **DOCUMENT HISTORIQUE (2026-01-16).** Revérifiée en entier le 2026-12-08 (`verifie:`) contre
> le code et les migrations : les affirmations fausses sont corrigées sur place, les scores, le plan
> d'action et les modèles de documents restent ceux de janvier. État **actuel** et écarts : [`README.md`](README.md).
> Drifts connus : hébergement US→**UE (eu-west-3)** ; emails consentement Gmail→**Brevo** ; grâce
> **30 j glissants** ; `audit_logs` 730 j→**60 j** ; IA **Groq actif** ; cookies de session `sb-*`
> **non `httpOnly`** ; Google Classroom **désactivé** (`GOOGLE_CLASSROOM_ENABLED = false`).

> **Date d'audit** : 2026-01-16
> **Version** : 1.12
> **Statut global** : CONFORME (9/10) — appréciation de janvier 2026, non refaite.

## En clair

### Ce que ça fait

Ce document est l'**audit RGPD de janvier 2026** : la liste de ce qui manquait alors pour
respecter la loi sur les données personnelles (pas de droit à l'effacement, pas d'accord des
parents, pas de durée de conservation…) et de ce qui a été construit pour y répondre. Il est
gardé pour l'historique et corrigé sur place quand le code change ; l'état du jour, point par
point, est dans le sommaire de la conformité. Ce que l'appli fait aujourd'hui pour les droits des
élèves :

- **Effacer son compte** : l'élève supprime lui-même son compte depuis sa page profil. Partent son
  profil, sa progression, ses messages (pour tout le monde), ses gidouilles, bonus et cartes VIP,
  ses fichiers et pièces jointes, ses jeux, et les notifications qui le citent chez les autres. Ses
  anciens partenaires d'échange lisent « Élève supprimé ». Restent, sans son nom : les lignes du journal des
  erreurs (30 jours) et du journal des écritures (60 jours, vidées des valeurs copiées), et une
  trace de la suppression elle-même (adresse brouillée, gardée 1 an) pour pouvoir prouver qu'elle
  a eu lieu.
- **Emporter ses données** : tout compte télécharge, depuis sa page profil, un fichier qui
  contient tout ce que Chiphre sait de lui : profil, accord des parents, évaluations et réponses,
  exercices, cartes de révision, contrôles, messages, amitiés, jeux (Mathou, Palotin, Bêtes de la
  Descente, Comptes du jour réussis), récompenses, classes, conversations avec le tuteur.
- **L'accord des parents** : pour tout élève hors 1re et terminale, un parent doit dire oui par
  un lien reçu par courriel ; sans lui, après 30 jours de grâce, l'élève peut lire mais plus
  répondre, jouer ni acheter (détail dans la doc du consentement parental).
- **Ne rien garder trop longtemps** : chaque dimanche, une purge efface les comptes d'élèves
  sans activité depuis **5 ans**, les messages de plus de **3 ans**, les conversations avec le
  tuteur **1 an** après le dernier message, les pré-inscriptions jamais activées après **1 an**,
  les erreurs après **30 jours**, le journal des écritures après **60 jours**. Chaque 1er août,
  la réponse tapée case par case des questions de l'année passée est effacée (réussi ou raté
  reste). Les signalements partent **90 jours** après leur traitement.
- **Le travail laissé dans le navigateur** (conversation avec le Père Ubu, code Python et
  Blocs, atelier, calculatrice, grapheur, parties de jeux…) est effacé à la déconnexion, et dès
  qu'un autre compte ouvre une page sur le même appareil : l'élève suivant, sur l'ordinateur de la
  salle, ne voit pas le travail du précédent.
- **Les courriels** à propos d'un enfant à identifiant partent **au parent**, par un service français.
  Seule exception : si l'enfant a sa propre adresse (facultative, donnée par le parent ou le prof), il y
  reçoit le lien pour la confirmer (avec son identifiant, pour qu'une adresse mal tapée ne donne pas le
  compte à un inconnu), puis « Mot de passe oublié ».
  Sur l'ordinateur de travail, ils ne partent pas : ils sont rangés dans un dossier, pour qu'un
  essai n'écrive jamais à un vrai parent.
- **Les pages publiques** : politique de confidentialité (version 1.15 du 31 décembre 2026),
  conditions d'utilisation et mentions légales, ouvertes par le bouton « ? » de l'accueil, et
  rappelées aux pages d'inscription et d'accord des parents.

<!-- capture: /dashboard/profile compte=eleve zone="[aria-label='Gestion du compte']" -->

![La partie « Compte » de la page profil d'un élève : changer son mot de passe, exporter ses données, se déconnecter, supprimer son compte](images/rgpd-compte-eleve.webp)

### Comment s'en servir

- **Élève** : page profil, partie « Compte ». « Exporter mes données » télécharge le fichier
  (une fois par heure au plus). « Supprimer mon compte » ouvre un avertissement qui dit ce qui sera
  supprimé, puis demande de taper `SUPPRIMER MON COMPTE` ; une seule tentative par 24 heures. La
  suppression est immédiate et sans retour.
- **Prof** : demande l'accord des parents depuis la page « Consentement parental » ; peut exporter ses
  propres données, mais **ne peut pas supprimer son compte** lui-même (le bouton n'apparaît pas).
- **Parent** : n'a pas de compte. Il donne son accord par le lien du courriel ; pour toute autre
  demande (voir, corriger, effacer les données de son enfant), il s'adresse au prof.
- **Admin (David)** : ferme à la main un compte de prof ou d'admin ; répond aux demandes des
  parents (qui a modifié la fiche de l'enfant : le journal des écritures, 60 jours, se lit en
  base, sans écran) ; garde la politique de confidentialité à jour à chaque nouvel usage des
  données.

### Les décisions et pourquoi

- **Le genre n'est plus demandé** (2026-01-15) : la loi demande de ne collecter que le
  nécessaire, et il ne servait à rien.
- **Un service français pour les courriels aux parents** (2026-01-16) ; l'envoi par Gmail, prévu
  pour les élèves, a été abandonné puis retiré (2026-12-18).
- **Seul un élève peut supprimer son compte** (2026-10-10, décision de David) : avec un seul
  prof, la suppression d'un compte de prof emporterait les classes et le travail de tous les
  élèves.
- **Les messages de l'élève partent pour tout le monde, et ses gidouilles sont supprimées plutôt
  qu'anonymisées** (2026-10-10, décisions de David).
- **La suppression a été réparée** (2026-10-14) : depuis la refonte des tables, elle échouait
  pour tout le monde, sans que personne ne s'en aperçoive ; un test la surveille désormais. Elle
  efface tout ou rien : si une donnée oubliée la retient, rien n'est effacé à moitié.
- **Effacer les comptes d'élèves inactifs depuis 5 ans** (2026-10, décision de David) : l'audit
  de janvier le disait fait, mais rien ne le faisait.
- **Effacer le travail du navigateur à la déconnexion** (2026-10-13, décision de David) : les
  ordinateurs de l'école passent d'un élève à l'autre.
- **Effacer la réponse case par case à la rentrée** (2026-11-11) : elle sert au prof pendant
  l'année, pas au-delà.
- **Le parent n'est vérifié que par son clic** (2026-10-21, risque accepté) : un adolescent qui
  donne sa propre seconde adresse se donne l'accord ; c'est la même limite qu'à l'inscription.
- **Le journal des écritures d'un compte supprimé est vidé de ses valeurs** (2026-12-19, décision
  de David).

### Ce qu'on pourrait améliorer

- **Le document lui-même** : notes, plan d'action et modèles de documents légaux datent de janvier
  et ne servent plus ; l'état du jour vit dans le sommaire. On pourrait le réduire à l'historique.
- **Les lectures ne sont pas notées** : à « qui a regardé les données de mon enfant ? », on ne
  sait répondre que pour les modifications, et sans écran.
- **Les cookies de connexion sont lisibles par le navigateur** : un script malveillant injecté
  dans une page pourrait les lire (c'est le fonctionnement de la bibliothèque de connexion).
- **Après la suppression d'un compte**, deux textes restent : la raison d'une modération qui le
  visait et, en théorie, le contenu d'une requête en erreur ; l'adresse brouillée de la trace de
  suppression pourrait être retrouvée par essais.
- **Sans déconnexion**, le travail reste dans le navigateur jusqu'à ce qu'un autre compte ouvre
  une page.
- **Les comptes de prof et d'admin ne sont jamais purgés.**

---

## Table des matieres

1. [Resume executif](#1-resume-executif)
2. [Donnees personnelles collectees](#2-donnees-personnelles-collectees)
3. [Flux de donnees](#3-flux-de-donnees)
4. [Securite existante](#4-securite-existante)
5. [Lacunes critiques](#5-lacunes-critiques)
6. [Plan d'action](#6-plan-daction)
7. [Implementation technique](#7-implementation-technique)
8. [Documents legaux a creer](#8-documents-legaux-a-creer)
9. [Checklist de conformite](#9-checklist-de-conformite)

---

## 1. Resume executif

### Etat de conformite par categorie

Scores attribués par l'audit de janvier 2026 (appréciation, pas une mesure du code).

| Categorie                       | Score    | Statut           |
| ------------------------------- | -------- | ---------------- |
| Authentification & Autorisation | 9/10     | Excellent        |
| Chiffrement & Securite          | 8/10     | Bon              |
| Minimisation des donnees        | 9/10     | Excellent        |
| Retention des donnees           | 8/10     | Bon (v1.5)       |
| Droits utilisateur              | 10/10    | Excellent (v1.6) |
| Documentation legale            | 7/10     | Bon (v1.3)       |
| Consentement mineurs            | 9/10     | Excellent (v1.8) |
| Tracabilite & Audit             | 8/10     | Bon (v1.9)       |
| **GLOBAL**                      | **9/10** | **CONFORME**     |

### Risques legaux

- **Amende CNIL** : Jusqu'a 20M EUR ou 4% du chiffre d'affaires
- **Poursuites parentales** : Si donnees d'enfants mal gerees
- **Interdiction d'operation** : En cas de violations graves (art. 83 RGPD)

### Points forts actuels

- Chiffrement AES-256-GCM des tokens Google (`src/lib/server/google/encryption.ts`)
- Row-Level Security (RLS) activée sur toutes les tables de `public` (la RLS dit seulement que les
  policies s'appliquent, pas qu'elles sont justes)
- Cookies de session Supabase `sb-*` : `secure` (en HTTPS) et `sameSite=lax`, durée plafonnée à 30 jours
  (`src/lib/utils/session-cookies.ts`) — **pas `httpOnly`** : `@supabase/ssr` les écrit avec
  `httpOnly: false` et le client du navigateur les lit et les réécrit (`document.cookie`). Seuls les
  cookies du flux OAuth Google (`google_oauth_state`, `google_code_verifier`) sont `httpOnly`.
- Validation Zod des entrées des endpoints API (règle du projet ; « tous » non vérifié le 2026-12-08)
- Connexion Google Classroom (professeur) par OAuth avec PKCE et `state` anti-CSRF ; fonction
  désactivée (`GOOGLE_CLASSROOM_ENABLED = false`, `src/lib/config/google-classroom.ts`)
- **Minimisation des donnees** : champ `gender` supprime (v1.1)

_Vérifié le 2026-12-08._

---

## 2. Donnees personnelles collectees

Colonnes « Sensibilité » et « Base légale » : appréciation de l'audit de janvier ; les champs sont
confrontés au schéma.

### 2.1 Donnees de profil (`profiles`)

| Champ                              | Sensibilite    | Base legale               | Mineurs      |
| ---------------------------------- | -------------- | ------------------------- | ------------ |
| `id` (UUID)                        | Haute          | Contrat                   | Oui          |
| `email`                            | **Tres haute** | Contrat                   | Oui          |
| `firstname`, `lastname`            | Moyenne        | Contrat                   | Oui          |
| `avatar_url`                       | Basse          | Contrat                   | Oui          |
| ~~`gender`~~                       | ~~Haute~~      | **SUPPRIME** (2026-01-15) | Art. 5(1)(c) |
| `grade` (6eme, 5eme...)            | Moyenne        | Contrat                   | Oui          |
| `role` (student/teacher/admin)     | Basse          | Contrat                   | Oui          |
| `gidouilles`, `bonus`, `vip_cards` | Basse          | Contrat                   | Oui          |

Autres colonnes depuis : consentement (`consent_required`, `consent_granted_at`,
`consent_grace_period_ends`, `consent_rule_pending`), déclaration d'âge (`age_declaration`,
`age_declared_at`), `google_avatar_url`, `worn_avatar`, `school_id`, `class_ids`, `status`.

### 2.2 Donnees Google OAuth (`google_integrations`)

> **Enseignants uniquement** — Google Classroom est désactivé (`GOOGLE_CLASSROOM_ENABLED = false`) :
> toute route `/api/google/**` refuse, sauf `auth/disconnect` et `auth/status`.

| Champ           | Sensibilite    | Chiffrement |
| --------------- | -------------- | ----------- |
| `access_token`  | **Tres haute** | AES-256-GCM |
| `refresh_token` | **Tres haute** | AES-256-GCM |
| `google_email`  | **Tres haute** | Non         |
| `scopes`        | Moyenne        | Non         |

**Scopes demandes** (`src/lib/server/google/oauth.ts`) :

- `openid`, `email`, `profile` - Identite
- `classroom.courses.readonly` - Cours Google Classroom
- `classroom.topics.readonly` - Rubriques
- `classroom.coursework.students.readonly` - Notes et travaux
- `classroom.courseworkmaterials` - Supports non notés (lecture/écriture)
- `drive.file` - Fichiers Google Drive créés par l'application

À part, sans le compte du prof : un **compte de service** (`drive.readonly`) lit les notes de cours dans
les seuls dossiers que le prof partage avec lui (ADR 0061).

### 2.3 Donnees pre-enregistrees (`pending_students`)

| Champ                   | Sensibilite    | Remarque                                 |
| ----------------------- | -------------- | ---------------------------------------- |
| `email`                 | **Tres haute** | Email enfant avant activation            |
| `firstname`, `lastname` | Moyenne        |                                          |
| ~~`gender`~~            | ~~Haute~~      | **SUPPRIME** (2026-01-15) - Art. 5(1)(c) |
| `grade`                 | Moyenne        |                                          |
| `parent_email`          | **Tres haute** | Ajouté depuis l'audit                    |

La ligne est supprimée à l'activation du compte (trigger, `20260902100000_security_rgpd_erasure.sql`),
et une pré-inscription jamais activée l'est au bout d'un an (`run_retention_c11`, § 5.1).

### 2.4 Donnees pedagogiques

`student_attempts`, `student_progress` et `assignment_submissions` (audit de janvier) n'existent
plus. Tables actuelles principales :

#### `skill_attempts` - Traces des questions

```
student_id        -> Identite eleve
success, grade    -> Performance
answer_parts      -> Reponse tapee case par case (purgee apres l'annee scolaire, § 5.1)
part_verdicts     -> Verdict par case (idem)
response_ms, allotted_ms, place, seed, with_help, answered_as_choice -> Contexte de la reponse
```

#### `exercise_completions` / `student_exercise_mastery` - Activite sur les exercices

```
student_id        -> Identite eleve
exercise_id       -> Exercice
completed_at, view_count, last_viewed_at -> Activite (completions)
status            -> Maitrise (mastery)
```

Autres : `student_point_state`, `student_competence_level`, `student_observable_state`,
`test_sessions` / `test_answers`, `srs_decks`, `series_assignments` / `series_assignment_runs` (séries
données et passages terminés) (liste exportée au § 7.3).

### 2.5 Donnees de communication

#### `messages` / `private_messages` - Contenu des echanges

```
sender_id         -> Identite auteur
content           -> Contenu du message (TipTap JSON)
plain_text        -> Texte brut (pour recherche)
```

> **Attention** : Les messages supprimes sont en "soft delete" (`messages.deleted_at` posé par la
> modération ; `private_messages.deleted_by_sender` et `message_inbox.deleted` pour la messagerie
> privée) : le contenu reste en base jusqu'à la purge à 3 ans (§ 5.1). Pour `messages`, la policy de
> lecture exige `deleted_at IS NULL` : seul le code serveur au client service le lit encore, dont
> l'export de son auteur (§ 7.3).

#### `friendships` - Reseau social

```
requester_id      -> Identite demandeur
addressee_id      -> Identite destinataire
status            -> pending/accepted/rejected (refusées purgées après 2 ans)
friendship_type   -> Type de lien
```

#### `user_presence` - Tracking temps reel

```
user_id           -> Identite utilisateur
status            -> online/offline
last_heartbeat    -> Derniere activite (ligne purgee 30 jours apres sa derniere mise a jour)
```

### 2.6 Donnees de gamification

#### `game_players` - Profil joueur

```
user_id           -> Identite joueur
level, xp         -> Progression
total_combats     -> Historique activite
last_played_at    -> Dernier acces
```

#### `student_last_visits` - Presence de l'eleve (Palotin « tu m'as manque », 2026-10-21)

```
student_id        -> Identite eleve (supprimee avec le profil, ON DELETE CASCADE)
last_visit_date   -> Jour UTC de la derniere page vue (hors API), remplace chaque jour de presence
welcome_back_on   -> Jour du retour apres 21 jours d'absence, efface des que le Palotin l'a salue,
                     ou au plus tard au premier passage apres 7 jours
week_celebrated_on -> Lundi de la derniere semaine active fetee par le Palotin
                     (src/lib/server/buddy-weeks.ts, 2026-11-12)
```

Lisible par le serveur seul (RLS sans policy, droits retires a anon et authenticated) ; le navigateur
ne recoit que « retour a feter oui/non ». Aucun cookie. Detail : [buddy-palotins.md](../buddy-palotins.md).

### 2.7 Donnees de monitoring (`error_logs`)

```
user_id           -> Identite utilisateur (nullable)
url               -> Page visitee
stack_trace       -> Erreur technique
request_body      -> Corps de requete (peut contenir PII)
user_agent        -> Navigateur/OS
browser_name, os_name -> Empreinte technique
```

> ~~**Probleme** : Les `request_body` peuvent contenir des donnees personnelles non sanitisees.~~
> Traité : `sanitizeErrorData` assainit avant écriture et la table est purgée à 30 jours (§ 5.9).

_Vérifié le 2026-12-08._

---

## 3. Flux de donnees

Les flux Google (§ 3.1, § 3.2) sont désactivés : `assertGoogleClassroomEnabled()` refuse (403) tant
que `GOOGLE_CLASSROOM_ENABLED = false`.

### 3.1 Connexion Google Classroom (OAuth, professeur)

```
Professeur -> POST /api/google/auth/connect
           <- URL Google + cookies state/PKCE (httpOnly, secure, 10 min)

Professeur -> Google OAuth
           <- Consentement utilisateur

Google -> GET /api/google/auth/callback
       -> Validation du state (CSRF) et du code verifier (PKCE)
       -> Echange code -> tokens
       -> Chiffrement AES-256-GCM
       -> Stockage google_integrations (le professeur est deja connecte : pas de nouvelle session)
```

### 3.2 Sync Google Classroom

```
Professeur -> POST /api/google/sync
           -> Decryptage access_token
           -> Refresh si expire
           -> GET Google Classroom API : cours, rubriques, devoirs, supports
           -> Stockage google_classroom_courses / _topics / _coursework / _materials
```

> ~~**Risque** : Les emails des eleves Google Classroom sont importes sans consentement explicite.~~
> La synchronisation (`src/lib/server/google/sync.ts`) ne lit ni les rendus ni les adresses des élèves.

### 3.3 Messagerie

```
Eleve -> POST /api/messages/send (requireConsent)
      -> RPC send_private_message : refus si l'expediteur n'est pas auth.uid() (sauf admin)
      -> Creation private_messages
      -> Creation message_inbox (1 par destinataire)
```

`private_messages` et `message_inbox` ne sont pas dans la publication Realtime (seuls `messages`,
`notifications`, `student_achievements` et deux tables du démineur multijoueur y sont,
`20260914140000_republish_realtime_tables.sql`).

### 3.4 Error logging

```
Erreur client -> POST /api/errors/log (Zod, 20 / minute / IP)
             -> logError : sanitizeErrorData (secrets, courriels)
             -> Stockage error_logs (user_id, url, stack_trace, request_body...)
             -> Signature SHA-256 (trigger set_error_signature)
             -> Deduplication error_occurrences (trigger update_error_occurrence)
```

> ~~**Probleme** : Pas de sanitization des PII dans request_body.~~ Traité (§ 5.9).

_Vérifié le 2026-12-08._

---

## 4. Securite existante

### Points positifs

Colonne « Evaluation » : appréciation de janvier 2026.

| Mecanisme          | Implementation                                                                                                   | Evaluation    |
| ------------------ | ---------------------------------------------------------------------------------------------------------------- | ------------- |
| Chiffrement tokens | AES-256-GCM                                                                                                      | Excellent     |
| Cookies            | Session `sb-*` : `secure`, `sameSite=lax`, 30 j max, **pas `httpOnly`** ; OAuth Google : `httpOnly`, `secure`    | ~~Excellent~~ |
| Authentication     | Google OAuth PKCE + `state` (Classroom, désactivé)                                                               | Excellent     |
| JWT                | Signe, expiry 1h (`jwt_expiry = 3600` de `supabase/config.toml` ; prod non vérifiée le 2026-12-08), refresh auto | Bon           |
| Validation inputs  | Zod (« sur tous endpoints » non vérifié le 2026-12-08)                                                           | Bon           |
| RLS Supabase       | Activée sur toutes les tables de `public`                                                                        | Bon           |
| Rate limiting      | Table `rate_limits` (`src/lib/server/rateLimiter.ts`), fenêtre par usage (connexion : 15 min)                    | Bon           |
| CSRF               | Contrôle d'origine (`src/lib/server/csrfHandle.ts`)                                                              | —             |

### Variables d'environnement protegees

```
GOOGLE_TOKEN_ENCRYPTION_KEY   # Cle AES-256
SUPABASE_SERVICE_ROLE_KEY     # Cle admin Supabase
CRON_SECRET                   # Secret taches planifiees
```

_Vérifié le 2026-12-08._

---

## 5. Lacunes critiques

### 5.1 ~~CRITIQUE - Pas de politique de retention~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 5(1)(e) - Limitation de la conservation

> ⚠️ **Realite mesuree le 2026-10-11 (C11)** : la liste ci-dessous etait fausse — rien ne purgeait
> les profils inactifs ni la pedagogie. Decisions de David : `run_retention_c11()` (appelee par la
> purge hebdomadaire `run_cleanup_expired_data`, migration `20261015090500`) supprime les comptes
> **eleves sans activite depuis 5 ans** (connexion, session rafraichie ou presence) (suppression complete, tracee dans
> `account_deletion_audit`), les **conversations du tuteur 1 an apres leur dernier message**, les
> **pre-inscriptions non activees apres 1 an**. Les fichiers du storage d'un compte purge ne sont
> pas retires par le SQL (chemins consignes dans `cleanup_result`) : une tache hebdomadaire
> (`/api/cron/deleted-account-files`, cron Vercel du dimanche) les retire, et date la ligne
> d'audit (`storage_removed_at`) une fois tout retire. Elle reprend aussi les retraits echoues
> de la suppression par l'eleve, et ses suppressions en echec (base nettoyee, identifiant pas
> efface) une fois le compte disparu : tant qu'il existe, ses fichiers sont encore les siens
> (ecart L217, 2026-12-21). Le meme passage retire les pieces jointes de la messagerie restees
> sans ligne en base (message purge apres 3 ans, piece jointe retiree). Autres durees reelles :
> `error_logs` 30 j, `audit_logs` 60 j, `user_presence` 30 j, `friendships` refusees 2 ans,
> `messages` / `private_messages` 3 ans.
>
> **L6 (2026-11-11, chantier `formes-de-serie`, migration `20261111224115`)** : la meme purge appelle
> `purge_trace_answers()`, qui efface la reponse case par case et le verdict par case des traces
> (`skill_attempts.answer_parts`, `part_verdicts`) creees avant le 1er aout de l'annee scolaire en
> cours (minuit, heure de Paris). Le reste de la trace (reussi/rate, lieu, durees, graine, date)
> est garde ; les copies de controle (`test_answers`) ne sont pas touchees.
>
> **Mesures de performance (2026-11-21, chantier `amelioration`, migration `20261121205833`)** : la
> meme purge appelle `purge_web_vital_samples()`, qui efface les lignes de `web_vital_samples`
> de plus de **90 jours**. La table est anonyme (heure arrondie, page generique, indicateur,
> valeur, type d'appareil), ecrite par le serveur seul et lue par l'admin seul.

**Situation actuelle** (historique, 2026-01) :

- ~~`profiles` : Conservation indefinie~~ Comptes **élèves** sans activité depuis 5 ans supprimés
  (`run_retention_c11`) ; comptes prof et admin non purgés
- ~~`student_attempts` / `student_progress`~~ : tables disparues ; la pédagogie part avec le compte
  (suppression ou purge à 5 ans), seules réponse et verdict par case des traces sont effacés plus tôt (L6)
- ~~`messages` : Conservation indefinie~~ **3 ans (HARD delete)**
- ~~`private_messages` : Soft delete uniquement~~ **3 ans (HARD delete)**
- `user_presence` : **30 jours**
- `friendships` (rejected) : **2 ans**
- `error_logs` : **30 jours** (tous ; réel `run_cleanup_expired_data`, corrigé le 2026-10-11)
- `rate_limits` : clés de limites de débit, dont des **IP** (connexion, inscription, OAuth, `error-log` ; `web-vitals` : empreinte SHA-256 de l'IP, pas l'IP en clair) et des **e-mails** (connexion, reset) ; ligne gardée le temps de sa fenêtre (≤ 24 h), purgée chaque jour par `run_cleanup_all` (job `cleanup-all`, 2 h). Lue et écrite par `service_role` seul.

> **Amelioration 2026-01-15** : Implementation de la politique de retention via pg_cron. Job hebdomadaire `rgpd-retention-cleanup` (dimanche 03:00 UTC) nettoie automatiquement les donnees expirees. Audit complet dans `background_job_runs` avec compteurs par table pour preuve de conformite. Messages en HARD delete (pas soft delete) conformement a l'Art. 17.
>
> Preuve (code actuel, `20261218235423_purges_conformite.sql`, écart D51, 2026-12-19) : le
> passage `retention_cleanup` suit ses douze étapes (`run_retention_c11`, `purge_trace_answers`,
> `purge_web_vital_samples`, puis journaux d'erreurs, présence, amitiés, messages, messages
> privés, `audit_logs`, `error_occurrences`, `background_job_runs`, `account_deletion_audit`) et
> se note `success` si toutes réussissent, **`partial`** si une au moins échoue et une au moins
> réussit (compté avec les échecs dans la page admin des tâches), `failed` sinon ; chaque étape a
> son `*_success` dans les métadonnées. `background_job_runs` est gardé **1 an** : la preuve dure
> une année.

- `bug_reports` (signalements) et leur capture d'écran : **90 jours après leur traitement**
  (`resolved_at` : résolu, ne sera pas corrigé, doublon ; remis à zéro à la réouverture), **1 an au
  plus après leur envoi** (écart D48, 2026-12-19). Tâche Vercel hebdomadaire
  `/api/cron/bug-reports-retention` (`src/lib/server/bug-reports-retention.ts`) : liste par
  `list_expired_bug_reports` (serveur seul), qui rend aussi tous les fichiers du dossier
  `<auteur>/<rapport>/` (ancienne capture restée, dépôts directs de l'élève) ; fichiers retirés
  d'abord, signalement effacé ensuite ; un fichier qui résiste garde le signalement, repris la
  semaine suivante (passage `partial`). Le lien signé de la capture dans l'export d'un rapport vaut 1 jour.

_Vérifié le 2026-12-08._

---

### 5.2 ~~CRITIQUE - Pas de droit a l'oubli~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 17 - Droit a l'effacement

**Situation actuelle** :

- ~~Aucune API pour supprimer un compte utilisateur~~ **API implementee** (`DELETE /api/account/delete`)
- ~~Aucune interface utilisateur pour demander la suppression~~ **UI implementee** (page profil
  `/dashboard/profile`, élèves seulement)
- ~~Soft deletes sur les messages (contenu reste accessible)~~ **Hard delete** des messages de
  l'élève ; ce qui reste (dont `audit_logs`, non anonymisé) : § 7.2

> **Amelioration 2026-01-15** : Implementation complete de la suppression de compte conforme RGPD Art. 17. Comprend : API avec rate limiting (1/24h), table d'audit, fonction SQL d'anonymisation, et interface utilisateur avec confirmation en deux etapes (avertissement, puis phrase à taper). Accessible depuis la page profil.

> ⚠️ **Correction 2026-10-10** : la suppression **échouait pour tout le monde** depuis la refonte
> des tables (la fonction écrivait dans des tables disparues et passait à NULL des colonnes
> obligatoires ; mesuré en prod, aucune tentative jamais enregistrée). Réparée par la migration
> `20261014100000_suppression_compte_art17`, prouvée par
> `tests/integration/suppression-compte-art17.test.ts`. Ce qui part, ce qui reste : §7.2.

_Vérifié le 2026-12-08._

---

### 5.3 ~~CRITIQUE - Pas de consentement parental pour mineurs~~ **CORRIGE** (2026-01-16)

**Article RGPD** : Art. 8 - Conditions applicables au consentement des enfants

**Situation actuelle** :

- ~~Aucune verification d'age~~ **CORRIGE** : Detection automatique par niveau scolaire (6eme-2nde = <15 ans)
- ~~Aucun mecanisme de consentement parental~~ **CORRIGE** : Systeme complet implemente
- ~~Collecte de `gender` (donnee sensible) sans consentement~~ **CORRIGE** (2026-01-15)
- Eleves de 11-15 ans concernes (grades 6, 5, 4, 3, 2) — **périmé** : depuis 2026-10-01, la base
  soumet tout niveau sauf 1re/Tle (primaire et niveau inconnu compris) ; le code s'y aligne depuis
  le 2026-10-10 (A3). Voir [README §4](README.md#4-consentement-parental-art-8).

> **Amelioration 2026-01-15** : Le champ `gender` a ete supprime des tables `profiles` et `pending_students` conformement au principe de minimisation des donnees (Art. 5(1)(c)).

> **Amelioration 2026-01-16** : Implementation complete du systeme de consentement parental :
>
> - **Detection automatique** : ~~Eleves en 6eme-2nde~~ aujourd'hui tout niveau sauf 1re et terminale
>   (trigger `apply_consent_rule_by_grade`, `GRADES_EXEMPT_FROM_CONSENT` de `src/lib/utils/consent.ts`)
> - **Mode lecture seule** : Sans consentement, eleves peuvent consulter mais pas soumettre/jouer/acheter
>   (`requireConsent` sur 23 routes, § 7.4)
> - **Periode de grace** : 30 jours glissants (création du compte, passage dans un niveau soumis,
>   retour en classe d'un compte `consent_rule_pending`)
> - **Workflow enseignant** : Dashboard `/dashboard/teacher/consent` pour gerer les emails parents
> - **Verification par email** : Token unique, expiration 7 jours, limite 5 emails/eleve
> - **Page de consentement** : `/consent/[token]` publique pour parents (sans authentification)
> - **Audit** : IP et user-agent enregistres lors du consentement
>
> **Tables creees** : `parental_consents` avec RLS
> **Champs ajoutes** : `profiles.consent_required`, `profiles.consent_granted_at`, `profiles.consent_grace_period_ends`
> **Fonctions SQL** : `get_consent_info()`, `grant_parental_consent()` (SECURITY DEFINER)

_Vérifié le 2026-12-08._

---

### 5.4 ~~CRITIQUE - Pas de politique de confidentialite~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 13-14 - Droit a l'information

**Situation actuelle** :

- ~~Aucun document de politique de confidentialite~~ **Cree** (`/legal/confidentialite`)
- ~~Aucunes mentions legales~~ **Cree** (`/legal/mentions-legales`)
- ~~Aucunes CGU~~ **Cree** (`/legal/cgu`)
- Aucun bandeau de consentement cookies (a implementer si cookies non-essentiels) — toujours aucun
  dans `src/` ; Vercel Analytics et Speed Insights sont actifs sans cookie (README § 7)

> **Amelioration 2026-01-15** : Creation de la documentation legale complete accessible via le footer : Politique de Confidentialite (Art. 13-14), Conditions Generales d'Utilisation, et Mentions Legales. Documents sources dans docs/legal/ (supprimé ; pages publiques aujourd'hui dans `src/routes/(public)/legal/`).

_Vérifié le 2026-12-08._

---

### 5.5 ~~IMPORTANT - Pas d'export de donnees~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 20 - Droit a la portabilite

**Situation actuelle** :

- ~~Aucune API pour exporter ses donnees~~ **API implementee** (`GET /api/account/export`)
- ~~Interface utilisateur a implementer~~ **UI implementee** (page profil `/dashboard/profile` >
  "Exporter mes donnees", tous les rôles)

> **Amelioration 2026-01-15** : Implementation complete de l'export de donnees conforme RGPD Art. 20. L'endpoint exporte les donnees personnelles en JSON structure (categories actuelles : § 7.3). Rate limiting (1/heure), headers de telechargement, et exclusion des tokens OAuth sensibles.

_Vérifié le 2026-12-08._

---

### 5.6 ~~IMPORTANT - Pas d'audit trail~~ **CORRIGE** (2026-01-16)

**Bonne pratique RGPD** : Art. 5(2) - Principe de responsabilite

**Situation actuelle** :

- ~~Aucun logging des acces aux donnees sensibles~~ **CORRIGE** : Table `audit_logs` avec triggers
- ~~Aucun logging des modifications de donnees pedagogiques~~ **CORRIGE** : Triggers sur `exercise_completions`, `student_exercise_mastery`
- "Qui a accede aux donnees de mon enfant ?" — **reponse partielle seulement** (realigne le
  2026-10-11, decision de David, constat C9) : `audit_logs` trace les **modifications** (pas les
  lectures), conservees **60 jours** ; il n'existe pas de role parent dans l'application. Un parent
  adresse sa demande au professeur, qui extrait les modifications des 60 derniers jours (aucun
  écran ni code de `src/` ne lit `audit_logs` : extraction hors application, non vérifié le
  2026-12-08). Les acces en lecture ne sont pas journalises.

> **Amelioration 2026-01-16** : Implementation complete de l'audit trail RGPD via migration `supabase/migrations_archive/20260116100000_create_audit_trail.sql`. Comprend :
>
> - **Table `audit_logs`** : Capture user_id, action, table_name, record_id, old/new values, timestamps
> - **Triggers automatiques** : Sur `profiles`, ~~`student_attempts`, `student_progress`~~
>   `exercise_completions`, `student_exercise_mastery`
> - **RLS** : admins voient tout, users voient leurs propres logs ; la policy « enseignants voient
>   logs de leurs eleves » est en réalité `is_teacher_or_admin()` : tout prof ou admin lit **tout**
>   le journal (modèle mono-professeur)
> - **Fonction de retention** : `cleanup_old_audit_logs(days)` pour nettoyage ponctuel (defaut 730 j,
>   `service_role` seul) ; la purge réelle est à 60 jours (§ 5.1)
> - **Minimisation** (`20260902107000_security_audit_trigger_minimize.sql`) : UPDATE = clés modifiées
>   seulement, DELETE = aucun instantané ; INSERT garde la ligne entière
> - **Documentation** : [audit-trail.md](audit-trail.md)

_Vérifié le 2026-12-08._

---

### 5.7 ~~IMPORTANT - Pas de DPA avec sous-traitants~~ **DOCUMENTE** (2026-01-16)

**Article RGPD** : Art. 28 - Sous-traitant

**Sous-traitants identifies et documentes** :

- Google (OAuth, Classroom, Drive, Gmail) - DPA disponible (Classroom désactivé dans le code)
- Supabase (hebergement, BDD) - DPA disponible, region UE
- Groq (LLM API) - ~~A verifier~~ actif (tuteur, `/api/chat`)
- Vercel (deploiement) - DPA disponible
- Sentry (monitoring) - Optionnel, non utilise (aucune dépendance Sentry)

Liste de janvier ; liste et état des DPA à jour : [registre-sous-traitants.md](registre-sous-traitants.md)
(Brevo et Vercel Analytics y sont aussi). « DPA disponible » : non vérifiable dans le code.

> **Amelioration 2026-01-16** : Creation du registre des sous-traitants `docs/systeme/conformite/registre-sous-traitants.md` conformement a l'Art. 28. Documente tous les sous-traitants, leurs DPAs, les donnees traitees, et les mecanismes de transfert hors UE (SCCs).
>
> **Actions restantes** :
>
> - Conserver copies signees des DPAs
> - Verifier politique zero-retention de Groq
> - Configurer regions UE pour Vercel si possible

_Vérifié le 2026-12-08._

---

### 5.8 ~~MOYEN - Scopes Google trop larges~~ **CORRIGE** (2026-01-16)

**Article RGPD** : Art. 5(1)(c) - Minimisation des donnees

**Situation actuelle** :

- Scope `gmail.send` retiré le 2026-12-18 (écart M73) : aucun courriel ne part par Gmail
- Emails de consentement parental envoyes via Brevo (emails personnels parents)

> **Amelioration 2026-01-16** : Strategie hybride pour l'envoi d'emails.
>
> - **Brevo** (service francais RGPD natif) pour emails consentement parental
>   - Variables : `BREVO_API_KEY`, `BREVO_SENDER_EMAIL`, `BREVO_SENDER_NAME`
>   - Implementation : `src/lib/server/email/brevo.ts`
> - **Gmail API** (scope `gmail.send`) pour emails bienvenue eleves : abandonnée, les courriels de
>   bienvenue passent aussi par Brevo ; le module et le scope ont été retirés le 2026-12-18 (M73)
>
> **2026-10-21** : un enfant inscrit par son parent n'a pas d'adresse ; son compte porte une
> adresse fictive `@eleves.chiph.re`. `sendEmail` refuse ce domaine : rien ne part vers l'enfant,
> tout passe par l'adresse du parent ([auth.md](../auth.md#le-domaine-fictif-eleveschiphre)).
> Depuis le 2026-12-27, il peut avoir une adresse personnelle (`student_emails`), sans effet avant son
> clic ; lue par le prof, l'admin et lui-même ; dans son export (§ 7.3,
> `profile.adresse_personnelle`) ; voir [auth.md](../auth.md#ladresse-personnelle-de-lélève).
> Le parent qui inscrit son enfant (`/auth/register/parent`) reçoit **un seul** courriel Brevo
> (`sendChildRegistrationEmail`) : identifiant de l'enfant + lien de consentement. Minimisation :
> prénom seul ; l'adresse du parent n'est stockée que dans `parental_consents` (lue par le prof et
> l'admin) ; le parent n'a pas de compte.
> Avant le clic du parent, le compte de l'enfant est en **lecture seule** (pas de délai de grâce).
> **Risque résiduel accepté** (audit 2026-10-21, F4) : l'adresse du « parent » n'est vérifiée que
> par le clic ; un adolescent qui saisit sa propre seconde adresse se donne le consentement — même
> limite que l'inscription de l'élève seul. En 1re/Tle, le clic est une confirmation d'adresse
> enregistrée dans `parental_consents` comme un accord (`granted`) : décision de David.
> **2026-11-25, cours particuliers** : l'admin peut inviter un élève (de tout âge depuis le 2026-12-27) ; le parent
> reçoit un courriel Brevo (`sendPrivateLessonInvitationEmail`) avec un lien de 7 jours. La page
> du lien (`/auth/register/invitation/[token]`) crée le compte et recueille CGU et consentement en
> une fois (même preuve que `/consent/[token]` : IP et navigateur de la requête, par
> `grant_parental_consent`) ; un second courriel Brevo (`sendPrivateLessonWelcomeEmail`) redit
> l'identifiant au parent. Prénom et adresse du parent sont gardés dans `private_lesson_invitations`,
> effacés 30 jours après la fin de l'invitation (cron quotidien) ; la politique de confidentialité
> le dit (version de l'ajout, v1.5, non vérifiée le 2026-12-08 ; la page est en v1.7 depuis le
> 2026-12-19). Élève qui a déjà un compte (2026-12-27) : même lien, pour le seul accord
> (`sendPrivateLessonTransferDone` ensuite) ; sa nouvelle adresse, s'il y en a une, est effacée de
> l'invitation dès l'accord ou l'annulation. Il reçoit un identifiant (2026-12-28) : son adresse passe de
> `profiles.email` à `student_emails`, sans donnée de plus ; `sendLoginIdCreated` dit l'identifiant à l'élève
> et, depuis le bouton de la fiche, au parent, sans dire au parent l'adresse de l'élève.
> Le jeton du lien ne sort pas : pas de
> referer, chemin masqué dans l'analytique et le journal des erreurs.
> Le courriel d'inscription dit aussi comment réinitialiser le mot de passe (PR 3). « Mot de passe
> oublié » avec l'identifiant envoie un second courriel Brevo (`sendChildPasswordResetEmail`) à
> l'adresse du parent de la demande la plus récente, **seulement si elle est confirmée**
> (`granted`) ; le parent choisit le mot de passe sans jamais être connecté au compte de l'enfant
> ([auth.md § Mots de passe des élèves](../auth.md#mots-de-passe-des-élèves)). Rien de nouveau
> n'est stocké ni lu : l'adresse vient de `parental_consents`, lue par la clé service.
> **Carnet de liaison (2026-11-16, ADR 0040)** : deux courriels Brevo de plus vers les parents —
> confirmation d'une adresse saisie par le professeur ou l'élève (prénom de l'élève et nom du
> professeur seulement) et lien du carnet (adresse confirmée seulement). Les adresses sont
> stockées dans `parent_contacts` (lues par le professeur, jamais par l'élève) ; chaque envoi
> laisse une ligne sans adresse dans `parent_notifications`. PR 4 : deux courriels de plus vers
> les adresses confirmées, au plus un par semaine — exception (évaluation non faite, révisions
> en retard, inactivité ; une phrase par motif) et fin de trimestre (sans aucun nombre) ; chaque
> courriel porte un jeton propre, haché. Les adresses d'un élève sans classe active depuis
> 90 jours sont effacées par le cron quotidien, et les lignes de `parent_notifications` au bout
> d'un an (Q42, 2026-11-17 ; politique v1.4, registre T9). Le lien du carnet expire à la fin de
> l'année scolaire de l'école (31 août sans dates saisies ; 2026-11-28, politique v1.6). Voir
> [carnet-de-liaison.md](../carnet-de-liaison.md).
>
> **Base locale (2026-11-17)** : `.env` porte la clé Brevo de prod ; avant ce jour, une adresse
> de parent saisie sur la base locale recevait un vrai courriel. Désormais, sur la base locale
> (adresse Supabase `localhost`/`127.0.0.1`, hors Vercel), `sendEmail` n'appelle plus Brevo : le
> courriel est écrit dans `.captures/courriels/` (ignoré par git), `EMAIL_ENVOI_REEL=1` pour
> envoyer quand même. Au moindre doute (adresse absente, Vercel), envoi réel : une capture en prod
> avalerait les courriels des parents. Voir `src/lib/server/email/capture.ts`.

_Vérifié le 2026-12-08._

---

### 5.9 ~~MOYEN - Error logs avec PII~~ **TRAITE** (verifie le 2026-10-13)

`logError` (`src/lib/server/errorMonitoring.ts`, `sanitizeErrorData`) assainit avant ecriture :
cles sensibles (`password`, `token`, `secret`, `auth`, `session`, `cookie`, `bearer`…) remplacees
par `[REDACTED]` dans les en-tetes, le corps et le contexte ; adresses courriel masquees dans
toutes les valeurs texte, l'URL, le message et la pile ; jetons des liens personnels (carnet,
invitation) masqués dans le contexte. Purge a 30 jours.

Mesure en prod (2026-10-13, lecture seule, non refaite le 2026-12-08) : 934 lignes, `request_body` jamais renseigne (0),
aucune adresse courriel dans un corps, une seule URL a parametre (recherche du glossaire), plus
ancienne ligne au 2026-09-11 (purge effective). Restent, assumes : `user_id` (pseudonyme,
necessaire au diagnostic) et les identifiants techniques dans les chemins d'URL.

_Vérifié le 2026-12-08._

---

## 6. Plan d'action

Plan de janvier 2026, gardé pour l'historique (efforts estimés alors). État de chaque action : les
sections 5.1 à 5.9 ; reste ouvert le bandeau cookies (aucun cookie d'analytique, § 5.4).

### Phase 1 - URGENT (1-2 semaines)

| Action                             | Priorite | Effort  | Article RGPD |
| ---------------------------------- | -------- | ------- | ------------ |
| Creer politique de confidentialite | CRITIQUE | 3 jours | Art. 13-14   |
| Creer CGU                          | CRITIQUE | 2 jours | -            |
| Creer mentions legales             | CRITIQUE | 1 jour  | LCEN         |
| Implementer droit a l'oubli (API)  | CRITIQUE | 3 jours | Art. 17      |
| Definir politique de retention     | CRITIQUE | 2 jours | Art. 5(1)(e) |

### Phase 2 - IMPORTANT (2-4 semaines)

| Action                         | Priorite | Effort  | Article RGPD |
| ------------------------------ | -------- | ------- | ------------ |
| Systeme consentement parental  | HAUTE    | 5 jours | Art. 8       |
| Export donnees utilisateur     | HAUTE    | 3 jours | Art. 20      |
| Bandeau cookies (si analytics) | HAUTE    | 2 jours | ePrivacy     |
| DPA avec sous-traitants        | HAUTE    | 3 jours | Art. 28      |

### Phase 3 - MOYEN TERME (1-3 mois)

| Action                       | Priorite    | Effort      | Article RGPD                 |
| ---------------------------- | ----------- | ----------- | ---------------------------- |
| Audit trail complet          | MOYENNE     | 5 jours     | Bonne pratique               |
| ~~Reduire scopes Google~~    | ~~MOYENNE~~ | ~~2 jours~~ | **FAIT** (strategie hybride) |
| Sanitization error logs      | MOYENNE     | 2 jours     | Art. 5(1)(c)                 |
| Jobs de cleanup automatiques | MOYENNE     | 3 jours     | Art. 5(1)(e)                 |
| DPIA (Analyse d'impact)      | MOYENNE     | 5 jours     | Art. 35                      |

_Vérifié le 2026-12-08._

---

## 7. Implementation technique

### 7.1 Politique de retention

**Implementation** : `run_cleanup_expired_data()` (créée par
`supabase/migrations_archive/20260115100000_pg_cron_rgpd_retention_cleanup.sql`, dernière
définition : `supabase/migrations/20261218235423_purges_conformite.sql`), lancée par le job
pg_cron `rgpd-retention-cleanup` (`0 3 * * 0`, dimanche 03:00 UTC). L'extrait SQL de janvier
(rétention pédagogique « 5 ans + inactif 2 ans », `student_attempts`, `student_progress`) ne
correspond plus au code et a été retiré. Ordre actuel :

1. `run_retention_c11()`, `purge_trace_answers()`, `purge_web_vital_samples()` (chacune isolée :
   son échec n'arrête pas la suite) ;
2. `error_logs` 30 j (toutes) ; `user_presence` 30 j ; `friendships` refusées 2 ans ; `messages`
   3 ans et `private_messages` 3 ans (HARD delete) ; `audit_logs` 60 j ; `error_occurrences` 30 j ;
   `background_job_runs` 1 an ; `account_deletion_audit` 1 an (`cleanup_account_deletion_audit`),
   sauf les lignes dont les fichiers ne sont pas encore retirés du stockage (`storage_removed_at`
   nul et `cleanup_result.storage_paths` non vide : la seule liste de ce qui reste à retirer),
   qui perdent leur IP et leur navigateur (écart L217, `20261221111602`) ;
3. compteurs par table dans `background_job_runs` (job `retention_cleanup`), statut `success`,
   `partial` (une étape au moins en échec) ou `failed`.

**Verification** :

```sql
-- Voir le job schedule
SELECT * FROM cron.job WHERE jobname = 'rgpd-retention-cleanup';

-- Voir les resultats
SELECT job_name, status, metadata FROM background_job_runs
WHERE job_name = 'retention_cleanup' ORDER BY started_at DESC LIMIT 1;
```

_Vérifié le 2026-12-08._

### 7.2 Droit a l'oubli

> Réécrit le 2026-10-10 contre le code (migration `20261014100000_suppression_compte_art17`).

**Implementation** : `src/routes/api/account/delete/+server.ts` → RPC `delete_user_account(p_user_id)`
(service_role seul) → `auth.admin.deleteUser`, dont la cascade sur `profiles` emporte le reste.
Le déroulé (audit, RPC, compte, fichiers, audit final) vit dans `src/lib/server/account-deletion.ts`
(`deleteStudentAccount`), partagé par deux portes :

- l'**élève lui-même**, page Profil (`/api/account/delete`) ; `requested_by` reste nul ;
- l'**admin**, page Users (`/api/admin/users/[id]/delete`, 2026-11-25) : nom de l'élève retapé,
  20 / h par admin, `requested_by` = la personne qui a cliqué (le prof, même en mode administration)
  ([comptes-classes-ecoles.md](../comptes-classes-ecoles.md#admin--comptes-et-élèves)). Preuve :
  `tests/integration/suppression-eleve-par-admin.test.ts`.

- **Comptes élèves seulement** : un prof ou un admin reçoit 403 (le bouton n'est affiché qu'aux
  élèves, page profil). En mono-prof, la cascade d'un prof emporterait classes et travaux de tous
  les élèves ; ces comptes se ferment à la main. La fonction refuse aussi tout rôle non élève.
- **Confirmation** : saisie de `SUPPRIMER MON COMPTE` (`src/lib/server/validation/account.ts`).
- **Limite** : 1 demande / 24 h (limiteur en base, partagé par toutes les instances).
- **Audit** : `account_deletion_audit` (hash SHA-256 de l'e-mail, IP, navigateur, statut,
  demandeur `requested_by`). Suppression réussie (`20261226134357`, décisions de David du
  2026-12-26) : `user_id`, IP et navigateur passent à NULL, et les noms de fichiers sont vidés
  dès que les fichiers sont retirés. Une suppression en échec garde IP et navigateur un an au
  plus ; son `user_id` part quand le compte est effacé pour de bon (déclencheur
  `trg_strip_deleted_profile_traces`), ou avec ses derniers fichiers.
- **Traces d'avant** : ramenées à la même forme par `20261226164145` (destructive, accord de David du
  2026-12-26), à appliquer après le `deploy:prod` de `20261226134357`.
  Preuve : `tests/integration/suppression-traces-en-base.test.ts`.
- **Suppression coupée en plein vol** : la liste des fichiers est notée avant d'effacer le
  compte ; une ligne `requested` de plus d'une heure est finie par le cron du dimanche. Compte
  disparu → `completed`, fichiers retirés ; compte présent → `failed`, rien d'autre supprimé. Même relecture
  du profil quand l'effacement du compte répond en erreur (réponse perdue).
- **Preuve de l'accord des parents** : pour un accord **donné**, `parental_consent_proofs` garde
  un an la date de l'accord, le jour de la suppression et l'empreinte de l'adresse du parent, ni
  nom ni identifiant de l'élève. Le jour seul : à l'instant près, la date rejoindrait la ligne
  d'`audit_logs` de l'élève, gardée 60 jours (déclencheur `trg_keep_parental_consent_proof`, purge par
  `cleanup_account_deletion_audit`, lecture par le serveur seul).
  Preuve : `tests/integration/suppression-trace-preuve.test.ts`.
- **Navigateur** : après la suppression réussie, `AccountDeletionDialog` efface de l'appareil les
  données de travail de l'élève (`clearWorkData`, voir ci-dessous).

**Données de travail dans le navigateur** (constat T17 étendu, décision de David du 2026-10-13 :
effacées à la déconnexion). `localStorage` garde le travail de l'élève : conversation avec le
Père Ubu, code Python et Blockly, atelier, console de calcul, calculatrice, grapheur, tableur,
tableau blanc, parties de jeux (démineur, 2048, Mathémo, Evoland, Cabinet Noir), profil de
joueur et heure du dernier passage du Palotin (`chiphre:palotin:dernier-passage`, un horodatage
sans identifiant, effacé pour que le plafond d'un élève ne fasse pas taire le Palotin du suivant),
minuteur Pomodoro et son compteur du jour. La liste des clés vit dans `src/lib/utils/work-data.ts` ; **une nouvelle clé de travail
s'y ajoute**, sinon elle survit au changement de compte. Le navigateur retient à qui ces données
appartiennent ; le layout racine (`src/routes/+layout.ts`) le vérifie à chaque page et à chaque
changement de session :

- même compte : rien ne change ;
- visiteur sans compte qui se connecte : son compte reprend son travail (le bac à sable Python
  propose alors de l'enregistrer dans le compte) ;
- autre compte, visiteur après un compte (session expirée), propriétaire inconnu (données
  d'avant le 2026-10-13) : effacées, puis la page est rechargée pour vider ce qui était déjà lu ;
- déconnexion (`submitLogoutForm`, page d'attente d'approbation) et suppression du compte :
  effacées.

Les adresses visitées et les gels que l'onglet retient pour les rapports de bug
(`sessionStorage`, clé `chiphre_freeze_data`) partent avec ces données, en mémoire comme dans
l'onglet (`clearFreezeDetectionData`), y compris dans les autres onglets ouverts quand le compte
change : l'élève suivant n'envoie pas, avec son rapport, les pages ouvertes par le précédent. Ces
adresses sont retenues sans paramètres ni fragment.

Les préférences (thème, police, position des barres d'outils) et les réglages du prof (classe,
période, panier de questions) restent. Limite : sans déconnexion, le travail reste dans le
navigateur jusqu'à la prochaine page ouverte par un autre compte ou un visiteur.

**Ce qui part** (décisions de David, 2026-10-10) :

- les **messages** écrits par l'élève, pour tous les participants, et l'aperçu de conversation qui
  recopiait son texte ; les **signalements** de ces messages partent avec eux (`message_reports`
  en cascade) ;
- toute l'**économie** (gidouilles, bonus, cartes VIP) : supprimée, plus anonymisée ;
- tout ce qui pointe vers le profil en cascade (jeux, SRS, progression, consentements…) ;
- les fichiers de `chat-attachments`, `message-attachments`, `bug-report-screenshots` : la fonction
  rend leurs chemins exacts, collectés avant la cascade, et la route les retire (au mieux : un échec
  est journalisé en erreur, il n'interrompt pas la suppression ; le cron du dimanche reprend).
  Le retrait se fait par tranches de 1000 noms au plus (`src/lib/server/deleted-account-files.ts`).
  Pour `message-attachments`, dont l'élève écrit lui-même le chemin, seul un chemin rangé chez
  lui est rendu (pièce jointe qu'il a déposée sur un message qu'il a envoyé,
  `messages/<son message>/…`, aucun segment `..`) : sinon il ferait retirer le
  fichier d'un camarade (`20261016101200`). Pour `bug-report-screenshots`, c'est **tout son
  dossier `<son id>/`**, lu dans `storage.objects`, fichiers qu'aucun rapport ne nomme compris
  (`20261128162608`, écart T34) ; seul l'élève (ou l'admin) écrit dans ce dossier.

**Atomicité** : en fin de fonction, si une clé étrangère sans `ON DELETE` vise encore le compte
(quelle que soit la table, future comprise), la fonction lève une exception et la transaction est
annulée — rien n'a été effacé à moitié, la route rend 500 et l'audit garde la cause.

**Ce qui reste** (relevé par `security-auditor` le 2026-10-10, à trancher — voir
`docs/wip/rgpd-securite-progress.md`) :

- sans identifiant, les lignes dont la clé étrangère est en `SET NULL` (`error_logs.user_id`,
  `audit_logs.user_id`, `message_moderation_logs.student_id`…) — mais `error_logs.request_body`,
  `message_moderation_logs.reason` gardent leur texte ;
- ~~`audit_logs` garde des copies du profil~~ **corrigé (écart D50, 2026-12-19,
  `20261218235423`)** : `delete_user_account` vide `old_values`, `new_values`, `ip_address` et
  `user_agent` des lignes de l'élève (ce qu'il a fait, son profil quel que soit l'auteur, les
  lignes qui le nomment par `student_id`, ses lignes d'exercices) ; date, action, table, auteur et
  ligne visée restent jusqu'à la purge à 60 jours. Les lignes écrites ensuite par l'effacement et
  la cascade sont des `DELETE`, déjà sans valeurs. Écart L218 (`20261221111602`) : la route rejoue
  le vidage (`minimize_account_audit_logs`) après `auth.admin.deleteUser`, pour une ligne écrite
  par l'élève entre les deux ; `delete_user_account` remet à NULL `profiles.status_changed_by` qui
  le nomme et vide les lignes d'audit de ces profils qui copient son identifiant. Reste : une
  modification par l'élève de sa maîtrise d'un exercice (`student_exercise_mastery`) entre les
  deux appels, que seul `record_id` rattache à lui, n'est pas vidée (la ligne part avec la
  cascade) ;
- les copies hors de portée : sauvegardes chiffrées de la base, faites chaque nuit et gardées
  30 jours ([sauvegarde-de-nuit.md](../../pratiques/sauvegarde-de-nuit.md)), courriels déjà envoyés
  (dit dans la politique de confidentialité) ;
- des identifiants orphelins, sans nom (audit du 2026-11-25, non recontrôlé depuis) :
  `srs_deck_assignments.assigned_to`, `game_combats.*_player_ids`, `message_drafts.recipient_ids`,
  `school_year_closures.class_member_ids` ;
- non examiné : les textes libres du prof (`class_journal_entries`, `rag_*`) et les messages
  d'autres élèves qui citeraient l'élève ;
- `account_deletion_audit` : hash SHA-256 **sans sel** de l'e-mail ; IP et navigateur seulement
  si la suppression a échoué (celles des réussies d'avant sont effacées par `20261226164145`) ; purgée à
  **1 an** par la purge du dimanche (écart D51), sauf les lignes dont les fichiers restent à
  retirer du stockage, qui perdent alors IP et navigateur (écart L217) ; l'empreinte de l'e-mail
  et la liste des fichiers restent.

_Vérifié le 2026-12-08._

### 7.3 Export de donnees

**Implementation** : `src/routes/api/account/export/+server.ts`

Fonctionnalites implementees :

- **Rate limiting** : 1 export réussi par heure et par personne ; un export en échec ne compte pas, dans la limite de 5 essais par heure (écart L256, 2026-12-24)
- **Exhaustivité** : chaque liste est lue par pages, sans plafond, et une lecture en échec rend 500 : jamais une liste vide à la place d'une panne (écart T61, 2026-12-24). Seules les listes imbriquées gardent un plafond : 1 000 réponses par session, 1 000 messages par conversation avec le tuteur
- **Format** : JSON structure avec categories
- **Headers** : Content-Disposition pour telechargement automatique
- **Securite** : Exclusion des tokens OAuth sensibles

**Categories exportees** (format `1.4`, reecrit le 2026-10-11 contre le code — C12) :

| Categorie        | Tables                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `profile`        | `profiles` (identite, niveau, gidouilles, **consentement parental**, **declaration d'age**, avatar porté `worn_avatar` et photo Google `google_avatar_url` depuis le 2026-11-11)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `evaluation`     | `student_point_state`, `student_competence_level`, `skill_attempts` (lieu, durées, graine, réponse tapée et verdict par case depuis le 2026-11-11, ADR 0038 ; « répondu en QCM » depuis le 2026-11-22), `student_observable_state`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `activite`       | `exercise_completions`, `student_exercise_mastery`, `srs_decks`, `test_sessions` (+ reponses), `series_assignments` et `series_assignment_runs` (series donnees par le prof et passages termines, **2026-12-25** ; effaces en cascade avec le compte)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `communications` | `messages` (tous les messages de chat écrits par la personne, conversations quittées et messages supprimés compris, ces derniers avec `deleted_at` ; lus au client service, filtrés sur la session, par pages : **2026-12-24**, écart T44), `private_messages` (tous les messages privés envoyés ; `deleted_by_sender` dit ceux retirés des envoyés, **2026-12-24**, écart T61), `notifications`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `social`         | `friendships`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `gaming`         | `game_players`, `student_mathoux` (sieste `asleep` comprise depuis le 2026-10-21, décoration portée `decoration` depuis le 2026-10-24, collier porté `collar` depuis le 2026-10-25, lunettes `glasses` et chapeau `hat` portés depuis le 2026-10-26), `student_mathou_decorations` (décorations, colliers, lunettes et chapeaux achetés, sous `mathou_decorations`, 2026-10-24) et `student_buddies` (**ajoutées le 2026-10-18** ; dates `chosen_at` et `choice_reminder_dismissed_at` depuis le 2026-12-08) ; `student_avatars` (avatars achetés, sous `avatars`, 2026-11-11) ; `student_last_visits` (`dernier_passage`, `retour_a_feter`, 2026-10-22 ; `semaine_fetee`) ; La Descente de la Vistule sous `descente` : `student_beasts` (Bêtes et carnet, lues par pages) et `student_combat_moves` (coups gagnés), 2026-11-18 ; `comptes_daily_wins` (Comptes du jour réussis des Comptes de Mère Ubu, sous `comptes_du_jour`, 2026-12-19) ; `epures_daily_wins` (épures du jour gagnées des Épures d'Achras, sous `epures_du_jour`, 2026-12-24) ; `peages_daily_wins` (jours réussis aux Péages d'Empoche-les-Bains, sous `peages_du_jour`, 2026-12-27) |
| `rewards`        | `reward_events`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `classes`        | `class_members`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `tuteur`         | `tutor_conversations` + `tutor_messages` (**ajoute le 2026-10-11**), sans la correction de l'exercice (2026-12-22 : contenu du prof, pas une donnee de l'eleve)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `signalements`   | `bug_reports` (**ajoute le 2026-12-23**, ecart T58) : phrase, page, reponse en cours, reponse de l'admin, lien d'un jour vers l'image ; sans l'identite de l'admin ni le journal d'erreurs                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

**Metadata incluses** :

```json
{
	"_metadata": {
		"exported_at": "ISO timestamp",
		"user_id": "UUID",
		"format_version": "1.4",
		"gdpr_article": "Article 20 - Droit a la portabilite",
		"categories": [
			"profile",
			"evaluation",
			"activite",
			"communications",
			"social",
			"gaming",
			"rewards",
			"classes",
			"tuteur",
			"signalements"
		]
	}
}
```

**UI** : page profil (`/dashboard/profile`) > "Exporter mes donnees"

_Vérifié le 2026-12-19._

### 7.4 Consentement parental

**Implementation** : Systeme complet implemente (2026-01-16)

#### Schema de base de donnees

```sql
-- Champs ajoutes a profiles
ALTER TABLE profiles ADD COLUMN consent_required BOOLEAN DEFAULT FALSE;
ALTER TABLE profiles ADD COLUMN consent_granted_at TIMESTAMPTZ;
ALTER TABLE profiles ADD COLUMN consent_grace_period_ends TIMESTAMPTZ;

-- Table parental_consents
CREATE TABLE parental_consents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_id UUID REFERENCES profiles(id) ON DELETE CASCADE,
    parent_email TEXT NOT NULL,
    parent_name TEXT,
    status consent_status DEFAULT 'pending', -- 'pending' | 'granted' | 'expired'
    consent_token_hash TEXT UNIQUE NOT NULL, -- empreinte SHA-256 du code du lien (T52)
    expires_at TIMESTAMPTZ DEFAULT (NOW() + INTERVAL '7 days'),
    consent_given_at TIMESTAMPTZ,
    consent_ip INET,
    consent_user_agent TEXT,
    email_count INTEGER DEFAULT 0, -- CHECK email_count <= 5 (max 5 emails par demande)
    last_email_sent_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Fonctions SECURITY DEFINER pour acces anonyme des parents (rendent du JSONB)
CREATE FUNCTION get_consent_info(p_token UUID) RETURNS JSONB;

CREATE FUNCTION grant_parental_consent(p_token UUID, p_ip INET DEFAULT NULL, p_user_agent TEXT DEFAULT NULL)
RETURNS JSONB; -- statut 'granted', IP et navigateur ; profiles.consent_granted_at = NOW(), grâce effacée
```

Schéma résumé ; définition exacte dans le baseline (`20260616220000_baseline_schema.sql`).
`profiles.consent_rule_pending` s'y est ajouté depuis (§ 5.3). La route d'envoi plafonne aussi à
5 courriels par élève, toutes demandes confondues (`MAX_EMAILS_PER_STUDENT`).

#### Fichiers implementes

| Fichier                                                         | Description                                                                         |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `src/lib/utils/consent.ts`                                      | Utilitaires: `requiresParentalConsent()`, `hasValidConsent()`, `getConsentStatus()` |
| `src/lib/server/middleware/consent.ts`                          | Middleware: `requireConsent()` pour endpoints API                                   |
| `src/routes/(public)/consent/[token]/+page.svelte`              | Page publique de consentement parent                                                |
| `src/routes/(protected)/dashboard/teacher/consent/+page.svelte` | Dashboard enseignant                                                                |
| `src/routes/api/consent/send-email/+server.ts`                  | API envoi email via Brevo (`sendConsentEmail` de `src/lib/server/email/brevo.ts`)   |
| `src/lib/email-templates/parental-consent.ts`                   | Template email HTML/texte                                                           |
| `src/lib/components/ConsentBanner.svelte`                       | Banniere d'avertissement eleve                                                      |
| `src/lib/components/ConsentButton.svelte`                       | Bouton desactive si pas de consentement                                             |
| `src/lib/stores/consent.svelte.ts`                              | Store client-side pour etat consentement                                            |

#### Endpoints proteges par `requireConsent()`

23 routes (`git grep -l "requireConsent(" -- src/routes`, hors tests ; recomptées le 2026-12-19) :

- `/api/exercises/[id]/complete` - Soumission exercices
- `/api/python-exercises/[id]/submit` - Exercices Python
- `/api/riddles/[id]/submit` - Enigmes
- `/api/srs/review/submit`, `/api/srs/chapters/[chapterId]/submit` - Flashcards
- `/api/chat` - Messages IA
- `/api/messages/send`, `/api/messages/[id]/attachments` - Messagerie
- `/api/games/2048/scores`, `/api/games/2048/use-power`, `/api/games/mathemo/scores`,
  `/api/games/mathemo/use-power` - Scores et pouvoirs des jeux
- `/api/games/minesweeper/start` - Demarrage jeux
- `/api/vip-cards/{choose,exchange,purchase,request-activation,sell,use-card}` - Cartes VIP
- `/api/rewards/draw-vip-cards` - Tirage cartes
- `/api/marketplace/trades` - Marketplace
- `/api/student/avatars/buy`, `/api/student/mathoux/decorations/buy` - Achats

(`/api/student/chapters/[id]/quiz/submit`, de la liste de janvier, n'existe plus.)

#### Workflow

```
1. Admin importe eleves (CSV, /dashboard/admin/import-students) ou l'eleve s'inscrit
   ↓
2. Trigger apply_consent_rule_by_grade : tout niveau sauf 1re/Tle (inconnu compris)
   → consent_required = TRUE, 30 jours de grâce
   ↓
3. Eleve se connecte → banniere d'avertissement ; lecture seule a la fin de la grace
   ↓
4. Enseignant va sur /dashboard/teacher/consent
   ↓
5. Enseignant ajoute email parent + envoie demande (Brevo)
   ↓
6. Parent recoit email avec lien /consent/[token] (7 jours)
   ↓
7. Parent clique "J'autorise" → consent_granted_at = NOW()
   ↓
8. Eleve a acces complet
```

Autres entrées depuis l'audit : inscription par le parent (`/auth/register/parent`), invitation de
cours particulier (`/auth/register/invitation/[token]`) — § 5.8.

_Vérifié le 2026-12-08._

### 7.5 Audit trail

L'extrait SQL de janvier (« add_audit_trail.sql ») ne correspond plus au code et a été retiré :
triggers sur `student_attempts` / `student_progress` (disparues), index absents du baseline, ligne
entière copiée à chaque écriture. Code actuel :

- table `audit_logs` (`supabase/migrations/20260616220000_baseline_schema.sql`, créée par
  `supabase/migrations_archive/20260116100000_create_audit_trail.sql`), clé primaire seule ;
- `audit_trigger_func()` (`20260902107000_security_audit_trigger_minimize.sql`) : INSERT = ligne
  entière, UPDATE = clés modifiées, DELETE = aucun instantané ;
- triggers `audit_profiles`, `audit_exercise_completions`, `audit_student_exercise_mastery`
  (`AFTER INSERT OR UPDATE OR DELETE`) ;
- purge à 60 jours (§ 7.1).

Détail : [audit-trail.md](audit-trail.md).

_Vérifié le 2026-12-08._

---

## 8. Documents legaux a creer

Recommandations de janvier 2026, gardées comme modèles. Ce qui existe : les pages publiques
`src/routes/(public)/legal/{confidentialite,cgu,mentions-legales}/+page.svelte` (FR seulement) ;
le registre des traitements et celui des sous-traitants dans ce dossier. Le dossier docs/legal/ n'existe
pas (ni version anglaise, ni dossier `dpa/`).

### 8.1 Structure recommandee

```
docs/legal/
├── politique-confidentialite.md     # Politique de confidentialite (FR)
├── privacy-policy.md                # Privacy Policy (EN)
├── conditions-utilisation.md        # CGU (FR)
├── terms-of-service.md              # ToS (EN)
├── mentions-legales.md              # Mentions legales (LCEN)
├── consentement-parental.md         # Formulaire consentement
├── dpa/
│   ├── google-dpa.md               # DPA avec Google
│   ├── supabase-dpa.md             # DPA avec Supabase
│   └── template-dpa.md             # Template DPA
└── registre-traitements.md          # Registre des traitements (Art. 30)
```

### 8.2 Politique de confidentialite - Structure

```markdown
# Politique de Confidentialite - UbuMaths

## 1. Identite du responsable de traitement

- Nom de l'entite
- Adresse
- Contact DPO (si applicable)

## 2. Donnees collectees

- Donnees d'identification (nom, email)
- Donnees pedagogiques (exercices, notes, progression)
- Donnees de communication (messages)
- Donnees techniques (cookies, logs)

## 3. Finalites du traitement

- Fourniture du service educatif
- Suivi de la progression scolaire
- Communication eleve-enseignant
- Amelioration du service

## 4. Base legale

- Execution du contrat (service educatif)
- Consentement (mineurs, communications marketing)
- Interet legitime (securite, amelioration)

## 5. Destinataires des donnees

- Enseignants (donnees de leurs eleves)
- Sous-traitants (Supabase, Google)
- Aucune vente a des tiers

## 6. Transferts hors UE

- Google Cloud (adequation, SCCs)
- Supabase (serveurs EU preferes)

## 7. Duree de conservation

- Profils : duree de la scolarite + 5 ans
- Donnees pedagogiques : 5 ans apres fin d'annee
- Messages : 3 ans
- Logs techniques : 30 jours (`audit_logs` : 60 jours)

## 8. Droits des utilisateurs

- Droit d'acces
- Droit de rectification
- Droit a l'effacement
- Droit a la portabilite
- Droit d'opposition
- Contact : [email]

## 9. Protection des mineurs

- Consentement parental requis < 15 ans
- Minimisation des donnees collectees (pas de donnees sensibles)
- Droit de retrait du consentement

## 10. Securite

- Chiffrement des communications (HTTPS)
- Chiffrement des donnees sensibles (AES-256)
- Controle d'acces (RLS)

## 11. Cookies

- Cookies strictement necessaires (session)
- Pas de cookies analytics sans consentement

## 12. Modifications

- Notification par email en cas de changement majeur
- Date de derniere mise a jour
```

### 8.3 Mentions legales - Structure

```markdown
# Mentions Legales

## Editeur du site

- Raison sociale
- Forme juridique
- Capital social
- Siege social
- RCS / SIRET
- Directeur de publication

## Hebergement

- Vercel Inc.
- Adresse
- Supabase Inc.
- Adresse

## Propriete intellectuelle

- Tous droits reserves
- Marques deposees

## Limitation de responsabilite

- Clause standard

## Droit applicable

- Droit francais
- Tribunaux competents
```

_Vérifié le 2026-12-08._

---

## 9. Checklist de conformite

### Avant mise en production

- [x] Politique de confidentialite publiee et accessible (v1.2)
- [x] CGU publiees et acceptees lors de l'inscription (v1.2)
- [x] Mentions legales publiees (v1.2)
- [x] Mecanisme de consentement parental operationnel (v1.8)
- [x] API de suppression de compte fonctionnelle (v1.3) — élèves seulement ; cassée de la refonte
      des tables jusqu'au 2026-10-14 (§ 5.2)
- [x] API d'export de donnees fonctionnelle (v1.4)

### Obligations continues

- [x] Registre des traitements a jour (v1.11 - [registre-traitements.md](registre-traitements.md))
- [x] DPA documentes avec sous-traitants (v1.10 - [registre-sous-traitants.md](registre-sous-traitants.md))
- [x] Jobs de cleanup automatiques actifs (v1.5 - pg_cron rgpd-retention-cleanup ; présence du job en
      prod non vérifiée par ce lot)
- [x] Audit trail operationnel (v1.9 - audit_logs avec triggers ; écritures seulement)
- [ ] Formation des equipes (sensibilisation RGPD) (non vérifié le 2026-12-08)

### En cas de violation de donnees (Art. 33-34)

Procédure détaillée : [violation-de-donnees.md](violation-de-donnees.md).

1. **Notification CNIL** : 72h maximum
2. **Notification utilisateurs** : Si risque eleve pour droits
3. **Documentation** : Registre des violations
4. **Mesures correctives** : Rapport d'incident

_Vérifié le 2026-12-08._

---

## Annexes

### A. Contacts utiles

- **CNIL** : https://www.cnil.fr
- **Formulaire plainte CNIL** : https://www.cnil.fr/fr/plaintes
- **Referentiel CNIL Education** : A consulter pour conformite specifique

### B. References RGPD

- Art. 5 - Principes relatifs au traitement
- Art. 6 - Licéite du traitement
- Art. 8 - Conditions applicables au consentement des enfants
- Art. 13-14 - Droit a l'information
- Art. 17 - Droit a l'effacement
- Art. 20 - Droit a la portabilite
- Art. 28 - Sous-traitant
- Art. 30 - Registre des activites de traitement
- Art. 33-34 - Notification de violation

### C. Historique des modifications

| Date       | Version | Modifications                                                                |
| ---------- | ------- | ---------------------------------------------------------------------------- |
| 2026-01-16 | 1.12    | Strategie hybride emails: Brevo (parents) + Gmail (eleves scolaires)         |
| 2026-01-16 | 1.11    | Registre des traitements complet (Art. 30)                                   |
| 2026-01-16 | 1.10    | Registre des sous-traitants (Art. 28 - DPA documentes)                       |
| 2026-01-16 | 1.9     | Audit trail complet (Art. 5(2) - responsabilite, traçabilite)                |
| 2026-01-16 | 1.8     | Consentement parental complet (Art. 8 - mineurs <15 ans)                     |
| 2026-01-15 | 1.7     | Mise a jour doc technique (section 7) avec implementations reelles           |
| 2026-01-15 | 1.6     | UI export donnees (Art. 20 complet - menu utilisateur)                       |
| 2026-01-15 | 1.5     | Politique de retention pg_cron (Art. 5(1)(e) - limitation conservation)      |
| 2026-01-15 | 1.4     | API export donnees (Art. 20 - portabilite)                                   |
| 2026-01-15 | 1.3     | UI suppression compte (Art. 17 complet), rate limiting, audit table          |
| 2026-01-15 | 1.2     | API suppression compte (Art. 17), Documentation legale (Art. 13-14, CGU, ML) |
| 2026-01-15 | 1.1     | Suppression champ `gender` (Art. 5(1)(c) - minimisation)                     |
| 2026-01-15 | 1.0     | Audit initial                                                                |

Historique de janvier ; depuis, les corrections sont datées dans le corps du document (Gmail :
module et scope `gmail.send` retirés le 2026-12-18, § 5.8).

_Vérifié le 2026-12-08._

---

**Document genere le** : 2026-01-16
**Prochaine revue** : 2026-04-16 (trimestrielle)
