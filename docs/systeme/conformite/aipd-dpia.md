---
rubrique: rgpd
couvre:
  - 'src/routes/(public)/legal/confidentialite/**'
verifie: 2026-12-08
---

# L'analyse d'impact sur les données des élèves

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
| **Date**                      | 21 décembre 2026                                                                    |
| **Version**                   | 0.6 (brouillon)                                                                     |

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Cette page est l'**analyse d'impact** de Chiphre (« AIPD » en français, « DPIA » en anglais) :
l'étude que la loi (article 35 du RGPD) exige avant de traiter des données à risque. Ce n'est pas
un écran de l'appli, c'est un dossier que David garde et qu'il peut montrer à la CNIL si elle le
demande. Elle est obligatoire pour Chiphre parce que deux critères sont réunis : les utilisateurs
sont **mineurs** (du CP à la terminale), et l'appli **suit le niveau** de chacun (maîtrise,
progression, parcours), ce que la loi appelle du profilage. Elle est encore **en brouillon**
(version 0.6, commencée le 2026-06-15, plan d'action revu le 2026-11-03, données des parents
ajoutées le 2026-12-21) : personne ne l'a signée.

Elle répond, dans l'ordre que recommande la CNIL, à six questions :

- **Quelles données ?** Le prénom, le nom et l'avatar ; l'adresse e-mail (facultative pour un élève à identifiant) et le mot de passe
  (jamais gardé en clair) ; les réponses, scores et progrès ; les messages, échanges de cartes et
  tableaux blancs ; les amis et la présence ; les gidouilles, cartes et succès. Des **parents** :
  l'adresse e-mail (accord des parents, carnet de liaison, invitation de cours particulier), et la
  preuve de l'accord (date, adresse internet et navigateur du clic). Chiphre ne demande **ni date
  de naissance, ni genre, ni adresse postale, ni téléphone** : seulement, à un élève de Seconde,
  s'il a 15 ans ou plus.
- **Où vont-elles ?** La base et le site tournent **à Paris**. Partent ailleurs : la connexion avec
  Google (États-Unis, sous clauses contractuelles) et les courriels, envoyés par un prestataire
  français.
- **Combien de temps ?** Un compte élève sans activité depuis **5 ans** est effacé avec son
  travail ; les messages au bout de **3 ans** ; les erreurs du site au bout de **30 jours** ; la
  trace des modifications au bout de **60 jours** ; un signalement de bug et sa capture **90 jours
  après son traitement**, un an au plus. Une purge passe chaque semaine.
- **Quels droits, et comment ?** L'élève télécharge toutes ses données (un fichier), ou supprime
  son compte lui-même (une demande par jour au plus ; ce bouton est réservé aux élèves). Les autres
  demandes vont à contact@chiph.re. Le **consentement parental** : tout élève qui n'est pas en 1re
  ou en terminale a besoin de l'accord d'un parent ; il a **30 jours** pour l'obtenir, puis son
  compte passe en lecture seule. L'élève de Seconde qui répond « 15 ans ou plus » en est dispensé.
- **Quelles protections ?** Chaque table de la base a ses règles d'accès (235 sur 235, comptées en
  prod le 2026-12-08) : un élève ne voit rien d'un élève d'une autre école. Une session dure 30
  jours au plus. Un formulaire envoyé depuis un autre site est refusé. Les messages du chat sont
  comparés à une liste de mots, et ceux qui en contiennent sont **marqués** pour le prof (ils
  partent quand même) ; un élève peut **signaler** un message. Les modifications de la base sont
  tracées (pas les lectures).
- **Quels risques restent ?** Cinq, chacun noté en gravité et en vraisemblance (de
  « négligeable » à « maximale ») : quelqu'un lit ce qu'il ne devrait pas ; quelqu'un modifie des
  données ; des données disparaissent ; un **lien de parent** (carnet de liaison, invitation de
  cours particulier) tombe entre de mauvaises mains ; et, propre aux mineurs, un **contact
  inapproprié** entre élèves (harcèlement, informations personnelles). Ces notes sont une première estimation, à
  valider par David.

Elle finit par un **plan d'action** (ce qui reste à faire, avec qui et quand) et un cadre de
**validation** à signer.

