# Chantier `series-3e-thales` — séries « Je vérifie que j'ai compris », Théorème de Thalès (3e)

## Reprendre ici

_Mis à jour le 2026-12-13._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** :
  attendre le « oui » de David, puis phase 0 du lot des 14 modèles · **En attente de David** : découpage,
  composition et 3 recommandations · **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Calculer une longueur inaccessible : le théorème de Thalès »**,
  `983853af-9be7-4f33-9a36-ed038654229c`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **3-022** (reconnaître la configuration), **3-059** (écrire l'égalité), **3-060** (calculer une
  longueur), tous trois sous la sous-notion « calcul de longueurs » (`63e3a973`) ; **3-055** (réciproque et
  contraposée), sous « réciproque » (`216be680`). Notion « Théorème de Thalès » (`cef797b1`), branche « Géométrie ».
- Automatisme du BO de 3e (Triangles) : « utiliser la droite des milieux » (point 4-033 de 4e). Prolongement :
  repères historiques seulement → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-13)

5 modèles de 3e : 3-022 → `16478dab` (6 var.) ; 3-059 → `034e6b74` (3) ; 3-060 → `f55d07b0` (9), `210bffdd` (3) ;
3-055 → `37c13d51` (4, toujours des points dans le bon ordre). Aucun modèle de cours, aucune Méthode, aucun
problème en contexte. Voisins lus variation par variation : `bdcc75c5` droite des milieux (4e), `44a3062b`
quatrième proportionnelle (4e), `21c79ea0` égalités de rapports (4e), `19889310` (3-037, ch. 7) ; 3e sans point
(ancien programme) : `277be356`, `a5e70b85` (homothétie), `1f133534` (triangles semblables), `1584c3b5`
(agrandissement). Aucun modèle de Thalès rangé ailleurs.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-thales-composition.py`](questions/series-3e-thales-composition.py).
Page unique : https://claude.ai/artifact/1TdcmddfioTCFADPHk8ajp (page de `page-a-cocher.ts` sur les 8 modèles
retenus, découpage et composition en tête).

| Partie                    | Groupe                   | Notion              | Types                                   |
| ------------------------- | ------------------------ | ------------------- | --------------------------------------- |
| Théorème de Thalès        | Configurations de Thalès | calcul de longueurs | Cours · Applications                    |
| Théorème de Thalès        | Calculer une longueur    | calcul de longueurs | Méthodes · Applications · Problèmes     |
| Théorème de Thalès        | —                        | calcul de longueurs | Bilan                                   |
| Réciproque et contraposée | —                        | réciproque          | Cours · Méthodes · Applications · Bilan |

10 séries du bloc, 61 questions ; **14 modèles à écrire** (`grades: ['3']`) : 2 cartes, 2 vrai/faux de Cours,
7 Méthodes, 1 Application (A1 : rapports égaux, points dans un ordre différent), 3 Problèmes en contexte (ombre et
pyramide, rivière, charpente). Préparation : « Droite des milieux » (5 q.), « Égalité de deux quotients » (4 q.),
modèles de 4e.

### Questions posées à David

1. Écarter les 4 modèles de 3e sans point (homothétie, triangles semblables, agrandissement) et `19889310`
   (3-037, ch. 7) ? Recommandation : oui.
2. Préparation : deux séries de 4e, `niveauxPreparation: ["4"]`, la droite des milieux en Préparation plutôt que
   dans les séries ? Recommandation : oui.
3. Couper `16478dab` par ses variations : 0 et 1 (nommer la configuration) en Cours, 2 à 5 en Applications et
   Bilan ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 4 points relevés, 12 modèles exportés et lus variation par variation (8 retenus) ;
  découpage et composition publiés sur une seule page.
