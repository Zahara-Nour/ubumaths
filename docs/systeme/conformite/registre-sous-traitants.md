---
rubrique: rgpd
couvre:
  - src/lib/server/email/brevo.ts
  - src/lib/server/google/oauth.ts
  - src/routes/api/chat/+server.ts
  - src/lib/server/rag/embeddings.ts
  - src/lib/utils/analytics-redact.ts
verifie: 2026-12-08
---

# Les entreprises qui traitent nos données

> Revérifiée en entier le 2026-12-08 (`verifie:`) : ce que fait le code (services appelés, données
> envoyées, région des fonctions) est confronté ; ce qui relève du contrat ou du fournisseur (DPA,
> certifications, conservation chez lui) est marqué « (non vérifié le 2026-12-08) ».
>
> **DPA archivés le 2026-11-03** (écart T15) : version en vigueur de chaque DPA (Supabase, Vercel,
> Sentry, Groq, Google Cloud, Brevo) imprimée en PDF et rangée dans le dossier privé de conformité,
> **hors du dépôt** (public) (non vérifié le 2026-12-08). Reste à y ajouter, pour chacun, la preuve
> d'acceptation tirée du compte (DPA signé pour Supabase, date d'acceptation des conditions pour les
> autres).

> **Article RGPD** : Art. 28 - Sous-traitant
> **Derniere mise a jour** : 2026-12-19
> **Version** : 1.7

---

## En clair

### Ce que ça fait

Cette page est le **registre des sous-traitants** de Chiphre : la liste, exigée par la loi
(article 28 du RGPD), des entreprises qui traitent des données personnelles **pour le compte de
Chiphre**. Pour chacune, elle dit ce qu'elle fait, quelles données elle reçoit, où elle les garde
et quel contrat la lie à Chiphre (le « DPA », contrat de sous-traitance). Ce n'est pas un écran de
l'appli et elle n'est pas publiée : David la garde et la montre à la CNIL si elle la demande.

Les prestataires :

- **L'hébergeur de la base de données** (Supabase) : tous les comptes, tout le travail des élèves,
  les messages, les conversations avec le tuteur. Les données sont à **Paris** depuis le
  2026-06-15.
- **L'hébergeur du site** (Vercel) : le site tourne à **Paris** ; les fichiers sont servis par un
  réseau mondial. Il voit les journaux des visites (adresse IP, navigateur, page demandée). Il
  fait aussi la **mesure d'audience**, sans cookie ; avant l'envoi, le code secret des liens du
  carnet de liaison, des invitations de cours particulier, de l'accord des parents et des cours et
  cahiers partagés est remplacé par un mot neutre.
