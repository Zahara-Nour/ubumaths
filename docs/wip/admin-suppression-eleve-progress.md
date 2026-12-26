# Chantier `admin-suppression-eleve`

## Reprendre ici

_Mis à jour le 2026-12-26 : PR 3 codée et relue ; restent les corrections de l'audit de sécurité._

- **État** : PR 1, 2 et 2 bis en prod. PR 3 commitée sur sa branche, ni poussée ni ouverte. Points de
  `code-reviewer` corrigés, tests verts. `security-auditor` : rien de bloquant.
- **Prochaine action** : corriger la liste « PR 3 : reste de l'audit de sécurité » (en bas), rejouer
  les tests, faire relire le diff de la migration par `security-auditor`, puis PR, CI, merge,
  `db:migrate` (additive). Ensuite PR 3 bis.
- **En attente de David** : rien. PR 3 bis **accordée le 2026-12-26** : effacer dans les traces déjà
  en prod l'IP et le navigateur des `completed`, le `user_id` des `failed` de comptes disparus, les
  noms de fichiers. À livrer dans le même `deploy:prod` que la PR 3.
- **Pièges** : `db:migrate` AVANT `deploy:prod` ; migration retouchée → `pnpm db:test:reset` avant
  les tests ; `registre.md` jamais dans une PR, `pnpm ecarts ajouter` puis commit sur `main`.
- **Worktree / branche** : `../ubumaths-wt-admin-suppression-eleve`,
  `feat/admin-suppression-eleve-trace-suppression`.

## PR 2 : à reprendre des revues du 2026-12-26

- Ligne `failed` antérieure d'un élève supprimé ensuite : garde `user_id` jusqu'à 1 an. ⚠️ Ne pas
  le vider partout : `sweepDeletedAccountFiles` s'en sert pour savoir si le compte a disparu
  (sinon « unknown », fichiers jamais retirés). Seulement les lignes sans fichier à reprendre.
- Suppression coupée en plein vol : ligne `requested` jamais reprise par le cron.
- Noms de fichiers de l'élève gardés dans `cleanup_result` et dans le journal du serveur.
- IP et navigateur de l'admin gardés (réponse B : effacés dès la fin).
- Prof en mode administration : `requested_by` porte le compte admin, pas le sien.
- Texte « toutes ses données » : inexact tant que la réponse A (nom chez les partenaires) n'est pas faite.

**Sort de ces points, validé par David le 2026-12-26** (tous en PR 3) :

1. Ligne `failed` antérieure : `user_id` effacé dès la suppression réussie, ou dès les derniers
   fichiers retirés s'il en reste. Lignes déjà en base comprises.
2. Ligne `requested` abandonnée : reprise par la tâche hebdomadaire. Compte disparu → fichiers
   retirés ; compte présent → `failed`, rien d'autre supprimé.
3. Noms de fichiers : liste vidée une fois les fichiers retirés (lignes déjà en base comprises),
   plus écrits dans le journal du serveur.
4. Prof en mode administration : la trace nomme la personne qui a cliqué, pas le compte admin.
5. Texte « toutes ses données » précisé ; politique de confidentialité : trace et preuve gardées
   un an, sauvegardes, courriels déjà envoyés.

## But

David, 2026-11-25 : pouvoir supprimer définitivement un élève depuis le dashboard admin (il
n'existait que l'archivage d'adhésion et la suppression par l'élève lui-même, page Profil). Et
vérifier que la suppression enlève bien toutes les données (RGPD).

## Phase 0 (validée par David le 2026-11-25 : « je suis tes recommandations »)

**Emplacement** : page Users (`/dashboard/admin/users`), fiche de l'élève, encadré rouge
« Supprimer définitivement » tout en bas.

**Nominal**

- L'encadré n'apparaît que pour un élève (jamais prof/admin).
- Fenêtre qui dit ce qui disparaît (compte, progression, messages, fichiers, sans retour) ;
  confirmation en retapant prénom + nom exacts, bouton grisé sinon.
- Même suppression que la page Profil (nettoyage en base, compte, fichiers), journal des
  suppressions avec l'adresse hachée.
- Message de succès, fiche refermée, élève retiré de la liste.

**Limites**

- Admin seulement (élévation comprise) ; le serveur refuse les autres.
- Jamais son propre compte.
- Fichiers non retirés → compte supprimé quand même, le cron hebdomadaire reprend.

**Erreurs**

- Nettoyage en base en échec → rien n'est supprimé, message d'erreur, journal `failed`.
- Élève déjà supprimé → « Élève introuvable ».

