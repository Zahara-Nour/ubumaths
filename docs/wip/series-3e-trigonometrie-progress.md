# Chantier `series-3e-trigonometrie` — séries « Je vérifie que j'ai compris », Trigonométrie (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** : après
  le « oui » de David, phase 0 du lot (13 modèles neufs + erreurs prévues de `22d947f4` v3, v4) · **En attente de
  David** : la page et les 5 questions · **Pièges en cours** : aucun · **Worktree / branche** : aucun (ouvert au lot).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Relier angles et longueurs : la trigonométrie »**, `79ca9a2d-f16c-4677-926a-4f0f1ef474fd`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 2 points reliés, tous deux sur la notion « Trigonométrie du triangle rectangle » (`8809d4ee`, branche « Géométrie ») :
  **3-023** (écrire cos, sin, tan d'un angle), **3-061** (calculer une longueur ou un angle). Sous-notions : « calcul de
  longueurs » (`cb12c9a6`), « calcul d'angles » (`27425ad9`).
- BO : « Connaitre et utiliser les lignes trigonométriques dans le triangle rectangle : cosinus, sinus, tangente » ;
  prolongements (Thalès, polygones réguliers) sans rapport → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-15)

| Modèle     | Var. | Point | Nœud            | Erreurs prévues                  |
| ---------- | ---- | ----- | --------------- | -------------------------------- |
| `dbd5debf` | 8    | 3-023 | notion          | v4 à v7 (v0 à v3 : choix)        |
| `57c73be1` | 9    | 3-061 | notion          | v4 à v8 ; v0 à v3 sans (doubles) |
| `1e018c93` | 2    | 3-061 | calcul de long. | choix                            |
| `4484919e` | 3    | 3-061 | notion          | toutes                           |
| `ed662be1` | 2    | 3-061 | calcul d'angles | toutes                           |
| `2fd12448` | 6    | 3-061 | notion          | toutes (v5 case 2 : choix)       |

Aucun Cours ni Méthode. Écartés : `b30c4428` (2de, valeurs exactes), modèles de 1re spé (cercle trigonométrique).
Aucun modèle de trigonométrie rangé sous un autre chapitre. Préparation : `22d947f4` (Pythagore, 4e ; v1 à v5 sans
erreur prévue, v3 et v4 retenues → à compléter), `4e98c2d6` (somme des angles, 6e), `44a3062b` v4 (4e), `e75cb1a3`
(arrondir, 6e).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-trigonometrie-composition.py`](questions/series-3e-trigonometrie-composition.py).
Page unique : https://claude.ai/artifact/TgWM2UeB8tN6mWbaz5z4PK

| Partie        | Groupe                     | Notion                              | Types                                       |
| ------------- | -------------------------- | ----------------------------------- | ------------------------------------------- |
| Trigonométrie | Cosinus, sinus et tangente | Trigonométrie du triangle rectangle | Cours · Méthodes · Applications             |
| Trigonométrie | Longueur d'un côté         | calcul de longueurs                 | Méthodes · Applications · Problèmes         |
| Trigonométrie | Mesure d'un angle          | calcul d'angles                     | Cours · Méthodes · Applications · Problèmes |
| Trigonométrie | —                          | Trigonométrie du triangle rectangle | Bilan                                       |

11 séries du bloc + 2 de Préparation, 63 questions et 2 cartes (`--total` du script). **13 modèles à écrire** : C1–C5
(2 cartes), M1–M6, P1 (échelle, toboggan), P2 (pente en %, rampe d'accès).

### Questions posées à David

1. Une partie, trois groupes, rangements ci-dessus, bilan sous la notion ? Recommandation : oui.
2. Groupes « Longueur d'un côté » et « Mesure d'un angle » (« Calculer une longueur » est pris par Thalès) ?
   Recommandation : oui.
3. Couper `57c73be1` (v4–v6 longueurs, v7–v8 angles, v0–v3 écartées) et écarter `dbd5debf` v7 ? Recommandation : oui.
4. Préparation « Le triangle rectangle » (4 q.) et « Calculer avec un quotient » (3 q.), `niveauxPreparation`
   `["4", "6"]`, erreurs prévues ajoutées à `22d947f4` v3, v4 ? Recommandation : oui.
5. Pas de « Pour aller plus loin » ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 2 points, 6 modèles de 3e et 5 de Préparation exportés et lus variation par
  variation, `question:specs` sur chacun ; découpage et composition publiés sur une seule page.
