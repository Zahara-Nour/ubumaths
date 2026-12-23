# Chantier `series-4e-espace` — séries « Je vérifie que j'ai compris », pyramides et cônes (4e)

## Reprendre ici

_Mis à jour le 2026-12-23 : découpage et composition proposés._

- **État** : chapitre lu en prod, inventaire fait, page de composition en ligne ; rien d'écrit en base
- **Prochaine action** : après le « oui » de David, phase 0 du lot (18 modèles neufs, 4 publiés à compléter)
- **En attente de David** : validation du découpage et de la composition (4 questions ci-dessous)
- **Pièges** : bloc `patron` sans cône (patron du cône à dessiner en `figure`) ; cône plat refusé (hauteur > 0,5 × rayon)
- **Worktree** : aucun (à ouvrir au premier fichier hors `docs/`)

---

Skill `series-chapitre`, niveau `4`, chapitre 15 (le dernier) du [journal d'année](quatrieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-23)

- Modèle de chapitre **« Construire en pointe : pyramides et cônes »**, `c29f19a2-13fb-497d-b161-4f466c49135f`, `draft`.
  Chapitres de classe liés : **0**.
- 4 points reliés, aucun nœud archivé :

| Point        | Contenu                                    | Nœud                                       |
| ------------ | ------------------------------------------ | ------------------------------------------ |
| 4-027        | Reconnaître pyramide et cône de révolution | propriétés `ae67e98f` (Solides)            |
| 4-028        | Représentations des solides                | perspective cavalière `5becbd79` (Solides) |
| 4-029, 4-076 | Volume d'une pyramide, d'un cône           | pyramide et cône `9d1e864d` (Volumes)      |

- Nœud commun de la partie 1 : Solides `e567352e`.
- BO (`cycle-4/4-espace.md`) : ni démonstration ni algorithme ; prolongement : pyramide du Louvre, pyramides égyptiennes.

## Inventaire (prod, publiés, 2026-12-23)

`question:specs` : tous verts. Aucun Cours (hors choix de formule) ni Méthode de 4e. Numéros de variation depuis 0.

| Modèle     | Var. | Point | Contenu                                                                  | Sans erreur prévue |
| ---------- | ---- | ----- | ------------------------------------------------------------------------ | ------------------ |
| `0ea43bcd` | 5    | 4-027 | Reconnaître une pyramide, un cône                                        | v3 (3 cases)       |
| `235df57a` | 6    | 4-028 | Passer d'une représentation à l'autre                                    | v4, v5 (2 cases)   |
| `6a770d04` | 8    | 4-029 | Volume d'une pyramide                                                    | v2, v4, v5         |
| `35002b15` | 7    | 4-076 | Volume d'un cône                                                         | v2, v4             |
| `58f04074` | 7    | 4-034 | Pythagore dans un solide ; v5 cône, v6 pyramide, réservées à ce chapitre | —                  |

## Découpage et composition (validations 1 et 2, proposés le 2026-12-23)

Données : [`questions/series-4e-espace-composition.py`](questions/series-4e-espace-composition.py) (`--total`).
Page unique : https://claude.ai/artifact/N8oHweF5WrUswHGFxdRSkK

| Partie                     | Groupe                | Notion                | Types                                       |
| -------------------------- | --------------------- | --------------------- | ------------------------------------------- |
| Reconnaître et représenter | Pyramide et cône      | propriétés            | Cours · Applications                        |
| Reconnaître et représenter | Dessins et patrons    | perspective cavalière | Cours · Méthodes · Applications             |
| Reconnaître et représenter | —                     | Solides               | Bilan (8)                                   |
| Calculer un volume         | Volume d'une pyramide | pyramide et cône      | Cours · Méthodes · Applications · Problèmes |
| Calculer un volume         | Volume d'un cône      | pyramide et cône      | Cours · Méthodes · Applications · Problèmes |
| Calculer un volume         | —                     | pyramide et cône      | Bilan (13)                                  |

15 séries du bloc et 1 de Préparation, 84 questions et 10 cartes. 18 modèles à écrire : 6 cartes, 4 vrai/faux,
3 Méthodes, 3 Applications, 2 Problèmes.

### Questions posées à David

1. Deux parties, un bilan chacune ? Recommandation : oui.
2. Pythagore dans la pyramide et le cône rangé dans les Problèmes de volume, sans groupe à part ? Recommandation : oui.
3. Préparation « Solides, aire du disque et volumes de 5e » (4 cartes, 5 questions), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
4. Erreurs prévues de `0ea43bcd` v3, `235df57a` v4 v5, `6a770d04` v2 v4 v5, `35002b15` v2 v4 dans le même lot ?
   Recommandation : oui.

## Journal

- 2026-12-23 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés.
