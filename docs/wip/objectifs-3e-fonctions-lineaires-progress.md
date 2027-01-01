---
title: Objectifs de « Modéliser la proportionnalité : les fonctions linéaires » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs de `3e-fonctions-lineaires`

## Reprendre ici

_Mis à jour le 2027-01-01._

- **État** : 29 modèles publiés (2027-01-01) ; fichier des 18 objectifs prêt, simulation sans refus ; retrait de 7 séries accordé par David (2027-01-01).
- **Prochaine action** : PR mergée, David écrit les objectifs (`creer-objectifs-chapitre.ts --publier`) puis retire les séries (`retirer-series-remplacees.ts --publier`) ; vérifier en base, puis clore (étape 6).
- **En attente de David** : ces deux commandes, après le merge.
- **Pièges** : `45247528` mélange quatre objectifs (coefficient, expression, image, antécédent) ; `ccb51039` et `76f5f143`
  (4e et 3e) mélangent coefficient, calcul et pourcentage cherché. Modèles publiés : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-fonctions-lineaires`, branche `feat/objectifs-3e-fonctions-lineaires-objectifs`.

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

### Calculer avec une fonction linéaire — validé par David (2027-01-01)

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

### La droite d'une fonction linéaire — validé par David (2027-01-01)

| Objectif | Modèle                                                                                                         | Paquets | État    |
| -------- | -------------------------------------------------------------------------------------------------------------- | ------- | ------- |
| 5        | O5a : choisir tous les tracés qui représentent une fonction linéaire (dont une courbe qui passe par l'origine) | E, T    | à créer |
| 5        | O5b : quatre droites passant par l'origine, choisir celle de f(x) = −2x (pièges : signe, coefficient inversé)  | E, T    | à créer |
| 6        | `98c4172a` Méthode : quels points pour tracer la droite d'une fonction linéaire ? (3e)                         | E       | existe  |
| 6        | `aa186981` Tracer la droite d'une fonction linéaire (3e)                                                       | E, T    | existe  |
| 6        | O6a : tracer, coefficient en fraction seulement                                                                | E, T    | à créer |
| 7        | `10d707b8` Lire le coefficient d'une fonction linéaire sur sa droite (3e)                                      | E, T    | existe  |
| 7        | O7a : coefficient non entier, aucun point donné                                                                | E, T    | à créer |
| 8, 9     | `f63c8200` Méthode : résoudre graphiquement avec une fonction linéaire (3e)                                    | E       | existe  |
| 8        | `eb04ebf7` Résoudre f(x) = k sur un graphique (3e)                                                             | E, T    | existe  |
| 8        | O8a : même question, coefficient en fraction                                                                   | E, T    | à créer |
| 9        | `77500c81` Résoudre f(x) ⩽ k sur un graphique (3e)                                                             | E       | existe  |
| 9        | O9a : cas 1, droite qui monte                                                                                  | E, T    | à créer |
| 9        | O9b : cas 2, même énoncé, droite qui descend (le sens change)                                                  | E, T    | à créer |

`77500c81` tire au sort droite qui monte ou qui descend : pas dans T, où les deux doivent être réussies. Il sert aussi au
chapitre `3e-equations` (série « Graphiquement · Applications »), pris par une autre session : ne pas y toucher.

### Proportionnalité — validé par David (2027-01-01), reprise du modèle de 5e et 6e comprise

| Objectif | Modèle                                                                                                                           | Paquets | État    |
| -------- | -------------------------------------------------------------------------------------------------------------------------------- | ------- | ------- |
| 10       | `06df72fd` Reconnaître des situations de proportionnalité (5e, 6e)                                                               | E       | existe  |
| 10       | O10a : cas 1, choisir toutes les situations qui se traduisent par une fonction linéaire (abonnement, aire d'un carré… en pièges) | E, T    | à créer |
| 10       | O10b : cas 2, un tableau de relevés : fonction linéaire ou non, et pourquoi                                                      | E, T    | à créer |
| 11       | O11a : cas 1, valeur pour une unité donnée (prix au kilogramme, vitesse, périmètre d'un carré)                                   | E, T    | à créer |
| 11       | O11b : cas 2, valeur pour plusieurs unités (3 kg coûtent 7,50 €)                                                                 | E, T    | à créer |
| 12       | `5f535e68` Problème : une grandeur proportionnelle, image et antécédent (3e, formule donnée)                                     | E       | existe  |
| 12       | O12a : formule non donnée ; l'élève calcule une valeur, puis la quantité de départ qui donne une autre valeur                    | E, T    | à créer |
| 13       | `19889310` Proportionnalité, graphique et Thalès (3e)                                                                            | E       | existe  |
| 13       | O13a : compléter l'égalité de Thalès sur le graphique                                                                            | E, T    | à créer |

`19889310` mêle le choix de l'égalité et un calcul d'ordonnée : E seulement. `45247528` (prix et distance) reste écarté.

### Augmentations et diminutions en pourcentage — validé par David (2027-01-01), reprise des modèles de 2de et de 4e comprise

| Objectif | Modèle                                                                                | Paquets | État    |
| -------- | ------------------------------------------------------------------------------------- | ------- | ------- |
| 14       | `ea1ada2e` Méthode : évolution en pourcentage, quel calcul ? (3e)                     | E       | existe  |
| 14       | `290dcf6f` Augmentation (3e)                                                          | E       | existe  |
| 14       | `24f7a007` Diminution (3e)                                                            | E       | existe  |
| 14       | `28c649de` Calculer une valeur après une évolution : cas 1 (2de, hausse)              | E, T    | existe  |
| 14       | `a5e85466` Calculer une valeur après une évolution : cas 2 (2de, baisse)              | E, T    | existe  |
| 15, 16   | `08eb0cb4` Méthode : du taux au coefficient et du coefficient au taux (4e)            | E       | existe  |
| 15       | `e12e58cb` Trouver le coefficient multiplicateur (2de, hausse)                        | E, T    | existe  |
| 15       | `d98aa53a` Trouver le coefficient multiplicateur (2de, baisse)                        | E, T    | existe  |
| 15       | O15a : hausse ou baisse d'un pourcentage à un chiffre (piège : 1,4 au lieu de 1,04)   | E, T    | à créer |
| 16       | `2562438e` Trouver le pourcentage d'augmentation (2de)                                | E       | existe  |
| 16       | `e05bb79b` Trouver le pourcentage de diminution (2de)                                 | E       | existe  |
| 16       | O16a : cas 1, « multiplié par 1,35 » : hausse ou baisse, et de combien                | E, T    | à créer |
| 16       | O16b : cas 2, même énoncé, coefficient plus petit que 1                               | E, T    | à créer |
| 17       | `348422f6` Méthode : calculer une évolution avec le coefficient (4e)                  | E       | existe  |
| 17       | O17a : cas 1, un prix passe de 80 € à 92 € : hausse ou baisse, et de quel pourcentage | E, T    | à créer |
| 17       | O17b : cas 2, même énoncé, baisse                                                     | E, T    | à créer |
| 18       | O18a : cas 1, hausse : compléter f(x) = …                                             | E, T    | à créer |
| 18       | O18b : cas 2, même énoncé, baisse                                                     | E, T    | à créer |
| 18       | O18c : à l'envers, quelle évolution traduit f(x) = 0,85x ?                            | E       | à créer |

Écartés : `ccb51039` et `76f5f143` mélangent trois objectifs (ils restent dans Problèmes et Bilan) ; `60fbf773`, `da7b4bef`
et `d470d26a` (2de) disent « taux d'évolution » ou « variation absolue », mots de Seconde, avec des réponses négatives.

## Étape 5 : séries retirées (accord de David le 2027-01-01)

- `ee1577a7` 3e · Définition et image · Applications
- `4bfe19cf` 3e · Coefficient et proportionnalité · Applications
- `94a85b0c` 3e · Coefficient et proportionnalité · Problèmes
- `711672a9` 3e · Représentation graphique · Applications
- `a856a397` 3e · Proportionnalité et Thalès · Applications
- `fbad8882` 3e · Pourcentages · Applications
- `50cfce1e` 3e · Pourcentages · Problèmes

Restent 11 séries : 2 Préparation, 3 Cours, 3 Méthodes, 2 Bilans, « Pour aller plus loin ».
