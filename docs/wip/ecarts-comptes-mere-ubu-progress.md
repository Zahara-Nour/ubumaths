---
title: Écarts, lot comptes-mere-ubu
date: 2026-12-27
status: en cours
---

# Lot d'écarts `comptes-mere-ubu` (T63, V425, L279)

## Reprendre ici

_Mis à jour le 2026-12-27, avant toute PR._

- **État** : T63, L279 et V425 corrigés, tests rouges puis verts, V425 vérifié au clavier dans la
  page. Revues `code-reviewer` et `security-auditor` faites : rien de bloquant.
- **Prochaine action** : PR ouverte, merger dès la CI verte ; puis clore le lot (registre,
  `ecarts-lots.md`, ce journal aux archives).
- **En attente de David** : rien pour cette PR.
- **Pièges** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-comptes-mere-ubu`, `fix/ecarts-comptes-mere-ubu`.

## Les écarts

Les trois ont été vérifiés dans le code : vrais tous les trois. Le jeu des Péages (#4707) a déjà
les trois corrections, elles servent de modèle.

- **T63** (RGPD) : `games/comptes/+page.server.ts` ne lit plus ni le classement ni le Compte du
  jour sans consentement valide (`hasValidConsent`). Question d'accès : l'élève sans consentement
  ne reçoit plus des prénoms que l'écran lui cachait déjà ; personne d'autre ne perd rien.
- **L279** : « Réessayer » (`renvoi`) passé minuit n'enregistre plus une seconde fois la réponse
  du Compte d'hier (`src/lib/server/games/comptes.ts`).
- **V425** : focus perdu au clavier quand « Vérifier » disparaît (`ComptesPartie.svelte`).

## Phase 0 de V425, validée par David le 2026-12-27

Au clavier, après une grille juste, « Vérifier » disparaît. Décidé : le focus passe au message
« Les comptes tombent juste. » ; Tab mène ensuite à « Registre suivant ». Comme aux Péages. Rien ne
change à la souris ni au doigt, ni après une grille fausse.
