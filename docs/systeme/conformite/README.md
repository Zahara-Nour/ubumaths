---
rubrique: rgpd
couvre:
  - 'src/routes/api/account/**'
  - 'src/routes/api/consent/**'
  - 'src/routes/(public)/legal/**'
verifie: 2026-12-08
---

# La conformité au droit

Dossier central de la **conformité réglementaire** d'UbuMaths (RGPD, ePrivacy/cookies, LCEN, DSA).
Il rassemble la documentation existante **et** confronte l'audit RGPD historique au **code actuel**.

> ⚠️ **Statut de ce dossier** : l'audit RGPD de référence (`rgpd.md`) date du **2026-01-16** (v1.12,
> « CONFORME 9/10 »). L'implémentation est **toujours en place**, mais **~5 mois de commits** l'ont
> fait dériver. Ce README est la **source de vérité courante** ; les autres fichiers sont datés.
>
> Revérifiée en entier le 2026-12-08 (`verifie:`) contre le code et les migrations (pg_cron, triggers
> et policies lus en prod, en lecture seule).

---

## En clair

### Ce que ça fait

Cette page est l'**entrée du dossier « Conformité »** : les documents que la loi demande à
Chiphre (protection des données des élèves, cookies, mentions du site) et un **bilan** qui compare
ce que l'audit de janvier 2026 promettait avec ce que fait l'appli aujourd'hui. Ce n'est pas un
écran de l'appli : la version pour les familles, ce sont les pages publiques du site (mentions
légales, politique de confidentialité, conditions d'utilisation).

Les documents du dossier :

- **le registre des traitements** : tout ce que l'appli fait avec des données personnelles, à
  montrer à la CNIL ;
- **le registre des sous-traitants** : les entreprises qui traitent ces données pour Chiphre
  (hébergeurs, envoi des courriels, intelligence artificielle) ;
- **l'analyse d'impact** sur la vie privée des élèves, encore en brouillon ;
- **l'audit de janvier 2026**, gardé comme historique : l'état du jour, c'est cette page ;
- **l'accord des parents** : comment il est demandé et ce qui se passe sans lui ;
- **les journaux de la base** : récompenses, modération, erreurs, écritures ;
- **la marche à suivre en cas de fuite de données**, en brouillon.

**Le bilan** : ce qui a été construit en janvier **tient toujours** : l'élève peut supprimer son
compte et télécharger ses données, les parents donnent leur accord, les vieilles données
s'effacent seules, les modifications laissent une trace, et l'appli ne demande plus le genre.
Depuis :

- la base de données est **à Paris** depuis le 2026-06-15 (elle était aux États-Unis) ;
- les erreurs enregistrées ne contiennent plus ni mot de passe ni adresse e-mail ;
- **trois trous** ont été trouvés et refermés : le téléchargement des données sortait vide
  l'historique des exercices, la maîtrise et les devoirs (réparé le 2026-06-15, puis complété :
  évaluations, Mathoux, Palotin, avatars, Descente) ; la suppression de compte échouait pour tout
  le monde (mesuré le 2026-10-10, réparée le 2026-10-14) ; plus rien n'effaçait le travail des
  élèves partis (depuis le 2026-10-11, un compte élève sans connexion depuis **5 ans** est effacé
  chaque dimanche) ;
- l'**accord des parents** est demandé à **tout niveau sauf la Première et la Terminale**, et **à tout âge en cours particulier** ; sans
  lui, l'élève a 30 jours, puis passe en lecture seule.

Le bilan détaille, sujet par sujet, les durées de conservation (erreurs 30 jours, journal des
écritures 60 jours, messages 3 ans…), la suppression du compte, le téléchargement des données,
l'accord des parents, les journaux, les erreurs et les prestataires.

### Comment s'en servir

- **David** : commencer ici pour savoir où en est la conformité, puis ouvrir le document du
  sujet. Les gestes qui n'attendent que lui : remplir l'identité de Chiphre sur les pages légales,
  finir et signer l'analyse d'impact, relire la marche à suivre en cas de fuite, ranger les
  preuves des contrats, confirmer les engagements de l'intelligence artificielle.
