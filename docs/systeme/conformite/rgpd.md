---
couvre:
  - src/lib/utils/consent.ts
  - src/lib/utils/work-data.ts
  - src/lib/server/validation/account.ts
  - 'src/lib/server/email/**'
  - 'src/lib/components/account/**'
  - 'src/routes/api/account/**'
  - src/lib/server/deleted-account-files.ts
  - 'src/routes/api/cron/deleted-account-files/**'
  - 'src/routes/(public)/legal/**'
  - 'supabase/migrations/*_security_rgpd_erasure.sql'
  - 'supabase/migrations/*_suppression_compte_art17.sql'
---

# Audit de Conformite RGPD - UbuMaths

> ⚠️ **DOCUMENT HISTORIQUE (2026-01-16), partiellement daté.** État **actuel** et écarts confrontés au
> code dans [`README.md`](README.md). Drifts connus : hébergement US→**UE (eu-west-3)** ; emails
> consentement Gmail→**Brevo** ; grâce **30 j glissants** (date fixe retirée) ; rétention **pédagogique retirée
> du cron** ; `audit_logs` 730 j→**60 j** ; IA **Groq actif** + **HuggingFace** à documenter.

> **Date d'audit** : 2026-01-16
> **Version** : 1.12
> **Statut global** : CONFORME (9/10)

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

- Chiffrement AES-256-GCM des tokens Google
- Row-Level Security (RLS) sur toutes les tables Supabase
- Cookies httpOnly/secure/sameSite
- Validation Zod sur tous les endpoints API
- Authentification OAuth PKCE securisee
- **Minimisation des donnees** : champ `gender` supprime (v1.1)

---

## 2. Donnees personnelles collectees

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

### 2.2 Donnees Google OAuth (`google_integrations`)

> **Enseignants uniquement**

| Champ           | Sensibilite    | Chiffrement |
| --------------- | -------------- | ----------- |
| `access_token`  | **Tres haute** | AES-256-GCM |
| `refresh_token` | **Tres haute** | AES-256-GCM |
| `google_email`  | **Tres haute** | Non         |
| `scopes`        | Moyenne        | Non         |

**Scopes collectes** :

- `openid`, `email`, `profile` - Identite
- `classroom.courses.readonly` - Cours Google Classroom
- `classroom.coursework.students.readonly` - Notes et travaux
- `drive.file` - Fichiers Google Drive
- `gmail.send` - Envoi emails bienvenue eleves (necessaire pour emails scolaires)

### 2.3 Donnees pre-enregistrees (`pending_students`)

| Champ                   | Sensibilite    | Remarque                                 |
| ----------------------- | -------------- | ---------------------------------------- |
| `email`                 | **Tres haute** | Email enfant avant activation            |
| `firstname`, `lastname` | Moyenne        |                                          |
| ~~`gender`~~            | ~~Haute~~      | **SUPPRIME** (2026-01-15) - Art. 5(1)(c) |
| `grade`                 | Moyenne        |                                          |

### 2.4 Donnees pedagogiques

#### `student_attempts` - Historique des exercices

```
student_id        -> Identite eleve
submitted_answer  -> Reponse donnee (peut contenir texte libre)
is_correct        -> Performance
time_spent_seconds -> Temps passe
hints_used        -> Comportement d'apprentissage
```

#### `student_progress` - Statistiques agregees

```
student_id        -> Identite eleve
mastery_level     -> Niveau de maitrise (0.00-1.00)
exercises_completed -> Volume d'activite
total_points      -> Accumulation de points
```

#### `assignment_submissions` - Travaux remis

```
student_id        -> Identite eleve
completion_percentage -> Performance
submitted_at      -> Horodatage activite
```

### 2.5 Donnees de communication

#### `messages` / `private_messages` - Contenu des echanges

```
sender_id         -> Identite auteur
content           -> Contenu du message (TipTap JSON)
plain_text        -> Texte brut (pour recherche)
```

> **Attention** : Les messages supprimes sont en "soft delete" - le contenu reste accessible aux enseignants.

