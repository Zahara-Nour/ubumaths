---
rubrique: rgpd
verifie: 2026-12-08
---

# Ce que Chiphre fait des données personnelles

> **Document de conformité RGPD (article 30 du Règlement (UE) 2016/679).**
> Modèle aligné sur le [registre simplifié de la CNIL](https://www.cnil.fr/fr/RGPD-le-registre-des-activites-de-traitement).
> Ce document n'est **pas** publié sur le site : c'est le registre interne que le
> responsable de traitement doit tenir à jour et présenter à la CNIL en cas de contrôle.
>
> Revérifiée en entier le 2026-12-08 (`verifie:`) contre le code, les migrations et la politique de
> confidentialité (v1.6) ; ce qui relève d'un contrat ou d'un choix à faire est marqué « non vérifié ».

|                                               |                                                                                    |
| --------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Responsable de traitement**                 | [À COMPLÉTER — nom / raison sociale]                                               |
| **Coordonnées**                               | contact@chiph.re — [adresse postale À COMPLÉTER]                                   |
| **Représentant légal**                        | [À COMPLÉTER]                                                                      |
| **Délégué à la protection des données (DPO)** | [À COMPLÉTER — facultatif sauf si désignation obligatoire ; sinon « Non désigné »] |
| **Date de dernière mise à jour**              | 21 décembre 2026                                                                   |
| **Version**                                   | 1.9                                                                                |

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Cette page est le **registre des traitements** de Chiphre : la liste, exigée par la loi
(article 30 du RGPD), de tout ce que l'appli fait avec des données personnelles. Ce n'est pas un
écran de l'appli et elle n'est pas publiée : David la garde et la montre à la CNIL si elle la
demande. Pour chaque usage des données, appelé un « traitement », une fiche dit **à quoi il sert,
sur quelle base légale, qui est concerné, quelles données, d'où elles viennent, qui les reçoit,
si elles quittent l'Union européenne, combien de temps on les garde et comment on les protège**.

Il y a neuf fiches :

- **Les comptes et la connexion** : prénom, nom, adresse e-mail, mot de passe (jamais gardé en
  clair), connexion avec Google, rôle (élève, prof, admin), classe et école, état de l'accord des
  parents, et pour un élève de Seconde sa réponse « 15 ans ou plus ». Un compte élève sans
  connexion depuis **5 ans** est effacé ; ceux du prof et de l'admin ne le sont jamais.
- **Le suivi du travail** : réponses, scores, maîtrise, progression. Effacé avec le compte.
- **Les récompenses** : gidouilles, cartes, succès, classements, et le jour du dernier passage
  (pour que le Palotin fête un retour après une longue absence).
- **Les courriels** : vérification du compte, mot de passe oublié, invitations, notifications ;
  envoyés par un prestataire français.
- **Le chat et la messagerie** : messages et présence en ligne ; les messages sont effacés au bout
  de **3 ans**.
- **Le tuteur IA** : ce que l'élève lui écrit part chez un prestataire aux États-Unis, sans nom
  ni adresse ajoutés. Il est **en pause** depuis le 2026-11-03 ; les conversations sont effacées
  **un an** après le dernier message.
- **Les signalements de bug** : la description et la capture d'écran, effacées **90 jours après
  leur traitement**, un an au plus après l'envoi.
- **La mesure d'audience** : vitesse des pages et pages vues, **sans cookie** et sans savoir qui
  visite ; les mesures gardées chez nous sont effacées au bout de **90 jours**.
- **Le carnet de liaison** : les adresses des parents, l'état de chaque lien et le journal des
  courriels envoyés. Le carnet montre aux parents le travail de l'enfant, **jamais ses notes**.
  L'adresse est effacée 90 jours après que l'élève n'est plus dans aucune classe, ou aussitôt si
  la personne répond « Je ne suis pas le parent » ou si le prof la retire.

Suivent les mêmes informations rangées autrement, pour qu'un contrôleur les trouve d'un coup
d'œil : la liste des **prestataires** (hébergement de la base et du site à Paris, Google, envoi
des courriels, tuteur), les données qui **quittent l'Union européenne** (connexion Google, tuteur),
les **protections** (règles d'accès sur chaque table, mots de passe chiffrés, sessions de 30 jours
au plus, trace des modifications), un tableau de **toutes les durées de conservation**, les
précautions propres aux **mineurs**, et les **droits** des personnes (écrire à contact@chiph.re,
ou se plaindre à la CNIL).

Ce registre ne contient **aucune donnée** d'élève : il décrit des catégories (« adresse e-mail du
parent »), jamais des personnes.

### Comment s'en servir

- **David** : remplir l'en-tête (son nom ou celui de sa structure, son adresse postale, son
  représentant légal, et s'il a un délégué à la protection des données : sinon « Non désigné ») ;
  trancher la question du début (voir plus bas) ; confirmer les bases légales marquées « À
  CONFIRMER » ; garder une copie signée du contrat de chaque prestataire.
- **À chaque nouvel usage des données** (nouvelle fonction, nouveau prestataire, nouvelle durée) :
  ajouter ou corriger la fiche, monter la version et écrire une ligne dans l'historique, en bas.
- **Claude** : quand un changement de code touche une durée de conservation, un prestataire ou une
  donnée collectée, mettre à jour ce registre **et** la politique de confidentialité dans la même
  PR : les deux doivent dire la même chose.
- **Prof, élève, parent** : ne la voient pas. Leur version est la politique de confidentialité,
  page publique du site.

### Les décisions et pourquoi

