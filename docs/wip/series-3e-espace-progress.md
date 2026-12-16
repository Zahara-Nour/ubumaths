# Chantier `series-3e-espace` — séries « Je vérifie que j'ai compris », Sphère et sections (3e)

## Reprendre ici

_Mis à jour le 2026-12-16 : découpage et composition proposés._

- **État** : découpage et composition publiés sur une page (validations 1 et 2) · **Prochaine action** : phase 0 du lot
  (21 modèles neufs, 7 publiés à compléter) après la réponse de David · **En attente de David** : les 5 questions de la
  page · **Pièges en cours** : aucun · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Couper un solide : la sphère et les sections »**, `6bb6a024-982b-4a1d-9e96-0790bbdb29e3`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :

| Point | Contenu                                                              | Nœud                       | Notion (parent)    |
| ----- | -------------------------------------------------------------------- | -------------------------- | ------------------ |
| 3-018 | Définir la boule et la sphère                                        | propriétés `ae67e98f`      | Solides `e567352e` |
| 3-019 | Définir les grands cercles et le diamètre d'une sphère               | propriétés `ae67e98f`      | Solides            |
| 3-020 | Sections de pavé (∥ face), de cylindre (∥ ou ⊥ à l'axe), d'une boule | sections planes `79a5ec75` | Solides            |
| 3-021 | Volume d'une boule de rayon donné                                    | boule `17e866a3`           | Volumes `773d6f5c` |

- BO (`cycle-4/3-espace.md`) : prolongements historiques (Archimède, 2/3 du cylindre ; les cinq polyèdres réguliers).
  Les automatismes de la rubrique (reconnaître les solides, volumes de pyramide et de cône, patrons) ne sont pas des
  points du chapitre.

## Inventaire (prod, publiés, 2026-12-16)

Export dans le scratchpad (`export-question-templates.ts`), variations depuis 0.

| Modèle     | Niv. | Var. | Point | Contenu                                                    | Sans erreur prévue (cases) |
| ---------- | ---- | ---- | ----- | ---------------------------------------------------------- | -------------------------- |
| `6bcb3535` | 3    | 2    | 3-018 | Boule ou sphère ? (position de M ; définition) — choix     | — (choix)                  |
| `cd756e21` | 3    | 3    | 3-019 | Diamètre ↔ rayon ; rayon d'un grand cercle ; Terre (choix) | v0, v1                     |
| `7bb95104` | 3    | 5    | 3-020 | Sections : pavé, cylindre ⊥ et ∥ (choix) ; boule (cases)   | v3                         |
| `87f79961` | 3    | 6    | 3-021 | Volume d'une boule (exact, arrondi, diamètre, demi, boîte) | v0 à v4                    |
| `0761124d` | 5    | 4    | 5-050 | Volume d'un cube ou d'un pavé                              | v1 (Préparation)           |
| `47971d3d` | 5    | 3    | 5-053 | Volume d'un cylindre, valeur exacte                        | v0, v1 (Préparation)       |
| `6a770d04` | 4    | 8    | 4-029 | Volume d'une pyramide                                      | v1, v3 (Préparation)       |
| `35002b15` | 4    | 7    | 4-076 | Volume d'un cône                                           | v1, v3 (Préparation)       |
| `22d947f4` | 4    | 11   | —     | Calculer une longueur avec Pythagore                       | — (v0 choix ; v3, v4 ok)   |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Sphère de Tle spé (équation)
hors de portée.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-16)

Données : [`questions/series-3e-espace-composition.py`](questions/series-3e-espace-composition.py).
Page unique : https://claude.ai/artifact/9oLxLah26NcM3bo377qMV3

| Partie                    | Groupe                          | Notion          | Types                                       |
| ------------------------- | ------------------------------- | --------------- | ------------------------------------------- |
| Sphère, boule et sections | Sphère et boule                 | propriétés      | Cours · Applications                        |
| Sphère, boule et sections | Sections du pavé et du cylindre | sections planes | Cours · Méthodes · Applications             |
| Sphère, boule et sections | Section d'une boule             | sections planes | Cours · Méthodes · Applications · Problèmes |
| Sphère, boule et sections | —                               | Solides         | Bilan (13 q.)                               |
| Volume d'une boule        | Volume d'une boule              | boule           | Cours · Méthodes · Applications · Problèmes |
| Volume d'une boule        | —                               | boule           | Bilan (7 q.)                                |

15 séries du bloc + 2 de Préparation (« Volumes du collège », « Pythagore pour une longueur », niveaux 4 et 5) :
69 questions, cartes comptées 0 (`--total` du script). **21 modèles à écrire** : C1–C8 (4 cartes), M1–M4, A1–A5,
P1–P4. **7 publiés à compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Deux parties et leurs groupes, rangements ci-dessus (bilan de la partie 1 sous « Solides ») ? Recommandation : oui.
2. Pas de Méthodes pour « Sphère et boule », pas de Problèmes pour les sections du pavé et du cylindre ?
   Recommandation : oui.
3. P1 (rayon d'un parallèle de la Terre) se sert du cosinus du chapitre 11 : le garder ? Recommandation : oui.
4. Pas de « Pour aller plus loin » (Archimède déjà dans `87f79961` v5 et la carte C7) ? Recommandation : oui.
5. Préparation en deux séries, `niveauxPreparation` `["4", "5"]`, `niveauxAcceptes` vide, erreurs prévues des publiés
   repris dans le lot ? Recommandation : oui.

## Journal

- 2026-12-16 : chapitre retrouvé (4 points), 10 modèles exportés et lus ; découpage et composition publiés sur une
  seule page.
