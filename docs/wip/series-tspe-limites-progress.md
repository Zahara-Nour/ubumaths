# Chantier `series-tspe-limites` — séries « Je vérifie que j'ai compris », Limites de fonctions (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage + composition proposés à David sur une seule page (validations 1 et 2) · **Prochaine action** :
  après sa validation, phase 0 du lot (16 modèles à écrire) · **En attente de David** : validation de la page
  https://claude.ai/artifact/TuEJYpMCru6PrF7hBty8rG et des 3 questions ci-dessous · **Pièges en cours** : titres de
  groupe choisis pour ne pas reprendre ceux du ch. 1 (« Opérations », « Comparaison et encadrement »…) ·
  **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire le comportement aux bords : les limites de fonctions »**,
  `d3215410-a01f-49f6-9202-212a62113067`, grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 24 points reliés au modèle (ADR 0055) : TSPE-397, 572, 573, 398 (limites, asymptote) ; 399, 574, 575 (fonctions de
  référence) ; 400, 401 (comparaison, opérations) ; 402, 576 à 579 (suites) ; 403, 580 à 583 (fonctions) ; 404
  (asymptote ↔ limite) ; 391, 405 (démonstrations) ; 406, 584 (approfondissements : asymptotes obliques, branches
  infinies). Pas d'exemple d'algorithme au BO → pas de série Algorithmes.
- Arbre : branche « Fonctions » → notion « Limites de fonctions » (`e6e7e3e3`) → sous-notions limite en un point,
  opérations, formes indéterminées, comparaison et encadrement, croissances comparées, asymptotes, limites usuelles.
  Les points de suites (402, 576 à 579) sont sous « Suites > Limites de suites ».

## Inventaire (prod, publiés, 2026-12-13)

30 modèles publiés rangés dans la notion ou tagués d'un point du chapitre. Points sans modèle publié : TSPE-573
(limite en un point), 398 (asymptote), 399, 574, 575 (fonctions de référence ; les cinq « Cours : limites de la
fonction … » de Tle complémentaire les couvrent). Aucun modèle de cours sur les définitions, les opérations (hors
`f6415cb9`), les croissances comparées ; aucune Méthode. Déjà dans les séries du ch. 1 (suites) : `3d7d1d25`,
`94e4d691`, `c611f92b`, `98ba277c`, `ab0f98c4` (écartés). Ch. 7 (ln) : `2cef3442`, `f68e6a98`, `e49adb14` (écartés).
`ec040806` (quantité conjuguée) n'a pas de point. `04ec9518`, `806c10f4`, `d6eaa761` portent TSPE-415 (ch. 5) mais
sont rangés ici.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-limites-composition.py`](questions/series-tspe-limites-composition.py)
(21 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/TuEJYpMCru6PrF7hBty8rG (capacité `db`, export de 41 modèles par
`export-question-templates.ts`, page brute de `page-a-cocher.ts` regroupée par série, script jetable dans le
scratchpad).

| Partie                | Groupe                             | Notion                     | Types                   |
| --------------------- | ---------------------------------- | -------------------------- | ----------------------- |
| Limites et asymptotes | Limite en l'infini                 | Limites de fonctions       | Cours · Applications    |
| Limites et asymptotes | Limite en un point                 | limite en un point         | Cours · Applications    |
| Limites et asymptotes | Asymptotes                         | asymptotes                 | Cours · Applications    |
| Limites et asymptotes | —                                  | Limites de fonctions       | Bilan                   |
| Limites et asymptotes | Pour aller plus loin               | asymptotes                 | Problèmes (hors bilan)  |
| Calculer une limite   | Limites des fonctions de référence | limites usuelles           | Cours · Applications    |
| Calculer une limite   | Opérations sur les limites         | opérations                 | Cours · Applications    |
| Calculer une limite   | Formes indéterminées               | formes indéterminées       | Méthodes · Applications |
| Calculer une limite   | Limites par comparaison            | comparaison et encadrement | Cours · Applications    |
| Calculer une limite   | Croissances comparées              | croissances comparées      | Cours · Applications    |
| Calculer une limite   | Limites de l'exponentielle         | croissances comparées      | Démonstrations          |
| Calculer une limite   | Comportement à long terme          | Limites de fonctions       | Problèmes               |
| Calculer une limite   | —                                  | Limites de fonctions       | Bilan                   |

21 séries, **16 modèles à écrire** : 7 cartes (une par groupe de Cours), 5 Cours (vrai/faux, choix), 3 Méthodes
(une seule série de Méthodes : choisir la méthode face à une forme indéterminée), 2 Problèmes (logistique, chute avec
frottements). Bilans : partie 1 → 5 existants + 3 neufs ; partie 2 → 12 existants + 7 neufs (~19, un seul bilan).
Préparation : « Fonctions de référence » (4 modèles de 2de), « Calculer avec l'exponentielle » (5 modèles de 1re spé).

### Questions posées à David

1. `niveauxAcceptes: ["T_COMP"]` pour les cinq « Cours : limites de la fonction … » et `c7aa6bcf` (limites en
   contexte) ? Recommandation : oui.
2. « Pour aller plus loin » : `6248e597` (branches infinies) a une variation sur 4 avec ln, vu au ch. 7. Le garder ×2 ?
   Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["2", "1_SPE"]` ? Recommandation : oui.