- **Chiphre se déclare responsable des données** (et non simple prestataire d'une école), parce
  que c'est Chiphre qui décide à quoi elles servent. La question reste ouverte en tête du
  registre : si un jour un établissement déploie Chiphre et décide lui-même, l'établissement
  deviendra le responsable et il faudra un contrat avec lui.
- **Base de données rapatriée en France** (2026-06-15) : elle était aux États-Unis ; depuis, les
  données des élèves ne quittent plus l'Union européenne pour l'hébergement.
- **Le carnet de liaison repose sur l'« intérêt légitime »** (2026-11-17), pas sur un
  consentement : informer les parents fait partie du suivi scolaire, et chaque parent peut arrêter
  les courriels en un clic. Quand le parent confirme son adresse, il ne donne donc pas son accord
  au sens de la loi.
- **Mesure d'audience sans cookie** : aucune bannière de cookies n'est nécessaire, et on ne sait
  jamais quel élève a vu quelle page.
- **Signalements effacés au bout de 90 jours** (2026-12-19) : auparavant rien ne les effaçait ;
  une capture d'écran d'élève ne doit pas rester sans limite.

### Ce qu'on pourrait améliorer

- **L'en-tête est vide** : responsable, adresse, représentant, délégué (écarts T14 et T15).
- **Cinq bases légales restent « À CONFIRMER »** : comptes, suivi du travail, tuteur IA, accord
  des parents, invitations de cours particulier.
- **Le lien de l'accord des parents est gardé en clair** dans la base (le prof et l'admin peuvent
  le lire), alors que ceux du carnet de liaison et des invitations ne sont gardés que hachés.
- **Le tuteur IA** : le contrat avec le prestataire américain et la promesse qu'il ne garde rien
  sont à vérifier avant toute reprise (T13).
- **Les sauvegardes** sont citées comme protection, mais aucune restauration n'a jamais été
  essayée (T19).
- **Plusieurs lignes portent « non vérifié »** : elles dépendent de contrats (chiffrement chez
  l'hébergeur, durée des journaux d'envoi des courriels) que seul David peut lire.

---

## ⚠️ Préalable : responsable de traitement ou sous-traitant ?

Cette question conditionne **toutes** les fiches ci-dessous et doit être tranchée :

- **Si des établissements scolaires déploient UbuMaths** et décident eux-mêmes des finalités
  (qui sont leurs élèves, quelles données suivre), alors **l'établissement est responsable de
  traitement** et **UbuMaths est sous-traitant** (art. 28). Dans ce cas il faut un **contrat de
  sous-traitance (DPA)** avec chaque établissement, et le présent registre relève de l'**art. 30.2**
  (registre du sous-traitant).
- **Si UbuMaths fournit le service en direct** aux élèves/familles et décide des finalités, alors
  **UbuMaths est responsable de traitement** (art. 30.1) — c'est l'hypothèse retenue ci-dessous.

👉 **[À CONFIRMER]** : adapter l'en-tête et les bases légales selon le cas (les deux peuvent
coexister : responsable pour le grand public, sous-traitant pour les établissements).

_Vérifié le 2026-12-08._

---

## Liste des traitements

