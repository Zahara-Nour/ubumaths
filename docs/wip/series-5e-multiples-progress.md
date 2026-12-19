# Chantier `series-5e-multiples` — séries « Je vérifie que j'ai compris », Multiples et diviseurs (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (page à cocher) · **Prochaine action** : à la réponse
  de David, phase 0 du lot (17 modèles neufs) · **En attente de David** : validations 1 et 2 et les questions 2 à 4
  ci-dessous · **Pièges en cours** : 0 chapitre de classe lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Tester une division sans la poser : multiples et diviseurs »**,
  `b1e8fdbd-da42-4e04-a6d6-e32867ec9289`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 3 points reliés. Arbre (`curriculum_points.node_id`) : 5-009 → « multiples et diviseurs » ; 5-010, 5-119 →
  « critères de divisibilité » ; les deux sous « Divisibilité » (`0437884a`).
- BO : ni démonstration ni approfondissement ; « Mobiliser un algorithme dans le cadre du calcul numérique » (5-011,
  relié au ch. 1) ; prolongement historique et culturel : nombres premiers, crible d'Ératosthène. Automatismes du
  BO (critères par 2, 5, 10 ; division euclidienne ; 21 = 3 × 7) → Préparation et A1.

## Inventaire (prod, publiés, 2026-12-19)

Modèles publiés des nœuds de « Divisibilité », tous niveaux, et ceux de 6e et CM sur les multiples, exportés et lus
variation par variation (`question:specs --file`, 15/15 code 0, specs vertes).

| Nœud                     | 5e                                        | CM1, CM2, 6e (empruntables)                                                                       |
| ------------------------ | ----------------------------------------- | ------------------------------------------------------------------------------------------------- |
| multiples et diviseurs   | faf57d3b (3 var., choix)                  | CM1 5dbcc8dd, 6dbea912 ; CM2 9c69a637, d2be01f6, 2c8eb424, 84749b7b, 9adccef3, 71621ba5, 517dce40 |
| critères de divisibilité | e81493f7 (par 3), 9c03423a (par 9), choix | CM1 16056d25 (2), d6e49340 (5), 58cf29a1 (10)                                                     |
| division euclidienne     | —                                         | 6e c04b78f8, 7048083d, 0842eebd, 3c9284c5, 3f4bacc6, 595b954a, c98c7039                           |
| instructions condition.  | d01396e6 (Scratch, 5 var., point 5-011)   | —                                                                                                 |

**Aucun Cours ni Méthode de 5e.** 3e (f7d51551, 49a3d8ad, f4a88e1a) et 2de (5e7c28a2, d3657544, 6ca8d5f8, fa65910d,
943033bf, 5e6ce5a3, 73bceb97) : niveaux suivants, non empruntés.

**Erreurs prévues** : aucun modèle retenu n'en manque (choix, ou variations qui en ont : 84749b7b v0, c04b78f8 v0,
d01396e6 v2-v3 ; 84749b7b v1, seule sans erreur, est écartée).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-multiples-composition.py`](questions/series-5e-multiples-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/PyfSjhontnyGJmS2MmKaiN (capacité `db`).

| Partie                      | Groupes (rangement) · types                                                                                                                                                                                                                        | Séries | À écrire |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Multiples et diviseurs   | Multiple, diviseur, divisible C M A · Lister des diviseurs et des multiples M A · Problèmes de multiples et de diviseurs P · Multiples et diviseurs avec un programme Alg (d01396e6 ×5) · Bilan (11) ; tous rangés sous « multiples et diviseurs » | 8      | 11       |
| 2. Critères de divisibilité | Critères de divisibilité par 3 et par 9 C M A · Bilan (7) ; rangés sous « critères de divisibilité »                                                                                                                                               | 4      | 6        |
| Préparation                 | Multiples, diviseurs et division euclidienne en CM et en 6e : 5dbcc8dd (v0), 6dbea912 (v0), 16056d25, d6e49340, 58cf29a1, c04b78f8 ×2 (v0)                                                                                                         | 1      | 0        |

12 séries typées + 1 de Préparation, **66 questions + 2 cartes** dans le bloc (compte du script) ; Préparation 7
questions. **17 modèles à écrire** (`grades: ['5']`) : 2 cartes, 2 vrai/faux, 6 Méthodes, 5 Applications, 2 Problèmes.
Chaque groupe a un nom de groupe. Empruntés dans le bloc : 7048083d v2 (6e), 9c69a637 v2, d2be01f6 v0, 2c8eb424,
84749b7b v0 et v2 (CM2).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6", "CM2", "CM1"]`, et `niveauxAcceptes: ["6", "CM2"]` pour les emprunts du
   bloc ? Recommandation : oui.
3. Nombres premiers, crible (prolongement historique et culturel du BO) : une série « Pour aller plus loin » ?
   Recommandation : non (ce n'est pas un approfondissement ; même choix que Brahmagupta au ch. 4).
4. Partie 2 sans Problèmes ? Recommandation : oui (un contexte n'ajoute rien au critère).
