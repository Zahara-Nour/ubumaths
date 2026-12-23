---
title: Lot d'écarts signalements-export
date: 2026-12-23
status: en cours
---

# ecarts-signalements-export — T58, T59, T60, E124

## Reprendre ici

_Mis à jour le 2026-12-23, avant la première PR._

- **État** : T58, T59, T60 vérifiés dans le code, tous vrais ; correction en cours
- **Prochaine action** : PR des trois écarts RGPD, puis E124 à l'écran (Grand Prix, Czar)
- **En attente de David** : rien
- **Pièges** : `session_context` d'un vieux signalement peut porter une copie des erreurs du journal,
  réservées à l'admin (2026-10-13) : jamais dans l'export de l'élève
- **Worktree / branche** : `../ubumaths-wt-ecarts-signalements-export`, `fix/ecarts-signalements-export`

## Journal

### 2026-12-23 — vérification des écarts

- **T58** vrai : `api/account/export` ne lit pas `bug_reports`. L'élève lit déjà ses signalements sur
  « Mes signalements » : l'export ne donne aucun accès neuf.
- **T59** vrai : message, type, fichier et pile recopiés tels quels. La commande `grep` protégeait
  l'apostrophe par `\'`, qui ferme la chaîne en shell au lieu de la protéger.
- **T60** vrai : `slowRequests[].url` recopiée en entier.