- **Claude** : un défaut de conformité s'inscrit au **registre des écarts**, jamais ici ; ce bilan
  se met à jour quand le code touche à la suppression de compte, au téléchargement des données, à
  l'accord des parents ou aux pages légales (la garde de la doc le rappelle).
- **Élève** : supprimer son compte ou télécharger ses données depuis la partie « Compte » de son
  profil.
- **Prof, parent** : les pages publiques du site ; le parent n'a pas de compte.

### Les décisions et pourquoi

- **Comparer plutôt que réécrire** (2026-06-15) : l'audit de janvier reste tel quel, daté ; cette
  page dit ce qui a changé depuis, et c'est elle qui fait foi.
- **La base de données décide qui doit l'accord des parents** (2026-10-10) : une seule règle,
  tout niveau sauf Première et Terminale, que le code suit et qu'un test compare.
- **30 jours glissants pour l'accord** (2026-11-03) : comptés à la création du compte ou au
  passage dans un niveau concerné, au lieu d'une date fixe pour tous.
- **La suppression de compte réservée aux élèves** (2026-10-10), avec leurs messages et leurs
  récompenses.
- **Des journaux courts** (2026-05-24) : écritures gardées 60 jours au lieu de 2 ans, erreurs 30
  jours.

### Ce qu'on pourrait améliorer

- **Les pages légales** affichent encore « [À COMPLÉTER] » à la place de l'identité de Chiphre
  (T14).
- **L'analyse d'impact** est en brouillon et ne couvre ni le carnet de liaison ni les cours
  particuliers (T15, T49) ; la marche à suivre en cas de fuite attend la relecture de David.
- **L'intelligence artificielle** : contrat et promesse de ne rien garder à confirmer (T13).
- **Des restes rares, corrigés le 2026-12-21** (L217 à L220, en ligne au prochain déploiement) :
  une suppression de compte en échec est reprise quand le compte n'existe plus, et perd IP et
  navigateur au bout d'un an ; le journal des écritures est vidé une seconde fois après
  l'effacement du compte ; le nettoyage de chaque nuit se dit « partiel » quand une partie
  seulement a marché.
- **Des adresses secrètes qui fuient** : celles des cours et cahiers partagés par lien partent en
  clair vers la mesure d'audience (L215), et le détail technique d'une erreur n'est pas nettoyé
  (L214).
- **Ce bilan est long** : il mêle l'historique des réparations et l'état du jour ; il gagnerait à
  ne garder que l'état du jour.

---

## Index du dossier

Tous revérifiés contre le code le 2026-12-08 (`verifie:`).

| Fichier                      | Contenu                                          | État                                    |
| ---------------------------- | ------------------------------------------------ | --------------------------------------- |
| `README.md` (ce fichier)     | Index + **rapport de confrontation** code actuel | **à jour** (source de vérité courante)  |
| `registre-traitements.md`    | Registre des traitements (Art. 30)               | v1.7 (2026-12-23), en-tête à compléter  |
| `aipd-dpia.md`               | Analyse d'impact (Art. 35)                       | brouillon v0.5 (2026-11-03)             |
| `rgpd.md`                    | Audit RGPD maître (historique)                   | v1.12 (2026-01-16) — **historique**     |
| `registre-sous-traitants.md` | Sous-traitants & DPA (Art. 28)                   | v1.6 (2026-12-19)                       |
| `consentement-parental.md`   | Doc d'implémentation consentement (Art. 8)       | à jour                                  |
| `audit-trail.md`             | Journaux de la base (audit trail)                | à jour                                  |
| `violation-de-donnees.md`    | Procédure de violation de données (Art. 33-34)   | brouillon (2026-11-03), à valider (T15) |

**Pages publiques liées** : `src/routes/(public)/legal/{mentions-legales,confidentialite,cgu}/+page.svelte`.

_Vérifié le 2026-12-08._

---

## Synthèse : où en est la conformité ?

