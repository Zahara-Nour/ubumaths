# Chantier `faille-parse5` — journal

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : épinglages `parse5` 7.2.1 et `jsdom` 26.1.0 levés (`jsdom` 31.3.0, `parse5` 8.1.1) ; test neuf (texte vidé avec l'ancienne version, conservé avec la nouvelle) ; tests de nettoyage du HTML verts.
- **Prochaine action** : essai sur Vercel (Node 22, `ERR_REQUIRE_ESM` de novembre 2025), puis PR et merge **seulement s'il passe**. S'il échoue : remettre les épinglages, classer l'alerte Dependabot n° 148 « non exploitable ».
- **En attente de David** : rien (accord du 2026-12-23 pour la PR, sous cette condition).
- **Pièges** : les déploiements d'essai automatiques sont coupés (`vercel.json`) : `pnpm build` puis `vercel deploy --prebuilt`, variables factices, jamais la base de prod. `pnpm audit` critique sur `pnpm` lui-même : PR #4468, autre session.
- **Worktree / branche** : `ubumaths-wt-faille-parse5`, `chore/faille-parse5`.
