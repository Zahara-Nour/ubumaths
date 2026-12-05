# Chantier `ecarts-messagerie-3`

## Reprendre ici

_Mis à jour le 2026-12-05, avant l'ouverture de la PR._

- **État** : V215 corrigé sur la branche (phase 0 validée par David), tests verts, vu à l'écran.
- **Prochaine action** : PR, CI, merge, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien.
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

### 2026-12-05 — correctif

- Phase 0 validée par David (« je valide »), pastille mobile comprise.
- `messages/+layout.svelte` : `onMount` → `privateMessages.loadUnreadCount()` ; `mobileNavItems`
  en `$derived`. Test `messages/__tests__/layout-compteur-non-lus.svelte.test.ts`, rouge avant
  chacune des deux corrections.
- Vu à l'écran (`pnpm voir /messages/inbox --compte eleve --ordi`) : « Messages non lus : 2 » à
  l'arrivée, pour 2 messages non lus. Le menu mobile (tiroir à ouvrir) n'est vu que par le test
  dans Chromium : `pnpm voir` ne clique pas.
