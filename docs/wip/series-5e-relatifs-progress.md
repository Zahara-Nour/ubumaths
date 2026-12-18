# Chantier `series-5e-relatifs` — séries « Je vérifie que j'ai compris », Nombres relatifs (5e)

## Reprendre ici

_Mis à jour le 2026-12-18, découpage et composition proposés._

- **État** : découpage + composition proposés en une page (validations 1 et 2 réunies) · **Prochaine action** :
  sur le « oui » de David, phase 0 du lot (17 modèles neufs) et phase 0 des erreurs prévues (8 modèles publiés) ·
  **En attente de David** : les trois questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié (aucune
  publication tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Aller sous zéro : les nombres relatifs »**, `da401496-75f6-4e56-b337-05c589fa5bba`, grades
  `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 13 points reliés. Arbre (`curriculum_points.node_id`) : 5-012, 5-013, 5-120, 5-014 → « définition » (sous
  « Relatifs : sens et écritures ») ; 5-015 → « Relatifs : sens et écritures » (notion) ; 5-016, 5-121 → « droite
  graduée » ; 5-017, 5-122 → « ordre » ; 5-046, 5-127, 5-047, 5-128 → « coordonnées dans le plan » (Géométrie ›
  Repérage et déplacements).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongement historique (Brahmagupta) seulement.
  Automatismes du repérage (décimaux sur une demi-droite graduée) → Préparation.

## Inventaire (prod, publiés, 2026-12-18)

15 modèles de 5e publiés sur les 13 points, tous lus variation par variation (export dans le scratchpad), aucun
brouillon. **Aucun Cours, aucune Méthode** (fc8fb430, choix positif/négatif, rangé en Cours). Rien de 4e ni de 6e
sur ces nœuds ; 6e et CM pour la Préparation.

| Point | Modèles publiés (id8)                   |
| ----- | --------------------------------------- |
| 5-012 | f7f22023 (0 − a), 756bdbb7 (−a = 0 − a) |
| 5-013 | 0f182533                                |
| 5-120 | 3b9d3ec2                                |
| 5-014 | fc8fb430                                |
| 5-015 | c52836ad                                |
| 5-016 | 2f1302fe                                |
| 5-121 | 64a067cf                                |
| 5-017 | e0b6d00a, 12e27dba                      |
| 5-122 | 8683328e                                |
| 5-046 | a5418354                                |
| 5-127 | e4d1ea01                                |
| 5-047 | d4f38d30                                |
| 5-128 | d4d56c1b                                |

**Erreurs prévues** (`question:specs --file` sur l'export, 15/15 code 0, specs vertes) : sans erreur prévue, parmi les
retenus : 0f182533 2f1302fe 3b9d3ec2 756bdbb7 a5418354 c52836ad d4f38d30 (v1, v2) f7f22023. Sans case à saisie :
choix (fc8fb430, e0b6d00a, 12e27dba), rangement (8683328e), points à placer (64a067cf, e4d1ea01, d4d56c1b).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-5e-relatifs-composition.py`](questions/series-5e-relatifs-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/VCCJbaBRFnWRi2Ppwr74wC (capacité `db`).

| Partie                     | Groupes (rangement) · types                                                                                                                                                                        | Séries | À écrire |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les nombres relatifs    | Signe, opposé, distance à zéro (définition) C A · Des nombres sous zéro (Relatifs : sens et écritures) P · Droite graduée (droite graduée) C M A · Comparer et ranger (ordre) C M A P · Bilan (23) | 11     | 13       |
| 2. Se repérer dans le plan | Coordonnées d'un point (coordonnées dans le plan) C M A · Bilan (7)                                                                                                                                | 4      | 4        |
| Préparation                | Repérer et comparer des décimaux en 6e : 85bd1a70 ×2, ef73bd99, a1b46489 ×2 (v0, v2), 92db5823, 6dba93c8 (v1), 03c5df14 (v0), a434bd68 (CM1)                                                       | 1      | 0        |

15 séries typées + 1 de Préparation, **97 questions** dans le bloc (compte du script), plus 4 cartes ; **17 modèles à
écrire** (`grades: ['5']`) : 4 cartes (nombres relatifs, droite graduée, comparer, repère), 4 vrai/faux, 6 Méthodes
(graduation d'abord, entre quels entiers, étapes pour placer, comparer deux négatifs, sens de déplacement, étapes
pour lire des coordonnées), 1 Application (encadrer un relatif), 2 Problèmes (que veut dire ce nombre, comparer en
contexte). Écartés : d4f38d30 v5 (fractions irréductibles), 6dba93c8 hors v1.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Repérer et comparer des décimaux en 6e », `niveauxPreparation: ["6", "CM2", "CM1"]` ?
   Recommandation : oui.
3. Erreurs prévues des 8 modèles publiés repris qui n'en ont pas : dans ce chantier, phase 0 à part ?
   Recommandation : oui.
