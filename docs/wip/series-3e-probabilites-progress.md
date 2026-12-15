# Chantier `series-3e-probabilites` — séries « Je vérifie que j'ai compris », Probabilités (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition publiés sur une seule page · **Prochaine action** : phase 0 du
  lot (15 modèles neufs, 7 publiés à compléter) après la réponse de David · **En attente de David** : validation de
  la page et des 4 questions · **Pièges en cours** : le bloc de programme à écrire (`calcul`) n'a pas de nombre
  aléatoire · **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Simuler pour prévoir : les probabilités »**, `6ea00eac-5232-417d-8c4e-86231fa6843c`, grades `3`,
  `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :

| Point | Contenu                                                    | Nœud                                 | Notion (parent)                   |
| ----- | ---------------------------------------------------------- | ------------------------------------ | --------------------------------- |
| 3-033 | P(A ∪ B) + P(A ∩ B) = P(A) + P(B)                          | événements `bf76cfc3`                | Expériences aléatoires `ef42f135` |
| 3-034 | Simuler des expériences aléatoires indépendantes           | fréquences `fee494e2`                | Expériences aléatoires            |
| 3-035 | Stabilisation des fréquences, lien fréquence ↔ probabilité | fréquences `fee494e2`                | Expériences aléatoires            |
| 3-051 | Écrire un programme pour résoudre un problème              | Variables et instructions `506c3771` | Algorithmique (branche)           |

- BO (`cycle-4/3-donnees.md`) : prolongement « problème de l'erreur de D'Alembert ».

## Inventaire (prod, publiés, 2026-12-15)

`question:specs --template` sur chacun (tous verts ; variations depuis 0).

| Modèle     | Niv. | Var. | Point | Contenu                                      | Sans erreur prévue   |
| ---------- | ---- | ---- | ----- | -------------------------------------------- | -------------------- |
| `cd2ffd9b` | 3    | 7    | 3-033 | Relation P(A ∪ B), dans tous les sens        | v0 à v3              |
| `2c0bc696` | 3    | 4    | 3-033 | Tableau d'effectifs : et, ou, ou exclusif    | —                    |
| `bfb21166` | 3    | 4    | 3-033 | Jeux à deux épreuves                         | —                    |
| `c7928fc7` | 3    | 3    | 3-034 | Simuler deux épreuves (choix)                | — (choix)            |
| `302655b9` | 3    | 3    | 3-035 | Stabilisation des fréquences                 | v2                   |
| `6e99d291` | 3    | 5    | 3-051 | Programmes en blocs (chiffres, Syracuse…)    | — (rien d'aléatoire) |
| `d64ddd78` | 3    | 2    | 3-051 | Tortue (spirale, créneaux)                   | — (rien d'aléatoire) |
| `abd1eeb7` | 4    | 5    | 4-047 | Contraire, réunion, intersection (ensembles) | v0 à v3              |
| `b28ed4fa` | 4    | 9    | 4-049 | Deux épreuves                                | v0 à v3              |
| `e73b947f` | 4    | 5    | 4-048 | Probabilité d'un évènement                   | v0 à v3              |
| `247fddd1` | 4, 2 | 7    | 4-079 | Évènement contraire                          | v0 à v3              |
| `bb4dc318` | 4    | 3    | 4-050 | Fréquences et probabilités                   | v0                   |
| `17a469bb` | 4    | 3    | 4-051 | Fluctuation des fréquences (choix)           | —                    |
| `9507c1eb` | 6    | 1    | 6-187 | Carte : calculer une probabilité             | —                    |
| `ee4f1c09` | 6    | 1    | 6-188 | Carte : fréquence et probabilité             | —                    |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Le bloc de programme à écrire
(`calcul`) n'a pas de nombre aléatoire : la simulation se fait en lisant et complétant des programmes Scratch.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-probabilites-composition.py`](questions/series-3e-probabilites-composition.py).
Page unique : https://claude.ai/artifact/CnPm33ESjadEDRE7UA3nc8

| Partie                    | Groupe                             | Notion                    | Types                                       |
| ------------------------- | ---------------------------------- | ------------------------- | ------------------------------------------- |
| Réunion et intersection   | A ou B, A et B                     | événements                | Cours · Méthodes · Applications · Problèmes |
| Réunion et intersection   | —                                  | événements                | Bilan                                       |
| Fréquences et simulation  | Stabilisation des fréquences       | fréquences                | Cours · Méthodes · Applications             |
| Fréquences et simulation  | Simuler des épreuves indépendantes | fréquences                | Cours · Méthodes · Applications             |
| Fréquences et simulation  | —                                  | fréquences                | Bilan                                       |
| Programmer une simulation | Simuler avec un programme          | Variables et instructions | Algorithmes                                 |

13 séries du bloc + 2 de Préparation (« Calculer une probabilité », « Fréquence et probabilité », niveaux 4 et 6) :
73 items, dont 2 cartes de 6e (`--total` du script). **15 modèles à écrire** : C1–C6 (2 cartes), M1–M5, A1,
ALG1–ALG3. **7 publiés à compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Trois parties et leurs groupes, rangements ci-dessus, Algorithmes sans bilan ? Recommandation : oui.
2. Algorithmes en programmes Scratch à lire et à compléter (le bloc `calcul` n'a pas de nombre aléatoire), et l'outil
   « nombre aléatoire » du bloc à écrire noté aux outils manquants ? Recommandation : oui.
3. Erreur de D'Alembert : pas de « Pour aller plus loin », `c7928fc7` v1 la porte déjà ? Recommandation : oui.
4. Préparation en deux séries, `niveauxPreparation` `["4", "6"]`, `niveauxAcceptes` `["4"]` (`abd1eeb7`, `b28ed4fa`
   dans le bloc), erreurs prévues des publiés repris dans le lot ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé (4 points), 18 modèles exportés et lus, `question:specs` sur chacun ; découpage et
  composition publiés sur une seule page.
