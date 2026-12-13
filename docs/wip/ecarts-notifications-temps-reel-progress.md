# Lot d'écarts `notifications-temps-reel`

## Reprendre ici

_Mis à jour le 2026-12-13, avant toute PR._

- **État** : phase 0 posée à David (5 questions), aucun code écrit. Les 7 écarts sont vérifiés vrais dans le code (voir Journal).
- **Prochaine action** : attendre les réponses, puis tests rouges → corrections → une PR.
- **En attente de David** : réponses de la phase 0 (section « Phase 0 » ci-dessous).
- **Pièges en cours** : L153 demande une mesure sur la pile de test (verrou `supabase-test`) avant tout changement.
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

Questions posées à David le 2026-12-13 (réponses à recopier ici).
