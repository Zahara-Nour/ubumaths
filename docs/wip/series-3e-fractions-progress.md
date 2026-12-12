# Chantier `series-3e-fractions` — séries « Je vérifie que j'ai compris », Fractions (3e)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2 réunies) · **Prochaine
  action** : après la validation, phase 0 du lot des 17 modèles · **En attente de David** : validation de la page
  et des 3 questions · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre de classe lié · **Worktree /
  branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Simplifier pour mieux calculer : les fractions »**, `87b2f192-2acb-4780-93b8-39d086e98fbe`,
  grades `3`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 3 points reliés (ADR 0055) : **3-001** (fraction irréductible, sous-notion « simplification »), **3-003**
  (problèmes avec des fractions, notion « Fractions : calculs »), **3-010** (décomposition en facteurs premiers,
  automatisme, sous-notion « décomposition en facteurs premiers » de la notion « Nombres premiers »,
  branche Arithmétique). 3-002 est archivé (doublon de 3-001).
- L'automatisme du BO « additionner, soustraire, multiplier et diviser des fractions » n'est pas un point de 3e :
  ses modèles sont de 4e et de 5e (4-008, 4-011 à 4-013, 5-026).

## Inventaire (prod, publiés, 2026-12-12)

14 modèles de 3e publiés : 3-001 → `acbd2280`, `90dca27a`, `c9d6c5db` ; 3-003 → `93998734`, `1764d709`, `ac63bdae`,
`eede19fb` ; 3-010 → `77ab770d`, `1550954d` ; **sans point** (arithmétique de l'ancien programme) → `415db113`
(nombre premier), `00f35c55` (labyrinthe), `f7d51551` (chiffre manquant, critère), `49a3d8ad` (lots identiques),
`f4a88e1a` (engrenages). Aucun modèle de cours, aucune Méthode. Voisins de 4e, 5e, 6e (calculs, simplifier,
égalités de fractions, multiples) lus variation par variation ; 2de écartée (année postérieure).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-3e-fractions-composition.py`](questions/series-3e-fractions-composition.py)
(12 séries + 2 de Préparation, modèles × quantité, à écrire, notes, écartés). Page unique, découpage, questions,
composition par série et 29 fiches : https://claude.ai/artifact/52iJ1n6bpeaMWWeycTYvVe (capacité `db`, export de
`export-question-templates.ts`, page brute de `page-a-cocher.ts` complétée par un script jetable du scratchpad).

| Partie           | Groupe                            | Notion                       | Types                           |
| ---------------- | --------------------------------- | ---------------------------- | ------------------------------- |
| Nombres premiers | Nombres premiers et décomposition | Nombres premiers             | Cours · Méthodes · Applications |
| Nombres premiers | Partages et rencontres            | multiples et diviseurs       | Problèmes                       |
| Nombres premiers | —                                 | Arithmétique (branche)       | Bilan                           |
| Fractions        | Fraction irréductible             | simplification               | Cours · Méthodes · Applications |
| Fractions        | Calculer avec des fractions       | Fractions : calculs          | Applications                    |
| Fractions        | Problèmes avec des fractions      | Fractions : calculs          | Méthodes · Problèmes            |
| Fractions        | —                                 | Nombres et calculs (branche) | Bilan                           |

12 séries, ~100 questions, **17 modèles à écrire** (`grades: ['3']`) : partie 1 → 2 cartes, 2 Cours, 3 Méthodes
(3-010) ; partie 2 → 1 carte, 2 Cours, 6 Méthodes, 1 Application « calculer puis rendre irréductible » (3-001,
3-003). Ni Démonstrations ni Algorithmes (rien au BO pour ce chapitre), pas de « Pour aller plus loin » (le
prolongement ℕ, ℤ, 𝔻, ℚ n'est pas un point). Préparation : Multiples et diviseurs (5e), Fractions égales (6e, 4e).

### Questions posées à David

1. Garder les 5 modèles de 3e sans point (arithmétique) dans la partie 1, dont la série de Problèmes « Partages et
   rencontres » ? Recommandation : oui.
2. `niveauxAcceptes: ["4", "5"]` pour la série « Calculer avec des fractions » (l'automatisme du BO) ?
   Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["4", "5", "6"]` ? Recommandation : oui.

## Journal

- 2026-12-12 : chapitre retrouvé, 3 points relevés, 52 modèles exportés et lus variation par variation (29
  retenus) ; découpage et composition publiés sur une seule page.