**Garder qui a supprimé** (recommandé, validé) : colonne `requested_by` dans
`account_deletion_audit` (null = l'élève lui-même). Question d'accès : personne ne gagne de
lecture (table sans policy, service seul).

## Audit RGPD de la suppression (security-auditor, 2026-11-25, lecture seule)

Environ 140 tables partent en cascade ou par `delete_user_account` (messages, aperçus, consentements,
carnet, jeux, marché, fichiers des 3 buckets où un élève dépose) : OK. Ce qui RESTE :

1. **Permanent — nom de l'élève chez ses partenaires d'échange** : `execute_trade`
   (`20261004190000_echanges_garde_base.sql` l. 697, 708, 776, 780) recopie « Prénom Nom » dans
   `vip_cards_activity.metadata` (`traded_to_name`, `received_from_name` + uuid) et
   `gidouilles_activity.reason` (« Donné à / Reçu de … ») du partenaire. Prod : 172 + 84 lignes.
2. **Permanent — `account_deletion_audit`** : `cleanup_account_deletion_audit()` (purge à 1 an)
   n'est appelée par rien ; garde IP, navigateur, empreinte SHA-256 sans sel de l'adresse
   (retrouvable par dictionnaire) ; lignes `failed` / `rate_limited` gardent `user_id`.
3. **60 jours — `audit_logs`** : instantané complet du profil à sa création (adresse, prénom, nom)
   par `audit_trigger_func` (`20260902107000…:50`), `record_id` = l'élève.
4. **30 jours — notifications** qui citent son nom (signalement d'erreur au prof, échange aux
   partenaires) et celles qui le visent.
5. À signaler : `error_logs` 30 j (`user_id` à null) ; ids orphelins sans nom
   (`srs_deck_assignments.assigned_to` sans FK, `game_combats.*_player_ids`,
   `message_drafts.recipient_ids`, `school_year_closures.class_member_ids`) ; preuve de
   consentement parental effacée avec le compte ; courriels déjà envoyés et sauvegardes Supabase
   hors de portée (à dire dans la politique de confidentialité).
6. Non examiné : textes libres du prof (`class_journal_entries`, `rag_*`) et messages d'autres
   élèves qui citeraient l'élève.

Revue de sécurité de la PR 1 : le prof élevé n'apparaît pas dans `requested_by` (c'est l'id du
compte admin, pas `elevatedBy`).

### Recontrôle dans le code de `main` (2026-12-26)

- 1 (échanges) : **toujours vrai**, `execute_trade` n'a pas changé. `metadata.*_name` n'est lu
  nulle part dans `src` ; `gidouilles_activity.reason` est servi par `/api/student/gidouilles-activity`.
- 2 (journal des suppressions) : purge à 1 an **branchée** (D51, `cleanup_account_deletion_audit`),
  empreinte effacée avec la ligne. Reste : IP et navigateur gardés jusqu'à 1 an au lieu d'être
  effacés à la fin de la suppression.
- 3 (`audit_logs`) : **fait** (D50, L218, `minimize_account_audit_logs`).
- 4 (notifications) : toujours vrai, `delete_user_account` n'y touche pas (expiration à 30 jours).
- 5 (consentement parental) : toujours vrai, aucune preuve gardée après la cascade.

### À trancher par David

- A. Échanges (1) : remplacer le nom par « Élève supprimé » dans l'historique des partenaires à la
  suppression, et arrêter de recopier le nom (affichage par jointure) ?
- B. Journal des suppressions (2) : purge à 1 an branchée, IP et navigateur effacés dès la
  suppression terminée ; empreinte de l'adresse salée, ou effacée elle aussi au bout d'un an ?
- C. `audit_logs` et notifications (3, 4) : effacés par `delete_user_account` ?
- D. Consentement parental (5) : garder une preuve minimale (date + empreinte) après suppression ?

**Reconfirmé en phase 0 de la PR 2 (David, 2026-12-26)**, une question à la fois :

