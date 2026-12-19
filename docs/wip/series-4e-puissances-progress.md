# Chantier `series-4e-puissances` — séries « Je vérifie que j'ai compris », les puissances (4e)

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : inventaire fait ; découpage et composition proposés (page unique) · **Prochaine action** : attendre
  la validation 1 + 2 et les réponses aux questions 1 à 4, puis la phase 0 du lot · **En attente de David** :
  validation de la page https://claude.ai/artifact/WVnrCHeNv5WAqEW2kJdkV7 · **Pièges** : `dfe8ca79` (bloc trous)
  pas dessiné par la page à cocher, le voir dans l'aperçu · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Abréger un produit répété : les puissances »**, `d1d3ccc6-a4dd-4e31-81aa-7bdb47cef369`,
  grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-015** (définir les puissances d'exposant positif), nœud « définition » `9ab3a0d8` (sous
  « Puissances : sens et écritures » `81bb757f`) ; **4-016** (multiplier des puissances d'un même nombre) et
  **4-017** (même exposant), nœud « produit de puissances » `f713c47b` (sous « Puissances : calculs » `0440f40d`) ;
  **4-018** (problèmes), nœud « Puissances : calculs » `0440f40d`. Nœud « puissances de 10 » `ba16f838`, sous
  « Puissances : sens et écritures ».
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : 2² = 4, 2³ = 8, 3³ = 27 ;
  10² = 100, 10³ = 1 000.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                   | Publiés de 4e                                                                      | Empruntables                                                                       | Manque                                      |
| ----------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------- |
| Définition d'une puissance    | `3fe98dd9` (8 var.), `d9f2003b` (6), `9f660581` (2), `dfe8ca79` (2, trous : Cours) | 2de `8fb1a23a`, `f6d63dfa`, `fbb2d0da` (écartés)                                   | Cours, Méthodes, valeur et signe de aⁿ      |
| Puissances de 10              | `2d8e7948`, `ac0e5b62`, `ae8ad17a` (1 var. chacun)                                 | 5e `7b08589b` (Préparation)                                                        | Cours                                       |
| Produit de puissances         | `27d0361f`, `de2cd6a1` (1 var.), `2e9b26b0` (4, v3 choix : Cours)                  | 3e : `50c3bc2f` v0, v2 ; `31f959ed` v0, v1 ; `78029184` v2, v3 ; `58e55361` v0, v1 | carte de Cours, Méthode, a × aⁿ, 3 facteurs |
| Problèmes avec des puissances | `0fe6015f` (5 var.)                                                                | —                                                                                  | —                                           |
| Préparation                   | —                                                                                  | 5e : `3107454a`, `7b08589b`, `5edc1514`, `9d9b2301`                                | aucun Cours de 5e                           |

**Aucun Cours, aucune Méthode de 4e.** Erreurs prévues : aucune sur les 11 publiés de 4e, sauf `3fe98dd9` v6, v7.
Écartés : `bb9cff7b`, `5b627bb7` (3e, exposants négatifs) ; `3ec2075b` (carte de 3e avec le quotient) ; quotients et
exposants négatifs de 3e ; modèles de 2de.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-puissances-composition.py`](questions/series-4e-puissances-composition.py).
Page unique : https://claude.ai/artifact/WVnrCHeNv5WAqEW2kJdkV7 (découpage et composition en tête, puis les 19
modèles publiés retenus).

| Partie                       | Groupe                        | Notion                         | Types                           |
| ---------------------------- | ----------------------------- | ------------------------------ | ------------------------------- |
| Écrire et lire une puissance | Définition d'une puissance    | définition                     | Cours · Méthodes · Applications |
| Écrire et lire une puissance | Puissances de 10              | puissances de 10               | Cours · Applications            |
| Écrire et lire une puissance | —                             | Puissances : sens et écritures | Bilan                           |
| Calculer avec des puissances | Produit de puissances         | produit de puissances          | Cours · Méthodes · Applications |
| Calculer avec des puissances | Problèmes avec des puissances | Puissances : calculs           | Problèmes                       |
| Calculer avec des puissances | —                             | Puissances : calculs           | Bilan                           |

12 séries (11 du bloc, 1 de Préparation), 81 questions et 3 cartes (`--total`). **9 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 2 Cours vrai/faux (C2, C4), 2 Méthodes (M1, M2), 2 Applications (A1
valeur et signe d'une puissance, A2 a × aⁿ et trois facteurs). Bilans : 11 et 11 questions.

### Questions posées à David

1. Préparation « Carrés et cubes de 5e » (6 questions de 5e, sans Cours), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
2. `niveauxAcceptes: ["3"]` : 4 modèles de 3e (`50c3bc2f`, `31f959ed`, `78029184`, `58e55361`), seulement leurs
   variations sans quotient ni exposant négatif, dans les Cours et Méthodes du produit ? Recommandation : oui.
3. Erreurs prévues des publiés de 4e repris qui n'en ont pas (10 modèles), dans le même lot ? Recommandation : oui.
4. Deux Applications neuves (A1 valeur et signe de aⁿ, A2 a × aⁿ et trois facteurs), que l'existant ne tire jamais ?
   Recommandation : oui.

## Journal

- 2026-12-19 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
