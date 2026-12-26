# Chantier `message-connexion`

## Reprendre ici

_Mis à jour le 2026-12-12, après #3889._

- **État** : chantier clos, en prod en v0.148.0 (2026-12-12) ; le durable est dans `docs/systeme/auth.md`.

## Historique

- 2026-12-12 : suite de `limite-inscription-classe`. En classe, des élèves se connectaient avant d'avoir cliqué le lien de confirmation, voyaient « Identifiants invalides. » et recommençaient jusqu'au blocage de leur adresse (3 échecs de suite). David valide le texte : « Identifiants invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail. », le même pour tout échec (aucune énumération). Rendu vérifié (Chromium, format téléphone, échec de connexion sur le serveur du worktree).
- 2026-12-12 : #3889 mergée.
- 2026-12-12 : en prod en v0.148.0 ; journal archivé.
