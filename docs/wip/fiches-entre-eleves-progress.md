---
status: en-cours
---

# Fiches des élèves : ce qu'un élève lit de celles des autres

## Reprendre ici

_Mis à jour le 2026-12-31, relevé fait._

- **État** : relevé fait (§ Relevé) ; aucun code, aucune migration.
- **Prochaine action** : phase 0 (comportements en français), une fois la réponse de David reçue.
- **En attente de David** : le principe « un élève ne lit d'un autre que ce qu'un écran utilise »
  est-il retenu ? Rien n'est validé.
- **Pièges** : dépôt **public** : ni recette, ni détail d'accès ici, ils se disent à David hors du
  dépôt. Retirer une policy est aussi risqué qu'en ouvrir une (question d'accès en miroir).
- **Worktree / branche** : `ubumaths-wt-fiches-entre-eleves` · `feat/fiches-entre-eleves`

## Demande

David, 2026-12-28 (suite de #4753, sujet RGPD) : commencer par un relevé, sans rien changer ; lui
montrer la liste ; phase 0 ; et seulement après, le code.

## Relevé (2026-12-31) : ce que les écrans d'élève utilisent d'un autre élève

Lecture du code (`src/`), des vues et des fonctions SQL ; pas encore vérifié à l'écran.

| Écran                                     | Colonnes lues d'un autre élève                                     | Chemin                                           |
| ----------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------ |
| Amis (liste, demandes, camarades)         | prénom, nom, nom complet, avatar, rôle                             | table (`friends.svelte.ts`)                      |
| Amis (recherche)                          | les mêmes ; école et niveau servent de filtre                      | table (`friends.svelte.ts`)                      |
| Amis (élèves d'une classe du même niveau) | les mêmes                                                          | fonction `get_students_in_class_by_grade`        |
| Chat                                      | prénom, nom, avatar                                                | table et fonctions (`chat.svelte.ts`)            |
| Marché : annonces, propositions           | prénom, nom, avatar ; « Prénom N. » par la fonction                | table et `resolve_marketplace_participants`      |
| Marché : page d'un échange                | prénom, nom, avatar, cartes VIP ; gidouilles lues, jamais montrées | table (`marketplace/trade/[id]/+page.server.ts`) |
| Marché : mes propositions                 | cartes VIP, pour retrouver le nom des cartes offertes              | table (`api/marketplace/proposals/my`)           |
| Démineur : duel                           | prénom, nom                                                        | fonction `get_match_state`                       |
| Démineur : tournoi                        | prénom                                                             | vue `minesweeper_tournament_standings`           |
| Classements des jeux                      | prénom, parfois avatar                                             | fonctions `*_leaderboard`                        |

Les vues sont en `security_invoker` : elles dépendent des règles de `profiles`, un resserrement les
touche aussi (`minesweeper_tournament_standings` surtout).
