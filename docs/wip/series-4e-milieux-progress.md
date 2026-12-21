# Chantier `series-4e-milieux` — séries « Je vérifie que j'ai compris », droite des milieux et cercle circonscrit (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés (page à cocher), validation attendue._

- **État** : inventaire fait, découpage et composition proposés sur une page unique
  (https://claude.ai/artifact/EBuGUUkqVkW5rgcwMZ29xf) · **Prochaine action** : à la validation, phase 0 du lot
  (14 neufs, 3 publiés à compléter) · **En attente de David** : validation de la page et des 4 questions ci-dessous ·
  **Pièges** : `a95aedfd` (construction) a une alerte dans la page à cocher (solution non dessinée), à voir dans
  l'aperçu · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 11 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Démontrer avec les milieux : droite des milieux et cercle circonscrit »**,
  `202454c5-e192-44c3-a71f-9e31fd5d17d6`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés : **4-033** (trois théorèmes de la droite des milieux), nœud « droite des milieux » `08368588`
  (Géométrie › Théorème de Thalès) ; **4-036** (triangle rectangle et demi-cercle), **4-037** (centre du cercle
  circonscrit d'un triangle rectangle), **4-038** (rectangles sans équerre), nœud « triangles » `892e4d01`
  (Géométrie › Figures planes).
- Seul nœud commun : « Géométrie » (racine) → deux parties, un bilan chacune.
- BO : aucune démonstration listée ; prolongements : Varignon (démonstration d'Euclide par les aires), repères
  historiques. Aucun point de pensée informatique rattaché → pas d'Algorithmes.

## Inventaire (prod, publiés, 2026-12-21)

| Série visée                  | Publiés                                                                  | Manque                    |
| ---------------------------- | ------------------------------------------------------------------------ | ------------------------- |
| Théorèmes des milieux        | `bdcc75c5` (5 var., 4-033)                                               | Cours, Méthodes, contexte |
| Cercle et triangle rectangle | `75713f0c` (3, 4-036), `f7d802ae` (3, 4-037) ; 5e `a6b11e5f`, `6827dc2a` | Cours, Méthodes           |
| Rectangle sans équerre       | `a95aedfd` (1, 4-038, construction)                                      | Méthodes, application     |

Sans erreur prévue (`question:specs`, numéros depuis 0) : `bdcc75c5` v1, v2, v3 ; `f7d802ae` v1, v2 ; `75713f0c` v2.
Toutes les specs vertes. Écartés : voir `COMPLETER`/`ECARTES` de la composition.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-milieux-composition.py`](questions/series-4e-milieux-composition.py).
Page unique : https://claude.ai/artifact/EBuGUUkqVkW5rgcwMZ29xf

| Partie                       | Groupe                       | Notion             | Types                                       |
| ---------------------------- | ---------------------------- | ------------------ | ------------------------------------------- |
| Droite des milieux           | Théorèmes des milieux        | droite des milieux | Cours · Méthodes · Applications · Problèmes |
| Droite des milieux           | —                            | droite des milieux | Bilan                                       |
| Droite des milieux           | Pour aller plus loin         | droite des milieux | Problèmes (Varignon, hors bilan)            |
| Triangle rectangle et cercle | Cercle et triangle rectangle | triangles          | Cours · Méthodes · Applications · Problèmes |
| Triangle rectangle et cercle | Rectangle sans équerre       | triangles          | Méthodes · Applications                     |
| Triangle rectangle et cercle | —                            | triangles          | Bilan                                       |

14 séries (13 du bloc, 1 de Préparation), 77 questions et 5 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 2 cartes (C1, C3), 2 Cours vrai/faux (C2, C4), 4 Méthodes (M1 à M4), 2 Applications (A1, A3),
1 Applications « corde à treize nœuds » (A4), 2 Problèmes (P1, P3), 1 « Pour aller plus loin » (V1). Bilans : 11 et 13
questions.

### Questions posées à David

1. Préparation « Milieu, cercle circonscrit et rectangle » (3 cartes de 6e et 5e, 5 questions de 6e et 5e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. Erreurs prévues des publiés de 4e repris qui n'en ont pas (`bdcc75c5` v1–v3, `f7d802ae` v1, v2, `75713f0c` v2),
   dans le même lot ? Recommandation : oui.
3. Série « Pour aller plus loin » (Varignon par la droite des milieux, 3 questions, hors bilan) en fin de partie 1 ?
   Recommandation : oui.
4. Deux parties (Droite des milieux ; Triangle rectangle et cercle), faute de nœud commun ? Recommandation : oui.

## Journal

- 2026-12-21 : chapitre retrouvé (4 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 11 en cours.
