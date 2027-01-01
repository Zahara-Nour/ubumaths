---
status: en-cours
---

# Fiches des élèves : ce qu'un élève lit de celles des autres

## Reprendre ici

_Mis à jour le 2027-01-01, PR 1 fusionnée (#4971)._

- **État** : PR 1 (#4971, additive) fusionnée le 2027-01-01, sa migration `20261231220828` appliquée en
  production ; le code, lui, attend le `deploy:prod`.
- **À côté** : #4983 et #4990 fusionnées, migrations `20270101115752` et `20270101122213` appliquées le
  2027-01-01 (cartes offertes, école et auteur vérifiés par la base) ; rien à déployer pour elles.
- **Prochaine action** : PR 2 (retrait des quatre anciennes règles de lecture entre élèves), seulement
  après le `deploy:prod` qui livre la PR 1. Expliquer à David avant tout `DROP`, coller le grep des
  usages, ne pas merger sans son go. `profils-bornes.test.ts` est à adapter.
- **En attente de David** : la mise en production de la PR 1 ; sa réponse à la
  dernière question posée en session (suite de l'audit, détail hors du dépôt).
- **Pièges** : § PR 1 ci-dessous. Dépôt **public** : ni recette, ni détail d'accès ici, ils se disent à
  David hors du dépôt.
- **Worktree / branche** : `ubumaths-wt-fiches-entre-eleves` · `feat/fiches-entre-eleves`, retirés à la
  fusion ; en créer un neuf pour la suite.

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

## PR 1 (2026-12-31)

- **Tranché par David (2026-12-31)** : la recherche d'amis montre le prénom **et le nom** d'un
  participant du même tournoi (même école, même niveau), comme avant. Le classement du tournoi, lui,
  garde le prénom seul. Remplace le « prénom seul » de la phase 0 pour la recherche.
- La vue du classement de tournoi est lue sans élève connecté par `finalize_tournament` et
  `redistribute_tournament_rewards` : elle garde sa jointure directe sur `profiles`, à ne pas retirer.
- La règle d'insertion d'un échange entre amis ne lit plus `profiles` : elle appelle
  `is_student_friend`. Sans cela, la PR 2 bloquerait tous les échanges.
- Kanban de classe : lisait aussi les camarades, oublié du relevé, corrigé.
- `tests/helpers/database/profils-fermes.ts` répète la PR 2 dans une transaction annulée.
- Vérifier à l'écran sur la pile de test : les `.env` priment sur les variables du shell ; passer par
  un `.env.<mode>.local` et `vite dev --mode <mode>`.
- Rouge de CI sans rapport, corrigé dans la même PR : `sauvegarde-modeles-questions.test.ts` tirait
  parfois deux fois la même notion (environ 1 base neuve sur 5).
