# Lot d'écarts `notifications-temps-reel`

## Reprendre ici

_Mis à jour le 2026-12-13, avant toute PR._

- **État** : E104, L156, L187, V252, M61, L155 corrigés et commités sur la branche (tests ciblés verts, intégration notifications verte). PR pas encore ouverte, rien poussé.
- **Prochaine action** : relancer et lire ce qui tournait au /clear : `FORCE=1 pnpm check:incremental`, `pnpm types:cliquet`, `pnpm test:integration tests/integration/realtime-chat-client-prive.test.ts tests/integration/realtime-notifications-client.test.ts`, `VERIFS_PORT=5176 pnpm test:verifs e2e/verifs/base-locale-paquet9.spec.ts --project=ordi-chrome -g "élève"` (page Notifications, E104) ; revues `code-reviewer` (Sonnet) + `security-auditor` (Opus) sur `git diff origin/main...HEAD` (canal notifications sans filtre : payload d'une notification non visée ? `target_user_ids` exposés ?) ; `git merge origin/main` (13 commits de retard) ; puis PR.
- **En attente de David** : L153 (catalogue des succès lu par un visiteur → erreur) : (a) recommandé, lecture réservée aux comptes connectés, aucun accès nouveau ; (b) visiteurs autorisés à lire les succès actifs. Migration seulement après sa réponse (voir Journal).
- **Pièges en cours** : verrous `typecheck` et `supabase-test` très demandés (exit 2 = attendre). Toast des succès : affiché tout de suite (choix par défaut).
- **Worktree / branche** : `../ubumaths-wt-ecarts-notifications-temps-reel` · `fix/ecarts-notifications-temps-reel`.

## Écarts du lot

E104, L156, L187, L153, M61, L155, V252 (lignes au registre).

## Journal

### 2026-12-13 : vérification des écarts

- **E104** : vrai. `/api/notifications/unread-count` répond `{ count }`, `activityStore.fetchUnreadCounts` lit `unreadCount` → toujours 0.
- **L156** : vrai. Réponse HTTP en erreur → `{ unreadCount: 0 }` écrit dans les deux compteurs, malgré l'en-tête.
- **L187** : vrai. La table `notifications` n'a pas de `user_id` (ciblage par `target_type`, `target_user_ids`, `target_class_ids`, `target_roles`) ; les deux abonnements filtrent sur `user_id=eq.<moi>`. Un filtre `postgres_changes` ne sait pas tester « tableau contient » : la seule voie est l'abonnement sans filtre, la RLS de la table décidant qui reçoit quoi.
- **L153** : non mesuré. Policy « Users can view notifications targeting them » sans `TO`, sous-requête sur `profiles`.
- **M61** : vrai. `AchievementNotifications.svelte` n'est importé que par `components/achievements/index.ts`.
- **L155** : vrai. Aucun appel à `chatStore.cleanup()` dans `components/chat` ni dans la page du chat.
- **V252** : vrai. Page Amis : `loadFriendships()` (qui appelle `startPresenceTracking`) **avant** `presenceManager.init` → `startPresenceTracking` sort tôt (« not initialized ») à la première visite.

## Phase 0

Questions posées à David le 2026-12-13, validées le jour même (« je valide », sur mes recommandations) :

1. **E104, L156** : compteur = vrai nombre ; erreur HTTP → l'ancienne valeur reste (notifications et messages).
2. **L187** : abonnement `notifications` **sans filtre**, la RLS décide qui reçoit quoi ; test d'intégration : un élève non visé ne reçoit rien.
3. **V252** : `presenceManager.init` avant `loadFriendships`.
4. **M61** : brancher `AchievementNotifications` (toast « Succès débloqué » en direct). Moment du toast non tranché → le choix qui ne change rien : affiché tout de suite, pas de report en fin d'activité.

Sans question : L155 (quitter le canal du chat au démontage), L153 (mesurer d'abord, rien changer sans montrer la mesure).

### 2026-12-13 : corrections et mesure de L153

- E104, L156, L187, V252, M61, L155 corrigés (commit sur la branche), chacun avec un test rouge avant correction : `activity.svelte.test.ts` (3 rouges sur l'affirmation), page Amis (rouge sur l'affirmation), `ChatWindow.svelte.test.ts` (cleanup appelé 0 fois), `realtime-notifications-client.test.ts` (« postgres_changes jamais armé pour A » avec l'ancien filtre).
- Piège du test d'intégration : un `vi.mock` à factory rendait **le même espion** aux deux sessions (B semblait recevoir la notification de A). Corrigé par `vi.spyOn` sur le store rechargé de chaque session.
- L187 : écoute des UPDATE retirée en même temps (sans effet, et sans filtre elle aurait coûté une vérification RLS par abonné).
- **L153 mesuré** sur la pile de test (`set role anon`) :
  - `notifications` : la policy SELECT est déjà `TO authenticated` (migration du 2026-09-12) → anon lit 0 ligne, sans erreur. **Partie déjà corrigée.**
  - `achievements` : `select count(*) from achievements` en anon → `ERROR: permission denied for table profiles` (policy « Admins can manage achievements », FOR ALL, sans `TO`, sous-requête sur `profiles` que anon ne peut pas lire). **Vrai**, mais latent : les quatre lecteurs de `achievements` dans `src` passent par un compte connecté ou le serveur.
  - Correction = migration (`alter policy … to authenticated`) → question d'accès à David avant tout SQL.
