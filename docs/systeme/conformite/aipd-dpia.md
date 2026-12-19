---
couvre:
  - 'src/routes/(public)/legal/confidentialite/**'
verifie: 2026-12-08
---

# Analyse d'Impact relative à la Protection des Données (AIPD / DPIA) — UbuMaths

> Document de conformité RGPD (**article 35**). Méthodologie : guides **PIA de la CNIL**
> (description → nécessité & proportionnalité → mesures protectrices des droits → appréciation des
> risques de sécurité → plan d'action → validation).
> Document interne (non publié). Complémentaire du
> [registre des traitements](registre-traitements.md) et de la
> [politique de confidentialité](<../../../src/routes/(public)/legal/confidentialite>).
>
> Revérifiée en entier le 2026-12-08 (`verifie:`) : ce qui touche au code et aux migrations est
> confronté (pg_cron et RLS lus en prod, en lecture seule) ; contrats, sauvegardes et estimations de
> risque sont marqués « non vérifié ».

|                               |                                                                                     |
| ----------------------------- | ----------------------------------------------------------------------------------- |
| **Responsable de traitement** | [À COMPLÉTER — voir registre]                                                       |
| **DPO / référent**            | [À COMPLÉTER — ou « Non désigné »]                                                  |
| **Périmètre de l'AIPD**       | Ensemble de la plateforme UbuMaths (comptes, suivi pédagogique, fonctions sociales) |
| **Date**                      | 3 novembre 2026                                                                     |
| **Version**                   | 0.5 (brouillon)                                                                     |

_Vérifié le 2026-12-08._

---

## 1. Pourquoi une AIPD est-elle nécessaire ?

Une AIPD est **obligatoire** lorsqu'un traitement est susceptible d'engendrer un **risque élevé**
pour les droits et libertés (art. 35 RGPD). La CNIL/le CEPD retiennent qu'à partir de **2 critères**
parmi 9, l'AIPD est requise. Pour UbuMaths :

| Critère (liste CEPD / CNIL)                        | Applicable ?                                                     |
| -------------------------------------------------- | ---------------------------------------------------------------- |
| Données de **personnes vulnérables** (mineurs)     | ✅ cœur du public : niveaux CP à terminale acceptés (≈ 6–18 ans) |
| **Évaluation / scoring** incluant du **profilage** | ✅ niveau de maîtrise, progression, parcours personnalisé        |
| Traitement de données **à grande échelle**         | ⚠️ [À CONFIRMER selon le volume d'utilisateurs]                  |
| **Croisement** de données                          | ⚠️ pédagogique + social (messagerie, amis)                       |

➡️ **Au moins 2 critères réunis (mineurs + profilage) → AIPD obligatoire.**

_Vérifié le 2026-12-08._

---

## 2. Description du traitement

### 2.1 Vue d'ensemble

UbuMaths est une plateforme éducative de mathématiques (du CP à la terminale : `profiles_valid_grade`) offrant : exercices
interactifs, suivi de progression, gamification, **messagerie**, **marketplace/échanges**, **amis**,
intégration **Google Classroom**. Les finalités détaillées figurent dans le
[registre des traitements](registre-traitements.md) (T1 à T8).

### 2.2 Catégories de données

| Catégorie                  | Exemples                                                         | Sensibilité        |
| -------------------------- | ---------------------------------------------------------------- | ------------------ |
| Identité                   | prénom, nom, avatar (aucun pseudonyme en base)                   | Données de mineurs |
| Authentification           | email, mot de passe **haché**, identifiants Google OAuth         | Élevée (secrets)   |
| Pédagogiques (profilage)   | réponses, scores, niveau de maîtrise, progression                | Données de mineurs |
| Contenus utilisateur (UGC) | messages, échanges marketplace, tableau blanc, notebooks         | Modérables         |
| Social                     | liste d'amis, présence                                           | Données de mineurs |
| Gamification               | gidouilles, cartes VIP, achievements, jour de présence (Palotin) | Faible             |
| Techniques                 | logs, métriques de performance (sans cookie)                     | Pseudonymisées     |

> **Données NON collectées** (minimisation, art. 5.1.c) : genre, date de naissance précise, adresse
> postale, téléphone, données biométriques ou de santé. Seule une réponse d'âge (« 15 ans ou plus »,
> `profiles.age_declaration`) est gardée, pour le consentement parental.

_Vérifié le 2026-12-08._

### 2.3 Cycle de vie et supports

```
Collecte (navigateur / import enseignant / Google OAuth)
   → Transit chiffré (TLS)
   → Traitement : fonctions Vercel (cdg1 / Paris, UE)
   → Stockage : Supabase PostgreSQL + Auth + Storage + Realtime (eu-west-3 / Paris, UE)
   → Restitution (RLS : chacun ne voit que son périmètre)
   → Conservation (cf. durées) → suppression / anonymisation
```

| Support    | Rôle                                            | Localisation                               |
| ---------- | ----------------------------------------------- | ------------------------------------------ |
| Supabase   | BDD, Auth, Storage, Realtime                    | **UE — France (eu-west-3)**                |
| Vercel     | Application + fonctions                         | Fonctions **cdg1 / Paris**                 |
| Google     | OAuth / Classroom                               | USA (CCT + DPF, non vérifié le 2026-12-08) |
| Brevo      | Emails transactionnels                          | France (UE, non vérifié le 2026-12-08)     |
| Navigateur | Cookies de session + stockage local fonctionnel | Appareil utilisateur                       |

Régions : Supabase `eu-west-3` (réglage du projet, hors dépôt) ; fonctions Vercel `cdg1`
(`regions: ['cdg1']` de l'adaptateur, `vite.config.ts`).

_Vérifié le 2026-12-08._

---

## 3. Nécessité et proportionnalité

| Principe                                     | Évaluation                                                                                                                                                                                                                                                                                                | Statut                          |
| -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Finalités déterminées, explicites, légitimes | Service éducatif + suivi + social (cf. registre)                                                                                                                                                                                                                                                          | ✅                              |
| Base légale (art. 6)                         | Par traitement — [À CONFIRMER dans le registre] (non vérifié le 2026-12-08)                                                                                                                                                                                                                               | ⚠️                              |
| Minimisation (art. 5.1.c)                    | Données non nécessaires exclues                                                                                                                                                                                                                                                                           | ✅                              |
| Exactitude / qualité                         | Modification possible par l'utilisateur                                                                                                                                                                                                                                                                   | ✅                              |
| Durées de conservation                       | Compte élève et sa pédagogie : 5 ans sans activité ; messages 3 ans ; journaux d'erreurs 30 j, `audit_logs` 60 j (purge hebdomadaire `run_cleanup_expired_data`, pg_cron `rgpd-retention-cleanup`) ; signalements de bug et capture : 90 j après traitement, 1 an au plus (tâche `bug-reports-retention`) | ✅ (cf. registre — [à valider]) |
| Information des personnes (art. 12-14)       | Politique de confidentialité                                                                                                                                                                                                                                                                              | ✅                              |

_Vérifié le 2026-12-08._

---

## 4. Mesures protectrices des droits des personnes

| Droit / mesure                       | Mise en œuvre                                                                                                                                                                                                                                                           | Statut                                 |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| Information                          | Politique de confidentialité accessible                                                                                                                                                                                                                                 | ✅                                     |
| **Consentement parental (< 15 ans)** | Système Art. 8 **implémenté** : table `parental_consents`, détection auto (tout niveau sauf 1re/Tle, trigger `apply_consent_rule_by_grade`), mode lecture seule, dashboard enseignant, email Brevo, audit IP/UA (`consent_ip`, `consent_user_agent`)                    | ✅ — grâce de **30 jours glissants**   |
| Accès, rectification, **effacement** | `/api/account/delete` (RPC `delete_user_account`, table `account_deletion_audit`, rate-limit 1/24h), élèves seulement ([rgpd.md §7.2](rgpd.md#72-droit-a-loubli))                                                                                                       | ✅                                     |
| **Portabilité**                      | Endpoint `/api/account/export` (JSON) **implémenté + corrigé** (2026-06-15, README §3)                                                                                                                                                                                  | ✅                                     |
| Opposition / retrait                 | contact@chiph.re                                                                                                                                                                                                                                                        | ✅                                     |
| Sous-traitance (art. 28)             | DPA Supabase / Vercel / Sentry / Groq / Google / Brevo : versions en vigueur archivées le 2026-11-03 (dossier privé, hors dépôt public) ; copies signées ou preuves d'acceptation tirées des comptes à y ajouter (non vérifié le 2026-12-08 ; Sentry n'est pas branché) | 🟠 **preuves d'acceptation à ajouter** |
| Transferts hors UE                   | Google & Vercel via **CCT** (+ DPF Google ; non vérifié le 2026-12-08)                                                                                                                                                                                                  | ✅ documenté                           |

---

## 5. Mesures de sécurité (existantes / prévues)

- **Chiffrement** au repos et en transit (TLS) (non vérifié le 2026-12-08 : fourni par Supabase et
  Vercel).
- **Contrôle d'accès** : Row Level Security (RLS) sur toutes les tables du schéma `public` (235 sur
  235, lu en prod le 2026-12-08) ; séparation des rôles ; clé de service (`SUPABASE_SERVICE_ROLE_KEY`)
  côté serveur uniquement.
- **Authentification** : mots de passe hachés (Supabase Auth), OAuth, cookies de session `sb-*`
  `secure` et `sameSite=lax`, durée plafonnée à 30 jours (`src/lib/utils/session-cookies.ts`) — **pas `httpOnly`** :
  `@supabase/ssr` les écrit avec `httpOnly: false` et le client navigateur les lit et les réécrit
  par `document.cookie` ; protection CSRF par validation d'origine (`csrfHandle`).
- **Validation des entrées** : schémas Zod côté serveur (règle du projet ; non vérifié route par route
  le 2026-12-08).
- **UGC** : assainissement HTML (DOMPurify), marquage du chat sur une liste de mots en six catégories
  (`check_profanity_simple`, trigger en base ; le message part quand même ; rien sur la messagerie
  privée), modération enseignant sur la messagerie.
- **Secrets** : variables d'environnement Vercel ; **rotation effectuée le 15 juin 2026** (non vérifié
  le 2026-12-08).
- **Sauvegardes** : sauvegardes automatiques Supabase (non vérifié le 2026-12-08).
- **Journalisation** : `audit_logs` trace les écritures (insertion, modification, suppression), pas
  les lectures, gardé 60 jours ; logs d'accès de Vercel et Supabase (non vérifié le 2026-12-08).
- **Signalement** d'un message du chat : menu « ⋮ » → « Signaler » (motif + détails), traité par
  le professeur dans la modération ([messagerie-et-moderation.md](../messagerie-et-moderation.md)).
  En service (`ReportMessageDialog.svelte`, table `message_reports`).
- **Violation de données** : [procédure](violation-de-donnees.md) (CNIL < 72 h, registre des
  violations) — brouillon du 2026-11-03, à valider.

_Vérifié le 2026-12-08._

---

## 6. Appréciation des risques de sécurité

Échelle CNIL — **gravité** et **vraisemblance** : _négligeable · limitée · importante · maximale_.
Les niveaux ci-dessous sont une **première estimation à valider** (non vérifié le 2026-12-08 : jugement,
pas du code). Les mesures citées sont celles du § 5.

### Risque 1 — Accès illégitime aux données

|                        |                                                                                            |
| ---------------------- | ------------------------------------------------------------------------------------------ |
| **Impacts**            | Exposition de données de mineurs (identité, messages, progression) ; usurpation de compte. |
| **Sources de risques** | Attaquant externe, utilisateur malveillant, sous-traitant, fuite de secret.                |
| **Menaces**            | Vol de jeton/mot de passe, faille RLS, clé API exposée, injection.                         |
| **Mesures**            | Hachage, RLS, chiffrement, CSRF, Zod, rotation des clés, secrets serveur.                  |
| **Gravité**            | Importante [à valider]                                                                     |
| **Vraisemblance**      | Limitée [à valider]                                                                        |

### Risque 2 — Modification non désirée des données

|                        |                                                                                          |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Impacts**            | Altération de résultats/progression, falsification de messages, élévation de privilèges. |
| **Sources de risques** | Utilisateur malveillant, bug applicatif, attaquant.                                      |
| **Menaces**            | Contournement de RLS, requête forgée, absence de validation.                             |
| **Mesures**            | RLS, validation Zod, contrôles serveur, journalisation, sauvegardes.                     |
| **Gravité**            | Limitée [à valider]                                                                      |
| **Vraisemblance**      | Limitée [à valider]                                                                      |

### Risque 3 — Disparition de données

|                        |                                                                             |
| ---------------------- | --------------------------------------------------------------------------- |
| **Impacts**            | Perte de progression, de comptes, de contenus ; indisponibilité du service. |
| **Sources de risques** | Panne d'un sous-traitant, suppression accidentelle, incident.               |
| **Menaces**            | Défaillance Supabase/Vercel, erreur de migration, ransomware.               |
| **Mesures**            | Sauvegardes automatiques, hébergement géré, migrations versionnées.         |
| **Gravité**            | Limitée [à valider]                                                         |
| **Vraisemblance**      | Limitée [à valider]                                                         |

_Vérifié le 2026-12-08._

---

## 7. Risque spécifique — Protection des mineurs

Les fonctions **sociales** (messagerie, marketplace, amis) entre mineurs créent un risque propre,
au-delà de la sécurité technique :

|                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Impacts**                                                                                                                                                                                                     | Contact inapproprié, harcèlement, divulgation d'informations personnelles, exposition à un contenu illicite.                                                                                                                                                                                                                                                                                                                                               |
| **Mesures existantes**                                                                                                                                                                                          | **Consentement parental Art. 8 implémenté** (mode lecture seule sans accord) ; marquage du chat sur une liste de mots en six catégories (aucun filtre ne bloque l'envoi) ; accès enseignant aux messages de ses élèves ; pas de publicité ni de profilage commercial ; minimisation (champ `gender` supprimé) ; **classements de jeux limités à l'école** (retrait du classement public inter-écoles ; identité affichée = **prénom + avatar** seulement). |
| **Mesures à renforcer** ~~Mécanisme de signalement~~ (en service, vérifié le 2026-11-03) ; cloisonnement des échanges (élève ↔ classe/amis validés ?) ; grâce : **30 jours glissants** (tranché le 2026-11-03). |
| **Gravité**                                                                                                                                                                                                     | Importante [à valider]                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Vraisemblance**                                                                                                                                                                                               | [À ÉVALUER selon l'ouverture réelle des échanges]                                                                                                                                                                                                                                                                                                                                                                                                          |

_Vérifié le 2026-12-08._

---

## 8. Plan d'action

| #   | Mesure                                                                                                                                                                                                   | Priorité   | Responsable | Échéance   | Statut               |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ----------- | ---------- | -------------------- |
| 1   | ~~Rétention pédagogique~~ ✅ : `run_retention_c11` (appelée par la purge hebdomadaire) supprime le compte élève sans activité depuis 5 ans, sa pédagogie avec ; la politique dit « 5 ans sans activité » | ✔️ Fait    | —           | 2026-10-15 | Fait                 |
| 2   | ~~Export Art. 20 cassé~~ ✅ **Corrigé** : `/api/account/export` repointé + test de non-régression                                                                                                        | ✔️ Fait    | —           | 2026-06-15 | Fait (README §3)     |
| 3   | **Compléter le registre sous-traitants** : ~~HuggingFace~~ (fait 2026-11-03) ; reste Groq (CCT / zero-retention)                                                                                         | 🟠 Moyenne |             |            | En cours (README §7) |
| 4   | ~~Mécanisme de signalement~~ : en service (chat), rendu visible au toucher (#2330)                                                                                                                       | ✔️ Fait    | —           | 2026-11-03 | Fait                 |
| 5   | **Archiver les DPA** : versions en vigueur archivées ; reste les preuves d'acceptation tirées des comptes                                                                                                | 🟠 Moyenne | David       |            | En cours             |
| 6   | **Procédure de violation de données** : [rédigée](violation-de-donnees.md), à valider                                                                                                                    | 🟠 Moyenne | David       |            | À valider            |
| 7   | ~~Décider la suite de la période de grâce~~ : **30 jours glissants**                                                                                                                                     | ✔️ Fait    | David       | 2026-11-03 | Fait                 |
| 8   | Confirmer les **bases légales** par traitement + `[A COMPLÉTER]` mentions légales                                                                                                                        | 🟠 Moyenne |             |            | À faire              |
| 9   | Trancher **conservation logs** (30 j vs identification 1 an LCEN)                                                                                                                                        | 🟡 Basse   |             |            | À arbitrer           |

_Vérifié le 2026-12-08._

---

## 9. Validation

|                                           |                                                                           |
| ----------------------------------------- | ------------------------------------------------------------------------- |
| **Avis du DPO**                           | [À COMPLÉTER — ou « Non désigné »]                                        |
| **Point de vue des personnes concernées** | [À COMPLÉTER — recueilli ? ou justification de non-recueil]               |
| **Décision du responsable de traitement** | ☐ Traitement validé · ☐ Validé sous réserve du plan d'action · ☐ À revoir |
| **Date / signature**                      | [À COMPLÉTER]                                                             |

> 🔁 **Réviser l'AIPD** à chaque évolution significative (nouvelle fonctionnalité, nouveau
> sous-traitant, incident, changement de finalité), et au minimum tous les 3 ans.

_Vérifié le 2026-12-08._

---

## 10. Historique des révisions

| Date             | Version | Modification                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ---------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 19 décembre 2026 | 0.5     | Politique de confidentialité : durée de conservation des **signalements de bug** et de leur capture (90 jours après leur traitement, 1 an au plus après leur envoi ; écart D48), appliquée par la tâche hebdomadaire `bug-reports-retention`. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 28 novembre 2026 | 0.5     | Politique de confidentialité v1.6 : le **lien du carnet de liaison** expire à la fin de l'année scolaire de l'école (ses dates saisies ; le 31 août sans dates), comme les liens du cahier de texte et du cours. Durée raccourcie ou égale, jamais allongée au-delà du 31 août sauf date de fin saisie plus tardive par l'école.                                                                                                                                                                                                                                                                                                                                                            |
| 25 novembre 2026 | 0.5     | Politique de confidentialité v1.5 : durée de conservation des **invitations de cours particulier** (prénom de l'enfant, adresse du parent, niveau ; effacées 30 jours après leur fin). Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 17 novembre 2026 | 0.5     | Politique de confidentialité v1.4 : journal des courriels du carnet effacé au bout d'un an (Q42). v1.3 : le **carnet de liaison** (traitement T9 du registre) y est décrit (données des parents, durées, droits ; base légale intérêt légitime). Version de l'AIPD inchangée : l'analyse de risque du carnet reste à intégrer ici.                                                                                                                                                                                                                                                                                                                                                          |
| 22 octobre 2026  | 0.5     | Jour de présence de l'élève (Palotin, `student_last_visits`, lisible par le serveur seul) ajouté aux données de la Gamification ; en-tête remis à jour (date, version restée à 0.1 depuis la v0.2).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 16 juin 2026     | 0.4     | **Classements de jeux (safeguarding mineurs)** : suppression du **classement public global** (exposition de mineurs inter-écoles, identités anonymisées mais globales — vue `minesweeper_leaderboard_public`) au profit de classements **école-scopés** (classe / niveau / école) via fonctions `SECURITY DEFINER` bornées par `my_school()`. Identité affichée réduite à **prénom + avatar** (ni nom, ni e-mail). Accès **authentifié** requis (routes passées de `(public)` à `(protected)`). Base : minimisation (art. 5.1.c) + intérêt supérieur de l'enfant.                                                                                                                           |
| 16 juin 2026     | 0.3     | Modèle **mono-professeur** (refactor _single-teacher_) : le compte enseignant unique a désormais accès en **lecture à toutes les données élèves** — y compris sensibles (`parental_consents`, `audit_logs`, emails de bienvenue) — **indépendamment de l'inscription en classe** (la classe n'est plus une frontière d'accès côté enseignant ; helper RLS `is_my_student`). **Justification** : éducateur unique = responsable opérationnel de **tous** les élèves de la plateforme, accès déjà détenu via le rôle admin ; aucun 2ᵉ enseignant à cloisonner (trigger `enforce_single_teacher`). La minimisation par périmètre demeure **entre élèves** (frontière = **école**, art. 5.1.c). |
| 15 juin 2026     | 0.2     | Confrontation au code : consentement parental confirmé **implémenté** (Art. 8) ; ajout des trous rétention pédago + export Art. 20 (cf. README §1/§3).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 15 juin 2026     | 0.1     | Création du brouillon. Hébergement UE/France (eu-west-3) intégré.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

_Vérifié le 2026-12-08._
