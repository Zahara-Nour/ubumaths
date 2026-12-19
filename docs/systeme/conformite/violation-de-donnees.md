---
verifie: 2026-12-08
---

# Procédure en cas de violation de données (RGPD art. 33-34)

> Rédigée le 2026-11-03 (écart T15, plan d'action de l'[AIPD](aipd-dpia.md) n° 6). **Brouillon à
> relire par David** : tant qu'il ne l'a pas validée, elle sert de pense-bête, pas d'engagement.
> Document interne (non publié). Utilisateurs = **élèves mineurs** : le risque pour les personnes
> est à estimer **élevé par défaut** dès que des données d'élèves sont exposées.
>
> Revérifiée en entier le 2026-12-08 (`verifie:`) : la procédure elle-même est humaine (non vérifié le
> 2026-12-08) ; ce qu'elle dit du code (maintenance, liens signés, `audit_logs`, Brevo) est confronté.

## En clair

### Ce que ça fait

Cette page dit quoi faire si des données de Chiphre **fuient, se perdent ou sont abîmées** : une
« violation de données », au sens du RGPD. Ce n'est pas un écran de l'appli, c'est une marche à
suivre pour David. Elle est encore **en brouillon** : tant que David ne l'a pas validée, elle sert de
pense-bête, pas d'engagement.

Une violation, ce n'est pas seulement un piratage. Exemples propres à Chiphre :

- une règle d'accès trop large découverte en prod, par exemple un élève qui peut lire le travail
  d'un élève d'une autre école : ça compte **même si personne n'en a profité** ;
- une clé secrète publiée : le code de Chiphre est public, une clé commitée, montrée sur une capture
  d'écran ou écrite dans un journal est perdue ;
- une pièce jointe ou un export envoyé à la mauvaise personne ;
- des données effacées ou modifiées par erreur, sans copie pour les remettre ;
- un incident chez un prestataire (hébergement de la base, du site, tuteur IA, Google, courriels) :
  le délai part du moment où on l'apprend.

Les élèves sont mineurs : le risque est présumé **élevé** dès que des données d'élèves sortent de
leur école, que des messages ou des pièces jointes sont exposés, que des adresses de parents ou des
identifiants le sont, ou que les données ont pu être **copiées** (pas seulement mal rangées).

### Comment s'en servir

**David**, dès qu'il découvre le problème :

1. **Noter l'heure** : le délai de 72 heures part de là. Ouvrir une fiche dans le registre des
   violations.
2. Dans les deux heures, **contenir** : mettre le site en maintenance (`pnpm maintenance:on` ; le
   site est redéployé et montre la page de maintenance à tous, David garde un accès par un lien
   secret), changer la clé exposée, fermer la règle d'accès fautive. Un lien de téléchargement déjà
   envoyé ne se reprend pas, il expire seul : une heure pour les pièces jointes du chat, de la
   messagerie et des signalements, une minute pour un document de cours partagé, un jour pour la
   capture d'un signalement de bug exporté. **Garder les preuves** avant de corriger.
3. Dans les 24 heures, **évaluer** : quelles données, combien d'élèves, de quelles écoles, depuis
   quand, lues ou non. Chiphre ne garde la trace que des **écritures** (ajout, modification,
   suppression), jamais des lectures : savoir qui a lu demande les journaux de l'hébergeur de la
   base.
4. Au plus tard à 72 heures, **déclarer à la CNIL** sur son site, sauf si la violation n'entraîne
   aucun risque (à justifier sur la fiche). Une déclaration incomplète est permise, on la complète
   ensuite ; au-delà de 72 heures, il faut expliquer le retard.
5. Si le risque est élevé, **prévenir sans attendre les élèves et leurs parents**, en mots simples :
   courriel aux parents, message dans l'appli (page « Notifications système » de l'admin). Ce qui
   s'est passé, ce qui a été exposé, ce qu'on a fait, ce qu'ils peuvent faire (par exemple changer
   leur mot de passe), qui contacter (contact@chiph.re).
