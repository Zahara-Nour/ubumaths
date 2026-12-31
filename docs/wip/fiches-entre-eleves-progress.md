---
status: en-cours
---

# Fiches des élèves : ce qu'un élève lit de celles des autres

## Reprendre ici

_Mis à jour le 2026-12-31, phase 0 écrite._

- **État** : relevé fait ; règle retenue par David ; phase 0 écrite (§ Phase 0), **pas encore
  validée** ; aucun code, aucune migration.
- **Prochaine action** : après validation, PR 1 (tests d'intégration rouges d'abord).
- **En attente de David** : la validation de la phase 0.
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

## Phase 0 (écrite le 2026-12-31, à valider)

Règle retenue par David le 2026-12-31 : **un élève ne lit d'un autre que ce qu'un écran utilise.**

**Nominal**

1. Camarade de classe, ami, élève qui m'a demandé en ami : prénom, nom, avatar, rôle. Rien d'autre.
2. Co-participant d'un tournoi : le prénom, comme au classement du tournoi.
3. Recherche d'amis : même résultat qu'aujourd'hui (même école, même niveau) ; le filtre se fait dans
   la base, école et niveau ne sont pas rendus.
4. Échange en cours : les cartes VIP **mises dans l'offre** par le partenaire, pas sa collection. Une
   carte ajoutée pendant la négociation apparaît aussitôt.
5. « Mes propositions » : le nom des cartes offertes, sans lire la collection de l'autre.
6. Chat, duel, classements, annonces du Marché : inchangés à l'écran.

**Limites**

7. Amitié retirée, classe quittée ou archivée : la fiche n'est plus lisible ; un écran qui cite encore
   cet élève garde son repli actuel (« Partenaire », « Un élève »).
8. Demande d'ami en attente : le destinataire lit la fiche du demandeur, jamais l'inverse.
9. Ma propre fiche : entière, inchangée. Prof et admin : inchangés.

**Erreurs**

10. Colonne non prévue demandée sur un autre élève : rien n'est rendu.
11. Panne de lecture : l'écran montre son erreur habituelle, jamais une liste vide trompeuse.

**Découpage proposé**

- **PR 1, additive** : la lecture bornée d'une fiche (fonction SQL) et celle des cartes offertes ;
  tous les écrans d'élève passent dessus. Rien n'est encore retiré.
- **`deploy:prod`**, par David.
- **PR 2** : retrait des anciennes règles de lecture entre élèves, seulement une fois la PR 1 en prod.
  Aucune donnée effacée ; retour arrière = recréer les règles.

**Piège trouvé** : la règle `marketplace_trades_insert_friend_rules` lit la fiche de l'ami pour
vérifier son rôle. Sans la réécrire (PR 1), la PR 2 bloquerait la création de tout échange entre amis.

Tests : `tests/integration/profils-bornes.test.ts` et `security-classmate-expiry.test.ts` à étendre.
Revue : `code-reviewer` et `security-auditor`.