- **Google** : la connexion avec Google, Google Classroom (classes, rubriques, devoirs, et l'export
  des supports de cours) et Google Drive (les tableaux blancs, seulement les fichiers créés par
  l'appli). Depuis le 2026-12-28, aussi les **notes de cours** : des PDF du Drive du prof, lus par un
  compte robot qui ne voit que les dossiers partagés avec lui ; Google ne reçoit rien sur l'élève qui
  les ouvre. Les clés d'accès à Google sont gardées chiffrées. **Gmail ne sert plus à rien** depuis
  le 2026-12-18 : l'appli ne demande même plus l'autorisation d'envoyer des courriels.
- **L'envoi des courriels** (Brevo, entreprise française, à Paris) : **tous** les courriels de
  l'appli : demande d'accord aux parents, bienvenue aux élèves (la réponse va au prof), inscription
  d'un enfant par son parent, nouveau mot de passe d'un enfant, cours particuliers, carnet de
  liaison. Jamais à l'adresse inventée d'un enfant inscrit par son parent.
- **L'intelligence artificielle** (Groq, **aux États-Unis**) : le chat du Père Ubu et le tuteur.
  Elle reçoit ce que l'élève tape, **tel quel** (et ses images dans le chat), avec l'énoncé et la
  correction de l'exercice ; l'appli n'y ajoute **ni nom, ni adresse, ni identifiant**. Le tuteur
  est en pause depuis le 2026-11-03, mais rien ne le coupe.
- **Pas branchés** : un service de recherche dans les cours pour le tuteur (HuggingFace), qui
  recevrait aussi le message de l'élève ; et un service de suivi des erreurs (Sentry), remplacé par
  le journal des erreurs de notre propre base.
- **Les fichiers que le navigateur va chercher lui-même** (jsDelivr pour le Python, Typst pour les modules des PDF (figures, courbes, tableaux de variations), Plotly pour les
  graphiques Python, YouTube sans cookie pour les vidéos, unpkg pour une page de
  l'admin) : Chiphre ne leur envoie rien, mais ils voient l'adresse IP de l'élève ou du prof,
  comme tout site visité. Aucun contrat avec eux.

Suivent les **transferts hors de l'Union européenne** et ce qui les encadre (clauses types de la
Commission européenne, accord entre l'Union et les États-Unis de 2023), la **marche à suivre**
pour ajouter un prestataire, l'**historique** des versions et la **liste de contrôle** de ce
qu'un contrat doit contenir.

### Comment s'en servir

- **David** : garder les contrats. Leur texte est imprimé en PDF et rangé dans son dossier privé
  depuis le 2026-11-03 ; il reste à y joindre, pour chacun, la preuve qu'il a été accepté (date
  tirée du compte du prestataire). Obtenir de Groq, par écrit, qu'il ne garde rien des
  conversations.
- **Avant tout nouveau prestataire**, ou avant de brancher HuggingFace ou Sentry : vérifier ses
  garanties, accepter son contrat, puis mettre à jour **ce registre, le registre des traitements
  et la politique de confidentialité** ensemble.
- **Claude** : quand le code appelle un nouveau service ou lui envoie une donnée de plus, mettre ce
  registre à jour dans la même PR ; la garde de la doc le rappelle pour le code des courriels, de
  Google, du chat, de la recherche dans les cours et de la mesure d'audience.
- **Prof, élève, parent** : ne la voient pas. Leur version est la liste des prestataires de la
  politique de confidentialité, page publique du site.

### Les décisions et pourquoi

- **Base de données rapatriée à Paris** (2026-06-15) : elle était aux États-Unis ; depuis,
  l'hébergement des données des élèves ne quitte plus l'Union européenne. **Le site tourne lui
  aussi à Paris.**
- **Tous les courriels par Brevo** : d'abord ceux des parents (2026-01-16), puis ceux des élèves
  (2026-08-25), qui partaient du compte Gmail du prof. Un prestataire français, et plus besoin d'accéder à la
  messagerie du prof ; le reste de Gmail est retiré le 2026-12-18.
- **Le texte de l'élève part tel quel vers l'IA** (décision de David) : le nettoyer de toute
  information personnelle est impossible à garantir ; un avertissement, dans le chat et le tuteur,
  demande à l'élève de n'en pas écrire.
- **Mesure d'audience sans cookie**, et codes secrets des liens retirés avant l'envoi.
- **Les services appelés par le navigateur inscrits** (2026-12-18) : la police du jeu Evoland est
  désormais servie par Chiphre (plus de Google Fonts). Le Python reste chez jsDelivr : avec ses
  paquets, il pèse des centaines de Mo. Le compilateur des PDF est servi par Chiphre depuis le
  2026-12-20. Les modules des PDF, téléchargés chez Typst, y sont ajoutés le 2026-12-19.

### Ce qu'on pourrait améliorer

- **Groq** : son contrat et sa promesse de ne rien garder restent à confirmer par écrit (T13) ;
  un prestataire européen serait plus simple.
- **Les preuves d'acceptation des contrats** restent à ranger avec eux (T15).
- **Les anciennes autorisations Gmail** : les profs qui ont connecté Google avant le 2026-12-18 les
  ont encore données ; il faut compter ces comptes en prod (T46).
- **La mesure d'audience** reçoit encore en clair l'adresse des cours et cahiers partagés par lien
  secret (L215).
- **Beaucoup de lignes « non vérifié »** : lieux, certifications, conservation chez le prestataire
  sont ses déclarations, que seuls les contrats confirment.
- **Le document lui-même** : sans accents, contact « à définir » en bas, et le tableau des
  transferts ne cite ni HuggingFace ni les services appelés par le navigateur.

---

## Table des matieres

1. [Introduction](#1-introduction)
2. [Liste des sous-traitants](#2-liste-des-sous-traitants)
3. [Details par sous-traitant](#3-details-par-sous-traitant)
4. [Transferts hors UE](#4-transferts-hors-ue)
5. [Procedure de mise a jour](#5-procedure-de-mise-a-jour)

---

## 1. Introduction

Conformement a l'article 28 du RGPD, UbuMaths documente tous les sous-traitants qui traitent des donnees personnelles pour son compte. Ce registre est mis a jour lors de tout changement de sous-traitant.

### Obligations du responsable de traitement

- S'assurer que chaque sous-traitant presente des garanties suffisantes
- Conclure un contrat ou DPA (Data Processing Agreement) avec chaque sous-traitant
- Documenter les sous-traitants ulterieurs (sous-sous-traitants)
- Informer les personnes concernees des sous-traitants

_Vérifié le 2026-12-08._

---

## 2. Liste des sous-traitants

| Sous-traitant                          | Fonction                                         | Donnees traitees                                                                             | Localisation                    | DPA                         |
| -------------------------------------- | ------------------------------------------------ | -------------------------------------------------------------------------------------------- | ------------------------------- | --------------------------- |
| **Supabase**                           | Base de donnees, Auth                            | Toutes les donnees                                                                           | UE (Paris)                      | Oui                         |
| **Vercel**                             | Hebergement, CDN                                 | Logs, cookies session                                                                        | Fonctions : Paris ; CDN mondial | Oui                         |
| **Google Cloud**                       | OAuth, Classroom, Drive                          | Tokens, fichiers                                                                             | USA + UE                        | Oui                         |
| **Brevo**                              | Emails transactionnels                           | Emails destinataires (parents, eleves ; dont l'adresse personnelle d'un élève à identifiant) | UE (France)                     | Oui                         |
| **Groq**                               | API LLM (chatbot, tuteur IA)                     | Messages chatbot et tuteur                                                                   | USA                             | Oui                         |
| **Sentry**                             | Monitoring erreurs — **non utilise**             | Aucune (non branche)                                                                         | USA + UE                        | Optionnel                   |
| **Vercel** (Analytics, Speed Insights) | Mesure d'audience et de performance, sans cookie | Pages vues, métriques de chargement, agrégées                                                | USA + UE                        | DPA Vercel                  |
| **HuggingFace**                        | Embeddings RAG (tuteur IA) — **non activé**      | Extraits de cours, **et le message de l'eleve** des qu'un extrait est lisible                | USA                             | À conclure avant activation |
| **jsDelivr, Plotly, YouTube, unpkg**   | Fichiers chargés par le navigateur (§ 3.7)       | Adresse IP et navigateur de l'élève ou du prof, rien d'autre                                 | CDN mondiaux                    | Aucun (§ 3.7)               |

Localisations et DPA : déclarations des fournisseurs (non vérifié le 2026-12-08), sauf la région des
fonctions Vercel (`regions: ['cdg1']` dans `vite.config.ts`).

_Vérifié le 2026-12-08._

---

## 3. Details par sous-traitant

Adresses, liens de DPA et certifications : déclarations des fournisseurs (non vérifié le
2026-12-08).

### 3.1 Supabase Inc.

| Attribut           | Valeur                                       |
| ------------------ | -------------------------------------------- |
| **Raison sociale** | Supabase Inc.                                |
| **Adresse**        | 970 Toa Payoh North #07-04, Singapore 318992 |
| **Site web**       | https://supabase.com                         |
| **DPA**            | https://supabase.com/legal/dpa               |
| **Certifications** | SOC 2 Type II, HIPAA eligible                |

#### Donnees traitees

- Profils utilisateurs (noms, emails, roles)
- Donnees pedagogiques (exercices, progression, quiz)
- Messages et communications, dont les conversations avec le tuteur IA (`tutor_messages`)
- Tokens Google chiffres (AES-256-GCM, `src/lib/server/google/encryption.ts`)
- Donnees de gamification

#### Localisation des donnees

- **Region principale** : `eu-west-3` (Paris, France) — migration depuis `us-east-2` faite en 2026
  (projet nommé `eu-west-3` dans `supabase/migrations/20260616220000_baseline_schema.sql` ; région
  elle-même non vérifié le 2026-12-08)
- **Backups** : aucun chez Supabase (offre gratuite, David, 2026-12-08) ; la sauvegarde de nuit est
  faite et gardée par le responsable de traitement, sur son Mac mini, sans sous-traitant
  ([sauvegarde-de-nuit.md](../../pratiques/sauvegarde-de-nuit.md))
- **Pas de transfert hors UE** pour les donnees de production (non vérifié le 2026-12-08)

#### Mesures de securite

- Row Level Security (RLS) : dans les migrations
- Chiffrement au repos (AES-256), en transit (TLS 1.3), audit logs : côté Supabase (non vérifié le
  2026-12-08)

#### Lien DPA

Le DPA Supabase est disponible a : https://supabase.com/legal/dpa

**Actions requises** :

- [x] DPA standard accepte lors de la creation du projet (non vérifié le 2026-12-08)
- [ ] Conserver une copie signee du DPA

---

### 3.2 Vercel Inc.

| Attribut           | Valeur                                       |
| ------------------ | -------------------------------------------- |
| **Raison sociale** | Vercel Inc.                                  |
| **Adresse**        | 340 S Lemon Ave #4133, Walnut, CA 91789, USA |
| **Site web**       | https://vercel.com                           |
| **DPA**            | https://vercel.com/legal/dpa                 |
| **Certifications** | SOC 2 Type II                                |

#### Donnees traitees

- Logs de requetes (IP, user-agent, URLs)
- Cookies de session Supabase — **pas `httpOnly`** : le client Supabase du navigateur les lit et les
  écrit (`document.cookie`, `src/lib/utils/session-cookies.ts`) ; durée plafonnée à 30 jours
- Code source deploye
- Variables d'environnement (chiffrees, non vérifié le 2026-12-08)

#### Localisation des donnees

- **Edge Network** : Global (CDN)
- **Fonctions serverless** : `cdg1` (Paris), fixée par `regions: ['cdg1']` dans `vite.config.ts`

#### Transferts hors UE

Vercel utilise des mecanismes de transfert conformes (non vérifié le 2026-12-08) :

- Standard Contractual Clauses (SCCs)
- Adequation pour certaines regions

#### Lien DPA

Le DPA Vercel est disponible a : https://vercel.com/legal/dpa

**Actions requises** :

- [x] DPA standard accepte via ToS (non vérifié le 2026-12-08)
- [x] Region des fonctions en UE (`cdg1`)

#### Vercel Analytics et Speed Insights

Chargés côté navigateur par `src/routes/+layout.svelte` (`@vercel/analytics`,
`@vercel/speed-insights`).

- **Finalité** : mesure d'audience (pages vues) et de performance (temps de chargement).
- **Jetons retirés** : `redactAnalyticsEvent` (`src/lib/utils/analytics-redact.ts`) remplace le
  jeton des liens du carnet de liaison, des invitations de cours particulier et du consentement
  parental (`/consent/<jeton>`), des cours et cahiers partagés (`/cours/<jeton>`,
  `/cahier/<jeton>`), de la confirmation de l'adresse d'un élève et de l'agenda du professeur
  (`/agenda/<jeton>`) par `[token]` avant l'envoi ; le
  lien qui choisit un mot de passe perd ses paramètres ; le code de classe du lien d'inscription
  (`/auth/register?code=…`, écran du parent compris) devient `[code]` (depuis le 2026-12-27, L280).
- **Sans cookie** ni identifiant persistant : Vercel compte les visites par une empreinte
  quotidienne non réversible, renouvelée chaque jour (non vérifié le 2026-12-08).
- **Données** : URL de la page, référent, pays, type d'appareil et de navigateur, métriques Web
  Vitals ; agrégées, sans lien avec un compte (non vérifié le 2026-12-08).
- **Base légale** : intérêt légitime (mesure d'audience exemptée de consentement, sans cookie).
- **Couvert par** le même DPA Vercel.

---

### 3.3 Google Cloud Platform / Google Workspace

| Attribut           | Valeur                                                  |
| ------------------ | ------------------------------------------------------- |
| **Raison sociale** | Google LLC                                              |
| **Adresse**        | 1600 Amphitheatre Parkway, Mountain View, CA 94043, USA |
| **Site web**       | https://cloud.google.com                                |
| **DPA**            | https://cloud.google.com/terms/data-processing-addendum |
| **Certifications** | ISO 27001, SOC 1/2/3, FedRAMP, HIPAA                    |

#### Services utilises

| Service              | Usage                                             | Donnees                                                   |
| -------------------- | ------------------------------------------------- | --------------------------------------------------------- |
| Google OAuth         | Authentification (connexion par Google)           | Email, nom, photo profil                                  |
| Google Classroom API | Sync classes, export de supports de cours         | Cours, rubriques, eleves, devoirs, supports               |
| Google Drive API     | Synchronisation des tableaux blancs               | Fichiers créés par l'application                          |
| Google Drive API     | Notes de cours (compte de service, lecture seule) | PDF des dossiers que le prof partage avec le compte robot |
| Gmail API            | **Aucun appel** (scope retiré 2026-12-18)         | —                                                         |

#### Donnees traitees

- **OAuth tokens** : Access/refresh tokens (chiffres AES-256-GCM dans Supabase)
- **Profil Google** : Email, nom, avatar
- **Classroom** : cours, rubriques, eleves, devoirs ; ecriture des supports de cours exportés
- **Gmail** : aucun envoi ; ni module ni scope `gmail.send` depuis le 2026-12-18 (M73)

#### Scopes demandes

`GOOGLE_CLASSROOM_SCOPES` (`src/lib/server/google/oauth.ts`) :

```
openid
email
profile
classroom.courses.readonly
classroom.topics.readonly
classroom.coursework.students.readonly
classroom.courseworkmaterials
drive.file
```

> **Note** : aucun courriel ne part par Gmail : les courriels de bienvenue aux eleves passent par
> Brevo (`src/routes/api/teacher/send-welcome-email/+server.ts`), comme ceux de consentement
> parental.

#### Localisation des donnees

- Serveurs Google globaux avec options de localisation (non vérifié le 2026-12-08)
- Donnees pouvant etre stockees en UE ou USA selon configuration du compte Google de l'utilisateur
  (non vérifié le 2026-12-08)

#### Lien DPA

- **Cloud DPA** : https://cloud.google.com/terms/data-processing-addendum
- **Workspace DPA** : https://workspace.google.com/terms/dpa_terms.html

**Actions requises** :

- [x] DPA Google Cloud accepte (non vérifié le 2026-12-08)
- [ ] Verifier les parametres de localisation des donnees
- [x] Retirer le scope `gmail.send`, demandé sans usage (2026-12-18, M73)
- [ ] Jetons déjà accordés avec `gmail.send` (`google_integrations`) : les compter en prod (T46)

---

### 3.4 Brevo (ex-Sendinblue)

| Attribut           | Valeur                                       |
| ------------------ | -------------------------------------------- |
| **Raison sociale** | Brevo (anciennement Sendinblue)              |
| **Adresse**        | 106 boulevard Haussmann, 75008 Paris, France |
| **Site web**       | https://www.brevo.com                        |
| **DPA**            | https://www.brevo.com/legal/termsofuse/      |
| **Certifications** | ISO 27001, RGPD natif (entreprise francaise) |

#### Donnees traitees

- Adresses email des destinataires : parents (consentement, inscription d'un enfant, mot de passe
  d'un enfant, cours particuliers, carnet de liaison) et eleves (courriel de bienvenue). Jamais
  l'adresse fictive d'un enfant inscrit par son parent : `sendEmail` la refuse
- Contenu des emails transactionnels (prenom, nom, niveau de l'eleve pour le consentement ; liens à
  jeton)
- Logs d'envoi (deliverabilite, ouvertures) (non vérifié le 2026-12-08)

#### Localisation des donnees

- **Region** : France / Union Europeenne (non vérifié le 2026-12-08)
- **Pas de transfert hors UE** (non vérifié le 2026-12-08)

#### Finalites

Fonctions `send*Email` de `src/lib/server/email/brevo.ts` :

- Envoi d'emails de consentement parental (Art. 8 RGPD)
- Courriel de bienvenue aux eleves (reply-to : le professeur)
- Inscription d'un enfant par son parent, nouveau mot de passe d'un enfant
- Invitations et bienvenue des cours particuliers ; accord du parent pour un élève qui a déjà un compte, et son identifiant
- Carnet de liaison (confirmation, lien, exceptions, bilan trimestriel)

#### Mesures de securite

- Chiffrement TLS pour l'envoi (non vérifié le 2026-12-08)
- Pas de stockage long terme du contenu des emails (non vérifié le 2026-12-08)
- Authentification SPF/DKIM/DMARC (non vérifié le 2026-12-08)

#### Lien DPA

DPA disponible sur demande via le dashboard Brevo (non vérifié le 2026-12-08).

**Actions requises** :

- [x] Compte cree et API key configuree (`BREVO_API_KEY`)
- [ ] Verifier le domaine d'envoi (SPF/DKIM)
- [ ] Configurer l'adresse d'envoi verifiee (`BREVO_SENDER_EMAIL`)

---

### 3.5 Groq Inc.

| Attribut           | Valeur                                                                |
| ------------------ | --------------------------------------------------------------------- |
| **Raison sociale** | Groq Inc.                                                             |
| **Adresse**        | Mountain View, CA, USA                                                |
| **Site web**       | https://groq.com                                                      |
| **DPA**            | https://console.groq.com/docs/legal/customer-data-processing-addendum |

#### Donnees traitees

`POST /api/chat` (`src/routes/api/chat/+server.ts`), chatbot et tuteur :

- Messages envoyes, **tels que saisis par l'eleve** : texte libre, et images dans le chatbot (le
  tuteur n'envoie que du texte) ; s'il y ecrit son nom ou une information personnelle, elle est
  transmise
- Contexte pedagogique ajoute par l'application : niveau scolaire, enonce, correction et tentatives
  de l'exercice, extraits de cours (RAG)

**Tuteur en pause depuis le 2026-11-03** (décision de David) : aucun interrupteur ne le coupe, la
route répond tant que la clé Groq est posée en prod ([tuteur-ia.md](../tuteur-ia.md)).

#### Mesures de minimisation

- L'application n'ajoute ni nom, ni email, ni identifiant de compte a la requete
- Pas de retention des conversations par Groq (zero data retention policy) (non vérifié le
  2026-12-08). Les conversations du tuteur sont, elles, conservées par l'application dans
  `tutor_messages` (Supabase)
- **Pas d'anonymisation du texte libre** (decision de David, constat C10) : un avertissement dans
  le chatbot et le tuteur (`ChatBot.svelte`, `TutorChat.svelte`) invite l'eleve a ne pas ecrire
  d'information personnelle

#### Localisation

- Serveurs USA (non vérifié le 2026-12-08)
- Inference en temps reel (pas de stockage) (non vérifié le 2026-12-08)

#### Lien DPA

https://console.groq.com/docs/legal/customer-data-processing-addendum (en vigueur depuis le
2025-10-15, intégré au contrat de service GroqCloud : accepté avec lui) (non vérifié le
2026-12-08).

**Actions requises** :

- [ ] Verifier les conditions de service Groq
- [ ] Obtenir confirmation ecrite de la politique zero-retention
- [ ] Considerer alternative europeenne si necessaire

---

### 3.6 bis HuggingFace — **non activé**

| Attribut           | Valeur                                                                                 |
| ------------------ | -------------------------------------------------------------------------------------- |
| **Raison sociale** | Hugging Face, Inc.                                                                     |
| **Site web**       | https://huggingface.co                                                                 |
| **Service**        | API d'inférence, modèle `intfloat/multilingual-e5-large`                               |
| **Code**           | `src/lib/server/rag/embeddings.ts`                                                     |
| **Statut**         | **Non activé en prod** : `HF_API_KEY` absente, corpus vide (non vérifié le 2026-12-08) |

- **Données envoyées une fois activé** : les extraits de cours à transformer en vecteurs, **et le
  message de l'élève** (recherche du tuteur, `hybridSearch`) dès qu'au moins un extrait du corpus
  lui est lisible ; sans extrait lisible, rien ne part (test `search-sans-corpus.test.ts`).
- **Avant de définir `HF_API_KEY`** : conclure le DPA, vérifier l'absence de conservation des
  données, mettre à jour ce registre et la page de confidentialité.

### 3.7 Services chargés directement par le navigateur

Ces services ne reçoivent aucune donnée envoyée par Chiphre : c'est le navigateur de l'élève ou du
prof qui leur demande un fichier, et ils voient donc son **adresse IP** et son navigateur, comme
tout site visité. Aucun contrat n'est conclu avec eux. Inscrits le 2026-12-18 (écart D49) ; Typst
le 2026-12-19 (écart D61).

| Service                                  | Ce qui est chargé                                         | Qui, quand                                                                                                         | Code                                                                                                                                                                                            |
| ---------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **jsDelivr** (`cdn.jsdelivr.net`)        | Pyodide (Python) et ses paquets                           | élève ou prof qui lance du Python                                                                                  | `src/lib/types/python-worker.ts`                                                                                                                                                                |
| **Plotly** (`cdn.plot.ly`)               | la bibliothèque Plotly                                    | élève ou prof dont le code Python affiche un graphique Plotly                                                      | `src/lib/components/python/PythonOutput.svelte`, `src/lib/components/notebook/CellOutputs.svelte`                                                                                               |
| **Typst** (`packages.typst.org`)         | les paquets Typst `@preview` (cetz…), à la demande        | élève ou prof qui fabrique un PDF avec une figure, une courbe, un tableau de variations, un arbre ou un axe gradué | `src/lib/typst/compiler/typst-compiler.ts` (`$typst` les charge par défaut), `src/lib/typst/compiler/correction-fonts-compiler.ts` ; paquets cités dans `src/lib/ubumark/generators/*-typst.ts` |
| **YouTube** (`www.youtube-nocookie.com`) | le lecteur d'une vidéo intégrée, sans cookie publicitaire | élève ou prof qui ouvre une page avec une vidéo                                                                    | `src/lib/extensions/video-extension.ts`                                                                                                                                                         |
| **unpkg** (`unpkg.com`)                  | Swagger UI                                                | admin seul : la page `/dev/api` est réservée à l'administration en prod (`src/lib/server/reservedAreasHandle.ts`)  | `src/routes/(protected)/dev/api/+page.svelte`                                                                                                                                                   |

- La politique de confidentialité publique (§ 6.2) le dit en une phrase depuis le 2026-12-18.
- **Google Fonts** n'en fait plus partie : la police du jeu Evoland est servie par Chiphre depuis le
  2026-12-18 (`@fontsource/press-start-2p`), et la CSP n'autorise plus `fonts.googleapis.com` ni
  `fonts.gstatic.com`.
- Pyodide n'est pas servi par Chiphre : avec ses paquets (numpy, matplotlib…), il pèse des centaines
  de Mo.
- **Le compilateur Typst est servi par Chiphre** depuis le 2026-12-20 (écart D59) : programme,
  wasm (23 Mo) et polices par défaut viennent de chiph.re (`src/lib/typst/compiler/typst-assets.ts`),
  plus de jsDelivr pour les PDF. Seuls les paquets `@preview` viennent encore de Typst (D61).

### 3.6 Sentry (Functional Software Inc.)

| Attribut           | Valeur                                                     |
| ------------------ | ---------------------------------------------------------- |
| **Raison sociale** | Functional Software Inc. (Sentry)                          |
| **Adresse**        | 45 Fremont Street, 8th Floor, San Francisco, CA 94105, USA |
| **Site web**       | https://sentry.io                                          |
| **DPA**            | https://sentry.io/legal/dpa/                               |
| **Certifications** | SOC 2 Type II, GDPR compliant                              |

#### Statut

**OPTIONNEL** - Sentry n'est pas utilise : aucune dependance Sentry, et `SENTRY_DSN` a été retirée
de `src/lib/server/env.ts` le 2026-12-18 (M73). Le monitoring des erreurs est gere via la table
`error_logs` dans Supabase (`src/lib/server/errorMonitoring.ts`).

#### Donnees potentiellement traitees (si active)

- Stack traces d'erreurs
- User ID (si fourni)
- URL de la page
- Metadonnees navigateur

#### Lien DPA

Le DPA Sentry est disponible a : https://sentry.io/legal/dpa/

**Actions requises** :

- [ ] Si Sentry est active, accepter le DPA
- [ ] Configurer le scrubbing des donnees personnelles
- [ ] Choisir la region UE si disponible

_Vérifié le 2026-12-08._

---

## 4. Transferts hors UE

### Mecanismes de transfert

Conformement au Chapitre V du RGPD, les transferts vers des pays tiers sont encadres par (non
vérifié le 2026-12-08 : contrats des fournisseurs) :

| Sous-traitant | Mecanisme                    | Reference              |
| ------------- | ---------------------------- | ---------------------- |
| Supabase      | Region UE (pas de transfert) | -                      |
| Vercel        | SCCs + DPA                   | Art. 46(2)(c)          |
| Google        | SCCs + DPA + BCRs            | Art. 46(2)(c), Art. 47 |
| Brevo         | France (pas de transfert)    | -                      |
| Groq          | SCCs (a verifier)            | Art. 46(2)(c)          |
| Sentry        | SCCs + DPA                   | Art. 46(2)(c)          |

### Decisions d'adequation

La Commission europeenne a reconnu un niveau de protection adequat pour :

- Suisse, Canada, Japon, Royaume-Uni, Coree du Sud, etc.
- USA : Data Privacy Framework (depuis juillet 2023)

_Vérifié le 2026-12-08._

---

## 5. Procedure de mise a jour

### Ajout d'un nouveau sous-traitant

1. **Evaluation** : Verifier les garanties de securite et conformite RGPD
2. **DPA** : S'assurer qu'un DPA est disponible et l'accepter
3. **Documentation** : Mettre a jour ce registre
4. **Notification** : Informer les utilisateurs si necessaire (mise a jour politique de confidentialite)

### Revue periodique

- **Frequence** : Trimestrielle (non vérifié le 2026-12-08)
- **Responsable** : Responsable de traitement / DPO
- **Actions** : Verifier la validite des DPAs, les certifications, les incidents de securite

### Historique des modifications

| Date       | Version | Modification                                                                                     |
| ---------- | ------- | ------------------------------------------------------------------------------------------------ |
| 2026-12-20 | 1.8     | § 3.7 compilateur Typst servi par Chiphre, retiré de jsDelivr (D59)                              |
| 2026-12-19 | 1.7     | § 3.7 Typst (`packages.typst.org`, paquets des PDF) inscrit (D61)                                |
| 2026-12-19 | 1.6     | « En clair » ; § 3.3 scope `gmail.send` retiré (tableau et actions) ; § 3.5 tuteur en pause      |
| 2026-12-18 | 1.5     | § 3.7 services chargés par le navigateur (D49) ; Google Fonts retiré ; `gmail.send` retiré (M73) |
| 2026-12-08 | 1.4     | Revérifié contre le code : Brevo pour tous les courriels, scopes, HuggingFace, cookies, `cdg1`   |
| 2026-11-03 | 1.3     | HuggingFace (non activé), Vercel Analytics, Supabase eu-west-3                                   |
| 2026-01-16 | 1.2     | Strategie hybride: Brevo (parents) + Gmail (eleves)                                              |
| 2026-01-16 | 1.1     | Ajout Brevo pour emails consentement parental                                                    |
| 2026-01-16 | 1.0     | Creation initiale du registre                                                                    |

_Vérifié le 2026-12-08._

---

## Annexe : Checklist DPA

### Pour chaque sous-traitant, verifier :

- [ ] Existence d'un DPA ecrit (Art. 28(3))
- [ ] Objet et duree du traitement definis
- [ ] Nature et finalite du traitement definis
- [ ] Types de donnees personnelles traites
- [ ] Categories de personnes concernees
- [ ] Obligations et droits du responsable de traitement
- [ ] Instructions documentees (Art. 28(3)(a))
- [ ] Confidentialite des personnes autorisees (Art. 28(3)(b))
- [ ] Mesures de securite appropriees (Art. 28(3)(c))
- [ ] Conditions pour les sous-traitants ulterieurs (Art. 28(3)(d))
- [ ] Assistance pour les droits des personnes (Art. 28(3)(e))
- [ ] Assistance pour les obligations de securite (Art. 28(3)(f))
- [ ] Suppression ou restitution des donnees (Art. 28(3)(g))
- [ ] Audits et inspections possibles (Art. 28(3)(h))

_Vérifié le 2026-12-08._

---

**Document maintenu par** : Equipe UbuMaths
**Contact** : [A definir]