6. Ensuite : corriger la cause, ajouter le test qui l'aurait vue, compléter la fiche, revoir
   l'analyse d'impact.

Le **registre des violations** est obligatoire, même pour une violation qu'on n'a pas déclarée. Il
se garde **hors du dépôt**, qui est public, dans le dossier privé de conformité, à côté des contrats
des prestataires. Une fiche par violation : les dates, les faits, le risque et sa raison, la
déclaration à la CNIL (ou pourquoi pas), l'information des familles (ou pourquoi pas), les mesures.

### Les décisions et pourquoi

- **Écrite le 2026-11-03**, dans le plan d'action de l'analyse d'impact : la loi (articles 33 et 34
  du RGPD) impose de savoir quoi faire avant que ça arrive.
- **Risque élevé par défaut** pour les élèves : ce sont des mineurs, et l'école est la frontière de
  ce qu'un élève peut voir des autres.
- **Une règle d'accès trop large est une violation, même sans preuve qu'on s'en est servi** : on ne
  peut parler d'« aucun risque » que si les journaux de l'hébergeur prouvent que personne n'y a eu
  accès avant la correction.
- **Le registre vit hors du dépôt** : le dépôt est public, une fiche y publierait ce qu'elle décrit.

### Ce qu'on pourrait améliorer