#### `friendships` - Reseau social

```
requester_id      -> Identite demandeur
addressee_id      -> Identite destinataire
status            -> pending/accepted/rejected
```

#### `user_presence` - Tracking temps reel

```
user_id           -> Identite utilisateur
status            -> online/offline
last_heartbeat    -> Derniere activite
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

> **Probleme** : Les `request_body` peuvent contenir des donnees personnelles non sanitisees.

---

## 3. Flux de donnees

### 3.1 Authentification Google OAuth

```
Client -> POST /api/google/auth/connect
       <- URL Google + cookies CSRF/PKCE (httpOnly, 10 min)

Client -> Google OAuth
       <- Consentement utilisateur

Google -> GET /api/google/auth/callback
       -> Validation CSRF
       -> Echange code -> tokens
       -> Chiffrement AES-256-GCM
       -> Stockage google_integrations
       -> Creation session Supabase
```

### 3.2 Sync Google Classroom

```
Enseignant -> POST /api/google/classroom/sync
           -> Decryptage access_token
           -> Refresh si expire
           -> GET Google Classroom API
              - /courses
              - /coursework
              - /submissions (contient emails eleves!)
           -> Stockage dans BD UbuMaths
```

> **Risque** : Les emails des eleves Google Classroom sont importes sans consentement explicite des eleves/parents.

### 3.3 Messagerie

```
Eleve -> POST /api/messages/private/send
      -> Validation sender = auth.uid()
      -> Creation private_messages
      -> Creation message_inbox (1 par destinataire)
      -> Realtime broadcast aux participants
```

### 3.4 Error logging

```
Erreur client -> POST /api/error-logs
             -> Collecte: user_id, url, stack_trace, request_body
             -> Hash signature SHA-256
             -> Stockage error_logs
             -> Deduplication error_occurrences