La base RGPD construite en janvier 2026 **tient toujours** : droit à l'effacement, export,
consentement parental (Art. 8), rétention automatisée, audit trail, minimisation (champ `gender`
supprimé) — **tout est encore dans le code**. Trois évolutions majeures depuis :

1. ✅ **Hébergement migré US → UE (eu-west-3, Paris)** le 2026-06-15 → fin du transfert hors UE pour la BDD.
2. ✅ **Lacune « error logs PII » fermée** : `sanitizeErrorData()` masque secrets/emails avant insertion.
3. ✅ **Deux régressions de rétention/export** sur les données pédagogiques, refermées (§ 1 et § 3).

**Verdict** : conformité globale **maintenue** ; les deux trous de rétention et d'export sont
refermés ; le registre des sous-traitants liste désormais Groq et HuggingFace (CCT / zero-retention
de Groq encore ouverts) ; des **docs datées** restent à rafraîchir.

_Vérifié le 2026-12-08._

---

## Rapport de confrontation — doc janvier 2026 vs code actuel

### 1. Rétention des données (`run_cleanup_expired_data()`, cron `rgpd-retention-cleanup`, dim. 03:00 UTC)

| Donnée                                       | Doc janv.             | **Code actuel**                                    | Drift                                                                                    |
| -------------------------------------------- | --------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| error_logs                                   | 90 j (resolved)       | **30 j (tous)**                                    | modifié (24/05)                                                                          |
| user_presence                                | 30 j                  | 30 j                                               | ✓                                                                                        |
| friendships (rejected)                       | 2 ans                 | 2 ans                                              | ✓                                                                                        |
| messages                                     | 3 ans (hard delete)   | 3 ans                                              | ✓                                                                                        |
| private_messages                             | 3 ans                 | 3 ans                                              | ✓                                                                                        |
| audit_logs                                   | —                     | **60 j**                                           | ajouté (24/05)                                                                           |
| error_occurrences                            | —                     | **30 j**                                           | ajouté                                                                                   |
| background_job_runs                          | —                     | **7 j**                                            | ajouté                                                                                   |
| **student_attempts / student_progress**      | 5 ans + inactif 2 ans | **🔴 RETIRÉS**                                     | tables « mortes », cleanup supprimé (24/05)                                              |
| skill_attempts : réponse et verdict par case | —                     | **avant le 1er août de l'année scolaire en cours** | ajouté (L6, 2026-11-11, `purge_trace_answers`)                                           |
| private_lesson_invitations                   | —                     | **30 j après la fin** (utilisée, annulée, expirée) | ajouté (2026-11-25, cron `invitations-cours-particulier`) ; écrit dans la politique v1.5 |

> **Trou n°1 (historique) — rétention pédagogique non appliquée** : après le retrait des tables
> mortes, le cron ne purgeait plus aucune donnée pédagogique, alors que la
> [politique de confidentialité §7](<../../../src/routes/(public)/legal/confidentialite>) promet
> « 5 ans sans activité ».
>
> ✅ **Refermé le 2026-10-11 par C11** : `run_retention_c11()`,
> appelée en tête de `run_cleanup_expired_data()`, supprime chaque dimanche les comptes élèves sans
> activité depuis 5 ans (connexion, session rafraîchie ou présence ; comptes de test exclus) par
> `delete_user_account` puis `auth.users` : `exercise_completions` et `exercise_assignments` effacées
> par la fonction, le reste de la pédagogie (`student_exercise_mastery`, `skill_attempts`…) par
> cascade. Prod (lecture seule, 2026-12-05) : cron `rgpd-retention-cleanup` actif, dernier passage
> réussi, 0 compte concerné (plus ancien profil élève : 2025-10-11). Détail : [rgpd.md](rgpd.md).
> Test : `tests/integration/conservation-c11.test.ts`.

_Vérifié le 2026-12-08._

### 2. Droit à l'effacement (Art. 17)

