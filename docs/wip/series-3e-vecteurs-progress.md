# Chantier `series-3e-vecteurs` — séries « Je vérifie que j'ai compris », Translations et vecteurs (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page publiée · **Prochaine action** :
  phase 0 du lot (19 modèles neufs, 2 publiés à compléter) après la réponse de David · **En attente de David** :
  les 5 questions de « Découpage et composition » · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Décrire un glissement : translations et vecteurs »**, `8a50c265-45bf-4a78-830b-c321b00a7e70`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :
  - **3-024** (translation, définition ponctuelle avec parallélogramme) → nœud « Translations » (`34971ab0`, notion,
    Géométrie) ;
  - **3-025** (vecteur, vecteurs égaux, nul, opposé) → nœud « Vecteurs » (`c3205350`, notion, Géométrie) ;
  - **3-026** (somme de deux vecteurs par enchaînement de deux translations), **3-027** (relation de Chasles) →
    « somme et relation de Chasles » (`145027b5`, sous-notion de Vecteurs).
- Sous-notions utiles : « égalité de vecteurs » (`5cc5fd1c`, sous Vecteurs) ; « frises et pavages » (`0e9a8fa4`),
  « translation et vecteur » (`649073f5`).
- Prolongements du BO (hexagone fait de triangles équilatéraux ; fractales de Koch, Sierpinski) : pas des points de
  l'arbre.

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points, **tous à choix** : `ff3bd841` (vecteurs égaux, opposés, nul, 4 var.), `787cc937` (somme de deux
vecteurs, 3), `d157dfb2` (relation de Chasles, 4), `c8306505` (translation et parallélogramme, 4e et 3e, 3). 4e :
`0150ef82` (effet d'une translation, 4), `e7ef2835` (ce que conserve une translation, 5). Préparation (5e) :
`9920615f` (définir le parallélogramme), `95bea43b` (côtés opposés et diagonales), `b23f88b2` (est-ce un
parallélogramme ?), `fc22e0ae` (placer le 4e sommet). Aucun Cours ni Méthode de 3e ; aucun brouillon sur ces nœuds.
Modèles de vecteurs de 2de : niveau suivant, non repris.

Sans erreur prévue sur une case à nombre (`pnpm question:specs --template`, numéros depuis 0) : `e7ef2835` v2, v3 ;
`95bea43b` v1 → complétés dans le lot. Les autres avertissements portent sur des cases à choix (aucune erreur prévue
possible).

Aucun modèle publié n'attend une réponse tapée en vecteur (`\overrightarrow{…}`) ni en lettre de point : les modèles
neufs à case écrite demandent des **coordonnées de points** dans un repère.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-vecteurs-composition.py`](questions/series-3e-vecteurs-composition.py)
(`--total` : 85 questions dans le bloc, plus 4 cartes ; 6 en Préparation ; 16 séries du bloc).
Page unique : https://claude.ai/artifact/P9dFHRDYGX6L9BDTjFD4Q2 (découpage et composition en tête, puis les 10 modèles
publiés retenus).

| Partie      | Groupe                       | Notion                       | Types                                       |
| ----------- | ---------------------------- | ---------------------------- | ------------------------------------------- |
| Translation | —                            | Translations                 | Cours · Méthodes · Applications · Problèmes |
| Translation | —                            | Translations                 | Bilan (9 q.)                                |
| Vecteurs    | Vecteurs égaux, opposés, nul | égalité de vecteurs          | Cours · Méthodes · Applications             |
| Vecteurs    | Somme de deux vecteurs       | somme et relation de Chasles | Cours · Méthodes · Applications · Problèmes |
| Vecteurs    | Relation de Chasles          | somme et relation de Chasles | Cours · Méthodes · Applications             |
| Vecteurs    | —                            | Vecteurs                     | Bilan (15 q.)                               |

**19 modèles à écrire** (`grades: ['3']`) : 4 cartes (translation, vecteur, somme, Chasles), 4 vrai/faux, 4 Méthodes,
4 Applications (image d'un point dans un repère, placer D tel que AB = CD, deux translations à la suite, compléter
Chasles), 3 Problèmes (pavage, courant, deux déplacements). Préparation : « Parallélogramme » (6 q., 5e).

### Questions posées à David

1. Deux parties (Translation, sans nom de groupe ; Vecteurs, trois groupes), bilans rangés sous « Translations » et
   « Vecteurs » ? Recommandation : oui.
2. « Vecteurs égaux, opposés, nul » sous « égalité de vecteurs » ; somme et Chasles sous « somme et relation de
   Chasles » ? Recommandation : oui.
3. Modèles de 4e `0150ef82`, `e7ef2835` dans la partie 1 : `niveauxAcceptes` = `["4"]` ? Recommandation : oui.
4. Préparation « Parallélogramme » (5e), `niveauxPreparation` = `["5"]` ? Recommandation : oui.
5. Réponses tapées en coordonnées de points (A1, A2, A3, P2), jamais en vecteurs ni en coordonnées de vecteurs (2de) ?
   Recommandation : oui.

### Réponse de David