- A : **oui**. « Élève supprimé » chez les partenaires, plus aucune copie du nom (lu dans le profil à
  l'affichage), anciennes lignes corrigées aussi.
- B : **oui**. IP et navigateur effacés dès que la suppression a réussi, lignes `completed` déjà en
  base comprises ; gardés un an au plus si elle a échoué. Le reste de la ligne : un an (déjà en place).
- C : **oui**. À la suppression, effacer les notifications adressées à l'élève seul et celles qui
  citent son nom (partenaires d'échange, profs, admins). Une notification à plusieurs destinataires
  qui ne le cite pas reste. Les nouvelles portent l'identifiant de l'élève cité (pas de recherche par
  nom : homonymes) ; celles d'avant la mise en service expirent seules (30 jours environ).
- D : **oui**. Pour un accord donné (`granted`) seulement : garder un an la date de l'accord, la date
  de la suppression et l'empreinte de l'adresse du parent, rien d'autre ; lisible par le serveur
  seul, purge automatique, à écrire dans la politique de confidentialité (durée : avis, pas avis
  juridique).

**Réponses (2026-12-15)** — recommandations de Claude, David : « je te suis ». À reconfirmer en
phase 0 de la PR 2 (C et D : avis, pas avis juridique) :

- A : oui, « Élève supprimé » et affichage par jointure, plus aucune copie du nom.
- B : purge à 1 an ; IP et navigateur effacés dès la suppression terminée ; empreinte de l'adresse
  effacée elle aussi à 1 an.
- C : notifications effacées ; `audit_logs` gardés mais l'identité de l'élève retirée.
- D : oui, preuve minimale (date + empreinte), même durée bornée d'un an.

## PR 2 : conception (2026-12-26)

- Copie manquée par l'audit : `reward_events.description` et `.metadata` (déclencheurs `log_*`).
- Texte stocké neutre (« Reçu d’un élève (échange #…) ») + `counterpart_id` ; nom mis à l'affichage
  par `withTradePartnerNames` (client service, sur des lignes déjà rendues par la RLS).
- `notifications.about_user_id` en cascade ; déclencheur sur `profiles` pour les notifications
  adressées à l'élève seul (`target_user_ids` est un tableau, pas de clé étrangère).
- L'export RGPD d'un élève dit « un élève » pour ses partenaires (donnée d'un tiers).
- Preuve rouge sans la migration : 3 sur 3.
- Revues du 2026-12-26 : `security-auditor` sans finding bloquant, personne ne gagne d'accès. Deux
  notifications oubliées, corrigées : signalement d'erreur au prof (`create_error_report_notification`)
  et compte en attente aux admins (`notifyAdminsOfPendingUser`). Preuve rouge refaite.
- ⚠️ Ordre : `db:migrate` AVANT `deploy:prod` (le nouveau code écrit `about_user_id`).
- Pour la PR 2 bis (anciennes lignes) : remplir `counterpart_id` depuis `metadata.traded_to` /
  `received_from`, puis retirer aussi ces identifiants pour un compte disparu.
- Limite acceptée : un nom tapé en texte libre (message d'une erreur critique) échappe à
  `about_user_id` ; la notification expire en 30 jours.
- PR 2 bis (#4680), audit du 2026-12-26 : forme oubliée « Échange avec <nom> » (6 lignes de janvier
  2026 et leurs copies), ajoutée ; la migration s'annule s'il reste un nom sous une forme connue.
- Pour la PR 3 : à la suppression d'un compte, retirer `traded_to` / `received_from` / `partner_id`
  de `vip_cards_activity.metadata` et `reward_events.metadata` (identifiant orphelin, sans nom).

## PR 3 : conception (2026-12-26)

- Déclencheurs sur `profiles` (toutes les portes, purge de conservation comprise) :
  `trg_keep_parental_consent_proof` (avant la cascade) et `trg_strip_deleted_profile_traces`.
- Trou comblé : la liste des fichiers n'était écrite qu'à la fin ; coupée après l'effacement du
  compte, la suppression la perdait. Elle est notée avant `auth.admin.deleteUser`.
- Une ligne `requested` n'est reprise qu'après une heure (elle peut être en cours).
- Une suppression en échec garde son IP un an au plus (réponse B), même si l'élève réussit ensuite.
- Preuve rouge sans la migration ni le code : 11 tests sur 12 (le 12e vérifie qu'on ne touche pas
  une demande récente).
- Lignes déjà en base : rien dans cette PR, tout dans la PR 3 bis (accord de David).
- `code-reviewer` (2026-12-26) : rien de bloquant. Corrigé : traces en échec aux listes de fichiers
  vides relues sans fin, assertions `toMatchObject` sans valeur, compteur `interrupted`, durée
  exacte dans la politique de confidentialité.
- ⚠️ La politique v1.9 dit IP et navigateur effacés après une suppression réussie : vrai pour les
  traces d'avant seulement une fois la PR 3 bis appliquée, à livrer avec le même `deploy:prod`.

## PR 3 : reste de l'audit de sécurité (2026-12-26, à corriger avant la PR)

- **I1** : `strip_deleted_profile_traces` oublie `partner_id` dans `reward_events.metadata` (6 lignes
  en prod, janvier 2026) ; l'ajouter, avec un test. Voisin : `metadata.removed_by` vise un autre
  élève sur 11 lignes `removed` ; à retirer aussi ou à noter comme limite.
- **I2** : politique de confidentialité, dire qu'une suppression en échec garde IP et navigateur 1 an
  au plus, et remplacer « deux copies » par une liste non fermée (journaux techniques 30 jours,
  `audit_logs` 60 jours sans valeurs, fichiers en attente du dimanche).
- **M1** : `account_deleted_at` égale `audit_logs.created_at` à l'instant près, donc relie la preuve à
  l'élève pendant 60 jours. La stocker en `date` ; sinon nuancer « aucun lien » (table et rgpd.md).
- **M2** : remettre `cleanup_result` dans la mise à jour du `catch` de `account-deletion.ts` (sinon
  trace `failed` jamais reprise, fichiers laissés).
- **M3** : journal du serveur en fin de suppression : `auditId` au lieu de `userId`.
- **M4** : tests manquants : `run_retention_c11` avec un accord donné ; trace `requested` posée AVANT
  l'effacement du compte.