| Élément       | Doc janv.                        | **Code actuel**                                                        | Drift         |
| ------------- | -------------------------------- | ---------------------------------------------------------------------- | ------------- |
| Endpoint      | `DELETE /api/account/delete`     | identique, + `DELETE /api/admin/users/[id]/delete` (admin, 2026-11-25) | ✓             |
| RPC SQL       | `delete_user_account_rgpd(uuid)` | **`delete_user_account(p_user_id)`**                                   | nom différent |
| Table d'audit | `account_deletion_requests`      | **`account_deletion_audit`**                                           | nom différent |
| Rate limit    | —                                | 1 / 24 h                                                               | ✓ (ajouté)    |

> 🔴 **Ce tableau disait « fonctionnel » : c'était faux.** Mesuré en prod le 2026-10-10 : la
> fonction écrivait dans des tables disparues → 500 pour tout le monde, aucune suppression jamais
> aboutie. ✅ **Réparée** (migration `20261014100000_suppression_compte_art17`, élèves seulement,
> messages et économie supprimés) : détail dans [rgpd.md §7.2](rgpd.md#72-droit-a-loubli).
> Fichiers du storage : retirés par la route, et repris chaque dimanche par
> `/api/cron/deleted-account-files` tant que `account_deletion_audit.storage_removed_at` est nul
> (purge C11 comprise, 2026-10-13). Lignes d'`audit_logs` de l'élève vidées de leurs valeurs, IP et
> navigateur (D50), une seconde fois après l'effacement du compte (L218) ; `account_deletion_audit`
> purgée à 1 an, sauf fichiers encore à retirer (D51), qui perdent alors IP et navigateur (L217). Une suppression
> réussie n'y laisse ni IP, ni navigateur, ni nom de fichier, et un accord parental donné laisse une
> preuve d'un an dans `parental_consent_proofs` (2026-12-26).

_Vérifié le 2026-12-08._

### 3. Portabilité (Art. 20)

Endpoint `GET /api/account/export` présent. **Bug CONFIRMÉ** (vérifié dans `src/lib/types/database.ts`) :
il requête `student_attempts` (l. 64), `student_progress` (l. 74) et `assignment_submissions` (l. 82)
— **3 tables qui n'existent plus** dans le schéma actuel. Comme le code fait `result.data || []`,
l'export ne plante pas mais renvoie ces catégories **systématiquement vides**.

> 🔴 **Trou n°2 — export pédagogique vide (confirmé).** Les catégories `learning.attempts`,
> `learning.progress` et `learning.submissions` sont **toujours `[]`** → l'**historique d'exercices,
> la maîtrise et les devoirs de l'élève sont absents** de l'export de portabilité (seul
> `learning.flashcards` était censé marcher, mais `srs_cards` était **aussi cassé**).
>
> ✅ **CORRIGÉ (2026-06-15).** L'export requête désormais `exercise_completions`,
> `student_exercise_mastery` et `srs_decks` (decks possédés par l'élève), colonnes réalignées. La
> correction a révélé que **`private_messages`, `notifications` et `game_players` étaient AUSSI
> cassés** (colonnes/filtres obsolètes) → corrigés également. `format_version` → `1.1`. Garde de
> non-régression dans `src/routes/api/account/export/__tests__/export.test.ts` (assert les tables
> réelles, **interdit** les tables mortes).
>
> 🔎 **Complété (2ᵉ passe).** L'export restait à côté de l'essentiel : **aucune évaluation
> référentielle**. Ajout d'une section **`evaluation`** — référentiel de **connaissances** (famille A,
> `student_point_state`), référentiel de **compétences** (famille B, `student_competence_level`),
> tentatives (`skill_attempts`) et indicateurs observables (`student_observable_state`). L'activité
> exercices (`exercise_completions`/`student_exercise_mastery`/`srs_decks`) passe dans une section
> **`activite`** distincte. `format_version` → `1.2`.
>
> ➕ **2026-10-18.** La section **`gaming`** exporte aussi la mémoire des Mathoux
> (`student_mathoux`, meilleur stade et étoiles par notion) et le Palotin de l'élève
> (`student_buddies`, décision de David ; Palotin tiré ou choisi et bandeau fermé, `chosen_at` et
> `choice_reminder_dismissed_at`, depuis le 2026-12-08) ; une lecture en échec rend 500, jamais un export
> incomplet. `format_version` inchangé (`1.4`). Tableau des catégories : [rgpd.md § 7.3](rgpd.md).
>
> ➕ **2026-11-11.** `gaming.avatars` exporte la collection de la boutique d'avatars
> (`student_avatars` : clé, prix payé, date) ; le profil exporté dit l'avatar porté
> (`worn_avatar`) et la photo Google gardée (`google_avatar_url`). Une lecture en échec rend 500.
> `format_version` inchangé (`1.4`).
>
> ➕ **2026-12-23.** `signalements` exporte les signalements « Un souci ? » de l'élève
> (`bug_reports` : phrase, page, réponse en cours, réponse de l'admin, lien d'un jour vers l'image ;
> écart T58), sans l'identité de l'admin ni le journal d'erreurs. Une lecture en échec rend 500.
> `format_version` inchangé (`1.4`).
>
> ➕ **2026-12-24.** `communications.messages_sent` contient tous les messages de chat écrits par la
> personne (écart T44) : ceux d'une conversation quittée et ceux qui sont supprimés mais encore en
> base (`deleted_at`, sans dire qui a supprimé), sans plafond. Lus au client service, filtrés sur
> l'identité de la session. Une lecture en échec rend 500. `format_version` inchangé (`1.4`).
>
> ➕ **2026-12-25.** `activite.series_donnees` et `activite.series_passages` exportent les séries données
> à l'élève (titre, échéance, consigne) et ses passages terminés (`series_assignments`,
> `series_assignment_runs`), effacés en cascade avec le compte. Une lecture en échec rend 500.
> `format_version` inchangé (`1.4`).
>
> ➕ **2026-12-24.** Toutes les listes de l'export sont lues par pages, sans plafond, et toute lecture
> en échec rend 500 (écart T61 : messages privés coupés à 500, récompenses et traces à 1 000,
> notifications à 200, pannes rendues en listes vides). `private_messages_sent` porte
> `deleted_by_sender`. Un export en échec ne consomme plus l'export de l'heure, dans la limite de
> cinq essais (écart L256). `format_version` inchangé (`1.4`).
>
> ➕ **2026-12-27.** `gaming.peages_du_jour` exporte les jours réussis aux Péages d'Empoche-les-Bains
> (`peages_daily_wins` : date, moment). Une lecture en échec rend 500. `format_version` inchangé
> (`1.4`).
>
> ➕ **2026-12-24.** `gaming.epures_du_jour` exporte les épures du jour gagnées des Épures d'Achras
> (`epures_daily_wins` : date, moment). Une lecture en échec rend 500. `format_version` inchangé
> (`1.4`).
>
> ➕ **2026-12-19.** `gaming.comptes_du_jour` exporte les Comptes du jour réussis des Comptes de
> Mère Ubu (`comptes_daily_wins` : date, moment). Une lecture en échec rend 500.
> `format_version` inchangé (`1.4`).
>
> ➕ **2026-11-18.** `gaming.descente` exporte La Descente de la Vistule : les Bêtes de l'élève
> (`student_beasts`, vivantes, reparties et vaincues, donc son carnet ; lues par pages, au-delà
> du plafond de 1 000 lignes) et ses coups gagnés (`student_combat_moves`). Une lecture en échec
> rend 500. `format_version` inchangé (`1.4`).
>
> ➕ **2026-11-22.** Les traces (`skill_attempts`) exportent aussi « répondu en QCM »
> (`answered_as_choice`, chantier `idees-format`, idée 4). `format_version` inchangé.
>
> ➕ **2026-11-11.** Les traces (`skill_attempts`) exportent aussi lieu, durées, graine, réponse
> tapée et verdict par case (ADR 0038, chantier `formes-de-serie`). `format_version` inchangé.
>
> ➕ **2026-10-22.** `gaming` exporte aussi la présence de l'élève (`student_last_visits` :
> `dernier_passage`, jour de la dernière page vue, et `retour_a_feter`, retour après une longue
> absence pas encore salué par le Palotin), lisible par le serveur seul. Décrite en
> [rgpd.md § 2.6](rgpd.md) et sur la page Confidentialité (§ 3.2 et § 7).
>
> ➕ **2026-10-24.** `gaming` exporte aussi les décorations de panse des Mathoux : la décoration
> portée (`student_mathoux.decoration`) et les achats (`student_mathou_decorations`, sous
> `mathou_decorations` : décoration, prix payé, date). Une lecture en échec rend 500.
>
> ➕ **2026-10-25.** Les colliers des Mathoux suivent : le collier porté
> (`student_mathoux.collar`) et les colliers achetés (mêmes `mathou_decorations`).
>
> ➕ **2026-10-26.** Puis les lunettes et les chapeaux : portés (`student_mathoux.glasses`,
> `.hat`) et achetés (mêmes `mathou_decorations`).

