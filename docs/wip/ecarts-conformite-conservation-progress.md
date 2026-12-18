---
title: Lot d'écarts conformite-conservation
date: 2026-12-19
status: en cours
---

# Lot d'écarts `conformite-conservation`

## Reprendre ici

- **État** : #4261 mergée (L175, C61 clos ; L214, L215 inscrits). D48, D50, D51 : décisions et
  comportements validés par David le 2026-12-19 (section « Décisions » plus bas). PR 2 en cours
  sur `fix/ecarts-conformite-purges`.
- **Prochaine action** : migration + tâche planifiée + page admin + confidentialité, tests
  d'intégration rouges d'abord ; revues `code-reviewer` + `security-auditor`.
- **En attente de David** : « oui » explicite avant `db:migrate` (migration qui efface).
- **Pièges** : le SQL ne peut pas effacer le stockage (`protect_objects_delete`) : captures
  effacées côté serveur ; une ligne d'`account_deletion_audit` à `storage_removed_at` nul est la
  liste des fichiers encore à retirer, ne jamais la purger ; statut `partial` absent de la
  contrainte de `background_job_runs`.
- **Worktree** : `../ubumaths-wt-ecarts-conformite-conservation`, branche
  `fix/ecarts-conformite-purges`.

## Décisions de David (2026-12-19)

- **D48** : signalement effacé 90 j après son traitement (`resolved_at` : résolu, ne sera pas
  corrigé, doublon ; rouvert = compteur remis à zéro) et au plus tard 1 an après sa création ;
  capture effacée avec lui, signalement gardé si la capture résiste (reprise la semaine
  suivante) ; nouvelle tâche planifiée du site, hebdomadaire ; lien de l'export : 1 jour ;
  ligne « Signalements de bug » dans la page de confidentialité.
- **D50** : à la suppression d'un compte, ses lignes d'`audit_logs` (son profil, ce qu'il a fait)
  gardent date et action, perdent les valeurs copiées, l'IP et le navigateur. Les lignes des
  autres comptes gardent leur auteur, mais plus les valeurs de l'élève.
- **D51** : purge du dimanche « partielle » si une étape échoue (visible dans la page admin,
  comptée avec les échecs) ; `background_job_runs` gardés 1 an ; `account_deletion_audit` purgée
  à 1 an, sauf lignes dont les fichiers ne sont pas encore retirés.
- Question d'accès : personne ne gagne d'accès ; l'admin perd les signalements anciens, les
  traces de suppression de plus d'un an, les valeurs copiées des comptes supprimés.

## Journal

### 2026-12-19

- Session ouverte par `pnpm ecarts lancer` (lot déjà réservé, worktree déjà créé).
- L175 vrai : `redactSecretUrl` (`src/lib/utils/analytics-redact.ts`) masque `/carnet/…` et
  `/auth/register/invitation/…`, pas `/consent/<jeton>` (jeton UUID,
  `src/routes/(public)/consent/[token]/+page.server.ts:17`).
- C61 vrai : `src/lib/server/rateLimiter.ts:65` dit « No user data or PII » ;
  `SESSION_SECRET`, `CSRF_SECRET` (`src/lib/server/env.ts:134-135`) n'ont de lecteur que leurs tests.
- L175 corrigé : `CONSENT_PATH` (UUID) dans `redactSecretUrl`, test rouge puis vert.
- C61 corrigé : commentaire de `rateLimiter.ts` ; `SESSION_SECRET`, `CSRF_SECRET` retirées
  (`env.ts`, `.env.example`, `.github/ci.env`, tests). Encore posées chez Vercel peut-être :
  ignorées par le schéma, retrait possible par David (hygiène, sans urgence).
- Revues : `code-reviewer` rien ; `security-auditor` rien de bloquant, deux défauts hors lot
  inscrits au registre (jetons dans `stack_trace`/`file_path` d'error_logs ; `/cours/<jeton>` et
  `/cahier/<jeton>` non masqués).
- #4261 mergée ; L175, C61 barrés au registre ; L214, L215 inscrits.
- Phase 0 de D48, D50, D51 validée par David (deux fois : recommandations, puis comportements).
