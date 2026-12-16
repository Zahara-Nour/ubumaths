# Chantier `series-seconde-tableaux-croises` — séries « Je vérifie que j'ai compris », Tableaux croisés (2de)

## Reprendre ici

_Mis à jour le 2026-12-16, découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2) · **Prochaine action** : à la
  réponse de David, écrire la phase 0 du lot (8 neufs, 2 publiés à compléter) · **En attente de David** : « oui » à la
  page et aux 4 questions ci-dessous · **Pièges** : modèles empruntés à une année **suivante** (1re G, 1re techno),
  à faire valider · **Worktree** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Croiser deux caractères : les tableaux croisés »**, `2bd7ed41-9e2d-4a0f-af85-c648ecf52208`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 9 points reliés (ADR 0055) :
  - « tableau croisé d'effectifs » (`20901f3c`, sous-notion) : 2-383, 2-386, 2-487, 2-388 ;
  - « fréquences marginales et conditionnelles » (`794d04f6`, sous-notion) : 2-384, 2-485, 2-385, 2-486 ;
  - « Tableaux croisés » (`6924738e`, notion, sous « Statistiques ») : 2-387 (filtres ET, OU, NON).
- Ni démonstration au BO ; deux « Exemples d'algorithme » (2-387, 2-388). Nœud commun des deux sous-notions lu en base :
  « Tableaux croisés ».

## Inventaire (prod, publiés, 2026-12-16)

Modèles des trois nœuds, des points, et titres « croisé », « conditionnel », « marginal », « fréquence », « double
entrée », tous niveaux ; 20 exportés et lus variation par variation (scratchpad).

- **2de** (Applications seulement, aucun Cours ni Méthode) : eb0dcd85 (lire), 89e928a4 (compléter par les effectifs),
  b6ab5599 (compléter avec une fréquence conditionnelle, 1 variation), ba16b4f4, d64946e4 (reconnaître la fraction),
  62105594, ed96107e (calculer), 82101744, e5da67bb (Python).
- **1re G** (chapitre « ajustement », `1_GEN-ajustement.json`, même contenu que le BO de 2de, rangés sous les nœuds de
  2de) : 82ffb442, 0757d69d (Cours), f60a9ce4 (Méthode), bb9b2cc5 (Cours), b08b60c8 (Problème), 9bedbaf4. **1re
  techno** : 2405ca31 (tableau croisé d'après des données brutes).
- Écartés : 23ceafb0 (2-394, finit par une probabilité) et les modèles « tableaux croisés » des probabilités (ch. 14) ;
  2e898e54 (tableur, 1re G, hors BO de 2de) ; 9bedbaf4 v0, v3 (diagrammes circulaires).
- `question:specs --template` sur les 16 retenus hors Préparation : tous verts ; **sans erreur prévue** : 82101744 v0,
  e5da67bb v0 (case du nombre calculé) → **2 à compléter**.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-16)

Données : [`questions/series-seconde-tableaux-croises-composition.py`](questions/series-seconde-tableaux-croises-composition.py)
(14 séries + 1 de Préparation, 77 + 6 items comptés par script, cartes comprises). Page à cocher :
https://claude.ai/artifact/8D4amoX4mu2ci3n1PjTEeh

| Partie                                   | Groupe                                   | Notion                                   | Types                                       |
| ---------------------------------------- | ---------------------------------------- | ---------------------------------------- | ------------------------------------------- |
| Tableau croisé d'effectifs               | Tableau croisé d'effectifs               | tableau croisé d'effectifs               | Cours · Méthodes · Applications             |
| Tableau croisé d'effectifs               | Fichier des individus                    | tableau croisé d'effectifs               | Applications · Algorithmes                  |
| Tableau croisé d'effectifs               | —                                        | tableau croisé d'effectifs               | Bilan (8)                                   |
| Fréquences conditionnelles et marginales | Fréquences marginales et conditionnelles | fréquences marginales et conditionnelles | Cours · Méthodes · Applications · Problèmes |
| Fréquences conditionnelles et marginales | Comparer deux groupes                    | Tableaux croisés                         | Cours · Méthodes · Problèmes                |
| Fréquences conditionnelles et marginales | —                                        | Tableaux croisés                         | Bilan (13)                                  |

**8 modèles à écrire** : 2 cartes (C1 tableau croisé, C2 fréquences marginale et conditionnelle), C3 vrai/faux
(fréquences), M1 (compléter : quel calcul pour cette case ?), M2 (phrase des médias : on divise par l'effectif de
qui ?), A1 (ET, OU, NON lus dans un tableau croisé), P1 (un tableau croisé à partir d'un texte), P2 (lire une
statistique dans les deux sens). Préparation « Fréquences et pourcentages (6e, 5e) » : 278487f5, ade95ae4, 21ebfb57
v0 à v2, c382e240 v3 (6 items).

### Questions posées à David

1. Emprunter 6 modèles de 1re G et 1 de 1re techno (`niveauxAcceptes: ["1_GEN", "1_TECHNO"]`) : une année suivante,
   pas antérieure. Recommandation : oui.
2. Préparation « Fréquences et pourcentages (6e, 5e) », `niveauxPreparation: ["6", "5"]` ? Recommandation : oui.
3. Deux parties, chacune son bilan (8 et 13), ou une seule (bilan de 21) ? Recommandation : deux.
4. A1 relié à 2-383 (tableau croisé d'effectifs) plutôt qu'à 2-387 (exemple d'algorithme) ? Recommandation : 2-383.

## Journal

- 2026-12-16 : chapitre retrouvé, 9 points relevés, 20 modèles lus ; découpage et composition publiés sur une seule
  page.
