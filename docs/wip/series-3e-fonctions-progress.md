# Chantier `series-3e-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (3e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : à la validation, phase 0
  du lot (11 modèles neufs, 9 publiés à compléter) · **En attente de David** : validations 1 et 2 et les 4 questions
  ci-dessous · **Pièges en cours** : aucun · **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire une dépendance : la notion de fonction »**, `c6382096-af98-4b72-8ddb-8f1befe9dd31`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 3 points reliés : **3-039** (représentations : formule, graphique, tableau de valeurs ; nœud « Généralités sur les
  fonctions », `acb6a17e`), **3-040** (image, antécédents ; « images et antécédents », `233d6b1b`, enfant de
  `acb6a17e`), **3-050** (structurer des programmes ; « blocs personnalisés », `262c14e2`, branche Algorithmique).
- Prolongement du BO : « méthode de simple fausse position » (y = ax) → fonctions linéaires, chapitre 7.

## Inventaire (prod, publiés, 2026-12-13)

7 modèles de 3e sur les 3 points : `4aaa75c0` (images puis points de la courbe), `6ad254b4` (formule, tableau,
courbe, 7 var.), `b213f446` (représenter une fonction affine), `7c7b7593` (image ou antécédent par une formule, 7 var.),
`d820232a` (image et antécédent : tableau, courbe, formule, 11 var.), `6897aa8b` (traduire f(a) = b, choix), `0a470416`
(bloc personnalisé, Scratch). Voisins lus : 4e (programmes de calcul, produire une formule, formule-tableau-graphique),
5e (lire un tableau, un graphique, tableau à partir d'une formule), 2de (cours, méthodes et lectures graphiques : niveau
suivant, non repris). Aucun Cours ni Méthode de 3e ; aucun problème de 3e en contexte.

**Rangé ailleurs** : `b213f446` (fonction affine, chapitre 10) est rangé sous 3-039 ; à déplacer sous le point des
fonctions affines au chapitre 10 (question 4).

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `d820232a` (0, 1,
2, 3, 5, 6, 8), `6ad254b4` (0, 1, 2, 4 case 2), `0a470416` (0 à 3), `cb545bd7` (0, 1, 3), `e678f1d0` (0, 1), et pour la
Préparation `edcc194a` (0, 1), `bd2aa548` (0, 1), `87e396e4` (0 à 2), `6f3c6c5f` (0, 2) → complétés dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-fonctions-composition.py`](questions/series-3e-fonctions-composition.py).
Page unique : https://claude.ai/artifact/2cXVEGRw8QmCx1krxDoJ8u (découpage et composition en tête, puis les 12 modèles
publiés retenus).

| Partie                  | Groupe                               | Notion                        | Types                           |
| ----------------------- | ------------------------------------ | ----------------------------- | ------------------------------- |
| Notion de fonction      | Image et antécédent                  | images et antécédents         | Cours                           |
| Notion de fonction      | Avec une formule                     | Généralités sur les fonctions | Méthodes · Applications         |
| Notion de fonction      | Avec un tableau de valeurs           | Généralités sur les fonctions | Méthodes · Applications         |
| Notion de fonction      | Avec une courbe                      | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Notion de fonction      | Une grandeur en fonction d'une autre | Généralités sur les fonctions | Problèmes                       |
| Notion de fonction      | —                                    | Généralités sur les fonctions | Bilan (17 q.)                   |
| Structurer un programme | —                                    | blocs personnalisés           | Algorithmes                     |

11 séries du bloc ; **11 modèles à écrire** (`grades: ['3']`) : 2 cartes (fonction-image-antécédent ; trois façons de
donner une fonction), 2 Cours (vrai/faux), 4 Méthodes, 2 Problèmes (aire d'un rectangle ; hauteur d'une balle), 1
Algorithme (bloc qui calcule une image). Préparation : « Programmes de calcul » (3 q., 4e), « Lire un tableau ou un
graphique » (4 q., 5e).

### Questions posées à David

1. Partie à part « Structurer un programme », seule série Algorithmes, sans bilan (comme « Variables en programmation »
   au chapitre 4) ? Recommandation : oui.
2. Problèmes avec deux modèles de 4e (`cb545bd7` « Produire une formule », `e678f1d0` « Formule, tableau et
   graphique ») et Préparation de 4e et 5e : `niveauxAcceptes` et `niveauxPreparation` = `["4", "5"]` ? Recommandation :
   oui.
3. Pas de série « Pour aller plus loin » (le prolongement du BO relève des fonctions linéaires) ? Recommandation : oui.
4. `b213f446` (représenter une fonction affine) rangé sous 3-039 : le déplacer au chapitre 10, avec ses séries ?
   Recommandation : oui, à ce chapitre-là.

## Journal

- 2026-12-13 : chapitre retrouvé, 3 points relevés, 12 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
