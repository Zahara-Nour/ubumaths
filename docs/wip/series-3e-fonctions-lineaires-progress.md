# Chantier `series-3e-fonctions-lineaires` — séries « Je vérifie que j'ai compris », Fonctions linéaires (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page unique · **Prochaine action** : phase 0 du lot (14
  modèles neufs, 15 publiés à compléter) dès la réponse · **En attente de David** : validation de la page et des quatre
  recommandations · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Modéliser la proportionnalité : les fonctions linéaires »**,
  `71427326-b72f-4693-9f11-c5a1740d8049`, grades `3`, `draft`, 6 sections. Chapitres de classe liés : **0**. Aucune
  série.
- 10 points reliés :
  - nœud « fonction linéaire » (`144df13a`, Fonctions › Fonctions affines) : **3-041** (reconnaître : expression,
    droite par l'origine), **3-064** (image), **3-042** (résoudre graphiquement f(x) = k), **3-065** (f(x) ⩽ k),
    **3-043** (fonctions linéaires et proportionnalité) ;
  - nœud « caractérisation » (`026bc8f6`, Proportionnalité › Situations de proportionnalité) : **3-037** (droite de
    proportionnalité et Thalès) ;
  - nœud « variations en pourcentage » (`4eb20dcf`, Proportionnalité › Évolutions) : **3-036**, **3-063** (traduire
    une augmentation, une diminution), **3-068**, **3-069** (automatismes : augmenter, diminuer sans coefficient).
- « fonction linéaire » (racine Fonctions) et les deux autres (racine Proportionnalité) n'ont **aucun nœud commun** :
  deux parties, un bilan chacune (bilan 2 : nœud « Proportionnalité », `57453fce`).
- Prolongement du BO : « méthode de simple fausse position (pour les problèmes du type y = ax) ».

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points : `0612be84` (reconnaître une fonction linéaire, 4 var.), `81dda1bd` (image, 4), `45247528`
(linéaire et proportionnalité, 7), `eb04ebf7` (f(x) = k graphique, 2), `77500c81` (f(x) ⩽ k graphique, 2), `19889310`
(proportionnalité, graphique et Thalès, 2), `290dcf6f` (augmentation sans coefficient, 4), `24f7a007` (diminution, 4),
`ccb51039` (augmentation et coefficient, 4e-3e, 8), `76f5f143` (diminution et coefficient, 4e-3e, 7). Voisins lus :
`d727be44` (coefficient multiplicateur, 4e), proportionnalité de 5e et 4e (`570a6e6b`, `ae7a332e`, `44a3062b`,
`40a9edf0`), pourcentages de 5e et 4e (`4f599434`, `ef08a256`), pourcentages de 2de (niveau suivant, non repris),
coefficient directeur et tracé de fonction affine (`0d0e88f5`, `b9771108`, `b213f446` : chapitre 10). Aucun Cours ni
Méthode de 3e ; pas de tracé ni de lecture du coefficient pour une fonction linéaire.

`ae7a332e` (Préparation) n'a pas de point (sans conséquence pour une série ; signalé par la page à cocher).

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `81dda1bd` (0 à
3), `45247528` (0 à 3), `eb04ebf7` (0, 1), `77500c81` (0, 1), `19889310` (1), `290dcf6f` (0 à 3), `24f7a007` (0 à 3),
`ccb51039` (0 à 2), `76f5f143` (0 à 2) ; Préparation `d727be44` (0, 1), `ae7a332e` (0), `44a3062b` (0 à 3), `570a6e6b`
(0, 1), `4f599434` (1), `ef08a256` (0 à 2) → complétés dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-fonctions-lineaires-composition.py`](questions/series-3e-fonctions-lineaires-composition.py)
(`--total` : 89 questions dans le bloc, plus 2 cartes ; 8 en Préparation).
Page unique : https://claude.ai/artifact/AmraZcpA3QUfk3rpsfUU7H (découpage et composition en tête, puis les 17 modèles
publiés retenus).

| Partie                           | Groupe                          | Notion                    | Types                                       |
| -------------------------------- | ------------------------------- | ------------------------- | ------------------------------------------- |
| Fonctions linéaires              | Définition et image             | fonction linéaire         | Cours · Applications                        |
| Fonctions linéaires              | Coefficient et proportionnalité | fonction linéaire         | Méthodes · Applications · Problèmes         |
| Fonctions linéaires              | Représentation graphique        | fonction linéaire         | Cours · Méthodes · Applications             |
| Fonctions linéaires              | —                               | fonction linéaire         | Bilan (15 q.)                               |
| Fonctions linéaires              | Pour aller plus loin            | fonction linéaire         | Problèmes (fausse position, hors bilan)     |
| Proportionnalité et pourcentages | Proportionnalité et Thalès      | caractérisation           | Applications (2 q.)                         |
| Proportionnalité et pourcentages | Pourcentages                    | variations en pourcentage | Cours · Méthodes · Applications · Problèmes |
| Proportionnalité et pourcentages | —                               | Proportionnalité          | Bilan (9 q.)                                |

16 séries du bloc ; **14 modèles à écrire** (`grades: ['3']`) : 2 cartes (fonction linéaire ; augmenter ou diminuer de
t %), 3 vrai/faux, 5 Méthodes, 1 tracé (T1), 1 lecture du coefficient (A1), 1 Problème (image et antécédent en
contexte), 1 fausse position. Préparation : « Reconnaître et utiliser la proportionnalité » (5 q., 5e et 4e),
« Pourcentages » (3 q., 5e et 4e).

### Questions posées à David

1. Deux parties (Fonctions linéaires ; Proportionnalité et pourcentages), un bilan chacune, puisque l'arbre n'a pas de
   nœud commun ? Recommandation : oui.
2. Série « Proportionnalité et Thalès » de 2 questions seulement (`19889310`) ? Recommandation : oui (pas de minimum).
3. Série « Pour aller plus loin » sur la fausse position (F1, 2 var.), hors bilan ? Recommandation : oui.
4. Modèle de 4e dans les séries (`d727be44`, Cours) et Préparation de 4e et 5e : `niveauxAcceptes` = `["4"]`,
   `niveauxPreparation` = `["4", "5"]` ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 10 points relevés, 17 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
