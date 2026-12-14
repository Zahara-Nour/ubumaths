# Chantier `series-3e-equations` — séries « Je vérifie que j'ai compris », Équations et inéquations (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés (page unique) · **Prochaine action** : après le « oui » de David,
  phase 0 du lot (14 modèles neufs, 6 publiés à compléter) · **En attente de David** : validation du découpage et de la
  composition (5 questions ci-dessous) · **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal sur
  `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver toutes les solutions : équations et inéquations »**,
  `d5d46267-e9a6-4f60-97fe-01a31003d692`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés :
  - **3-015** (résoudre une équation produit nul) → nœud « produit nul » (`17987933`, Algèbre › Équations : produit et
    quotient) ;
  - **3-017** (analyse-synthèse dans une résolution d'équation) → nœud « Équations : premier degré » (`f4d9a099`,
    Algèbre) ;
  - **3-014**, **3-057** (résoudre ax ⩾ b par le calcul, graphiquement) → nœud « ax + b < c » (`eab18112`, Algèbre ›
    Inéquations : premier degré) ;
  - **3-048** (conditions composées) → nœud « instructions conditionnelles » (`195147df`, Algorithmique › Variables et
    instructions).
- Nœud commun des équations : « Algèbre » (`600d983b`) seulement. Algorithmique : aucun nœud commun avec l'algèbre.
- Pas de prolongement du BO pour ces points (Sophie Germain : chapitre 4).

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points : `2ab49a6f` (produit nul, 9 var.), `24aff7b0` (ax ⩾ b, 3), `06601c87` (ax ⩾ b et droite graduée, 3),
`320f5ac7` (ax ⩾ b graphiquement, 2), `9f9bddbd` (conditions composées en Scratch, 6), `a63f24b7` (conditions composées
en blocs, 4) ; 4e-3e : `bf8a9d2d` (résoudre un problème par une équation, 6). Repris du chapitre 7 : `f63c8200` (méthode,
lire f(x) ⩽ 6), `77500c81` (f(x) ⩽ k sur un graphique). Préparation (4e) : `c81c5852` (ax + b = c), `779ee55a`
(ax + b = cx + d, avec parenthèses), `5e2db3d1` (mettre en équation). Aucun Cours ni Méthode de 3e ; rien sur
l'analyse-synthèse. Cours et méthodes de 2de (`bb72d7d0`, `3cf9da89`, `13bd1001`, `e7cb67d5`, `2f757541`…) : niveau
suivant, non repris.

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `2ab49a6f` (0 à
8), `24aff7b0` (0 à 2), `320f5ac7` (0, 1) ; Préparation `c81c5852` (0, 1), `779ee55a` (0), `5e2db3d1` (2 ; 3 et 4 hors
séries) → complétés dans le lot. `06601c87` (droite graduée), `9f9bddbd`, `a63f24b7` : sans case à écriture
mathématique ou déjà complets.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-equations-composition.py`](questions/series-3e-equations-composition.py)
(`--total` : 80 questions dans le bloc, plus 3 cartes ; 4 en Préparation).
Page unique : https://claude.ai/artifact/KWX1i3wtMxm4uPUFuLRLvK (découpage et composition en tête, puis les 12 modèles
publiés retenus).

| Partie               | Groupe               | Notion                       | Types                                       |
| -------------------- | -------------------- | ---------------------------- | ------------------------------------------- |
| Équations            | Équation produit nul | produit nul                  | Cours · Méthodes · Applications · Problèmes |
| Équations            | Analyse et synthèse  | Équations : premier degré    | Cours · Méthodes · Applications · Problèmes |
| Équations            | —                    | Algèbre                      | Bilan (11 q.)                               |
| Inéquations          | Par le calcul        | ax + b < c                   | Cours · Méthodes · Applications · Problèmes |
| Inéquations          | Graphiquement        | ax + b < c                   | Méthodes · Applications                     |
| Inéquations          | —                    | ax + b < c                   | Bilan (8 q.)                                |
| Conditions composées | Conditions composées | instructions conditionnelles | Algorithmes (8 q., sans bilan)              |

17 séries du bloc ; **14 modèles à écrire** (`grades: ['3']`) : 3 cartes (produit nul ; analyse-synthèse ; inéquation
ax ⩾ b), 3 vrai/faux, 4 Méthodes, 1 Application (tester une solution), 3 Problèmes (produit nul en contexte ; carré et
rectangle, une solution à écarter ; mettre en inéquation). Préparation : « Équations du premier degré » (4 q., 4e).

### Questions posées à David

1. Trois parties (Équations ; Inéquations ; Conditions composées), un bilan pour les deux premières, la troisième en
   Algorithmes seuls comme « Variables en programmation » au chapitre 4 ? Recommandation : oui.
2. Bilan des Équations rangé sous « Algèbre » (seul nœud commun à « produit nul » et « Équations : premier degré ») ?
   Recommandation : oui.
3. Groupe « Analyse et synthèse » (3-017), avec des modèles neufs seulement (rien n'existe) : carte, vrai/faux, ranger
   les étapes, tester une solution, problème où une solution est à écarter ? Recommandation : oui.
4. Reprendre au groupe « Graphiquement » deux modèles du chapitre 7 (`f63c8200` v1, `77500c81`), proches de `320f5ac7`
   mais écrits avec f(x) ? Recommandation : oui (la maîtrise compte dans les deux chapitres).
5. Modèles de 4e : `bf8a9d2d` (4e et 3e, déjà au niveau) dans les séries ; Préparation de 4e : `niveauxAcceptes` = `[]`,
   `niveauxPreparation` = `["4"]` ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 5 points relevés, 12 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