| N°  | Traitement                                            | Base légale principale                                      | Données sensibles ? |
| --- | ----------------------------------------------------- | ----------------------------------------------------------- | ------------------- |
| T1  | Gestion des comptes et authentification               | [Contrat / Consentement — À CONFIRMER]                      | Non                 |
| T2  | Suivi pédagogique et progression                      | [Intérêt légitime / Mission d'intérêt public — À CONFIRMER] | Non                 |
| T3  | Gamification et récompenses                           | Intérêt légitime                                            | Non                 |
| T4  | Communications transactionnelles (emails)             | Contrat / Intérêt légitime                                  | Non                 |
| T5  | Messagerie et collaboration temps réel                | Contrat / Intérêt légitime                                  | Non                 |
| T6  | Assistance IA — tuteur/chat + RAG (Groq, HuggingFace) | [Intérêt légitime / Consentement — À CONFIRMER]             | Non                 |
| T7  | Support et signalement de bugs                        | Intérêt légitime                                            | Non                 |
| T8  | Mesure d'audience et performance technique            | Intérêt légitime                                            | Non                 |
| T9  | Carnet de liaison (information des parents)           | Intérêt légitime (art. 6.1.f)                               | Non                 |
| T10 | Accord des parents (consentement, art. 8)             | [Obligation légale — À CONFIRMER]                           | Non                 |
| T11 | Invitations de cours particulier                      | [Mesures précontractuelles — À CONFIRMER]                   | Non                 |

> Aucune **donnée sensible** au sens de l'art. 9 (santé, opinions, etc.) n'est traitée. ⚠️ Les
> données concernent en grande partie des **mineurs** → vigilance renforcée (voir § dédié en fin de doc).

_Vérifié le 2026-12-08._

---

## Fiches détaillées

### T1 — Gestion des comptes et authentification

| Champ                              | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Créer et gérer les comptes ; authentifier les utilisateurs (email/mot de passe et Google OAuth) ; gérer les rôles (élève, enseignant, admin — il n'existe pas de rôle parent : un parent agit par le lien de consentement et par l'enseignant) et l'appartenance aux classes.                                                                                                                                                                                                                                                                                   |
| **Base légale**                    | [À CONFIRMER] — exécution du contrat (art. 6.1.b) et/ou consentement (art. 6.1.a). Pour les mineurs : consentement du titulaire de l'autorité parentale (art. 8).                                                                                                                                                                                                                                                                                                                                                                                               |
| **Personnes concernées**           | Élèves (souvent mineurs), enseignants, administrateurs ; parents seulement via l'e-mail de consentement (pas de compte).                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Catégories de données**          | Identité (prénom, nom ; aucun pseudonyme en base), email, mot de passe (haché — jamais en clair), identifiants OAuth Google, rôle, classe/établissement, dates de création/connexion ; statut du consentement parental (détail : T10) et **déclaration d'âge** (`age_declaration`, `age_declared_at` : « 15 ans ou plus » en 2nde) ; **adresse personnelle de l'élève**, facultative, pour un compte à identifiant (`student_emails` : adresse, dates de demande et de confirmation, empreinte du lien), pour se connecter et recevoir « Mot de passe oublié ». |
| **Source**                         | Saisie directe par l'utilisateur ou import par l'enseignant ; Google (OAuth) ; adresse personnelle de l'élève : son parent ou l'enseignant, puis confirmée par l'élève.                                                                                                                                                                                                                                                                                                                                                                                         |
| **Destinataires / sous-traitants** | Supabase (BDD + Auth) ; Google (OAuth) ; Brevo (courriel de confirmation de l'adresse de l'élève). L'enseignant et l'admin lisent cette adresse ; ni les autres élèves, ni les parents.                                                                                                                                                                                                                                                                                                                                                                         |
| **Transferts hors UE**             | Auth Google : USA → CCT + Data Privacy Framework. BDD : **néant** (UE/France).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Durée de conservation**          | Compte élève supprimé après 5 ans sans activité (`run_retention_c11`), son adresse personnelle avec lui ; adresse jamais confirmée : 30 jours après l'expiration du lien (7 jours) ; prof et admin : jamais purgés (cf. § Durées de conservation).                                                                                                                                                                                                                                                                                                              |
| **Mesures de sécurité**            | Hachage des mots de passe, RLS PostgreSQL, chiffrement au repos et en transit (non vérifié le 2026-12-08), cookies de session `sb-*`, contrôle d'origine contre le CSRF (pas de jeton).                                                                                                                                                                                                                                                                                                                                                                         |

**Agenda de l'enseignant (2026-12-27)** : en cours particulier, un lien d'abonnement privé envoie à
l'agenda personnel de l'enseignant (Calendrier d'Apple) la date et les heures des cours et le nom de la
classe. Ce nom est un texte libre, choisi par l'enseignant : il contient souvent le **prénom de
l'élève**, et rien n'empêche d'y écrire un nom de famille. Destinataire : Apple (iCloud), pour le
compte personnel de l'enseignant ; **stockage hors UE possible**, garanties [À CONFIRMER]. Jeton de
32 octets, gardé haché, remplaçable à tout moment. Durée : cours à venir et des 12 derniers mois,
**ceux d'une classe fermée compris**. L'agenda garde sa propre copie : un cours qui n'est plus envoyé
en disparaît à l'actualisation suivante, mais si le lien est remplacé, la dernière copie peut rester
jusqu'à ce que l'enseignant supprime l'abonnement.

**Heures prises de l'enseignant (2026-12-27)** : à l'inverse, le serveur lit le « Calendrier public »
iCloud dont l'enseignant a collé le lien, pour lui montrer ses heures déjà prises quand il ajoute un
cours. Données de l'enseignant seul ; les titres traversent le serveur sans être enregistrés,
journalisés ni affichés. Aucune donnée d'élève ne part chez Apple par cette voie. Le lien est gardé
en base, lisible par le serveur seul, jusqu'à ce que l'enseignant le retire.

_Vérifié le 2026-12-08._

### T2 — Suivi pédagogique et progression

| Champ                              | Contenu                                                                                                                                                                                                                                                       |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Enregistrer les réponses aux exercices, scores, progression, statistiques et historique d'apprentissage ; permettre à l'enseignant de suivre ses élèves.                                                                                                      |
| **Base légale**                    | [À CONFIRMER] — intérêt légitime (art. 6.1.f) ou mission d'intérêt public (art. 6.1.e) selon le cas établissement.                                                                                                                                            |
| **Personnes concernées**           | Élèves, enseignants.                                                                                                                                                                                                                                          |
| **Catégories de données**          | Réponses aux questions, scores, niveaux de maîtrise par compétence, historique d'activité, statistiques agrégées (achievements). Notes de cours du prof (PDF de son Google Drive ; consigne : aucun nom complet d'élève).                                     |
| **Source**                         | Activité de l'élève sur l'application.                                                                                                                                                                                                                        |
| **Destinataires / sous-traitants** | Supabase (BDD) ; Google Drive (notes de cours, compte du prof).                                                                                                                                                                                               |
| **Transferts hors UE**             | BDD : néant (UE/France). Notes de cours : Google (USA) → CCT + Data Privacy Framework.                                                                                                                                                                        |
| **Durée de conservation**          | Supprimées avec le compte élève, 5 ans après la dernière activité (aucune anonymisation). Notes de cours : gardées dans le Drive du prof, qui les supprime ; l'élève retiré de la classe n'y a plus accès.                                                    |
| **Mesures de sécurité**            | RLS (un élève ne voit que ses données ; le professeur unique / l'admin accède aux données de **tous** les élèves — `is_my_student`, modèle mono-professeur ; frontière sociale = école entre élèves), journal des écritures (`audit_logs`, pas des lectures). |

_Vérifié le 2026-12-08._

### T3 — Gamification et récompenses

| Champ                              | Contenu                                                                                                                                                                                                |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Finalité(s)**                    | Système de motivation : « gidouilles » (monnaie), cartes VIP, achievements, classements ; le Palotin (compagnon) remarque le retour de l'élève après une longue absence.                               |
| **Base légale**                    | Intérêt légitime (art. 6.1.f) — engagement pédagogique.                                                                                                                                                |
| **Personnes concernées**           | Élèves.                                                                                                                                                                                                |
| **Catégories de données**          | Solde de récompenses, cartes/objets débloqués, statistiques de jeu ; jour du dernier passage et jour du retour après une longue absence (`student_last_visits`, lisible par le serveur seul).          |
| **Destinataires / sous-traitants** | Supabase (BDD + Storage public `vip-card-images` pour les images de cartes).                                                                                                                           |
| **Transferts hors UE**             | Néant (UE/France).                                                                                                                                                                                     |
| **Durée de conservation**          | Liée au compte (supprimée avec lui). Jour du dernier passage : remplacé chaque jour de présence ; jour du retour : effacé dès que le Palotin l'a salué, au plus tard au premier passage après 7 jours. |
| **Mesures de sécurité**            | RLS, validation serveur (Zod), chiffrement.                                                                                                                                                            |

_Vérifié le 2026-12-08._

### T4 — Communications transactionnelles (emails)

| Champ                              | Contenu                                                                                                           |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Envoi d'emails de service : vérification de compte, réinitialisation de mot de passe, notifications, invitations. |
| **Base légale**                    | Exécution du contrat (art. 6.1.b) / intérêt légitime (art. 6.1.f).                                                |
| **Personnes concernées**           | Tous les utilisateurs.                                                                                            |
| **Catégories de données**          | Email, prénom/nom, contenu de la notification.                                                                    |
| **Destinataires / sous-traitants** | Brevo (envoi d'emails) ; Supabase Auth (emails d'authentification).                                               |
| **Transferts hors UE**             | Brevo : société française (UE) → **néant**. [À CONFIRMER] (non vérifié le 2026-12-08).                            |
| **Durée de conservation**          | [À COMPLÉTER] — logs d'envoi chez Brevo conservés [X] mois (non vérifié le 2026-12-08).                           |
| **Mesures de sécurité**            | Connexions chiffrées (TLS), clés API en variables d'environnement.                                                |

_Vérifié le 2026-12-08._

### T5 — Messagerie et collaboration temps réel

| Champ                              | Contenu                                                                                                                                                                             |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Messagerie/chat, présence et fonctionnalités temps réel entre utilisateurs autorisés.                                                                                               |
| **Base légale**                    | Exécution du contrat / intérêt légitime.                                                                                                                                            |
| **Personnes concernées**           | Élèves, enseignants.                                                                                                                                                                |
| **Catégories de données**          | Messages, métadonnées (auteur, horodatage, statut de présence).                                                                                                                     |
| **Destinataires / sous-traitants** | Supabase (BDD + Realtime).                                                                                                                                                          |
| **Transferts hors UE**             | Néant (UE/France).                                                                                                                                                                  |
| **Durée de conservation**          | 3 ans.                                                                                                                                                                              |
| **Mesures de sécurité**            | RLS, modération (marquage du chat sur une liste de mots en six catégories, en base, sans bloquer l'envoi ; aucun filtre sur la messagerie privée), assainissement HTML (DOMPurify). |
| **Remarque**                       | Chat et messagerie privée sont dans le code (`src/lib/stores/chat.svelte.ts`, table `private_messages`) ; purge à 3 ans par `run_cleanup_expired_data`.                             |

_Vérifié le 2026-12-08._

### T6 — Assistance IA (tuteur/chat + RAG) — **en pause depuis le 2026-11-03**

Pause décidée par David (D21) ; rien ne coupe la route : elle répond tant que la clé Groq est posée
en prod (non vérifié le 2026-12-19).

| Champ                              | Contenu                                                                                                                                                                             |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Tuteur/chatbot pédagogique (`/api/chat`) et recherche augmentée (RAG).                                                                                                              |
| **Base légale**                    | [Intérêt légitime / Consentement — À CONFIRMER].                                                                                                                                    |
| **Personnes concernées**           | Élèves, enseignants.                                                                                                                                                                |
| **Catégories de données**          | Messages élève + contexte d'exercice transmis au LLM ; texte des cours indexé pour les embeddings et, quand le RAG est activé (`ENABLE_RAG`), la question de l'élève.               |
| **Destinataires / sous-traitants** | **Groq** (LLM, llama-3.3-70b) ; **HuggingFace** (embeddings RAG, `multilingual-e5-large` ; non activé en prod d'après le registre des sous-traitants, (non vérifié le 2026-12-08)). |
| **Transferts hors UE**             | **USA → CCT** (Groq + HuggingFace). [DPA / zero-retention à confirmer] (non vérifié le 2026-12-08).                                                                                 |
| **Durée de conservation**          | Dépend du prestataire — exiger une politique **« zero data retention »**.                                                                                                           |
| **Mesures de sécurité**            | Minimisation (aucun nom ni e-mail ajouté ; le texte tapé par l'élève part tel quel), rate-limiting, clés API serveur.                                                               |
| **Remarque**                       | Groq et HuggingFace sont listés au [registre des sous-traitants](registre-sous-traitants.md) (cf. [README](README.md) §7).                                                          |

_Vérifié le 2026-12-08._

### T7 — Support et signalement de bugs

| Champ                              | Contenu                                                                                                                                                                                                                              |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Finalité(s)**                    | Recevoir et traiter les signalements de bugs et demandes de support.                                                                                                                                                                 |
| **Base légale**                    | Intérêt légitime (art. 6.1.f).                                                                                                                                                                                                       |
| **Personnes concernées**           | Tous les utilisateurs.                                                                                                                                                                                                               |
| **Catégories de données**          | Description du problème, image de la page (retirable avant l'envoi, mots de passe masqués, jamais en messagerie), identifiant utilisateur, contexte technique ; dans un exercice, la question affichée, la réponse et sa correction. |
| **Destinataires / sous-traitants** | Supabase (BDD + Storage privé pour captures).                                                                                                                                                                                        |
| **Transferts hors UE**             | Néant (UE/France).                                                                                                                                                                                                                   |
| **Durée de conservation**          | 90 jours après le traitement, 1 an au plus après l'envoi (tâche du dimanche `/api/cron/bug-reports-retention`, D48, 2026-12-19 : fichiers du dossier puis ligne) ; plus tôt à la main par l'admin, ou avec le compte.                |
| **Mesures de sécurité**            | Bucket privé `bug-report-screenshots` (l'auteur lit son dossier, l'admin tout), liens signés d'1 h (24 h dans un export), RLS.                                                                                                       |

_Vérifié le 2026-12-08._

### T8 — Mesure d'audience et performance technique

| Champ                              | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Statistiques d'usage et de performance (Web Vitals) pour améliorer le service.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Base légale**                    | Intérêt légitime (art. 6.1.f).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Personnes concernées**           | Tous les visiteurs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Catégories de données**          | Pages vues, métriques de performance, données techniques agrégées/anonymisées. Depuis novembre 2026, aussi **chez nous** (table `web_vital_samples`) : heure arrondie à l'heure, page sous sa forme générique (identifiant de route, jamais l'adresse réelle), indicateur, valeur, type d'appareil (mobile, tablette, ordinateur). Depuis décembre 2026, l'indicateur peut aussi être `NAV`, le temps d'un changement de page dans le site : **une seule mesure par visite**, tirée au hasard (le serveur n'en garde qu'une par envoi), pour que le parcours d'une visite ne se lise pas dans la table. Les lignes d'un même envoi restent reliables entre elles par qui lit la base (même transaction, même heure arrondie, même appareil) : au plus quatre pages génériques par visite (arrivée, pire clic, changement de page tiré, page affichée à l'envoi), sans chemin réel ni compte. Ni compte, ni adresse IP, ni navigateur, ni identifiant de visite. |
| **Destinataires / sous-traitants** | Vercel (Analytics + Speed Insights — **sans cookie**). Table `web_vital_samples` : Supabase (hébergeur de la base, UE), lecture des lignes par l'admin seul. Le relevé mensuel (GitHub Actions, issue publique du dépôt) ne reçoit que des résultats calculés, par jours entiers : nombre de mesures par page, et 75ᵉ centile à partir de 5 mesures.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Transferts hors UE**             | Vercel : société US → CCT (non vérifié le 2026-12-08). Traitement réalisé sur les fonctions **cdg1/Paris**. Table `web_vital_samples` : aucun (base en UE, eu-west-3).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **Durée de conservation**          | Selon Vercel (données agrégées). Table `web_vital_samples` : **90 jours** (purge hebdomadaire `purge_web_vital_samples`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Mesures de sécurité**            | Mesure **sans cookie** et sans identifiant persistant. Table `web_vital_samples` : écrite par le serveur seul, qui ne se sert pas de la session et n'accepte que les pages du site ; pages d'admin non mesurées. L'adresse IP ne sert qu'à limiter le nombre d'envois : son empreinte (SHA-256, un **pseudonyme** et non une donnée anonyme) reste dans `rate_limits` jusqu'à la purge quotidienne (au plus ~26 h), sans lien avec les mesures. Risque résiduel : l'heure d'une mesure est arrondie, mais l'ordre d'écriture des lignes reste lisible par qui a accès à la base (admin).                                                                                                                                                                                                                                                                                                                                                                        |
| **Remarque**                       | Cohérent avec les mentions légales (« aucun cookie de mesure d'audience ») : Vercel Analytics et Speed Insights fonctionnent sans cookie.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

_Vérifié le 2026-12-08._

---

### T9 — Carnet de liaison (information des parents)

Mis en place par le chantier `partage-parents` (novembre 2026). Décision :
[ADR 0040](../../adr/0040-carnet-de-liaison-lien-par-parent.md) ; fonctionnement :
[carnet-de-liaison.md](../carnet-de-liaison.md).

| Champ                              | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Informer les parents du travail de leur enfant, sans compte : une page par parent et par élève (le carnet de liaison), et des courriels seulement quand quelque chose ne va pas (évaluation non faite, révisions en retard, inactivité), plus un message positif par trimestre s'il y a du vrai à dire. Activé par le professeur, classe par classe.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Base légale**                    | **Intérêt légitime** (art. 6.1.f), tranché le 2026-11-17 et écrit dans la politique de confidentialité ; à revoir (mission d'intérêt public, art. 6.1.e) si un établissement déploie Chiphre. L'information des titulaires de l'autorité parentale court jusqu'à 18 ans ; un élève majeur obtient l'arrêt auprès du professeur. La confirmation de l'adresse par le parent n'a **pas** valeur de consentement.                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Personnes concernées**           | Élèves des classes dont le professeur a activé le carnet ; leurs parents (deux adresses au plus par élève) ; une personne dont l'adresse a été saisie par erreur (elle ne reçoit qu'un courriel de confirmation).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Catégories de données**          | **Parent** : adresse e-mail et son empreinte (sha256), état (en attente, confirmée, refusée, invalide, retirée), origine (consentement, professeur, élève), dates de confirmation et d'arrêt des courriels ; empreinte des liens et des jetons de courriel (jamais en clair), expiration, révocation, nombre et date du dernier accès ; journal des courriels envoyés (date, nature, motifs — sans l'adresse). **Élève** (lu, non copié) : prénom, palier de jours de travail par semaine (0, 1, 2-3, 4+ ; 5 semaines), nombre de révisions en retard, évaluations faites ou non avec échéance (**jamais la note**), liens du cahier et du cours de sa classe ; en cours particulier : prochains cours (date, heures, annulé ou déplacé), nom et dates des vacances, fuseau horaire. Épisodes d'exception (motif, dates). Aucune date de naissance. |
| **Destinataires / sous-traitants** | Le détenteur du lien (le parent) ; l'élève lui-même (même carnet, et la liste des courriels envoyés, jamais les adresses) ; le professeur de la classe (adresses et état des liens, jamais les empreintes). Brevo (envoi des courriels) ; Supabase (hébergement) ; Vercel (hébergement ; les journaux d'exécution gardent l'adresse de la page, jeton compris (non vérifié le 2026-12-08)).                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Transferts hors UE**             | Brevo : société française (UE) → néant [À CONFIRMER] (non vérifié le 2026-12-08). Vercel : société US → CCT, traitement réalisé sur les fonctions **cdg1/Paris**.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Durée de conservation**          | Adresse : tant que l'élève est membre d'une classe active ; **effacée 90 jours** après qu'il n'en a plus aucune (passage quotidien) ; effacée aussitôt si le destinataire répond « Je ne suis pas le parent » ou si le professeur la retire (l'empreinte reste alors pour bloquer la ressaisie, jusqu'à l'effacement des 90 jours). Lien : expire à la **fin de l'année scolaire de l'école** (le 31 août si elle n'a pas saisi ses dates) ; effacé avec l'adresse. Épisodes d'exception : effacés avec l'adresse. Journal des courriels : chaque ligne **effacée 1 an** après l'envoi (passage quotidien, Q42). Tout est supprimé avec le profil de l'élève.                                                                                                                                                                                       |
| **Mesures de sécurité**            | Jetons de 32 octets aléatoires, stockés hachés ; accès par fonctions `SECURITY DEFINER` réservées au serveur, aucune policy `anon` ; pages `noindex`, `Cache-Control: private, no-store`, aucun Referer ; jeton masqué dans la mesure d'audience et dans le journal des erreurs ; limites de débit par IP et par adresse ; confirmation et refus par bouton (un antivirus de messagerie qui ouvre le lien ne confirme rien) ; réponse identique que l'adresse soit connue ou non (« J'ai perdu mon lien ») ; la forme du carnet est filtrée côté serveur (une donnée ajoutée par erreur ne descend pas).                                                                                                                                                                                                                                            |
| **Droits**                         | Le parent arrête les courriels en un clic (le carnet reste ouvert) ; le destinataire d'une confirmation se déclare « pas le parent » (adresse effacée) ; l'élève voit exactement ce que voient ses parents ; un élève majeur obtient la coupure du partage auprès du professeur. Autres droits : § Droits des personnes concernées.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Remarque**                       | La politique de confidentialité publique (`/legal/confidentialite`, version 1.8 du 2026-12-23) décrit ce traitement : § 3.3, 4, 5.2, 6, 7 et 8.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

_Vérifié le 2026-12-08._

### T10 — Accord des parents (consentement, art. 8)

Fonctionnement : [consentement-parental.md](consentement-parental.md).

| Champ                              | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Recueillir l'accord d'un titulaire de l'autorité parentale avant qu'un élève de moins de 15 ans utilise pleinement Chiphre, et pouvoir **prouver** cet accord (art. 7.1). Une fois l'accord donné, l'adresse sert aussi au lien « Mot de passe oublié » d'un enfant qui se connecte avec un identifiant, et devient une adresse confirmée du carnet de liaison (T9) quand le professeur l'active.                                                                                                                                                                                                                                                             |
| **Base légale**                    | [À CONFIRMER] — obligation légale (art. 6.1.c) : l'art. 8 impose l'accord, l'art. 7.1 impose de pouvoir le démontrer.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Personnes concernées**           | Élèves soumis à l'accord : tout niveau sauf 1re et terminale, sauf l'élève de Seconde qui a répondu « 15 ans ou plus », et l'élève de niveau inconnu ; leurs parents ; une personne dont l'adresse a été tapée par erreur (elle reçoit le courriel, rien ne se passe si elle ne clique pas).                                                                                                                                                                                                                                                                                                                                                                  |
| **Catégories de données**          | **Parent** : adresse e-mail. Une colonne `parent_name` existe, mais aucun écran ne la remplit (relevé du 2026-12-21). **Demande** (`parental_consents`) : état (en attente, accordé, expiré), empreinte du lien (le code n'est plus gardé ; les codes des demandes créées avant le 2026-12-21 restent en clair jusqu'au retrait de l'ancienne colonne, T52), échéance du lien (7 jours), nombre de courriels envoyés (5 au plus) et date du dernier. **Preuve** : date, adresse IP et navigateur du clic du parent. **Élève** : les marques du profil (accord exigé, date de l'accord, fin du délai de 30 jours, réponse à la question d'âge) relèvent de T1. |
| **Source**                         | Adresse tapée par le professeur, par le parent qui inscrit son enfant, ou par l'admin dans une invitation de cours particulier (T11) ; preuve relevée par le serveur au clic du parent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Destinataires / sous-traitants** | Le professeur et l'admin (adresse, état, envois, preuve) ; le parent par son lien (prénom et niveau de l'enfant, nom du professeur, jamais la preuve) ; l'élève ne voit que l'état de son accord. Brevo (envoi du courriel) ; Supabase (hébergement).                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Transferts hors UE**             | Brevo : société française (UE) → néant [À CONFIRMER] (non vérifié le 2026-12-21). Base : néant (UE/France).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Durée de conservation**          | Aucune purge propre : la demande et sa preuve restent tant que le compte de l'élève existe, et partent avec lui (suppression du compte, ou 5 ans sans activité, `run_retention_c11`). D'un accord donné, il reste ensuite 1 an la date de l'accord, celle de la suppression et l'empreinte de l'adresse du parent (`parental_consent_proofs`). Une demande remplacée (adresse changée) reste, à l'état « expiré ».                                                                                                                                                                                                                                            |
| **Mesures de sécurité**            | La preuve (date, IP, navigateur, passage à « accordé ») n'est écrite que par `grant_parental_consent`, appelée par le serveur au clic du parent ; le professeur et l'admin ne peuvent ni l'écrire ni la déplacer vers un autre élève (garde `guard_parental_consent_proof`, Q76). Adresse figée une fois l'accord donné ; changer l'adresse d'une demande en attente envoie un nouveau lien et ferme l'ancien. 5 courriels au plus par demande ; jamais vers une adresse `@eleves.chiph.re`. RLS : professeur (`is_my_student`) et admin seulement.                                                                                                           |
| **Droits**                         | Le parent ne retire pas son accord en ligne : il écrit à contact@chiph.re. Autres droits : § Droits des personnes concernées.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

_Vérifié le 2026-12-21._

### T11 — Invitations de cours particulier

Fonctionnement : [comptes-classes-ecoles.md § Admin : cours particuliers](../comptes-classes-ecoles.md#admin--cours-particuliers).

| Champ                              | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Finalité(s)**                    | Permettre à l'admin d'inviter par courriel le parent d'un élève de cours particulier (école réglée `is_private_lessons`) : le lien crée le compte de l'enfant dans sa classe, recueille les CGU et l'accord du parent (T10, à tout âge) dans le même formulaire, et active le carnet de liaison (T9). Élève qui a déjà un compte : le lien recueille le seul accord du parent, puis l'élève change d'école et de classe.                                                                      |
| **Base légale**                    | [À CONFIRMER] — mesures précontractuelles prises à la demande du parent (art. 6.1.b).                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Personnes concernées**           | L'enfant invité ; son parent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Catégories de données**          | Prénom de l'enfant, adresse e-mail du parent, niveau ; empreinte du lien (sha256, jamais le lien en clair), échéance (7 jours), date du dernier envoi, nombre de courriels (5 au plus), dates d'annulation, de réservation et d'utilisation ; compte et classe créés, nom donné à cette classe ; admin qui a invité. Passage d'un compte existant : l'élève visé et, s'il y a lieu, sa nouvelle adresse (effacée dès l'accord ou l'annulation, lue par le serveur et montrée à l'admin seul). |
| **Source**                         | Saisie par l'admin.                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Destinataires / sous-traitants** | L'admin et le professeur (lecture) ; la page du lien ne montre que le prénom, le niveau, l'école et l'échéance, jamais l'adresse. Brevo (courriel d'invitation, puis courriel final avec l'identifiant de l'enfant et le lien du carnet) ; Supabase (hébergement) ; Vercel (hébergement ; ses journaux d'exécution gardent l'adresse de la page, lien compris (non vérifié le 2026-12-21)).                                                                                                   |
| **Transferts hors UE**             | Brevo : société française (UE) → néant [À CONFIRMER] (non vérifié le 2026-12-21). Vercel : société US → CCT, traitement sur les fonctions **cdg1/Paris**.                                                                                                                                                                                                                                                                                                                                     |
| **Durée de conservation**          | **Effacée 30 jours après sa fin** (utilisation, annulation, sinon expiration), tâche quotidienne `/api/cron/invitations-cours-particulier` ; plus tôt si le compte créé est supprimé. À l'utilisation, l'adresse du parent est recopiée dans l'accord (T10) et suit sa durée.                                                                                                                                                                                                                 |
| **Mesures de sécurité**            | Aucune policy `anon`, aucune écriture par un compte connecté : le serveur écrit après sa garde de rôle. Lien de 32 octets aléatoires, gardé haché, à usage unique ; lecture par le lien réservée au serveur, même réponse pour un lien inconnu, expiré, annulé ou utilisé. 20 invitations ou renvois par heure et par admin ; limite d'inscriptions par adresse IP. Un compte resté à moitié créé est supprimé la nuit suivante.                                                              |
| **Droits**                         | Le parent ne reçoit rien tant que l'admin ne l'a pas invité ; il peut ignorer le courriel (invitation effacée 30 jours après l'expiration du lien). Autres droits : § Droits des personnes concernées.                                                                                                                                                                                                                                                                                        |

_Vérifié le 2026-12-21._

---

## Récapitulatif des sous-traitants (art. 28)

| Sous-traitant          | Rôle                                                              | Siège       | Localisation des données               | Garanties / encadrement                                        |
| ---------------------- | ----------------------------------------------------------------- | ----------- | -------------------------------------- | -------------------------------------------------------------- |
| **Supabase Inc.**      | Hébergement BDD, Auth, Storage, Realtime                          | Singapour   | **UE — France (AWS eu-west-3, Paris)** | DPA Supabase ; chiffrement ; UE → **pas de transfert hors UE** |
| **Vercel Inc.**        | Hébergement application + fonctions                               | USA         | Fonctions **cdg1/Paris (UE)**          | DPA Vercel ; **CCT** (société US)                              |
| **Google LLC**         | Authentification OAuth / Classroom (+ Gmail API emails élèves)    | USA         | USA                                    | **CCT + Data Privacy Framework**                               |
| **Brevo (Sendinblue)** | Emails transactionnels (consentement parental, carnet de liaison) | France (UE) | UE                                     | DPA ; UE — pas de transfert hors UE [À CONFIRMER]              |
| **Groq Inc.**          | LLM tuteur/chat (`/api/chat`)                                     | USA         | USA                                    | **CCT** ; exiger zero-retention [À CONFIRMER]                  |
| **Hugging Face Inc.**  | Embeddings RAG (`multilingual-e5-large`, non activé)              | USA         | USA                                    | **CCT** [DPA à confirmer]                                      |
| **Vercel (Analytics)** | Mesure d'audience/perf **sans cookie**                            | USA         | USA (agrégé)                           | **CCT** ; cookieless                                           |

> Penser à conserver une **copie signée du DPA** de chaque sous-traitant. Sièges, garanties et DPA de
> ce tableau : contrats, non vérifié le 2026-12-08. Sentry, listé au registre des sous-traitants,
> n'est pas branché (aucun SDK dans le code).

_Vérifié le 2026-12-08._

---

## Transferts de données hors Union Européenne

| Destinataire      | Pays          | Encadrement                                                 | Donnée concernée                                                                                                            |
| ----------------- | ------------- | ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Google LLC        | USA           | Clauses Contractuelles Types (CCT) + Data Privacy Framework | Identifiants d'authentification (OAuth), emails élèves (Gmail API) ; notes de cours du prof (PDF, sans nom complet d'élève) |
| Vercel Inc.       | USA (société) | CCT — traitement effectif en UE (cdg1)                      | Logs techniques, métriques (sans cookie)                                                                                    |
| Groq Inc.         | USA           | CCT (exiger zero-retention)                                 | Messages élève + contexte d'exercice (tuteur/chat)                                                                          |
| Hugging Face Inc. | USA           | CCT                                                         | Texte des cours indexé et question de l'élève, si le RAG est activé                                                         |

> **L'hébergement de la base de données ne donne plus lieu à aucun transfert hors UE** depuis la
> migration du **15 juin 2026** (us-east-2/Ohio, USA → **eu-west-3/Paris, France**).
>
> Les encadrements (CCT, DPF) sont contractuels (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

---

## Mesures de sécurité techniques et organisationnelles (TOMs)

- **Chiffrement** : au repos (base et stockage) et en transit (TLS/HTTPS) (non vérifié le 2026-12-08).
- **Contrôle d'accès** : Row Level Security (RLS) PostgreSQL sur l'ensemble des tables du schéma
  `public` (lu en prod le 2026-12-08) ; séparation stricte des rôles ; clé de service
  (`SUPABASE_SERVICE_ROLE_KEY`) côté serveur uniquement.
- **Authentification** : mots de passe hachés ; OAuth ; cookies de session `sb-*` (`sameSite=lax`,
  30 jours au plus, **pas `httpOnly`** : le client navigateur les lit) ; protection CSRF par contrôle
  d'origine.
- **Validation des entrées** : schémas Zod côté serveur (règle du projet ; non vérifié route par
  route le 2026-12-08).
- **Minimisation** : ne sont collectées que les données nécessaires aux finalités.
- **Journalisation** : `audit_logs` (écritures sur `profiles`, `exercise_completions`,
  `student_exercise_mastery` ; 60 jours ; à la suppression d'un compte, ses lignes perdent les
  valeurs copiées, l'IP et le navigateur, D50) ; logs d'accès de Supabase et Vercel (non vérifié le 2026-12-08).
- **Gestion des secrets** : variables d'environnement (Vercel) ; rotation des clés réalisée le
  15 juin 2026 (mots de passe BDD + clés API) (non vérifié le 2026-12-08).
- **Sauvegardes** : une sauvegarde chiffrée (gpg, AES-256) de la base et des fichiers déposés,
  chaque nuit, sur le Mac mini du responsable de traitement, gardée 30 jours puis supprimée ; une
  répétition de restauration par semaine ([sauvegarde-de-nuit.md](../../pratiques/sauvegarde-de-nuit.md)).
  Offre gratuite de Supabase : aucune sauvegarde chez l'hébergeur (David, 2026-12-08). Un compte
  supprimé reste donc au plus 30 jours dans ces sauvegardes (politique de confidentialité, § 7).
- **Sous-traitance** : DPA avec chaque sous-traitant ; localisation UE privilégiée (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

---

## Durées de conservation (récapitulatif)

> Durées reprises de la **politique de confidentialité §7** — à valider et à tenir **cohérentes
> entre les deux documents** (toute modification ici doit être répercutée sur la page publique).

| Donnée                                   | Durée de conservation                                                                           |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Profil utilisateur (élève)               | Supprimé après 5 ans sans activité, ou sur demande                                              |
| Données pédagogiques                     | Supprimées avec le profil, après 5 ans sans activité                                            |
| Conversations avec le tuteur IA          | 1 an après le dernier message                                                                   |
| Préinscriptions non activées             | 1 an                                                                                            |
| Messages                                 | 3 ans                                                                                           |
| Logs techniques                          | 30 jours (journaux d'erreurs) ; `audit_logs` 60 jours                                           |
| Signalements de bugs (et leur capture)   | 90 jours après leur traitement, 1 an au plus après leur envoi                                   |
| Invitations de cours particulier         | 30 jours après leur fin                                                                         |
| Adresse personnelle de l'élève           | Avec le compte, ou dès son retrait ; jamais confirmée : 30 jours après l'expiration du lien     |
| Accord des parents (adresse et preuve)   | Avec le compte de l'élève ; preuve minimale (dates, empreinte) 1 an après                       |
| Journal des courriels aux parents        | 1 an après l'envoi                                                                              |
| Adresses des parents (carnet de liaison) | 90 jours après que l'élève n'est plus dans aucune classe active ; aussitôt sur refus ou retrait |
| Liens du carnet de liaison               | Expirent à la fin de l'année scolaire de l'école (31 août par défaut) ; effacés avec l'adresse  |

Purges : `run_cleanup_expired_data` (pg_cron `rgpd-retention-cleanup`, dimanche 03:00 UTC, actif en
prod) et les tâches Vercel `/api/cron/carnet-de-liaison`, `/api/cron/invitations-cours-particulier` et
`/api/cron/bug-reports-retention`.

_Vérifié le 2026-12-08._

---

## Spécificités « données de mineurs »

- L'application s'adresse en grande partie à des **élèves mineurs** → vigilance renforcée (CNIL,
  art. 8 RGPD).
- **Consentement parental** : pour les moins de 15 ans (France), recueillir/encadrer le consentement
  du titulaire de l'autorité parentale, ou s'appuyer sur le cadre de l'établissement scolaire.
- **Minimisation** stricte : pas de données superflues, pas de finalité commerciale (non vérifié le 2026-12-08), **aucun
  cookie publicitaire ni de suivi**.
- **Information adaptée** : politique de confidentialité accessible et compréhensible.
- **Droits** : accès, rectification, effacement, portabilité, opposition — exercés via
  contact@chiph.re ; réclamation possible auprès de la CNIL.

_Vérifié le 2026-12-08._

---

## Droits des personnes concernées

Conformément aux art. 15 à 22 du RGPD : droit d'accès, de rectification, à l'effacement, à la
limitation, à la portabilité et d'opposition. Exercice à : **contact@chiph.re**.
Autorité de contrôle : **CNIL** — www.cnil.fr — 3 Place de Fontenoy, TSA 80715, 75334 PARIS CEDEX 07.

_Vérifié le 2026-12-08._

---

## Historique des révisions

| Date             | Version | Modification                                                                                                                                           |
| ---------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 28 décembre 2026 | 1.10    | T2 : notes de cours lues dans le Google Drive du prof (ADR 0061).                                                                                      |
| 27 décembre 2026 | 1.9     | T1 : adresse personnelle de l'élève (`student_emails`).                                                                                                |
| 23 décembre 2026 | 1.8     | T7 : réponse validée, attendu et verdict d'une correction ; modèle d'un contrôle ou d'un jeu joint quand l'admin lit, pas écrit avant la correction.   |
| 23 décembre 2026 | 1.7     | T7 : image de la page jointe à un signalement, retirable ; politique de confidentialité v1.8, § 3.4.                                                   |
| 23 décembre 2026 | 1.6     | T7 : question affichée et réponse en cours jointes à un signalement (« Un souci ? »).                                                                  |
| 21 décembre 2026 | 1.5     | T10 : accord des parents ; T11 : invitations de cours particulier (T50).                                                                               |
| 19 décembre 2026 | 1.4     | T7 : signalements effacés 90 jours après traitement, 1 an au plus (D48) ; lien d'export 24 h ; T6 en pause ; `audit_logs` d'un compte supprimé (D50).  |
| 17 novembre 2026 | 1.3     | T9 : journal des courriels effacé au bout d'un an (Q42).                                                                                               |
| 17 novembre 2026 | 1.2     | T9 : carnet de liaison (chantier `partage-parents`, ADR 0040) ; Brevo : courriels du carnet.                                                           |
| 22 octobre 2026  | 1.1     | T3 : présence de l'élève pour le Palotin (`student_last_visits` : jour du dernier passage, jour du retour à fêter), finalité, données et conservation. |
| 15 juin 2026     | 1.0     | Création du registre. Hébergement BDD migré USA (us-east-2) → UE/France (eu-west-3).                                                                   |

_Vérifié le 2026-12-08._
