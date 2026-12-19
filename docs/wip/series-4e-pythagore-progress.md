# Chantier `series-4e-pythagore` — séries « Je vérifie que j'ai compris », Pythagore et racine carrée (4e)

## Reprendre ici

_Mis à jour le 2026-12-20 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page (validations 1 et 2) · **Prochaine
  action** : à la réponse de David, phase 0 du lot (13 neufs, 4 publiés à compléter) · **En attente de David** :
  « oui » sur la page, et les 4 questions ci-dessous · **Pièges** : aucun encore · **Worktree / branche** : aucun
  (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 7 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Calculer une longueur dans un triangle rectangle : le théorème de Pythagore »**,
  `a0cd90ae-b8a5-4e48-a7d7-28f68abcf815`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 6 points reliés : **4-019** (définition de la racine carrée) et **4-020** (encadrer), nœud « définition »
  `bb08fec7` (Nombres et calculs › Racines carrées : sens et écritures) ; **4-034** (théorème), nœud « calcul de
  longueurs » `8e87ba03` ; **4-072** (réciproque et contraposée) et **4-035** (logique), nœud « réciproque »
  `4d461e9a` (les deux sous Géométrie › Théorème de Pythagore `67a8665d`) ; **4-066** (instructions
  conditionnelles), nœud `195147df` (Algorithmique).
- Racine carrée et Pythagore n'ont aucun nœud commun (Nombres / Géométrie) : deux parties, un bilan chacune.
- BO : ni démonstration ni approfondissement (prolongements : √2 non décimal, repères historiques) ; automatisme
  « carrés de 0 à 12 » → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                | Publiés de 4e                                                         | Manque                    |
| -------------------------- | --------------------------------------------------------------------- | ------------------------- |
| Racine carrée d'un nombre  | `99f5a54a` (1), `ce6c3465` (2), `4df558f0` (4), `ee4e4979` (8), 4-019 | Cours, Méthodes           |
| Encadrer une racine carrée | `207d451a` (3), 4-020                                                 | Méthodes                  |
| Calculer une longueur      | `22d947f4` (11 var., 4-034), `58f04074` (7 var., solides)             | Cours, Méthodes, contexte |
| Réciproque et contraposée  | `5e85f283` (3, 4-072), `03f891f6` (4, 4-035)                          | Cours, Méthodes, calcul   |
| Algorithmes                | `8b6f9e98` (5), `81ab97a2` (3), 4-066                                 | test de la réciproque     |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `22d947f4` v1, v2, v5 ; `207d451a` v1 ; `4df558f0`
v0–v3 ; `8b6f9e98` v1–v3. Toutes les specs vertes. Écartés : `22d947f4` v9, v10 (racine simplifiée, hors 4e) ;
`58f04074` v5, v6 (cône, pyramide : ch. 15) ; `70449b92`, `a81d1cdc` (3e).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-4e-pythagore-composition.py`](questions/series-4e-pythagore-composition.py).
Page unique : https://claude.ai/artifact/LC41LFXkQBbG6s7f4PUz1p

| Partie                | Groupe                               | Notion                       | Types                                       |
| --------------------- | ------------------------------------ | ---------------------------- | ------------------------------------------- |
| Racine carrée         | Racine carrée d'un nombre            | définition                   | Cours · Méthodes · Applications             |
| Racine carrée         | Encadrer une racine carrée           | définition                   | Méthodes · Applications                     |
| Racine carrée         | —                                    | définition                   | Bilan                                       |
| Théorème de Pythagore | Calculer une longueur avec Pythagore | calcul de longueurs          | Cours · Méthodes · Applications · Problèmes |
| Théorème de Pythagore | Réciproque et contraposée            | réciproque                   | Cours · Méthodes · Applications             |
| Théorème de Pythagore | Tester un triangle avec un programme | instructions conditionnelles | Algorithmes                                 |
| Théorème de Pythagore | —                                    | Théorème de Pythagore        | Bilan                                       |

16 séries (15 du bloc, 1 de Préparation), 94 questions et 5 cartes (`--total`). **13 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 4 Méthodes (M1 à M4), 1 Problèmes en
situation (P1), 1 Application « tester un triangle » (R1), 1 Algorithmes (A1, la réciproque en programme).
Bilans : 10 et 13 questions, sans la série Algorithmes.

### Questions posées à David

1. Préparation « Carrés, aire du carré et arrondis » (2 cartes de 6e, 5 questions de 5e et 6e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. Écarter `22d947f4` v9, v10 (racine simplifiée) et `58f04074` v5, v6 (cône, pyramide, ch. 15) ?
   Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (`22d947f4` v1, v2, v5 ; `207d451a` v1 ; `4df558f0` v1, v2 ;
   `8b6f9e98` v1–v3), dans le même lot ? Recommandation : oui.
4. Deux parties (Racine carrée, puis Théorème de Pythagore), faute de nœud commun ? Recommandation : oui.

## Journal

- 2026-12-20 : chapitre retrouvé (6 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 7 en cours.
