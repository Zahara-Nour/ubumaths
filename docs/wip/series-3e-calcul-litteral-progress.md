# Chantier `series-3e-calcul-litteral` — séries « Je vérifie que j'ai compris », Développer et factoriser (3e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition publiés sur une page unique, en attente · **Prochaine action** : après le
  « oui » de David, phase 0 du lot (20 modèles neufs, 10 publiés à compléter) · **En attente de David** : validation
  du découpage, de la composition et des 4 questions · **Pièges en cours** : aucun · **Worktree / branche** : aucun
  (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Choisir la bonne écriture : développer et factoriser »**,
  `c2d943de-210c-49bc-9565-bb0b4ef21d4c`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **3-011** (opposé d'une expression, automatisme ; « opposé d'une expression »), **3-012**
  (simplifier produits et rapports ; « écriture simplifiée »), **3-013** (double distributivité ; « développement »),
  **3-054** (factoriser, facteur apparent ; « factorisation »), **3-016** et **3-058** (identités remarquables, développer
  et factoriser ; « identités remarquables »), **3-047** (variables, pensée informatique ; « variables et affectation »,
  branche Algorithmique). Les six premiers sous la notion « Calcul littéral » (`ce9818ba`), branche « Algèbre ».
- Automatismes du BO de 3e (pas des points) : nature d'une expression (somme / produit), développer et factoriser une
  expression simple, simplifier des expressions littérales. Prolongement : identité de Sophie Germain (question 1).

## Inventaire (prod, publiés, 2026-12-13)

21 modèles de 3e sur les 7 points, plus `77b82211` (réduire une somme, 3e sans point). Voisins lus variation par
variation : 4e (développer, factoriser, plus grand facteur commun, démontrer, pairs et impairs), 5e (somme ou produit,
réduire), 2de (opposé, forme adaptée, factoriser le second degré). Aucun modèle de cours, aucune Méthode, aucun modèle
des « rapports » de 3-012, aucun problème en contexte. Aucun modèle du chapitre rangé ailleurs.

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`) : `c32ebff9`, `843c3186`, `1703620c`,
`dcaabf69`, `18e2afca`, `32cf5766`, `a6a6c491`, `ff9bb2fb`, `bfbd40fc` (v1, case 2), `962da675` (v0, v1) → complétés
dans le lot. `93a5f7a9` et `77b82211` : seules les variations qui en ont sont retenues.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-calcul-litteral-composition.py`](questions/series-3e-calcul-litteral-composition.py).
Page unique : https://claude.ai/artifact/KS8nocPp7hxsvZjiphDLzq (page de `page-a-cocher.ts` sur les 25 modèles
retenus, découpage et composition en tête).

| Partie                     | Groupe                                     | Notion                   | Types                           |
| -------------------------- | ------------------------------------------ | ------------------------ | ------------------------------- |
| Développer et factoriser   | Réduire une expression                     | Calcul littéral          | Cours · Applications            |
| Développer et factoriser   | Double distributivité                      | développement            | Cours · Méthodes · Applications |
| Développer et factoriser   | Factoriser                                 | factorisation            | Cours · Méthodes · Applications |
| Développer et factoriser   | —                                          | Calcul littéral          | Bilan                           |
| Identités remarquables     | Développer avec les identités remarquables | identités remarquables   | Cours · Méthodes · Applications |
| Identités remarquables     | Factoriser avec les identités remarquables | identités remarquables   | Méthodes · Applications         |
| Identités remarquables     | Calculer astucieusement                    | identités remarquables   | Problèmes                       |
| Identités remarquables     | —                                          | identités remarquables   | Bilan                           |
| Variables en programmation | —                                          | variables et affectation | Algorithmes                     |

17 séries du bloc ; **20 modèles à écrire** (`grades: ['3']`) : 3 cartes (développer, factoriser, identités), 5 Cours
(vrai/faux), 8 Méthodes, 1 Application (A1 : simplifier un quotient), 2 Problèmes (aire d'un carré agrandi, allée
autour d'une pelouse), 1 Algorithme (programme Scratch → expression). Préparation : « Somme ou produit ? » (3 q., 5e),
« Simple distributivité » (5 q., 4e), « Réduire une somme » (2 q., 5e).

### Questions posées à David

1. Une série « Pour aller plus loin » (Problèmes, partie 2, hors bilan) sur l'identité de Sophie Germain, 1 modèle
   guidé ? Recommandation : oui.
2. 3-047 dans une partie à part, « Variables en programmation », avec la seule série Algorithmes et sans bilan (un
   bilan ne contient pas d'algorithme) ? Recommandation : oui.
3. Préparation : trois séries, `niveauxPreparation: ["4", "5"]` ? Recommandation : oui.
4. « Calculer astucieusement · Problèmes » a 12 questions : la garder ainsi (ou la couper) ? Recommandation : la garder.

## Journal

- 2026-12-13 : chapitre retrouvé, 7 points relevés, 37 modèles exportés et lus variation par variation (25 retenus,
  dont 6 de Préparation) ; découpage et composition publiés sur une seule page.
