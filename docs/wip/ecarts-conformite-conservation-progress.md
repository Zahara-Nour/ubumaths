---
title: Lot d'écarts conformite-conservation
date: 2026-12-19
status: en cours
---

# Lot d'écarts `conformite-conservation`

## Reprendre ici

- **État** : L175 et C61 corrigés sur la branche, PR ouverte (revues faites, rien de bloquant).
  D48, D50, D51 : phase 0 posée à David le 2026-12-19, sans réponse.
- **Prochaine action** : PR mergée → barrer L175 et C61 au registre ; puis, avec les réponses de
  David, D48, D50, D51 (migrations : tests d'intégration + `security-auditor`).
- **En attente de David** : D48 (durée de conservation des signalements ; lien de 7 jours de
  l'export), D50 (instantanés du profil dans `audit_logs` après effacement : effacer, vider nom
  et courriel, ou garder 60 j), D51 (purge « partielle », comptes rendus 1 an, purge à 1 an
  d'`account_deletion_audit`, destructive).
- **Pièges** : purge qui efface = destructive au sens de `CLAUDE.md` (s'arrêter, dire ce qui
  sera perdu) ; `cleanup_old_audit_logs` est morte mais la purge à 60 j se fait déjà dans
  `run_cleanup_expired_data`.
- **Worktree** : `../ubumaths-wt-ecarts-conformite-conservation`, branche
  `fix/ecarts-conformite-conservation`.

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
