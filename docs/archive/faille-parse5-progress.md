# Chantier `faille-parse5` — journal

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : chantier clos. La montée à `jsdom` 31.3.0 et `parse5` 8.1.1 plante sur Vercel (`ERR_REQUIRE_ESM`, essai du 2026-12-24) : épinglages gardés (`parse5` 7.2.1, `jsdom` 26.1.0), alerte Dependabot n° 148 classée « pas exploitable ».
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : ni les tests ni `pnpm build` ne voient cette panne, seul un appel sur Vercel la montre. Essai : `pnpm build`, puis `vercel deploy --prebuilt --archive=tgz --target=preview` avec des variables factices (`-e`) et une route qui appelle `sanitizeNotificationHtml`, puis `vercel curl`. `vercel curl` crée un jeton de contournement de la protection : le révoquer après (`vercel project protection disable --protection-bypass`).
- **Durable** : `docs/pratiques/failles-de-dependances.md` § Historique, commentaire dans `pnpm-workspace.yaml`, test `sanitize-substituts-parse5.test.ts`.
