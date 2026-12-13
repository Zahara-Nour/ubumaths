# Chantier `series-1spe-produit-scalaire` — séries « Je vérifie que j'ai compris », Produit scalaire (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition validés._

- **État** : découpage et composition validés (« je valide ») · **Prochaine action** : phase 0 du lot (18 modèles, A
  à J) à faire valider · **En attente de David** : rien · **Pièges en cours** : titre de Préparation distinct de
  celui de la trigonométrie (déjà en prod) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Calculer angles et longueurs dans tout triangle : le produit scalaire »**,
  `62cbc583-86ab-46a9-8d85-83194574a28c`, `1_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 23 points reliés (ADR 0055), tous de la rubrique « Calcul vectoriel et produit scalaire ».

## BO (transcription `1_SPE.md`)

- Contenus : produit scalaire par la projection orthogonale et par le cosinus, caractérisation de l'orthogonalité ;
  bilinéarité, symétrie, expressions en base orthonormée (produit scalaire, norme, orthogonalité, coordonnées) ;
  développements de ‖u⃗ ± v⃗‖², Al-Kashi ; transformation de MA⃗·MB⃗.
- Capacités : démontrer une orthogonalité, calculer un angle, une longueur (318–320) ; calculer un produit
  scalaire en choisissant la méthode (321) ; résoudre un problème géométrique (436).
- **Démonstrations** : Al-Kashi (322) ; ensemble des points M tels que MA⃗·MB⃗ = 0 (323).
- **Approfondissements** : loi des sinus (324), concourance des hauteurs (325), médianes et centre de gravité (326).
- **Pas d'algorithme.**

## Points et rangement (prod)

| Rangement                                                | Points                                           |
| -------------------------------------------------------- | ------------------------------------------------ |
| sous-notion expressions du produit scalaire (`3779c173`) | 310, 412, 313, 414, 314, 321                     |
| sous-notion propriétés (`b5b42982`)                      | 311, 312, 413, 415, 318                          |
| sous-notion angles et longueurs (`35cfd263`)             | 315, 416, 316, 319, 320, 322 [démo], 324 [appr.] |
| sous-notion lieux de points (`26b15bc5`)                 | 317, 323 [démo]                                  |
| notion Produit scalaire (`13322c55`)                     | 436, 325 [appr.]                                 |
| notion Vecteurs (`c3205350`)                             | 326 [appr.]                                      |

## Inventaire (prod, publiés, 2026-12-13)

37 modèles publiés de 1re spé (tous les points en ont au moins un), exportés et lus variation par variation
(`export-question-templates.ts`, scratchpad). **Aucune carte de cours, aucune Méthode, aucun Problème en contexte.**
Des « à savoir » à choix existent (7bf472bc, 4f8c7b91, 24ca7584, 52a3ad9b, 9af16245, 71205949, et une variation à
choix de 8bc17308, d43747e1, 6ba40e95, 1608d73f, 1ef71e63) : ils vont en Cours (`variations` pour séparer).
Prérequis publiés : 2de (5a97d95a coordonnées de AB⃗, cf08f061 norme, 576e8aed distance, 09007e44 base
orthonormée), 3e (dbd5debf, 57c73be1 trigonométrie du triangle rectangle), 4e (22d947f4 Pythagore).

## Découpage et composition (validations 1 et 2 réunies)

Page à cocher par série : https://claude.ai/artifact/1zAkiy2cXxHcuXkAG8BQPz (capacité `db`). Données :
[`questions/series-1spe-produit-scalaire-composition.py`](questions/series-1spe-produit-scalaire-composition.py).
**25 séries en trois parties + 2 de Préparation ; 18 modèles à écrire** (7 cartes, 4 Cours à choix, 5 Méthodes dont
2 étapes à ranger, 2 Problèmes).

| Partie                       | Groupe                          | Rangement                       | Nom de groupe | Types                                            |
| ---------------------------- | ------------------------------- | ------------------------------- | ------------- | ------------------------------------------------ |
| Calculer un produit scalaire | Projection et cosinus           | expressions du produit scalaire | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Coordonnées en base orthonormée | expressions du produit scalaire | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Bilinéarité et symétrie         | propriétés                      | oui           | Cours · Applications                             |
| Calculer un produit scalaire | Orthogonalité                   | propriétés                      | oui           | Cours · Méthodes · Applications                  |
| Calculer un produit scalaire | Bilan (~19 q.)                  | Produit scalaire                | —             | Bilan                                            |
| Angles et longueurs          | Carré scalaire et normes        | angles et longueurs             | oui           | Cours · Applications                             |
| Angles et longueurs          | Choisir la méthode de calcul    | expressions du produit scalaire | oui           | Méthodes · Applications                          |
| Angles et longueurs          | Al-Kashi et calcul d'angles     | angles et longueurs             | oui           | Cours · Méthodes · Applications · Démonstrations |
| Angles et longueurs          | Bilan (~13 q.)                  | Produit scalaire                | —             | Bilan                                            |
| Lieux de points et problèmes | Lieux de points                 | lieux de points                 | non           | Cours · Applications · Démonstrations            |
| Lieux de points et problèmes | Problèmes géométriques          | Produit scalaire                | oui           | Problèmes                                        |
| Lieux de points et problèmes | Pour aller plus loin            | Produit scalaire                | oui           | Problèmes (hors bilan)                           |
| Lieux de points et problèmes | Bilan (~7 q.)                   | Produit scalaire                | —             | Bilan                                            |

Préparation (`niveauxPreparation: ["2", "3", "4"]`) : « Vecteurs et distances dans un repère orthonormé » (2de, 7 q.) ;
« Cosinus et Pythagore dans un triangle rectangle » (3e, 4e, 6 q.).

Modèles à écrire : A1 carte projection et cosinus, A2 signe du produit scalaire ; B1 carte base orthonormée ; C1
règles de calcul, C2 carte ; D1 carte orthogonalité, D2 quel calcul pour démontrer une perpendicularité, D3 étapes
(triangle rectangle par les coordonnées) ; E1 produit scalaire à partir des normes, E2 carte ; F1 quelle expression
utiliser ; G1 carte Al-Kashi, G2 que calculer dans un triangle, G3 étapes (angle par les coordonnées) ; H1
MA⃗·MB⃗ = MI² − IA², H2 carte ; J1 travail d'une force, J2 charpente (Al-Kashi). Détail : page et fichier de données.

Recommandations : bilans sans démonstration (322, 323), sans approfondissement, sans carte ni étapes à ranger ;
séries courtes acceptées (Bilinéarité · Applications 5 q., Lieux de points · Applications 6 q.) ; au-delà d'une
dizaine (11 q.) : Projection et cosinus · Applications (cinq gestes), Carré scalaire · Applications (deux gestes
inverses), Al-Kashi · Applications (angle, longueur, vecteurs, aire). Écarté : 31177044 (aire ½ab sin C, 2de).

### Questions (validations 1 et 2)

1. Trois parties, ou deux (la troisième fondue dans la deuxième, bilan coupé) ? Recommandation : trois.
2. « Choisir la méthode de calcul » (321) en groupe à part au début de la partie 2, une fois les quatre expressions
   vues ? Recommandation : oui.
3. Problèmes en contexte J1 (travail d'une force, cité par le BO) et J2 (charpente) ? Recommandation : les deux.
4. « Pour aller plus loin » avec la démonstration des médianes (d4db2207, rangé sous Vecteurs), notion de la série
   = Produit scalaire ? Recommandation : oui.
5. Préparation : deux séries de 2de, 3e et 4e ? Les valeurs exactes de cos 30°, 45°, 60° viennent du chapitre de
   trigonométrie (même année), pas en Préparation.

## Réponse de David (validations 1 et 2, 2026-12-13)

« Je valide » : découpage et composition validés tels que proposés, 25 séries + 2 de Préparation, 18 modèles à
écrire. Les cinq questions n'ont pas de réponse séparée : retenu le choix listé (qui était la recommandation) —
trois parties (Q1), « Choisir la méthode de calcul » en groupe à part (Q2), J1 et J2 (Q3), les médianes en « Pour
aller plus loin », notion Produit scalaire (Q4), deux séries de Préparation, `niveauxPreparation: ["2", "3", "4"]`
(Q5). Elles sont reposées avec la phase 0.
