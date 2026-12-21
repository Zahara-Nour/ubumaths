# Chantier `series-4e-ratios` — séries « Je vérifie que j'ai compris », ratios et grandeurs quotients (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés (page à cocher)._

- **État** : inventaire fait, découpage et composition proposés sur une seule page · **Prochaine action** : lire la
  réponse de David, puis phase 0 du lot (19 modèles neufs, 5 publiés à compléter) · **En attente de David** :
  validation 1 et 2 (page https://claude.ai/artifact/MCneK2Ta4QsNF9U3KK9NR3, 3 questions) · **Pièges** : aucun ·
  **Worktree / branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 12 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Comparer par un rapport : ratios et grandeurs quotients »**,
  `526e6420-98d8-400d-9f8b-01b0e0ccb960`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-052** (grandeurs quotients), nœud « Vitesse » `f294eccf` (Proportionnalité › Vitesse) ;
  **4-053** (comparer par un rapport ou un ratio), **4-054** (égalités de rapports, ratio), **4-059** (partage
  proportionnel), nœud « ratio » `38228cd1` (Proportionnalité › Situations de proportionnalité › ratio) ; **4-055**
  (quatrième proportionnelle), nœud « quatrième proportionnelle » `4cb8e77b` (même parent).
- Nœud commun : « Proportionnalité » (racine du domaine) ; « ratio » et « quatrième proportionnelle » ont
  « Situations de proportionnalité » en commun.
- BO : ni démonstration, ni prolongement, aucun point de pensée informatique → ni Démonstrations, ni Algorithmes,
  ni « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-21)

| Série visée               | Publiés de 4e                                                       | Manque                                              |
| ------------------------- | ------------------------------------------------------------------- | --------------------------------------------------- |
| Grandeurs quotients       | `6b44d220` (1 var.), `1f44f932` (3), `1dd4d0ea` (6) ; 5e `ae994710` | Cours, Méthodes, durée h-min, km/h ↔ m/s, problèmes |
| Rapport et ratio          | `342cff76` (3)                                                      | Cours, Méthodes, écrire un ratio, problèmes         |
| Quatrième proportionnelle | `21c79ea0` (3), `44a3062b` (6)                                      | Cours, Méthodes, problèmes                          |
| Partage proportionnel     | `0c5f6039` (3)                                                      | Méthodes, partage à l'envers, problèmes             |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `6b44d220` v0 ; `1dd4d0ea` v0–v5 ; `342cff76` v0, v1 ;
`21c79ea0` v0, v1 ; `0c5f6039` v0–v2. `1f44f932` et `44a3062b` en ont. Toutes les specs vertes. Aucun brouillon sur
les trois nœuds.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-ratios-composition.py`](questions/series-4e-ratios-composition.py).
Page unique : https://claude.ai/artifact/MCneK2Ta4QsNF9U3KK9NR3

| Partie              | Groupe                    | Notion                         | Types                                       |
| ------------------- | ------------------------- | ------------------------------ | ------------------------------------------- |
| Grandeurs quotients | Grandeurs quotients       | Vitesse                        | Cours · Méthodes · Applications · Problèmes |
| Grandeurs quotients | —                         | Vitesse                        | Bilan                                       |
| Rapports et ratios  | Rapport et ratio          | ratio                          | Cours · Méthodes · Applications · Problèmes |
| Rapports et ratios  | Quatrième proportionnelle | Situations de proportionnalité | Cours · Méthodes · Applications · Problèmes |
| Rapports et ratios  | Partage proportionnel     | ratio                          | Méthodes · Applications · Problèmes         |
| Rapports et ratios  | —                         | Situations de proportionnalité | Bilan                                       |

18 séries (17 du bloc, 1 de Préparation), 94 questions et 6 cartes (`--total`). **19 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 5 Méthodes (M1 à M5), 4 Applications
(A1, A2, A3, A5), 4 Problèmes (P1, P3, P4, P5). Bilans : 11 et 14 questions.

### Questions posées à David

1. Deux parties (Grandeurs quotients ; Rapports et ratios), un bilan chacune ? Recommandation : oui.
2. Préparation « Coefficient, quotients et « par » en 5e » (3 cartes de 6e et 5e, 5 questions), `niveauxPreparation:
["5", "6"]`, et `ae994710` (5e) en Problèmes, `niveauxAcceptes: ["5"]` ? Recommandation : oui.
3. Erreurs prévues des cinq publiés de 4e repris qui n'en ont pas, dans le même lot ? Recommandation : oui.

## Journal

- 2026-12-21 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 12 en cours.
