---
title: Lot d'écarts conformite-conservation
date: 2026-12-19
status: en cours
---

# Lot d'écarts `conformite-conservation`

## Reprendre ici

- **État** : #4261 mergée (L175, C61 clos). PR 2 (D48, D50, D51) ouverte sur
  `fix/ecarts-conformite-purges` : migration `20261218235423_purges_conformite.sql`, tâche
  `bug-reports-retention`, statut `partial`, confidentialité v1.7. Revues faites
  (`code-reviewer` Opus, `security-auditor`) : rien de bloquant après correction du dossier des
  signalements. Rendu vu à l'écran (page admin des tâches, confidentialité).
- **Prochaine action** : CI verte → merge ; puis `db:migrate` **seulement après le « oui » de
  David** (la migration efface) ; barrer D48, D50, D51 ; clore le lot (étape 7 de la skill).
- **En attente de David** : « oui » pour `db:migrate`. La tâche Vercel ne tourne qu'après
  `deploy:prod`.
- **Pièges** : `list_expired_bug_reports` doit exister en prod avant que la route tourne
  (migrer avant le `deploy:prod`) ; lignes `failed` d'`account_deletion_audit` gardées (L217).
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
- PR 2 codée par un agent (Opus), tests d'intégration rouges puis verts (19). Revues :
  `security-auditor` rien de bloquant (L217, L218 inscrits) ; `code-reviewer` : dossier entier
  des signalements à vider (corrigé), L219 (run_cleanup_all « partial »), L220 (balayage
  d'audit_logs sans index) inscrits. Page de confidentialité passée en v1.7.
