# Chantier `series-3e-puissances` — séries « Je vérifie que j'ai compris », Puissances (3e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage + composition publiés sur une page (validations 1 et 2 réunies) · **Prochaine action** :
  phase 0 du lot des 18 modèles, après la validation · **En attente de David** : « oui » sur la page et les 3
  questions · **Pièges en cours** : 0 chapitre de classe lié · **Worktree / branche** : aucun (rien hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Écrire l'infiniment grand et petit : les puissances »**,
  `b2604d73-b9ca-4269-9411-52d42af5529d`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **3-004** (exposant négatif, sous-notion « définition »), **3-005** (multiplier, « produit de
  puissances »), **3-052** (diviser, « quotient de puissances »), **3-006** (notation scientifique), **3-007**
  (problèmes, « notation scientifique »). Notions : « Puissances : sens et écritures » (`81bb757f`) et
  « Puissances : calculs » (`0440f40d`), branche « Nombres et calculs » (`ba60d71a`).
- Automatismes du BO de 3e (pas des points) : multiplication itérée ; produit de puissances d'un nombre ; produit
  de puissances de même exposant de deux nombres. Prolongements : échiquier de Sissa, papyrus de Rhind (historiques,
  pas d'approfondissement → pas de « Pour aller plus loin »).

## Inventaire (prod, publiés, 2026-12-13)

18 modèles de 3e : 3-004 → `15368b02`, `65110463` ; 3-005 → `bb9cff7b`, `5b627bb7` ; 3-052 → `18761148`,
`8b213d74`, `1db08bdc`, `743c0809`, `8ac99be4`, `dc68386c` ; 3-006 → `953574d4`, `9f380957` ; 3-007 → `3a27da01`,
`f0ad3ff0`, `d95b5eff`, `65d05984`, `35f82aad` ; sans point → `cf4468c3` (puissance d'une puissance). Aucun
modèle de cours, aucune Méthode, aucun modèle de 10⁻ⁿ ↔ écriture décimale. Aucun modèle de puissances rangé
ailleurs. Voisins de 4e (4-010, 4-011, 4-015 à 4-018) et de 5e lus variation par variation ; 2de écartée.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-puissances-composition.py`](questions/series-3e-puissances-composition.py).
Page unique : https://claude.ai/artifact/VqmpcvZudT3ejzjmc2E859 (page brute de `page-a-cocher.ts` sur les 26
modèles retenus, découpage et composition en tête).

| Partie                | Groupe                             | Notion                       | Types                           |
| --------------------- | ---------------------------------- | ---------------------------- | ------------------------------- |
| Puissances            | Exposants négatifs                 | définition                   | Cours · Applications            |
| Puissances            | Calculer avec des puissances       | Puissances : calculs         | Cours · Méthodes · Applications |
| Puissances            | —                                  | puissances de 10             | Applications                    |
| Puissances            | —                                  | Nombres et calculs (branche) | Bilan                           |
| Notation scientifique | —                                  | notation scientifique        | Cours · Méthodes · Applications |
| Notation scientifique | Problèmes et notation scientifique | notation scientifique        | Méthodes · Problèmes            |
| Notation scientifique | —                                  | notation scientifique        | Bilan                           |

13 séries, ~110 questions, **18 modèles à écrire** (`grades: ['3']`) : 3 cartes, 6 Cours, 8 Méthodes, 1 Application
(A1 : 10⁻ⁿ ↔ écriture décimale). Préparation : « Puissances d'exposant positif » (7 q.), « Inverse d'un nombre »
(3 q.), modèles de 4e.

### Questions posées à David

1. Écarter « Puissance d'une puissance » (`cf4468c3`, 3e sans point ; (aᵐ)ⁿ est de 2de) ? Recommandation : oui.
2. `niveauxAcceptes: ["4"]` pour « Puissance d'un produit » (`2e9b26b0`, automatisme de 3e) ? Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["4"]` ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 5 points relevés, 33 modèles exportés et lus variation par variation (26
  retenus) ; découpage et composition publiés sur une seule page.