_Vérifié le 2026-12-19._

### 4. Consentement parental (Art. 8)

| Élément                                 | Doc janv.              | **Code actuel**              | Drift                       |
| --------------------------------------- | ---------------------- | ---------------------------- | --------------------------- |
| Grades déclencheurs                     | 6,5,4,3,2 + défaut sûr | **tout sauf 1re/Tle** (base) | ⚠️ corrigé le 2026-10-10    |
| **Période de grâce**                    | 30 jours               | **30 jours glissants**       | ✓ (date fixe retirée)       |
| Service email                           | Gmail                  | **Brevo** (`email/brevo.ts`) | modifié                     |
| Endpoints protégés                      | ~12                    | **23** (`requireConsent`)    | étendu (+jeux, marketplace) |
| Tables / fonctions / mode lecture seule | présents               | présents                     | ✓                           |

> **Règle (A3, décision de David du 2026-10-10)** : la **base fait foi** —
> `apply_consent_rule_by_grade` soumet **tout niveau sauf 1re et terminale** (primaire, collège,
> 2nde et niveau inconnu compris ; question d'âge en 2nde ; 30 jours de grâce à la création ou à
> l'entrée dans un niveau soumis ; dispense possible par le prof). Le code suit :
> `GRADES_EXEMPT_FROM_CONSENT` (`src/lib/utils/consent.ts`), comparée à la base par
> `tests/integration/regle-consentement-code-base.test.ts` ; la page des consentements du prof
> liste tout élève d'un niveau soumis, ou soumis en base. Comptes **antérieurs** à la règle et
> jamais soumis (33 en prod, archivés) : marqués `consent_rule_pending`, soumis à leur **retour en
> classe** (migration `20261015090100`).

> **Période de grâce (confirmée par David le 2026-11-03)** : **30 jours glissants**, comptés à la
> création du compte, au passage dans un niveau soumis, ou au retour en classe d'un compte
> `consent_rule_pending` (migrations `20261001210000`, `20261015090100`). L'ancienne date fixe du
> 2026-06-30 n'existe plus. Sans consentement validé à l'échéance, l'élève passe en **lecture seule**.

_Vérifié le 2026-12-08._

### 5. Audit trail (Art. 5.2)

| Élément                   | Doc janv.                                    | **Code actuel**                                                   | Drift     |
| ------------------------- | -------------------------------------------- | ----------------------------------------------------------------- | --------- |
| Table                     | `audit_logs`                                 | identique                                                         | ✓         |
| Tables tracées            | profiles, student_attempts, student_progress | **profiles, exercise_completions, student_exercise_mastery**      | renommage |
| Rétention                 | `cleanup_old_audit_logs(730 j)`              | fonction présente mais **non appelée** ; réel = **60 j** via cron | réduit    |
| RLS (admin / user / prof) | présent                                      | présent                                                           | ✓         |

_Vérifié le 2026-12-08._

### 6. Sécurité des error logs (Art. 5.1.c) — ✅ lacune fermée

La lacune §5.9 du doc (PII non sanitisées dans `request_body`) est **corrigée** :
`sanitizeErrorData()` (`src/lib/server/errorMonitoring.ts`) masque password/token/secret/api_key et
anonymise les emails avant insertion.

_Vérifié le 2026-12-08._

### 7. Sous-traitants (Art. 28)

| Sous-traitant                        | Doc janv.                 | **Code actuel**                                                                                                                                                              | Drift                                                          |
| ------------------------------------ | ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| Supabase                             | UE                        | **UE — France eu-west-3**                                                                                                                                                    | ✓ (migration)                                                  |
| Google (OAuth/Classroom/Drive/Gmail) | 7 scopes                  | **+`classroom.topics.readonly`, `courseworkmaterials`**                                                                                                                      | scopes élargis                                                 |
| Google Drive (notes de cours)        | **absent**                | PDF du Drive du prof, lus par un compte de service en lecture seule (2026-12-28, politique v1.14)                                                                            | registres T2 et sous-traitants                                 |
| Brevo                                | emails parents            | + carnet de liaison (2026-11, politique v1.4 ; expiration du lien v1.6 ; actif d'office en cours particulier v1.10 ; prochains cours et vacances v1.12)                      | ✓ documenté (2026-11-17)                                       |
| Gmail API                            | emails élèves (scolaires) | **retiré** : bienvenue des élèves par Brevo (2026-08-25), scope `gmail.send` retiré (2026-12-18, M73)                                                                        | jetons déjà accordés : T46                                     |
| **Groq** (LLM tuteur/chat)           | « à vérifier »            | **🟠 branché en prod** (`/api/chat`, llama-3.3-70b ; sans nom ni e-mail ajouté, le texte de l'élève part tel quel ; tuteur en pause depuis le 2026-11-03, sans interrupteur) | ✓ au registre ; CCT / zero-retention ouverts                   |
| **HuggingFace** (embeddings RAG)     | **absent**                | **non activé** (`HF_API_KEY` absente en prod, non vérifié le 2026-12-08)                                                                                                     | ✓ documenté (2026-11-03)                                       |
| Apple (agenda personnel du prof)     | **absent**                | date, heures et nom de la classe des cours particuliers, par un lien privé (politique v1.13)                                                                                 | registre T1 ; stockage hors UE possible, garanties à confirmer |
| Vercel Analytics / Speed Insights    | non détaillé              | **actifs, sans cookie**                                                                                                                                                      | ✓ documenté (2026-11-03)                                       |
| Sentry                               | non utilisé               | non utilisé                                                                                                                                                                  | ✓                                                              |

> ✅ **2026-11-03** : registre complété (HuggingFace non activé, Vercel Analytics). Reste ouvert :
> Groq (CCT / zero-retention) et l'archivage des DPA (écart T15).
>
> 🟠 **Trou n°3 (historique) — registre des sous-traitants incomplet.** **HuggingFace** (RAG) manque totalement, et
> **Groq** doit passer de « à vérifier » à « actif » (préférer un prestataire _zero-retention_ + CCT
> pour ces deux IA US). À reporter dans `registre-traitements.md` (T6) et `registre-sous-traitants.md`.

_Vérifié le 2026-12-08._

---

## Écarts à traiter (priorisés)

Les écarts de cette zone sont au [registre des écarts](../../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

| #   | Écart                                             | Priorité | Article | Piste                                   |
| --- | ------------------------------------------------- | -------- | ------- | --------------------------------------- |
| 5   | Docs datées (hébergement US, email Gmail, durées) | 🟡 Basse | —       | Bandeaux ajoutés ; rafraîchir au besoin |

_Vérifié le 2026-12-08._

---

## Méthode de confrontation

Confrontation menée le 2026-06-15 via lecture du code et des migrations (4 axes : rétention/effacement/
export, consentement, audit/error-logs, sous-traitants). Sources vérifiées :
`supabase/migrations_archive/20260524015516_*`, `20260524020331_*`, `20260115100000_*`, `20260116100000_*`,
`20260215184116_*` ; `src/routes/api/account/{delete,export}/`, `src/routes/api/consent/`,
`src/lib/utils/consent.ts`, `src/lib/server/{errorMonitoring,email/brevo,google/oauth}.ts`,
`src/routes/+layout.svelte`.

_Vérifié le 2026-12-08._