Les familles ne lisent pas ce dossier : elles lisent la **politique de confidentialité**, page
publique du site, qui en est la version courte. Chaque changement de cette page est noté dans
l'historique de l'analyse d'impact.

<!-- capture: /legal/confidentialite format=ordi zone="section:nth-of-type(5)" -->

![La partie « Protection des mineurs » de la politique de confidentialité : âge des utilisateurs (accord des parents sous 15 ans) et mesures de protection (minimisation, messagerie modérée, pas de publicité ni de profilage commercial, transparence envers l’élève, élève majeur)](images/aipd-protection-des-mineurs.webp)

### Comment s'en servir

- **David** : la relire, valider (ou corriger) les notes de risque, puis remplir le cadre de
  validation à la fin : qui est responsable, s'il y a un délégué à la protection des données, et
  une des trois décisions (« validé », « validé sous réserve du plan d'action », « à revoir »),
  datée et signée. Trancher les lignes ouvertes du plan d'action (voir plus bas).
- **À chaque nouveauté qui touche des données personnelles** (nouvelle fonction, nouveau
  prestataire, incident, nouvel usage d'une donnée), et au moins tous les 3 ans : la revoir, et
  ajouter une ligne à son historique.
- **Claude** : quand la politique de confidentialité change, ajouter la ligne d'historique dans
  la même PR (c'est cette page que la garde de la doc désigne).
- **Prof, élève, parent** : ne la voient pas. Ils ont la politique de confidentialité, les
  mentions légales, et pour l'élève, l'export et la suppression de son compte.

### Les décisions et pourquoi

- **Hébergement en France** (2026-06-15) : base à Paris, site à Paris. Les données d'élèves
  restent dans l'Union européenne.
- **Un seul professeur, qui voit tous les élèves** (2026-06-16) : la classe n'est plus une
  frontière pour le prof, puisqu'il n'y a pas d'autre prof à cloisonner et qu'il avait déjà tout en
  tant qu'admin. Entre élèves, la frontière reste **l'école**.
- **Classements de jeux limités à l'école** (2026-06-16) : l'ancien classement public mélangeait
  des mineurs de toutes les écoles. Il est remplacé par des classements de classe, de niveau ou
  d'école, qui ne montrent que le prénom et l'avatar, et seulement à un élève connecté.
- **Pas de date de naissance** : une seule question d'âge, et seulement en Seconde (le seul
  niveau où l'âge change la règle). Le champ « genre » a été supprimé.
- **30 jours pour l'accord du parent**, comptés depuis le moment où l'élève y est soumis (création
  du compte, passage à un niveau soumis, retour en classe d'un ancien compte) : tranché le
  2026-11-03, à la place d'une date fixe pour tous.
- **Le chat marque, il ne bloque pas** : un mot de la liste n'empêche pas l'envoi ; le prof voit
  les messages marqués et ceux qu'un élève signale.

### Ce qu'on pourrait améliorer

- **La finir et la signer** (écart T15) : responsable, délégué et point de vue des familles sont
  encore « à compléter » ; l'identité du responsable manque aussi sur les mentions légales (T14).
- **Les liens des parents** : les journaux d'exécution de Vercel gardent l'adresse des pages, donc
  le lien du carnet ou de l'invitation (non vérifié). Le lien de l'accord des parents n'est plus
  cherché que par son empreinte, comme les deux autres ; les codes des demandes créées avant le
  2026-12-21 restent en clair dans la base jusqu'au retrait de l'ancienne colonne (T52).
- **Plan d'action** : confirmer la base légale de chaque traitement ; trancher la durée des
  journaux (30 jours aujourd'hui, ou un an comme le demande la loi sur l'économie numérique pour
  identifier un auteur) ; ranger les preuves d'acceptation des contrats des prestataires ;
  valider la procédure en cas de [violation de données](violation-de-donnees.md).
- **Le tuteur IA** envoie les messages à un prestataire aux États-Unis : il est en pause depuis le
  2026-11-03, mais s'il reprend, ce transfert devra entrer dans l'analyse (contrat encore à
  vérifier, T13).
- **Les sauvegardes n'ont jamais été essayées** (T19) : le risque « disparition de données »
  compte sur elles sans preuve qu'une restauration marche.
- **Le volume** (traitement « à grande échelle » ou non) et la vraisemblance du risque propre aux
  mineurs restent à évaluer.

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
intégration **Google Classroom**, **carnet de liaison** pour les parents, **invitations de cours
particulier**. Les finalités détaillées figurent dans le
[registre des traitements](registre-traitements.md) (T1 à T11).

### 2.2 Catégories de données

| Catégorie                  | Exemples                                                                                                                       | Sensibilité        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------ |
| Identité                   | prénom, nom, avatar (aucun pseudonyme en base)                                                                                 | Données de mineurs |
| Authentification           | email (dont l'adresse personnelle, facultative, d'un élève à identifiant), mot de passe **haché**, identifiants Google OAuth   | Élevée (secrets)   |
| Pédagogiques (profilage)   | réponses, scores, niveau de maîtrise, progression                                                                              | Données de mineurs |
| Contenus utilisateur (UGC) | messages, échanges marketplace, tableau blanc, notebooks                                                                       | Modérables         |
| Social                     | liste d'amis, présence                                                                                                         | Données de mineurs |
| Gamification               | gidouilles, cartes VIP, achievements, jour de présence (Palotin)                                                               | Faible             |
| Techniques                 | logs, métriques de performance (sans cookie)                                                                                   | Pseudonymisées     |
| Parents                    | adresse e-mail, preuve de l'accord (date, IP, navigateur), état des adresses du carnet, journal des courriels (sans l'adresse) | Contact d'un tiers |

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

| Principe                                     | Évaluation                                                                                                                                                                                                                                                                                                                                                                                   | Statut                          |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Finalités déterminées, explicites, légitimes | Service éducatif + suivi + social (cf. registre)                                                                                                                                                                                                                                                                                                                                             | ✅                              |
| Base légale (art. 6)                         | Par traitement — [À CONFIRMER dans le registre] (non vérifié le 2026-12-08)                                                                                                                                                                                                                                                                                                                  | ⚠️                              |
| Minimisation (art. 5.1.c)                    | Données non nécessaires exclues                                                                                                                                                                                                                                                                                                                                                              | ✅                              |
| Exactitude / qualité                         | Modification possible par l'utilisateur                                                                                                                                                                                                                                                                                                                                                      | ✅                              |
| Durées de conservation                       | Compte élève et sa pédagogie : 5 ans sans activité ; messages 3 ans ; journaux d'erreurs 30 j, `audit_logs` 60 j (purge hebdomadaire `run_cleanup_expired_data`, pg_cron `rgpd-retention-cleanup`) ; signalements de bug et capture : 90 j après traitement, 1 an au plus (tâche `bug-reports-retention`) ; après la suppression d'un compte, trace et preuve de l'accord des parents : 1 an | ✅ (cf. registre — [à valider]) |
| Information des personnes (art. 12-14)       | Politique de confidentialité                                                                                                                                                                                                                                                                                                                                                                 | ✅                              |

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
- **Sauvegardes** : sauvegarde chiffrée de la base et des fichiers déposés, chaque nuit, sur le Mac
  mini du responsable de traitement (disque chiffré, mot de passe dans son trousseau), gardée
  30 jours ; répétition de restauration chaque semaine
  ([sauvegarde-de-nuit.md](../../pratiques/sauvegarde-de-nuit.md)). Aucune sauvegarde côté Supabase
  (offre gratuite). Limites connues : une seule copie, sur une seule machine ; le chiffrement protège
  une copie sortie de la machine, pas une compromission du compte de la machine (le mot de passe
  se lit dans le trousseau sans invite) ; pendant la répétition, la base de test est fermée au
  réseau avant de recevoir les données (mots de passe aléatoires, services arrêtés).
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

|                        |                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------- |
| **Impacts**            | Perte de progression, de comptes, de contenus ; indisponibilité du service.       |
| **Sources de risques** | Panne d'un sous-traitant, suppression accidentelle, incident.                     |
| **Menaces**            | Défaillance Supabase/Vercel, erreur de migration, ransomware.                     |
| **Mesures**            | Sauvegarde chiffrée de nuit (30 jours), hébergement géré, migrations versionnées. |
| **Gravité**            | Limitée [à valider]                                                               |
| **Vraisemblance**      | Limitée [à valider]                                                               |

_Vérifié le 2026-12-08._

### Risque 4 — Un lien de parent entre de mauvaises mains

Concerne le **carnet de liaison** (T9 du registre) et les **invitations de cours particulier**
(T11) : deux liens envoyés par courriel, qui s'ouvrent sans compte.

|                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Impacts**            | Carnet : un tiers lit le résumé du travail d'un élève (prénom, jours de travail par semaine, révisions en retard, évaluations faites ou non, jamais la note ; en cours particulier, aussi les jours et heures de ses prochains cours, ses vacances et son fuseau horaire) et les courriels qu'il reçoit. Invitation : un tiers crée le compte de l'enfant et donne l'accord à la place du parent.                                                                                                                                                                                                                             |
| **Sources de risques** | Adresse mal tapée par le professeur, l'admin ou l'élève ; courriel transféré ou boîte partagée ; journaux d'exécution de Vercel, qui gardent l'adresse de la page, lien compris (non vérifié le 2026-12-21) ; antivirus de messagerie qui ouvre les liens.                                                                                                                                                                                                                                                                                                                                                                    |
| **Menaces**            | Lecture du carnet par un tiers ; création d'un compte par un tiers ; envoi répété de courriels à une adresse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Mesures**            | Liens de 32 octets aléatoires, gardés hachés ; carnet : une adresse saisie ne reçoit d'abord qu'une confirmation, par bouton (un antivirus qui ouvre le lien ne confirme rien), le destinataire peut répondre « Je ne suis pas le parent » (adresse effacée), le lien expire à la fin de l'année scolaire et le professeur peut le révoquer, l'élève voit exactement ce que voient ses parents ; invitation : lien de 7 jours, à usage unique, la page ne montre jamais l'adresse ; pour les deux : pages `noindex` sans cache ni Referer, même réponse pour un lien inconnu ou mort, limites de débit, aucune policy `anon`. |
| **Gravité**            | Limitée [à valider]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Vraisemblance**      | Limitée [à valider]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

_Vérifié le 2026-12-21._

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
| 28 décembre 2026 | 0.6     | Politique de confidentialité v1.14 (§ 6.2) : notes de cours de l'enseignant (PDF de son Google Drive), lues par un compte robot en lecture seule et transmises par Chiphre à l'élève actif de la classe. Google ne reçoit rien sur l'élève qui les ouvre ; consigne : aucun nom complet dans les dossiers ni les notes. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                        |
| 27 décembre 2026 | 0.6     | Politique de confidentialité v1.13 (§ 6.1) : l'enseignant peut afficher ses cours particuliers dans son agenda personnel (Calendrier d'Apple). Partent chez Apple la date, les heures et le nom de la classe, donc souvent le prénom de l'élève (choix de David) ; ce nom est libre, un nom de famille peut y être écrit. Stockage hors UE possible (Apple, garanties à confirmer). Cours à venir et des 12 derniers mois, classe fermée comprise ; l'agenda garde sa copie tant que l'abonnement n'est pas supprimé. Lien de 32 octets, gardé haché, remplaçable ; ni adresse, ni travail.                                                                                                 |
| 27 décembre 2026 | 0.6     | Politique de confidentialité v1.12 (§ 3.3) : en cours particulier, le carnet de liaison montre aussi les prochains cours (date, heures, annulé ou déplacé), les vacances et le fuseau horaire de l'élève. Impact du risque 4 complété ; mesures inchangées (même lien, mêmes gardes).                                                                                                                                                                                                                                                                                                                                                                                                       |
| 27 décembre 2026 | 0.6     | Politique de confidentialité v1.11 (durées de conservation) : l'invitation de cours particulier garde aussi le nom de la classe à créer et, pour un élève qui a déjà un compte, sa nouvelle adresse, effacée dès l'accord du parent ou l'annulation.                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 27 décembre 2026 | 0.6     | Politique de confidentialité v1.10 (§ 3.3) : en cours particulier, le carnet de liaison est actif dès l'inscription, et son lien part dans le courriel final au parent. L'accord du parent y est demandé à tout âge. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 26 décembre 2026 | 0.6     | Politique de confidentialité v1.9 (§ 7) : ce qui reste après la suppression d'un compte. Trace de la suppression et preuve de l'accord des parents, 1 an chacune, sans le nom de l'élève ; IP et navigateur effacés dès que la suppression a réussi ; sauvegardes et courriels déjà envoyés hors de portée. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                    |
| 23 décembre 2026 | 0.6     | Politique de confidentialité v1.8 (§ 3.4) : contenu d'un **signalement** (« Un souci ? »), question, réponse (en cours ou corrigée) et image de la page comprises. L'image peut montrer le nom d'un camarade affiché à l'écran : montrée avant l'envoi, retirable, mots de passe masqués, jamais prise en messagerie, chat ou modération ; lue par l'auteur et l'admin seuls, effacée avec le signalement. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                     |
| 21 décembre 2026 | 0.6     | **Données des parents** intégrées (écart T49) : carnet de liaison (T9 du registre), accord des parents (T10) et invitations de cours particulier (T11) dans la description (§ 2.1, 2.2) et un **risque 4** (§ 6 : un lien de parent entre de mauvaises mains).                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 19 décembre 2026 | 0.5     | Politique de confidentialité v1.7 : durée de conservation des **signalements de bug** et de leur capture (90 jours après leur traitement, 1 an au plus après leur envoi ; écart D48), appliquée par la tâche hebdomadaire `bug-reports-retention`. Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                                                                             |
| 28 novembre 2026 | 0.5     | Politique de confidentialité v1.6 : le **lien du carnet de liaison** expire à la fin de l'année scolaire de l'école (ses dates saisies ; le 31 août sans dates), comme les liens du cahier de texte et du cours. Durée raccourcie ou égale, jamais allongée au-delà du 31 août sauf date de fin saisie plus tardive par l'école.                                                                                                                                                                                                                                                                                                                                                            |
| 25 novembre 2026 | 0.5     | Politique de confidentialité v1.5 : durée de conservation des **invitations de cours particulier** (prénom de l'enfant, adresse du parent, niveau ; effacées 30 jours après leur fin). Version de l'AIPD inchangée.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 17 novembre 2026 | 0.5     | Politique de confidentialité v1.4 : journal des courriels du carnet effacé au bout d'un an (Q42). v1.3 : le **carnet de liaison** (traitement T9 du registre) y est décrit (données des parents, durées, droits ; base légale intérêt légitime). Version de l'AIPD inchangée : l'analyse de risque du carnet reste à intégrer ici.                                                                                                                                                                                                                                                                                                                                                          |
| 22 octobre 2026  | 0.5     | Jour de présence de l'élève (Palotin, `student_last_visits`, lisible par le serveur seul) ajouté aux données de la Gamification ; en-tête remis à jour (date, version restée à 0.1 depuis la v0.2).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 16 juin 2026     | 0.4     | **Classements de jeux (safeguarding mineurs)** : suppression du **classement public global** (exposition de mineurs inter-écoles, identités anonymisées mais globales — vue `minesweeper_leaderboard_public`) au profit de classements **école-scopés** (classe / niveau / école) via fonctions `SECURITY DEFINER` bornées par `my_school()`. Identité affichée réduite à **prénom + avatar** (ni nom, ni e-mail). Accès **authentifié** requis (routes passées de `(public)` à `(protected)`). Base : minimisation (art. 5.1.c) + intérêt supérieur de l'enfant.                                                                                                                           |
| 16 juin 2026     | 0.3     | Modèle **mono-professeur** (refactor _single-teacher_) : le compte enseignant unique a désormais accès en **lecture à toutes les données élèves** — y compris sensibles (`parental_consents`, `audit_logs`, emails de bienvenue) — **indépendamment de l'inscription en classe** (la classe n'est plus une frontière d'accès côté enseignant ; helper RLS `is_my_student`). **Justification** : éducateur unique = responsable opérationnel de **tous** les élèves de la plateforme, accès déjà détenu via le rôle admin ; aucun 2ᵉ enseignant à cloisonner (trigger `enforce_single_teacher`). La minimisation par périmètre demeure **entre élèves** (frontière = **école**, art. 5.1.c). |
| 15 juin 2026     | 0.2     | Confrontation au code : consentement parental confirmé **implémenté** (Art. 8) ; ajout des trous rétention pédago + export Art. 20 (cf. README §1/§3).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 15 juin 2026     | 0.1     | Création du brouillon. Hébergement UE/France (eu-west-3) intégré.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

_Vérifié le 2026-12-08._
