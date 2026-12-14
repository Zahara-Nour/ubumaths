# Chantier `series-6e-proportionnalite` — séries « Je vérifie que j'ai compris », la proportionnalité (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés (validations 1 et 2), page à cocher publiée · **Prochaine action** :
  phase 0 du lot (18 modèles neufs) et des erreurs prévues (11 modèles repris) une fois la composition validée ·
  **En attente de David** : les 3 questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié (séries
  publiées nulle part tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Passer d'une quantité à l'autre : la proportionnalité »**,
  `11034122-b23d-4abd-b109-c49c6d21d34d`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 6e ».
- 6 points reliés : 6-211 (automatisme : le tiers), 6-189 (définition, « prix au kilo »), 6-190 (reconnaître une
  situation), 6-191 (procédures : linéarité ×, +, retour à l'unité), 6-192 (tableau, notations), 6-193 (échelles).
- Arbre : « Proportionnalité » (`57453fce`) › « Situations de proportionnalité » (`4c009853`, 6-191, 6-192) ›
  « caractérisation » (`026bc8f6`, 6-189, 6-190) ; « Proportionnalité › Échelle d'une carte » (`059b0190`, 6-193) ;
  « Nombres et calculs › Entiers : multiplication › triple et tiers » (`0b3a8645`, 6-211).
- BO (`cycle-3/6-proportionnalite.md`) : ni démonstration, ni algorithme, ni approfondissement ; le « produit en
  croix » n'est pas enseigné ; garder les unités dans les calculs ; tableau avec le nom et l'unité des grandeurs.

## Inventaire (prod, publiés, 2026-12-14)

17 modèles de 6e publiés sur les 6 points, lus variation par variation (export dans le scratchpad) ; 4 de CM1-CM2.
**Aucun Cours** (sauf des « À savoir » à choix : c26597b4, d960edfb v1, 376e7768 v1, 7981dab0 v1), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                                                                 |
| ----- | --------------------------------------------------------------------------------------------------------------------- |
| 6-211 | 7981dab0 (4 var., double, moitié, tiers, quart)                                                                       |
| 6-189 | d960edfb (3, prix au kilo, par minute), c26597b4 (2, effet), 376e7768 (2, grandeurs)                                  |
| 6-190 | 5600e665 (2, peut-on le calculer ?), 06df72fd (3, 5e-6e), 496ac62e (2), d01e97d6 (2, doublon vertical)                |
| 6-191 | 3cfccd63 (4, retour à l'unité), 057a1424 (4, linéarité +), e0ccaf84 (8), 4b080eed (4), 447b5613 (4, doublon vertical) |
| 6-192 | 3838457d (3, représenter), 33d2cad7 (3, compléter)                                                                    |
| 6-193 | 52bf3fb9 (7, longueur réelle), 5e4e5e9d (7, longueur sur la carte)                                                    |
| CM    | 833b120a (CM1, proportionnel ou pas), 90d6612d (CM2, idem), 1dd68bdd (CM1, problème), 5343077e (CM2, linéarité)       |

**Erreurs prévues** (`question:specs --file` sur l'export) : cases retenues sans erreur prévue → 3838457d v1, v2 ;
4b080eed v1, v3 ; 7981dab0 v2 ; d960edfb v2, v3 ; e0ccaf84 v2, v6 ; 52bf3fb9 v1, v5 ; 5e4e5e9d v1, v5 ; 5343077e
v1, v3 ; 1dd68bdd v2 (variations depuis 1 ; 11 modèles, 16 variations). Les variations retenues ont été choisies,
à intérêt égal, parmi celles qui ont déjà leurs erreurs (e0ccaf84 v7).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-proportionnalite-composition.py`](questions/series-6e-proportionnalite-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/SxPS1jzsJWTzc8b9XR4Cc4 (capacité `db`).

| Partie                                           | Groupes · types                                                                                                                                                           | Séries | À écrire |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Reconnaître une situation de proportionnalité | Définition de la proportionnalité C A · Proportionnel ou pas ? C M A · Bilan (12) — tout sous « caractérisation »                                                         | 6      | 7        |
| 2. Calculer avec la proportionnalité             | Double, moitié, tiers, quart C A (triple et tiers) · Tableau de proportionnalité C A · Choisir une procédure C M A · Bilan (11) — sous « Situations de proportionnalité » | 8      | 7        |
| 3. Les échelles                                  | Échelle d'une carte C M A · Bilan (7)                                                                                                                                     | 4      | 4        |
| Préparation                                      | La proportionnalité au CM1 et au CM2 : 833b120a v1 · 90d6612d v2 · 5343077e v1, v3 · 1dd68bdd v2                                                                          | 1      | 0        |

19 séries, 100 questions (total compté par script). **18 modèles à écrire** (`grades: ['6']`) : 7 cartes
(définition, « prix au kilo », reconnaître, double / tiers / « fois plus », tableau, trois procédures, échelle),
5 vrai/faux, 6 Méthodes (tableau de proportionnalité ou non, un contre-exemple suffit, quelle procédure d'après les
nombres ×3, étapes du retour à l'unité, multiplier ou diviser par l'échelle, convertir d'abord). Ni Démonstrations,
ni Algorithmes, ni Problèmes (les Applications sont déjà en contexte). Applications de « Choisir une procédure » :
9 questions, trois par procédure. Écartés : doublons verticaux (447b5613, d01e97d6), périmètre du disque (ch. 10),
schéma en barres (ch. 11), pourcentages (ch. 8), quotients et graphiques (5e).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 2 (le groupe « Double, moitié, tiers, quart » est rangé sous « Nombres et calculs », sans nœud
   commun avec les deux autres) rangé sous « Situations de proportionnalité » ? Recommandation : oui.
3. Préparation « La proportionnalité au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, et erreurs prévues
   des 11 modèles repris écrites dans ce chantier (phase 0 à part) ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 6 points, 17 modèles de 6e et 4 de CM exportés et lus ; composition et page publiées.
