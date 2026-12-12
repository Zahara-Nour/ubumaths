# Chantier `message-connexion`

## Reprendre ici

_Mis à jour le 2026-12-12, avant la PR._

- **État** : message d'échec de connexion complété par un rappel du lien de confirmation · **Prochaine action** : PR, CI, merge · **En attente de David** : `pnpm deploy:prod` · **Pièges en cours** : aucun · **Worktree / branche** : `ubumaths-wt-message-connexion` / `fix/message-connexion-avant-confirmation`

## Historique

- 2026-12-12 : suite de `limite-inscription-classe`. En classe, des élèves se connectaient avant d'avoir cliqué le lien de confirmation, voyaient « Identifiants invalides. » et recommençaient jusqu'au blocage de leur adresse (3 échecs de suite). David valide le texte : « Identifiants invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail. », le même pour tout échec (aucune énumération). Rendu vérifié (Chromium, format téléphone, échec de connexion sur le serveur du worktree).
