# Lot d'écarts `messagerie-suppression` (V283)

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : V283 vérifié dans le code, toujours vrai ; phase 0 écrite, rien de codé.
- **Prochaine action** : après la réponse de David, tests rouges puis correctif.
- **En attente de David** : la validation de la phase 0 ci-dessous.
- **Pièges** : `ChatWindow` reçoit `isTeacher` vrai aussi pour l'admin et passe `currentUserRole="teacher"` : distinguer les deux, sinon l'admin perd le bouton.
- **Worktree / branche** : `../ubumaths-wt-ecarts-messagerie-suppression`, `fix/ecarts-messagerie-suppression`.

## Constat

- `ChatMessageList.svelte` (`canDeleteMessage`) montre « Supprimer le message » au prof et à l'admin sur tout message non supprimé.
- La route `DELETE /api/moderation/messages/[id]` n'accepte du prof que ses propres messages et ceux d'un élève ; l'admin supprime tout. Règle décidée par David (2026-10-10, étendue le 2026-12-13, T42) : elle ne change pas.

## Phase 0 (à valider)

Le bouton suit la règle de la route.

- **Nominal** : le prof voit « Supprimer » sur les messages d'élèves et sur les siens ; l'admin, sur tous ; l'élève, sur aucun.
- **Limite** : le prof ne le voit ni sur un message de l'admin (ou d'un autre prof), ni sur un message sans auteur (compte supprimé). « Signaler » ne change pas.
- **Erreur** : si le site n'arrive pas à savoir qui est du personnel, le prof ne voit le bouton que sur ses propres messages.

## Piste technique

Sans migration : `get_staff_directory()` rend déjà `role`, et le store du chat la lit déjà (`staffMember`). Personne ne lit rien de nouveau.

Revue prévue : `code-reviewer` + `security-auditor`. Doc à mettre à jour : `docs/systeme/messagerie-et-moderation.md` (renvoi à V283).
