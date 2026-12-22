# Chantier `series-5e-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (5e)

## Reprendre ici

_Mis à jour le 2026-12-22 : découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher), rien d'écrit hors `docs/` · **Prochaine action** : à la
  réponse de David, phase 0 du lot (19 modèles neufs + erreurs prévues de 3 publiés) · **En attente de David** : les
  4 questions de « Découpage et composition » · **Pièges** : le Bilan « Graphiques » n'a pas de nœud commun
  (question 2) · **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 14 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-22)

- Modèle de chapitre **« Relier deux grandeurs : la notion de fonction »**, `8637466b-6e87-4113-b3fc-de5164e6e1c6`,
  grades `5`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Section « Préparation » :
  `eba66232-09e2-42cf-9e8b-cdf4a076cfda`.
- 11 points reliés : **5-092** à **5-098**, **5-142**, **5-143** sur la notion « Généralités sur les fonctions »
  (`acb6a17e`, sous « Fonctions ») ; **5-099** (caractériser graphiquement la proportionnalité) sur « caractérisation »
  (`026bc8f6`, sous « Proportionnalité › Situations de proportionnalité ») ; **5-101** (entrées et sorties d'un
  programme) sur « Variables et instructions » (`506c3771`, sous « Algorithmique »). Aucun nœud archivé.
- BO (`cycle-4/5-fonctions.md`, `5-informatique.md`) : ni démonstration ; un point d'algorithmique (5-101).

## Inventaire (prod, publiés, 2026-12-22)

| Groupe visé                 | 5e (publiés)                                                              | Autres niveaux utiles                                                        |
| --------------------------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| En fonction de              | fa0c8afd (5-092, 3 var., choix)                                           | —                                                                            |
| Lire un tableau             | 87e396e4 (5-094, erreurs), c3d20985 (5-142, choix)                        | —                                                                            |
| Produire un tableau         | ef117fcd (5-093, **sans erreur**), 5e4f9ecf (5-097, erreurs)              | —                                                                            |
| Formule d'une dépendance    | 2cc9db57 (5-098, erreurs) ; carte 7be2717d (ch. 11)                       | cartes et méthodes de 4e (écartées : niveau postérieur)                      |
| Entrées et sorties          | b9e88a6e (5-101, v2 **sans erreur**)                                      | —                                                                            |
| Lire un graphique           | 2b3be6d7 (5-095, placer), 6f3c6c5f (5-096, erreurs)                       | —                                                                            |
| Interpréter un graphique    | 832df844 (5-143, **sans erreur**)                                         | —                                                                            |
| Proportionnalité, graphique | 40a9edf0 (5-099) ; ch. 8 : a3422df8 (carte), 18f9ad8a, 6191801f, 9567cb1d | —                                                                            |
| Préparation                 | —                                                                         | 8435e844 (carte), c382e240, 4e196673, d88cabf0, a434bd68, 98f54315, 6aef6255 |

**Aucun Cours ni Méthode de 5e** sur les fonctions (sauf la partie proportionnalité, faite au ch. 8). Titre de groupe
« Écrire une formule » et « Proportionnalité et graphique » déjà pris en 5e (ch. 11 et 8) : groupes renommés.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-22)

Données : [`questions/series-5e-fonctions-composition.py`](questions/series-5e-fonctions-composition.py) (totaux par
script : **24 séries typées + 1 de Préparation, 86 questions + 7 cartes** dans le bloc, Préparation 7 items, **19
modèles à écrire**). Page à cocher : https://claude.ai/artifact/L1DVPWHjWatum9286xuemu.

| Partie                             | Groupes (rangement) · types                                                                                                                                                                                                                                                | Séries |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Tableaux de valeurs et formules | En fonction de C A · Lire un tableau de valeurs C M A · Produire un tableau de valeurs C M A · Formule d'une dépendance C M A P (tous « Généralités sur les fonctions ») · Entrées et sorties d'un programme Algo (« Variables et instructions », hors bilan) · Bilan (14) | 14     |
| 2. Graphiques                      | Lire un graphique cartésien C M A · Interpréter un graphique cartésien C M A P (« Généralités sur les fonctions ») · Reconnaître la proportionnalité sur un graphique C A (« caractérisation ») · Bilan (11)                                                               | 10     |
| Préparation                        | « Lire un tableau, une courbe et appliquer une formule avant la 5e » : 8435e844, c382e240, 4e196673, d88cabf0, a434bd68, 98f54315, 6aef6255                                                                                                                                | 1      |

**19 modèles à écrire** (`grades: ['5']`) : 5 cartes (C1, C3, C5, C8, C10), 6 vrai/faux (C2, C4, C6, C7, C9, C11), 5
Méthodes (M1 à M5), 2 Problèmes (P1, P2), 1 Algorithme (AL1).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Notion du Bilan « Graphiques » : pas de nœud commun entre « Généralités sur les fonctions » et « caractérisation ».
   Recommandation : « Généralités sur les fonctions » (deux groupes sur trois). Autre choix : une 3e partie
   « Proportionnalité et graphique » avec son bilan.
3. `niveauxPreparation: ["6", "CM2", "CM1"]`, aucun `niveauxAcceptes` ? Recommandation : oui.
4. Erreurs prévues des 3 publiés repris sans erreur (ef117fcd, 832df844, b9e88a6e v2) dans le lot ? Recommandation : oui.

## Journal

- 2026-12-22 : chapitre retrouvé, 11 points relevés, inventaire ; page unique créée (23 modèles existants).
