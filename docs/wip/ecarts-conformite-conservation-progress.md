---
title: Lot d'écarts conformite-conservation
date: 2026-12-19
status: en cours
---

# Lot d'écarts `conformite-conservation`

## Reprendre ici

- **État** : lot pris (D48, D50, D51, L175, C61). L175 et C61 confirmés dans le code, sans
  décision à prendre ; D48, D50, D51 : phase 0 posée à David.
- **Prochaine action** : corriger L175 (masquer `/consent/<jeton>`) et C61 (commentaire de
  `rateLimiter.ts`, variables `SESSION_SECRET`/`CSRF_SECRET` sans lecteur), une PR.
- **En attente de David** : réponses de phase 0 sur D48 (durée de conservation des signalements),
  D50 (instantanés du profil dans `audit_logs` après effacement), D51 (purges et preuves de
  conformité).
- **Pièges** : migrations de purge = `security-auditor` ; toute purge qui efface = destructive au
  sens de `CLAUDE.md` (s'arrêter et expliquer ce qui sera perdu).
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