```

> **Probleme** : Pas de sanitization des PII dans request_body.

---

## 4. Securite existante

### Points positifs

| Mecanisme          | Implementation                 | Evaluation |
| ------------------ | ------------------------------ | ---------- |
| Chiffrement tokens | AES-256-GCM                    | Excellent  |
| Cookies            | httpOnly, secure, sameSite     | Excellent  |
| Authentication     | Google OAuth PKCE + CSRF       | Excellent  |
| JWT                | Signe, expiry 1h, refresh auto | Bon        |
| Validation inputs  | Zod sur tous endpoints         | Bon        |
| RLS Supabase       | Active sur toutes tables       | Bon        |
| Rate limiting      | Configurable (15 min window)   | Bon        |

### Variables d'environnement protegees

```
GOOGLE_TOKEN_ENCRYPTION_KEY   # Cle AES-256
SUPABASE_SERVICE_ROLE_KEY     # Cle admin Supabase
SESSION_SECRET                # Secret session
CSRF_SECRET                   # Secret CSRF
CRON_SECRET                   # Secret taches planifiees
```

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
> de la suppression par l'eleve. Le meme passage retire les pieces jointes de la messagerie restees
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

- ~~`profiles` : Conservation indefinie~~ Profils actifs conserves, donnees nettoyees apres inactivite
- ~~`student_attempts` : Conservation indefinie~~ **5 ans + user inactif 2 ans**
- ~~`student_progress` : Conservation indefinie~~ **5 ans + user inactif 2 ans**
- ~~`messages` : Conservation indefinie~~ **3 ans (HARD delete)**
- ~~`private_messages` : Soft delete uniquement~~ **3 ans (HARD delete)**
- `user_presence` : **30 jours**
- `friendships` (rejected) : **2 ans**
- `error_logs` : **30 jours** (tous ; réel `run_cleanup_expired_data`, corrigé le 2026-10-11)
- `rate_limits` : clés de limites de débit, dont des **IP** (connexion, inscription, OAuth, `error-log` ; `web-vitals` : empreinte SHA-256 de l'IP, pas l'IP en clair) et des **e-mails** (connexion, reset) ; ligne gardée le temps de sa fenêtre (≤ 24 h), purgée chaque jour par `run_cleanup_all` (job `cleanup-all`, 2 h). Lue et écrite par `service_role` seul.

> **Amelioration 2026-01-15** : Implementation de la politique de retention via pg_cron. Job hebdomadaire `rgpd-retention-cleanup` (dimanche 03:00 UTC) nettoie automatiquement les donnees expirees. Audit complet dans `background_job_runs` avec compteurs par table pour preuve de conformite. Messages en HARD delete (pas soft delete) conformement a l'Art. 17.

---

### 5.2 ~~CRITIQUE - Pas de droit a l'oubli~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 17 - Droit a l'effacement

**Situation actuelle** :

- ~~Aucune API pour supprimer un compte utilisateur~~ **API implementee** (`DELETE /api/account/delete`)
- ~~Aucune interface utilisateur pour demander la suppression~~ **UI implementee** (menu utilisateur)
- ~~Soft deletes sur les messages (contenu reste accessible)~~ **Hard delete avec anonymisation des audits**

> **Amelioration 2026-01-15** : Implementation complete de la suppression de compte conforme RGPD Art. 17. Comprend : API avec rate limiting (1/24h), table d'audit, fonction SQL d'anonymisation, et interface utilisateur avec confirmation en deux etapes. Accessible via le menu utilisateur dans le dashboard.

> ⚠️ **Correction 2026-10-10** : la suppression **échouait pour tout le monde** depuis la refonte
> des tables (la fonction écrivait dans des tables disparues et passait à NULL des colonnes
> obligatoires ; mesuré en prod, aucune tentative jamais enregistrée). Réparée par la migration
> `20261014100000_suppression_compte_art17`, prouvée par
> `tests/integration/suppression-compte-art17.test.ts`. Ce qui part, ce qui reste : §7.2.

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
> - **Detection automatique** : Eleves en 6eme-2nde (grades '6','5','4','3','2') necessitent consentement
> - **Mode lecture seule** : Sans consentement, eleves peuvent consulter mais pas soumettre/jouer/acheter
> - **Periode de grace** : 30 jours pour les eleves existants
> - **Workflow enseignant** : Dashboard `/dashboard/teacher/consent` pour gerer les emails parents
> - **Verification par email** : Token unique, expiration 7 jours, limite 5 emails/eleve
> - **Page de consentement** : `/consent/[token]` publique pour parents (sans authentification)
> - **Audit** : IP et user-agent enregistres lors du consentement
>
> **Tables creees** : `parental_consents` avec RLS
> **Champs ajoutes** : `profiles.consent_required`, `profiles.consent_granted_at`, `profiles.consent_grace_period_ends` > **Fonctions SQL** : `get_consent_info()`, `grant_parental_consent()` (SECURITY DEFINER)

---

### 5.4 ~~CRITIQUE - Pas de politique de confidentialite~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 13-14 - Droit a l'information

**Situation actuelle** :

- ~~Aucun document de politique de confidentialite~~ **Cree** (`/legal/confidentialite`)
- ~~Aucunes mentions legales~~ **Cree** (`/legal/mentions-legales`)
- ~~Aucunes CGU~~ **Cree** (`/legal/cgu`)
- Aucun bandeau de consentement cookies (a implementer si cookies non-essentiels)

> **Amelioration 2026-01-15** : Creation de la documentation legale complete accessible via le footer : Politique de Confidentialite (Art. 13-14), Conditions Generales d'Utilisation, et Mentions Legales. Documents sources dans docs/legal/ (supprimé ; pages publiques aujourd'hui dans `src/routes/(public)/legal/`).

---

### 5.5 ~~IMPORTANT - Pas d'export de donnees~~ **CORRIGE** (2026-01-15)

**Article RGPD** : Art. 20 - Droit a la portabilite

**Situation actuelle** :

- ~~Aucune API pour exporter ses donnees~~ **API implementee** (`GET /api/account/export`)
- ~~Interface utilisateur a implementer~~ **UI implementee** (menu utilisateur > "Exporter mes donnees")

> **Amelioration 2026-01-15** : Implementation complete de l'export de donnees conforme RGPD Art. 20. L'endpoint exporte toutes les donnees personnelles en JSON structure : profil, donnees pedagogiques (tentatives, progression, soumissions, flashcards), communications (messages, notifications), donnees sociales (amities), gaming, recompenses, et appartenance aux classes. Rate limiting (1/heure), headers de telechargement, et exclusion des tokens OAuth sensibles. UI accessible via le menu utilisateur dans le dashboard.

---

### 5.6 ~~IMPORTANT - Pas d'audit trail~~ **CORRIGE** (2026-01-16)

**Bonne pratique RGPD** : Art. 5(2) - Principe de responsabilite

**Situation actuelle** :

- ~~Aucun logging des acces aux donnees sensibles~~ **CORRIGE** : Table `audit_logs` avec triggers
- ~~Aucun logging des modifications de donnees pedagogiques~~ **CORRIGE** : Triggers sur `exercise_completions`, `student_exercise_mastery`
- "Qui a accede aux donnees de mon enfant ?" — **reponse partielle seulement** (realigne le
  2026-10-11, decision de David, constat C9) : `audit_logs` trace les **modifications** (pas les
  lectures), conservees **60 jours** ; il n'existe pas de role parent dans l'application. Un parent
  adresse sa demande au professeur, qui extrait les modifications des 60 derniers jours. Les acces
  en lecture ne sont pas journalises.

> **Amelioration 2026-01-16** : Implementation complete de l'audit trail RGPD via migration `supabase/migrations_archive/20260116100000_create_audit_trail.sql`. Comprend :
>
> - **Table `audit_logs`** : Capture user_id, action, table_name, record_id, old/new values, timestamps
> - **Triggers automatiques** : Sur `profiles`, `student_attempts`, `student_progress`
> - **RLS granulaire** : Admins voient tout, users voient leurs propres logs, enseignants voient logs de leurs eleves
> - **Fonction de retention** : `cleanup_old_audit_logs(days)` pour nettoyage (defaut 2 ans)
> - **Documentation** : `docs/systeme/conformite/audit-trail.md`

---

### 5.7 ~~IMPORTANT - Pas de DPA avec sous-traitants~~ **DOCUMENTE** (2026-01-16)

**Article RGPD** : Art. 28 - Sous-traitant

**Sous-traitants identifies et documentes** :

- Google (OAuth, Classroom, Drive, Gmail) - DPA disponible
- Supabase (hebergement, BDD) - DPA disponible, region UE
- Groq (LLM API) - A verifier
- Vercel (deploiement) - DPA disponible
- Sentry (monitoring) - Optionnel, non utilise

> **Amelioration 2026-01-16** : Creation du registre des sous-traitants `docs/systeme/conformite/registre-sous-traitants.md` conformement a l'Art. 28. Documente tous les sous-traitants, leurs DPAs, les donnees traitees, et les mecanismes de transfert hors UE (SCCs).
>
> **Actions restantes** :
>
> - Conserver copies signees des DPAs
> - Verifier politique zero-retention de Groq
> - Configurer regions UE pour Vercel si possible

---

### 5.8 ~~MOYEN - Scopes Google trop larges~~ **CORRIGE** (2026-01-16)

**Article RGPD** : Art. 5(1)(c) - Minimisation des donnees

**Situation actuelle** :

- Scope `gmail.send` conserve pour emails de bienvenue aux eleves (emails scolaires)
- Emails de consentement parental envoyes via Brevo (emails personnels parents)

> **Amelioration 2026-01-16** : Strategie hybride pour l'envoi d'emails.
>
> - **Brevo** (service francais RGPD natif) pour emails consentement parental
>   - Variables : `BREVO_API_KEY`, `BREVO_SENDER_EMAIL`, `BREVO_SENDER_NAME`
>   - Implementation : `src/lib/server/email/brevo.ts`
> - **Gmail API** (scope `gmail.send`) pour emails bienvenue eleves
>   - Necessaire car emails scolaires (@ecole.fr) bloquent expediteurs externes
>   - Email envoye depuis le compte du professeur (meilleure delivrabilite)
>
> **2026-10-21** : un enfant inscrit par son parent n'a pas d'adresse ; son compte porte une
> adresse fictive `@eleves.chiph.re`. `sendEmail` refuse ce domaine : rien ne part vers l'enfant,
> tout passe par l'adresse du parent ([auth.md](../auth.md#le-domaine-fictif-eleveschiphre)).
> Le parent qui inscrit son enfant (`/auth/register/parent`) reçoit **un seul** courriel Brevo
> (`sendChildRegistrationEmail`) : identifiant de l'enfant + lien de consentement. Minimisation :
> prénom seul ; l'adresse du parent n'est stockée que dans `parental_consents` (lue par le prof et
> l'admin) ; le parent n'a pas de compte.
> Avant le clic du parent, le compte de l'enfant est en **lecture seule** (pas de délai de grâce).
> **Risque résiduel accepté** (audit 2026-10-21, F4) : l'adresse du « parent » n'est vérifiée que
> par le clic ; un adolescent qui saisit sa propre seconde adresse se donne le consentement — même
> limite que l'inscription de l'élève seul. En 1re/Tle, le clic est une confirmation d'adresse
> enregistrée dans `parental_consents` comme un accord (`granted`) : décision de David.
> **2026-11-25, cours particuliers** : l'admin peut inviter un élève de moins de 15 ans ; le parent
> reçoit un courriel Brevo (`sendPrivateLessonInvitationEmail`) avec un lien de 7 jours. La page
> du lien (`/auth/register/invitation/[token]`) crée le compte et recueille CGU et consentement en
> une fois (même preuve que `/consent/[token]` : IP et navigateur de la requête, par
> `grant_parental_consent`) ; un second courriel Brevo (`sendPrivateLessonWelcomeEmail`) redit
> l'identifiant au parent. Prénom et adresse du parent sont gardés dans `private_lesson_invitations`,
> effacés 30 jours après la fin de l'invitation (cron quotidien) ; la politique de confidentialité
> le dit depuis sa v1.5 (2026-11-25, décision 9 de David). Le jeton du lien ne sort pas : pas de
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

---

### 5.9 ~~MOYEN - Error logs avec PII~~ **TRAITE** (verifie le 2026-10-13)

`logError` (`src/lib/server/errorMonitoring.ts`, `sanitizeErrorData`) assainit avant ecriture :
cles sensibles (`password`, `token`, `secret`, `auth`, `session`, `cookie`, `bearer`…) remplacees
par `[REDACTED]` dans les en-tetes, le corps et le contexte ; adresses courriel masquees dans
toutes les valeurs texte, l'URL, le message et la pile. Purge a 30 jours.

Mesure en prod (2026-10-13, lecture seule) : 934 lignes, `request_body` jamais renseigne (0),
aucune adresse courriel dans un corps, une seule URL a parametre (recherche du glossaire), plus
ancienne ligne au 2026-09-11 (purge effective). Restent, assumes : `user_id` (pseudonyme,
necessaire au diagnostic) et les identifiants techniques dans les chemins d'URL.

---

## 6. Plan d'action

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

---

## 7. Implementation technique

### 7.1 Politique de retention

**Implementation** : `supabase/migrations_archive/20260115100000_pg_cron_rgpd_retention_cleanup.sql`

```sql
-- Fonction principale de nettoyage RGPD (implementee)
CREATE OR REPLACE FUNCTION public.run_cleanup_expired_data()
RETURNS void
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $$
DECLARE
    v_run_id UUID;
    -- Compteurs pour audit trail
    v_error_logs_deleted INTEGER := 0;
    v_presence_deleted INTEGER := 0;
    v_friendships_deleted INTEGER := 0;
    v_messages_deleted INTEGER := 0;
    v_private_messages_deleted INTEGER := 0;
    v_attempts_deleted INTEGER := 0;
    v_progress_deleted INTEGER := 0;
