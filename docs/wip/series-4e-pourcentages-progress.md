# Chantier `series-4e-pourcentages` — séries « Je vérifie que j'ai compris », pourcentages (4e)

## Reprendre ici

_Mis à jour le 2026-12-22 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page à cocher (17 séries, 86 questions et
  5 cartes, 16 modèles à écrire) · **Prochaine action** : après le « oui » de David, phase 0 du lot (16 neufs +
  erreurs prévues de `4f599434` v0, v2) · **En attente de David** : validation de la composition (4 questions) ·
  **Pièges** : Cours et Méthode du coefficient multiplicateur de 3e existent (`e15a2da1`, `2338ae38`, `ea1ada2e`) :
  titres neufs distincts · **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 13 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-22)

- Modèle de chapitre **« Faire évoluer une quantité : les pourcentages »**, `15d159d6-b864-4c51-a3ca-3b0a578f899d`,
  grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-056** (calculer avec des pourcentages), nœud « calculs de pourcentages » `a013145c`
  (Proportionnalité › Pourcentages) ; **4-057** (augmentation → coefficient), **4-080** (diminution → coefficient),
  **4-058** (définir le coefficient), nœud « variations en pourcentage » `4eb20dcf` (Proportionnalité › Évolutions).
  Aucun nœud archivé.
- Nœud commun : « Proportionnalité » seulement → deux parties, un bilan chacune.
- BO : automatismes « a % de c quand a vaut 100, 50, 25, 10, 1 » et « 20 % de 120 = … ; 30 = …/100 × 1 000 » ; ni
  démonstration, ni prolongement, aucun point de pensée informatique → ni Démonstrations, ni Algorithmes, ni « Pour
  aller plus loin ».

## Inventaire (prod, publiés, 2026-12-22)

Aucun brouillon sur les deux nœuds.

| Série visée                      | Publiés de 4e                                                           | Manque                                    |
| -------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------- |
| Pourcentage d'une quantité       | `4f599434` v0, v1 ; `5c9f9111` (2, choix) ; `723c3b0b` (2, choix mult.) | Cours, Méthodes, taux décimaux, problèmes |
| Retrouver le taux ou la quantité | `4f599434` v2                                                           | Cours, Méthodes, le taux, problèmes       |
| Traduire une évolution           | `ccb51039` (8 var.), `76f5f143` (7 var.), `d727be44` v2                 | Cours, Méthodes                           |
| Calculer une évolution           | `ccb51039`, `76f5f143` v1, v3, v4 ; `d727be44` v0, v1                   | Méthodes, problèmes                       |

5e (Préparation) : cartes `ad17d4e6`, `60f64b55` ; `950cfa36`, `dfc918af`, `ade95ae4`, `ef08a256`, `5a6e1af9`.
3e (niveau suivant, non repris) : `e15a2da1` (carte), `2338ae38` (vrai/faux), `ea1ada2e` (méthode), `290dcf6f`, `24f7a007`.

`question:specs` (export dans le scratchpad) : toutes les specs vertes ; sans erreur prévue : `4f599434` v0, v2
seulement (le rapport dit « variation 1 (case 1) ; variation 3 (case 1) », numéros depuis 1). Choix des autres : sans objet.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-22)

Données : [`questions/series-4e-pourcentages-composition.py`](questions/series-4e-pourcentages-composition.py).
Page unique : https://claude.ai/artifact/Nr7w3TtUqPfhiWSZYA2Fys

| Partie                         | Groupe                           | Notion                    | Types                                       |
| ------------------------------ | -------------------------------- | ------------------------- | ------------------------------------------- |
| Calculer avec des pourcentages | Pourcentage d'une quantité       | calculs de pourcentages   | Cours · Méthodes · Applications · Problèmes |
| Calculer avec des pourcentages | Retrouver le taux ou la quantité | calculs de pourcentages   | Cours · Méthodes · Applications · Problèmes |
| Calculer avec des pourcentages | —                                | calculs de pourcentages   | Bilan                                       |
| Le coefficient multiplicateur  | Traduire une évolution           | variations en pourcentage | Cours · Méthodes · Applications             |
| Le coefficient multiplicateur  | Calculer une évolution           | variations en pourcentage | Méthodes · Applications · Problèmes         |
| Le coefficient multiplicateur  | —                                | variations en pourcentage | Bilan                                       |

17 séries (16 du bloc, 1 de Préparation), 86 questions et 5 cartes (`--total`). **16 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 4 Méthodes (M1 à M4), 3 Applications
(A1, A2, A3), 3 Problèmes (P1, P2, P3). Bilans : 12 et 9 questions.

### Questions posées à David

1. Deux parties (Calculer avec des pourcentages ; Le coefficient multiplicateur), deux groupes chacune, un bilan
   chacune ? Recommandation : oui.
2. Préparation « Appliquer un pourcentage en 5e » (2 cartes, 5 questions de 5e), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
3. Erreurs prévues de `4f599434` v0 et v2, dans le même lot ? Recommandation : oui.
4. Cours et Méthodes du coefficient multiplicateur écrits pour la 4e (C5, C6, M3, M4) plutôt que ceux de 3e ?
   Recommandation : oui.

## Journal

- 2026-12-22 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 13 en cours.
