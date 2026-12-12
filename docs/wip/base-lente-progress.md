# Chantier `base-lente` — une base lente ne doit déconnecter personne, nulle part

## Reprendre ici

_Mis à jour le 2026-12-12, ouverture du chantier._

- **État** : chantier ouvert par David le 2026-12-12 pour traiter les limites laissées par le
  chantier `grand-prix` (journal archivé : `docs/archive/wip/grand-prix-progress.md`). Rien de codé.
- **Prochaine action** : phase 0, comportements en français pour les trois points ci-dessous, à
  faire valider par David avant tout code.
- **En attente de David** : la validation de la phase 0 (pas encore écrite).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun.

## Les trois limites à traiter

1. **Cause de la lenteur de la base** du 2026-12-11 vers 16 h 52 (réponses à plus de 10 s,
   `/answer` à 25-54 s, « Slow request » dans `error_logs`, « Profile fetch timeout » dans les
   journaux Vercel), sans déploiement à ce moment. Jamais trouvée : les journaux Vercel n'étaient
   plus lisibles le soir même. Pour une prochaine fois : les lire pendant l'incident.
2. **Les ~100 autres appels `safeGetSession` des pages** : la PR #3881 n'a protégé que le hook
   (`src/hooks.server.ts`), `requireAuth` et le Grand Prix. Ailleurs, une base lente peut encore
   renvoyer vers la page de connexion (redirection, sans `signOut`).
3. **Rafraîchissement du jeton au-delà de 15 s** : si `getUser()` renouvelle le jeton mais répond
   après le délai, le cookie du nouveau jeton est perdu (limite notée dans `docs/systeme/auth.md`).
   Aussi noté : les form actions rendent une page HTML au lieu d'un `ActionResult` sur un 503.
