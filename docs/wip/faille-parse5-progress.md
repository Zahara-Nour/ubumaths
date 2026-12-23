# Chantier `faille-parse5` — journal

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : épinglages `parse5` 7.2.1 et `jsdom` 26.1.0 levés (`jsdom` 31.3.0, `parse5` 8.1.1) ; test neuf (texte vidé avec l'ancienne version, conservé avec la nouvelle) ; tests de nettoyage du HTML verts.
- **Essai Vercel non fait** : quota d'envoi du plan gratuit atteint le 2026-12-23 vers 8 h (5 000 fichiers par jour, `api-upload-free`), archive refusée aussi. Aucun déploiement créé.
- **Prochaine action** : à partir du 2026-12-24 vers 9 h, `vercel deploy --prebuilt --archive=tgz --target=preview` (une seule archive, sinon le quota saute de nouveau), avec `-e` factices : `PUBLIC_SUPABASE_URL=https://essai.invalid`, `PUBLIC_SUPABASE_ANON_KEY`, `PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_factice`, `SUPABASE_SERVICE_ROLE_KEY`. Puis `vercel curl /api/essai-parse5 --deployment <url>` : `piege` doit garder « avant » et « après ». Réussi → supprimer la route d'essai et le déploiement, PR, merge. `ERR_REQUIRE_ESM` → remettre les épinglages, classer l'alerte n° 148 « non exploitable ».
- **Route d'essai** : `src/routes/api/essai-parse5/+server.ts`, non suivie, **jamais commitée** ; déjà dans le build de `.vercel/output`.
- **En attente de David** : rien (accord du 2026-12-23 pour la PR, sous cette condition).
- **Pièges** : les déploiements d'essai automatiques sont coupés (`vercel.json`) : `pnpm build` puis `vercel deploy --prebuilt`, variables factices, jamais la base de prod. `pnpm audit` critique sur `pnpm` lui-même : PR #4468, autre session.
- **Worktree / branche** : `ubumaths-wt-faille-parse5`, `chore/faille-parse5`.