- **Valider la procédure** : en brouillon depuis le 2026-11-03, elle attend la relecture de David
  (écart T15, avec l'analyse d'impact et l'archivage des contrats).
- **Dire qui est responsable, et qui agit si David est absent** : pas encore écrit, comme l'identité
  attendue sur les mentions légales (T14).
- **Restaurer la prod n'a jamais été essayé** (T19) : une perte de données ne se répare pas encore
  de façon sûre.
- Chiphre ne garde **aucune trace des lectures** : pour savoir qui a vu une donnée exposée, il faut
  dépendre des journaux de l'hébergeur.

## Ce qui compte comme violation

Toute **perte de confidentialité, d'intégrité ou de disponibilité** de données personnelles,
accidentelle ou non (art. 4.12). Exemples propres à Chiphre :

- une policy RLS trop large, découverte en prod (un élève lit les données d'un autre, d'une
  autre école) : c'est une violation **même sans preuve que quelqu'un l'a exploitée** ;
- une clé `SUPABASE_SERVICE_ROLE_KEY` (ou un autre secret de `.env`) publiée : dépôt **public**,
  log, capture d'écran ;
- un lien signé de pièce jointe ou une exportation qui part au mauvais destinataire ;
- une suppression ou une altération de données non voulue (migration, script), sans sauvegarde
  qui permette de restaurer ;
- un incident annoncé par un sous-traitant (Supabase, Vercel, Groq, Google, Brevo :
  [registre](registre-sous-traitants.md) ; Sentry y figure mais n'est pas branché, aucun SDK dans le code). Il doit nous prévenir « dans les meilleurs délais »
  (art. 33.2) ; le délai de 72 h court **à partir du moment où nous le savons**.

_Vérifié le 2026-12-08._

## Les 72 heures, dans l'ordre

| Quand          | Quoi                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **H0**         | Noter l'heure de la découverte : elle fait partir le délai de 72 h. Ouvrir une fiche dans le registre des violations (plus bas).                                                                                                                                                                                                                                                                                                                                                            |
| **H0 → H+2**   | **Contenir.** Selon le cas : `pnpm maintenance:on` (la prod répond 503) ; rotation du secret exposé (dashboard Supabase → API keys, Vercel → Environment Variables, puis redéploiement) ; retrait de la policy fautive par une migration ; révocation des liens signés (pièces jointes du chat, de la messagerie et des signalements : 1 h ; document de cours partagé : 60 s ; capture d'un signalement de bug exporté : **24 h**). Garder les preuves (logs, captures) avant de corriger. |
| **H+2 → H+24** | **Évaluer.** Quelles données (identité, scores, messages du chat, pièces jointes), combien d'élèves, de quelles écoles, depuis quand, consultées ou non (logs Supabase ; `audit_logs` ne trace que les écritures — insertion, modification, suppression — jamais les lectures). Le risque pour les personnes : nul, réel ou élevé (critères plus bas).                                                                                                                                      |
| **≤ H+72**     | **Notifier la CNIL**, sauf si la violation n'entraîne **aucun risque** (à justifier dans le registre). Téléservice : [notifications.cnil.fr](https://notifications.cnil.fr/notifications/index). Une notification incomplète est permise : compléter ensuite (art. 33.4). Au-delà de 72 h, motiver le retard.                                                                                                                                                                               |
| **Sans délai** | **Informer les personnes** si le risque est **élevé** (art. 34) : les élèves **et leurs parents** (mineurs), en langage simple. Canal : email aux parents (Brevo, comme le consentement parental), message dans l'appli. Le contenu est donné plus bas.                                                                                                                                                                                                                                     |
| **Après**      | Corriger la cause, ajouter le test qui l'aurait vue (RLS → test d'intégration), compléter la fiche et réviser l'[AIPD](aipd-dpia.md).                                                                                                                                                                                                                                                                                                                                                       |

_Vérifié le 2026-12-08._

### Risque élevé : présumé si…

- les données touchent des **élèves mineurs** et sortent de leur école (frontière sociale,
  [CONTEXT.md](../../../CONTEXT.md)) ;
- des **messages** (chat, messagerie privée) ou des **pièces jointes** sont exposés ;
- des identifiants de connexion ou des emails de parents sont exposés ;
- la donnée a pu être **copiée** (secret publié, accès public), pas seulement mal rangée.

Aucun risque (pas de notification, mais fiche obligatoire) : donnée chiffrée et clé non
compromise, exposition limitée à une personne déjà autorisée, erreur corrigée avant tout accès
**prouvé** par les logs.

_Vérifié le 2026-12-08._

## Ce que disent la notification et l'information

Notification CNIL (art. 33.3) : nature de la violation, catégories et nombre approximatif de
personnes et d'enregistrements, contact (contact@chiph.re), conséquences probables, mesures prises
ou prévues.

Information des personnes (art. 34.2) : la même chose, **en langage clair**, adressée aux parents :
ce qui s'est passé, ce qui a été exposé, ce que nous avons fait, ce qu'ils peuvent faire (par
exemple changer le mot de passe), qui contacter.

_Vérifié le 2026-12-08._

## Registre des violations (art. 33.5)

**Obligatoire, même pour une violation non notifiée.** Une fiche par violation, conservée hors du
dépôt (le dépôt est public) dans le dossier privé de conformité, à côté des DPA (non vérifié le
2026-12-08). Contenu de chaque
fiche :

- date et heure de la découverte, de la violation (si connue), de la fin ;
- faits : quoi, comment, données et personnes touchées (nombres) ;
- évaluation du risque et sa raison ;
- notification CNIL : date et numéro, ou raison de ne pas notifier ;
- information des personnes : date et moyen, ou raison de ne pas informer ;
- mesures prises (contenir, corriger, prévenir).

_Vérifié le 2026-12-08._

## Points ouverts (pour David)

- **Qui** est le responsable de traitement, et qui agit si David est absent : [À COMPLÉTER] (même
  champ que l'AIPD et les mentions légales, T14).
- **Emplacement** du registre des violations : même dossier privé que les DPA.
- La restauration de la prod n'a jamais été jouée : [procedure-restauration.md](../../pratiques/procedure-restauration.md),
  « Reste à établir ». Une perte de données ne se répare donc pas encore de façon sûre.

_Vérifié le 2026-12-08._
