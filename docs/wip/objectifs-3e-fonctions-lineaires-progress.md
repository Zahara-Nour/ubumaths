---
title: Objectifs de « Modéliser la proportionnalité : les fonctions linéaires » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs de `3e-fonctions-lineaires`

## Reprendre ici

_Mis à jour le 2027-01-01._

- **État** : chapitre relevé en prod, liste de 18 objectifs validée par David (2027-01-01) ; paquets du groupe 1 proposés.
- **Prochaine action** : groupe 1 validé → le noter, puis proposer les paquets du groupe 2 (la droite).
- **En attente de David** : la validation des paquets du groupe 1.
- **Pièges** : `45247528` mélange quatre objectifs (coefficient, expression, image, antécédent) ; `ccb51039` et `76f5f143`
  (4e et 3e) mélangent coefficient, calcul et pourcentage cherché. Modèles publiés : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-fonctions-lineaires`, branche `feat/objectifs-3e-fonctions-lineaires`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de 3e sur le sujet : `71427326-b72f-4693-9f11-c5a1740d8049`, en brouillon, aucune classe liée,
  aucun objectif, aucun document. Section prévue : « Les exercices ».
- 10 points reliés, tous attendus : 3-036, 3-037, 3-041, 3-042, 3-043, 3-063, 3-064, 3-065, 3-068, 3-069.
- 18 séries : `scripts/series/chapitres/3-fonctions-lineaires.json`.
- Autres sessions en cours sur des chapitres voisins : `3e-fonctions-affines`, `3e-equations`.

## Étape 1 : la liste (validée par David le 2027-01-01, telle quelle)

**Calculer avec une fonction linéaire**

1. Reconnaître une fonction linéaire à sa formule (3-041)
2. Calculer l'image d'un nombre par une fonction linéaire (3-064)
3. Calculer l'antécédent d'un nombre par une fonction linéaire (3-064)
4. Trouver la formule d'une fonction linéaire quand on connaît l'image d'un nombre (3-043)

**La droite d'une fonction linéaire**

5. Reconnaître la droite d'une fonction linéaire (3-041)
6. Tracer la droite d'une fonction linéaire (3-041)
7. Lire le coefficient d'une fonction linéaire sur sa droite (3-041)
8. Résoudre graphiquement une équation comme f(x) = 6 (3-042)
9. Résoudre graphiquement une inéquation comme f(x) ⩽ 6 (3-065)

**Proportionnalité**

10. Dire si une situation se traduit par une fonction linéaire (3-043)
11. Écrire la fonction linéaire qui traduit une situation de proportionnalité (3-043)
12. Résoudre un problème concret avec une fonction linéaire (3-043, 3-064)
13. Écrire une égalité de Thalès sur le graphique d'une situation de proportionnalité (3-037)

**Augmentations et diminutions en pourcentage**

14. Calculer une quantité après une augmentation ou une diminution en pourcentage (3-036, 3-063, 3-068, 3-069)
15. Trouver le coefficient multiplicateur d'une augmentation ou d'une diminution (3-036, 3-063)
16. Retrouver le pourcentage d'évolution à partir du coefficient multiplicateur (3-036, 3-063)
17. Calculer de quel pourcentage une quantité a augmenté ou diminué (3-036, 3-063)
18. Écrire la fonction linéaire qui traduit une augmentation ou une diminution en pourcentage (3-036, 3-063, 3-043)

Les 10 points sont couverts. Laissés de côté : retrouver la quantité de départ avant une évolution et enchaîner deux
évolutions (programme de Seconde) ; la méthode de fausse position (prolongement, série « Pour aller plus loin »).

## Étape 2 : les paquets

E = « M'entraîner », T = « Me tester ».

### Calculer avec une fonction linéaire — proposé le 2027-01-01, à valider

| Objectif | Modèle                                                                            | Paquets | État    |
| -------- | --------------------------------------------------------------------------------- | ------- | ------- |
| 1        | O1a : cas 1, choisir toutes les fonctions linéaires (3x ; 3x + 2 ; 3x² ; 3/x)     | E, T    | à créer |
| 1        | O1b : cas 2, même énoncé, formules déguisées (x/4 ; −x ; 5x − 2x ; 4 − x ; x + 3) | E, T    | à créer |
| 2        | `81dda1bd` Calculer une image par une fonction linéaire (3e)                      | E, T    | existe  |
| 2        | O2a : coefficient en fraction, nombre positif ou négatif                          | E, T    | à créer |
| 3        | `f1d532d5` Méthode : antécédent par une fonction linéaire (3e)                    | E       | existe  |
| 3        | O3a : cas 1, coefficient entier, positif ou négatif, antécédent entier            | E, T    | à créer |
| 3        | O3b : cas 2, coefficient en fraction ou décimal                                   | E, T    | à créer |
| 4        | `65774413` Méthode : trouver le coefficient d'une fonction linéaire (3e)          | E       | existe  |
| 4        | O4a : cas 1, f(3) = −12 donné, coefficient entier                                 | E, T    | à créer |
| 4        | O4b : cas 2, f(6) = 4 donné, coefficient non entier                               | E, T    | à créer |
| 4        | O4c : les images sont données dans un tableau de valeurs                          | E       | à créer |

Écartés : `0612be84` mélange formules, tracés et fonction constante ; `45247528` mélange quatre objectifs. Ils restent dans
la série Bilan. Cas 1 et cas 2 ont le même énoncé.
