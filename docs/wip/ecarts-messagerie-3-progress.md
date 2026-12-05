# Chantier `ecarts-messagerie-3`

## Reprendre ici

_Mis à jour le 2026-12-05, avant la première PR._

- **État** : V215 vérifié dans le code, bug réel ; phase 0 posée à David, en attente.
- **Prochaine action** : selon la réponse, test rouge puis correctif dans `src/routes/(protected)/messages/+layout.svelte`.
- **En attente de David** : réponse à la phase 0 (ci-dessous).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-messagerie-3` · `fix/ecarts-messagerie-3`.

## Historique

### 2026-12-05 — vérification de V215

- Le compteur vient de `privateMessages.unreadCount`, chargé par `activityStore.refresh()` dans
  `dashboard/+layout.svelte` seulement. `/messages` n'est pas sous `/dashboard` : en arrivant
  directement sur la messagerie (lien, rechargement), personne ne le charge → 0 jusqu'à
  l'ouverture d'un message.
- Même fichier : le badge du menu mobile (`mobileNavItems`) est calculé une seule fois, à la
  création du composant ; il ne suit jamais le compteur.
- Phase 0 : arrivée sur la messagerie → le compteur montre tout de suite le nombre de messages
  non lus (3 en base → 3) ; idem pour la pastille du menu sur téléphone, qui suit aussi les
  changements (ouvrir un message la fait baisser).
