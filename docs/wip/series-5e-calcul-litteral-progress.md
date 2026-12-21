# Chantier `series-5e-calcul-litteral` — séries « Je vérifie que j'ai compris », Calcul littéral (5e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page à cocher · **Prochaine action** : lire la
  réponse de David, puis phase 0 du lot · **En attente de David** : validation du découpage et de la composition
  (4 questions ci-dessous) · **Pièges** : 17 publiés de 5e sans erreur prévue ; 3 publiés de 5e sans point ·
  **Worktree / branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 11 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Écrire une règle pour tous les nombres : le calcul littéral »**,
  `f9a03ec7-8286-4446-a991-322675913099`, grades `5`, `draft`, six sections dont « Préparation » (`0a18cb07`).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-034, 5-124, 5-037, 5-040 (démonstration), 5-041, 5-042 →
  « Calcul littéral » (`ce9818ba`, sous Algèbre) ; 5-033, 5-035, 5-036 → « substitution » (`2c5a0016`) ; 5-039 →
  « réduction » (`59d5a739`) ; 5-107 → « développement » (`f5dfa3d0`) ; 5-038 → « factorisation » (`2c0359a2`) ; ces
  quatre nœuds sont sous « Calcul littéral ». 5-102, 5-103 (algorithme) → « Variables et instructions » (`506c3771`).
- BO : démonstration 5-040 (générale, « démontrer une propriété générale par le calcul littéral ») ; aucun
  approfondissement ; automatismes : suites de motifs évolutifs.

## Inventaire (prod, publiés, 2026-12-21)

Export dans le scratchpad, lu variation par variation.

| Groupe visé        | 5e (publiés)                                                                          | Autres niveaux utiles                |
| ------------------ | ------------------------------------------------------------------------------------- | ------------------------------------ |
| Écrire une formule | 9815bed5 (6 var.), 61ffb696 (5), eca43ba8 (6, choix)                                  | 050c8807 v2 (4e, maison)             |
| Calculer la valeur | d0e52256, 6f196b0c, 11aa8848, 027d1e21, e1f18ff5 (5-033) ; 4cf28652, 57bf8629 (blocs) | 554496dd (4e, négatifs : écarté)     |
| Tester une égalité | 13d31ece (4, choix), 8263693b (2, choix)                                              | —                                    |
| Somme ou produit   | ee9256c0 (5, choix)                                                                   | —                                    |
| Réduire            | 9356e80e, 378f7535, 8af22815, ac5d0413, 08a3f943, 7410800b                            | —                                    |
| Développer         | d4679e2d (8), 2f556139 (4)                                                            | 3e, 4e : hors 5e                     |
| Factoriser         | e66089e0, 9231b54b, 1e68327e                                                          | 3e, 4e : hors 5e                     |
| Prouver ou réfuter | c18da717 (6, choix, 5-041)                                                            | 43c4f21f (4e, démonstration, 5 var.) |

**Aucun Cours ni Méthode de 5e.** **17 publiés de 5e retenus sans aucune erreur prévue** (liste `SANS_ERREUR` de la
composition). **3 publiés de 5e sans point** (rangés sous « réduction ») : `08a3f943`, `7410800b`, `8af22815`.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-calcul-litteral-composition.py`](questions/series-5e-calcul-litteral-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/HwJgQQN3iprZLFZysJAGmL.

| Partie                               | Groupes (rangement) · types                                                                                                                                                    | Séries |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| 1. Écrire et calculer une expression | Écrire une formule C A P (« Calcul littéral ») · Calculer la valeur d’une expression C M A Alg P (« substitution ») · Tester une égalité C M A (« substitution ») · Bilan (15) | 12     |
| 2. Transformer une expression        | Somme ou produit C M A (« Calcul littéral ») · Réduire C M A P (« réduction ») · Développer C M A P · Factoriser C M A P · Bilan (20)                                          | 16     |
| 3. Prouver avec des lettres          | Prouver ou réfuter C M D A Alg P (« Calcul littéral ») · Bilan (4)                                                                                                             | 7      |
| Préparation                          | « Formules, distributivité et motifs avant la 5e » : 6aef6255 v0, 0d55c1de v0, 533bb8d0 v0 (6e), 26d4c7c5, 98f54315 v1 (CM2), 5a9211c9 (carte), 3ffa86cd (CM2), 39bafe0e v0    | 1      |

35 séries typées + 1 de Préparation, **163 questions + 8 cartes** dans le bloc (compte du script) ; Préparation
7 questions + 1 carte. **33 modèles à écrire** (`grades: ['5']`) : 8 cartes, 8 vrai/faux, 7 Méthodes, 1 Application,
7 Problèmes, 1 Démonstration à ranger, 1 Algorithme (conjecture, 5-042). Les séries « Somme ou produit » et
« Calculer la valeur » portent un nom de groupe (le nœud n’est pas le groupe), comme les autres.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxPreparation: ["6", "CM2"]`, et `niveauxAcceptes: ["4"]` pour `43c4f21f` (Démonstrations, ses 5 variations
   ne demandent que réduire et factoriser) et `050c8807` v2 (aire de la maison) ? Recommandation : oui.
3. Erreurs prévues des 17 publiés de 5e repris, dans le lot de ce chapitre (gros lot : un générateur par partie,
   confié à des agents) ? Recommandation : oui.
4. Poser le point 5-039 (réduire) sur les 3 publiés sans point (`08a3f943`, `7410800b`, `8af22815`) dans la
   migration de rangement du lot ? Recommandation : oui.

## Journal

- 2026-12-21 : chapitre retrouvé (14 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 11 en cours.
