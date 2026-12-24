# Lot d'écarts `messagerie-suppression` (V283)

## Reprendre ici

_Mis à jour le 2026-12-24, à l'ouverture de la PR._

- **État** : phase 0 validée par David (2026-12-24), correctif et tests faits, revues sans finding bloquant, rendu vérifié en local (prof, prof avec annuaire en panne, élève).
- **Prochaine action** : merger la PR une fois la CI verte, puis clore le lot (barrer V283 au registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
- **Pièges** : `ChatWindow` reçoit `isTeacher` vrai aussi pour l'admin et passe `currentUserRole="teacher"` : distinguer les deux, sinon l'admin perd le bouton.
- **Worktree / branche** : `../ubumaths-wt-ecarts-messagerie-suppression`, `fix/ecarts-messagerie-suppression`.

## Constat

- `ChatMessageList.svelte` (`canDeleteMessage`) montre « Supprimer le message » au prof et à l'admin sur tout message non supprimé.
- La route `DELETE /api/moderation/messages/[id]` n'accepte du prof que ses propres messages et ceux d'un élève ; l'admin supprime tout. Règle décidée par David (2026-10-10, étendue le 2026-12-13, T42) : elle ne change pas.

## Phase 0 (validée par David, 2026-12-24)

Le bouton suit la règle de la route.

- **Nominal** : le prof voit « Supprimer » sur les messages d'élèves et sur les siens ; l'admin, sur tous ; l'élève, sur aucun.
- **Limite** : le prof ne le voit ni sur un message de l'admin (ou d'un autre prof), ni sur un message sans auteur (compte supprimé). « Signaler » ne change pas.
- **Erreur** : si le site n'arrive pas à savoir qui est du personnel, le prof ne voit le bouton que sur ses propres messages.

## Piste technique

Sans migration : `get_staff_directory()` rend déjà `role`, et le store du chat la lit déjà (`staffMember`). Personne ne lit rien de nouveau.

Revues `code-reviewer` + `security-auditor` : une réponse d'annuaire arrivée après la fermeture du chat remplissait le store fermé ; corrigé, avec son test. L'admin n'a pas été vérifié à l'écran (il n'est dans aucune conversation locale), seulement par les tests du composant.