BEGIN
    v_run_id := start_job_run('retention_cleanup', jsonb_build_object(
        'retention_periods', jsonb_build_object(
            'error_logs_days', 90,
            'presence_days', 30,
            'friendships_years', 2,
            'messages_years', 3,
            'pedagogical_years', 5,
            'inactive_threshold_years', 2
        )
    ));

    -- 1. Error logs (historique : 90 jours ; réel aujourd'hui : 30 jours, tous)
    -- 2. User presence (30 jours)
    -- 3. Friendships rejected (2 ans)
    -- 4. Messages chat (3 ans) - HARD delete
    -- 5. Private messages (3 ans) - CASCADE inbox/attachments
    -- 6. Student attempts (5 ans + user inactif 2 ans)
    -- 7. Student progress (5 ans + user inactif 2 ans)

    -- Complete job avec metadata audit
    PERFORM complete_job_run(v_run_id, 'success', NULL, jsonb_build_object(
        'total_deleted', v_total_deleted,
        'rgpd_compliance', 'Art. 5(1)(e) - Storage limitation'
    ));
END;
$$;

-- Job pg_cron schedule (dimanche 03:00 UTC)
-- Nom: 'rgpd-retention-cleanup'
-- Cron: '0 3 * * 0'
```

**Verification** :

```sql
-- Voir le job schedule
SELECT * FROM cron.job WHERE jobname = 'rgpd-retention-cleanup';

-- Voir les resultats
SELECT job_name, status, metadata FROM background_job_runs
WHERE job_name = 'retention_cleanup' ORDER BY started_at DESC LIMIT 1;
```

### 7.2 Droit a l'oubli

> Réécrit le 2026-10-10 contre le code (migration `20261014100000_suppression_compte_art17`).

**Implementation** : `src/routes/api/account/delete/+server.ts` → RPC `delete_user_account(p_user_id)`
(service_role seul) → `auth.admin.deleteUser`, dont la cascade sur `profiles` emporte le reste.

- **Comptes élèves seulement** : un prof ou un admin reçoit 403 (le bouton n'est affiché qu'aux
  élèves, page profil). En mono-prof, la cascade d'un prof emporterait classes et travaux de tous
  les élèves ; ces comptes se ferment à la main. La fonction refuse aussi tout rôle non élève.
- **Confirmation** : saisie de `SUPPRIMER MON COMPTE` (`src/lib/server/validation/account.ts`).
- **Limite** : 1 demande / 24 h (limiteur en base, partagé par toutes les instances).
- **Audit** : `account_deletion_audit` (hash SHA-256 de l'e-mail, IP, navigateur, statut) ;
  `user_id` passé à NULL une fois la suppression terminée.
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
  lui est rendu (`messages/<son message>/…`, aucun segment `..`) : sinon il ferait retirer le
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
- **`audit_logs` garde des copies du profil** (`new_values` des INSERT/UPDATE sur `profiles` : e-mail,
  nom, prénom) sous `record_id` = l'identifiant de l'élève, sans clé étrangère, jusqu'à la purge ;
- `account_deletion_audit` : hash SHA-256 **sans sel** de l'e-mail, IP, navigateur, sans durée de
  conservation.

### 7.3 Export de donnees

**Implementation** : `src/routes/api/account/export/+server.ts`

Fonctionnalites implementees :

- **Rate limiting** : 1 export par heure par utilisateur
- **Format** : JSON structure avec categories
- **Headers** : Content-Disposition pour telechargement automatique
- **Securite** : Exclusion des tokens OAuth sensibles

**Categories exportees** (format `1.4`, reecrit le 2026-10-11 contre le code — C12) :

| Categorie        | Tables                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `profile`        | `profiles` (identite, niveau, gidouilles, **consentement parental**, **declaration d'age**, avatar porté `worn_avatar` et photo Google `google_avatar_url` depuis le 2026-11-11)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `evaluation`     | `student_point_state`, `student_competence_level`, `skill_attempts` (lieu, durées, graine, réponse tapée et verdict par case depuis le 2026-11-11, ADR 0038 ; « répondu en QCM » depuis le 2026-11-22), `student_observable_state`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `activite`       | `exercise_completions`, `student_exercise_mastery`, `srs_decks`, `test_sessions` (+ reponses)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `communications` | `messages`, `private_messages`, `notifications`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `social`         | `friendships`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `gaming`         | `game_players`, `student_mathoux` (sieste `asleep` comprise depuis le 2026-10-21, décoration portée `decoration` depuis le 2026-10-24, collier porté `collar` depuis le 2026-10-25, lunettes `glasses` et chapeau `hat` portés depuis le 2026-10-26), `student_mathou_decorations` (décorations, colliers, lunettes et chapeaux achetés, sous `mathou_decorations`, 2026-10-24) et `student_buddies` (**ajoutées le 2026-10-18** ; dates `chosen_at` et `choice_reminder_dismissed_at` depuis le 2026-12-08) ; `student_avatars` (avatars achetés, sous `avatars`, 2026-11-11) ; `student_last_visits` (`dernier_passage`, `retour_a_feter`, 2026-10-22) ; La Descente de la Vistule sous `descente` : `student_beasts` (Bêtes et carnet, lues par pages) et `student_combat_moves` (coups gagnés), 2026-11-18 |
| `rewards`        | `reward_events`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `classes`        | `class_members`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `tuteur`         | `tutor_conversations` + `tutor_messages` (**ajoute le 2026-10-11**)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

**Metadata incluses** :

```json
{
	"_metadata": {
		"exported_at": "ISO timestamp",
		"user_id": "UUID",
		"format_version": "1.4",
		"gdpr_article": "Article 20 - Droit a la portabilite"
	}
}
```

**UI** : Menu utilisateur > "Exporter mes donnees"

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
    consent_token UUID UNIQUE DEFAULT gen_random_uuid(),
    expires_at TIMESTAMPTZ DEFAULT (NOW() + INTERVAL '7 days'),
    consent_given_at TIMESTAMPTZ,
    consent_ip INET,
    consent_user_agent TEXT,
    email_count INTEGER DEFAULT 0, -- Max 5 emails par eleve
    last_email_sent_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Fonctions SECURITY DEFINER pour acces anonyme des parents
CREATE FUNCTION get_consent_info(p_token UUID)
RETURNS TABLE(student_name TEXT, grade TEXT, school_name TEXT, teacher_name TEXT, status TEXT);

CREATE FUNCTION grant_parental_consent(p_token UUID, p_ip INET, p_user_agent TEXT)
RETURNS BOOLEAN;
```

#### Fichiers implementes

| Fichier                                                         | Description                                                                         |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `src/lib/utils/consent.ts`                                      | Utilitaires: `requiresParentalConsent()`, `hasValidConsent()`, `getConsentStatus()` |
| `src/lib/server/middleware/consent.ts`                          | Middleware: `requireConsent()` pour endpoints API                                   |
| `src/routes/(public)/consent/[token]/+page.svelte`              | Page publique de consentement parent                                                |
| `src/routes/(protected)/dashboard/teacher/consent/+page.svelte` | Dashboard enseignant                                                                |
| `src/routes/api/consent/send-email/+server.ts`                  | API envoi email via Gmail                                                           |
| `src/lib/email-templates/parental-consent.ts`                   | Template email HTML/texte                                                           |
| `src/lib/components/ConsentBanner.svelte`                       | Banniere d'avertissement eleve                                                      |
| `src/lib/components/ConsentButton.svelte`                       | Bouton desactive si pas de consentement                                             |
| `src/lib/stores/consent.svelte.ts`                              | Store client-side pour etat consentement                                            |

#### Endpoints proteges par `requireConsent()`

- `/api/exercises/[id]/complete` - Soumission exercices
- `/api/student/chapters/[id]/quiz/submit` - Soumission quiz
- `/api/python-exercises/[id]/submit` - Exercices Python
- `/api/riddles/[id]/submit` - Enigmes
- `/api/srs/review/submit` - Flashcards
- `/api/chat` - Messages IA
- `/api/messages/send` - Messagerie
- `/api/games/2048/scores` - Scores jeux
- `/api/games/minesweeper/start` - Demarrage jeux
- `/api/vip-cards/*` - Cartes VIP (achat, utilisation)
- `/api/rewards/draw-vip-cards` - Tirage cartes
- `/api/marketplace/trades` - Marketplace

#### Workflow

```
1. Enseignant importe eleves (CSV ou manuel)
   ↓
2. Systeme detecte grade ∈ ['6','5','4','3','2'] → consent_required = TRUE
   ↓
3. Eleve se connecte → Mode lecture seule + banniere d'avertissement
   ↓
4. Enseignant va sur /dashboard/teacher/consent
   ↓
5. Enseignant ajoute email parent + envoie demande
   ↓
6. Parent recoit email avec lien /consent/[token]
   ↓
7. Parent clique "J'autorise" → consent_granted_at = NOW()
   ↓
8. Eleve a acces complet
```

### 7.5 Audit trail

```sql
-- Migration: add_audit_trail.sql

CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES auth.users(id),
    action TEXT NOT NULL,
    table_name TEXT NOT NULL,
    record_id UUID,
    old_values JSONB,
    new_values JSONB,
    ip_address TEXT,
    user_agent TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Index pour recherche
CREATE INDEX idx_audit_logs_user ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_table ON audit_logs(table_name);
CREATE INDEX idx_audit_logs_created ON audit_logs(created_at);

-- Fonction trigger generique
CREATE OR REPLACE FUNCTION audit_trigger_func()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO audit_logs (
        user_id,
        action,
        table_name,
        record_id,
        old_values,
        new_values
    ) VALUES (
        auth.uid(),
        TG_OP,
        TG_TABLE_NAME,
        COALESCE(NEW.id, OLD.id),
        CASE WHEN TG_OP IN ('UPDATE', 'DELETE') THEN to_jsonb(OLD) END,
        CASE WHEN TG_OP IN ('INSERT', 'UPDATE') THEN to_jsonb(NEW) END
    );
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Appliquer sur tables sensibles
CREATE TRIGGER audit_profiles
AFTER INSERT OR UPDATE OR DELETE ON profiles
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_student_attempts
AFTER INSERT OR UPDATE OR DELETE ON student_attempts
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_student_progress
AFTER INSERT OR UPDATE OR DELETE ON student_progress
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();
```

---

## 8. Documents legaux a creer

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

---

## 9. Checklist de conformite

### Avant mise en production

- [x] Politique de confidentialite publiee et accessible (v1.2)
- [x] CGU publiees et acceptees lors de l'inscription (v1.2)
- [x] Mentions legales publiees (v1.2)
- [x] Mecanisme de consentement parental operationnel (v1.8)
- [x] API de suppression de compte fonctionnelle (v1.3)
- [x] API d'export de donnees fonctionnelle (v1.4)

### Obligations continues

- [x] Registre des traitements a jour (v1.11 - registre-traitements.md)
- [x] DPA documentes avec sous-traitants (v1.10 - registre-sous-traitants.md)
- [x] Jobs de cleanup automatiques actifs (v1.5 - pg_cron rgpd-retention-cleanup)
- [x] Audit trail operationnel (v1.9 - audit_logs avec triggers)
- [ ] Formation des equipes (sensibilisation RGPD)

### En cas de violation de donnees (Art. 33-34)

1. **Notification CNIL** : 72h maximum
2. **Notification utilisateurs** : Si risque eleve pour droits
3. **Documentation** : Registre des violations
4. **Mesures correctives** : Rapport d'incident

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

---

**Document genere le** : 2026-01-16
**Prochaine revue** : 2026-04-16 (trimestrielle)
