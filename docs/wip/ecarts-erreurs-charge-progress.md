---
title: Écarts, lot erreurs-charge (L213) — journal
date: 2026-12-20
status: B commité ; A en attente d'une précision de David
---

## Reprendre ici

_Mis à jour le 2026-12-20._

- **État** : B fait et commité (route sans relecture du profil, tests verts). A pas codé.
- **Prochaine action** : coder A selon la réponse de David (ci-dessous « Précision sur A »),
  tests rouges d'abord dans `errorMonitoring-web-vitals.svelte.test.ts`, puis revue
  `code-reviewer` + `security-auditor` (route d'API), doc `surveillance-des-erreurs.md`, PR.
- **En attente de David** : A complet ou A réduit (TTFB, FCP, LCP seulement) ?
- **Pièges** : `bug-report-errors.ts` lit les lignes `performance` du journal comme « requêtes
  lentes » des signalements ; les Web Vitals du navigateur y tombent aussi.
- **Worktree** : `../ubumaths-wt-ecarts-erreurs-charge`, branche `fix/ecarts-erreurs-charge`.

---

## Vérification de L213 (2026-12-20)

Toujours vrai. Un envoi à `POST /api/errors/log` coûte :

1. le profil lu par le hook (`userProfileHandle`, comme toute requête) ;
2. la session (`safeGetSession`) ;
3. `getUserContext` relit `profiles.role`, alors que `locals.profile` l'a déjà ;
4. l'insertion dans `error_logs` (service role), et le déclencheur qui regroupe dans
   `error_occurrences`.

Le navigateur y envoie, en plus des erreurs, chaque Web Vital au-dessus du seuil « bon »
(`reportWebVital`, `src/lib/utils/errorMonitoring.ts`) : LCP, FCP, TTFB, FID, CLS, INP. Or
**toutes** ces mesures, bonnes comprises, partent déjà à `web_vital_samples` par
`/api/web-vitals` (un envoi groupé par page, au départ de la page, plafond global). Le journal
des erreurs en reçoit donc un double, plus cher, au pire moment (base lente → TTFB/LCP lents →
envois).

## Phase 0 (question à David)

Proposé :

- **A. Les mesures de vitesse du navigateur ne vont plus au journal des erreurs** : elles
  restent toutes dans la table des mesures (p75 par page). Exemple : un élève dont la page met
  5 s à s'afficher n'écrit plus « Web Vital LCP: 5000ms » dans le journal ; sa mesure compte
  toujours dans le relevé mensuel. Le filtre « Performance » de `/dashboard/admin/errors` ne
  montre plus que les requêtes lentes vues par le serveur (> 3 s).
- **B. La route ne relit plus le rôle** : elle prend celui que le hook a déjà lu. Aucun
  changement visible.

Écarté : échantillonner ou regrouper (la table des mesures le fait déjà).

**Réponse de David (2026-12-20)** : « je suis tes recos » → A et B.

## B (fait)

`POST /api/errors/log` prend `user_id` de la session et `user_role` de `locals.profile` (lu par
`userProfileHandle`) ; `getUserContext` n'est plus appelé. Tests : `log.test.ts`, « charge sur la
base (écart L213) », rouges avant.

## Précision sur A (question reposée à David, 2026-12-20)

En codant A : INP et CLS envoyés au journal portent un détail absent de la table des mesures
(bouton cliqué, type d'événement, nombre de décalages), et ne dépendent pas de la base. Seuls
TTFB, FCP, LCP grossissent pendant un ralentissement. Recommandation : **A réduit**, TTFB, FCP,
LCP hors du journal ; INP et CLS gardés. Pas de réponse encore.
