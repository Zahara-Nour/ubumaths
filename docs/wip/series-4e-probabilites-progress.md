# Chantier `series-4e-probabilites` — séries « Je vérifie que j'ai compris », probabilités (4e)

## Reprendre ici

_Mis à jour le 2026-12-23 : découpage et composition validés._

- **État** : découpage et composition validés par David (28 séries, 110 questions et 10 cartes, 26 modèles à écrire)
- **Prochaine action** : écrire la phase 0 du lot (une ligne par modèle, erreurs prévues comprises), après lecture du
  § 3 de `series-chapitre-pieges.md`, puis la faire valider
- **En attente de David** : rien
- **Pièges en cours** : le bloc `calcul` n'a pas de nombre aléatoire (outil n° 125) · **Worktree / branche** : aucun (journal sur `main`)

---

Skill `series-chapitre`, niveau `4`, chapitre 14 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-23)

- Modèle de chapitre **« Calculer ses chances : les probabilités »**, `6cd052a2-227c-4c42-8364-21a46925bd2b`. Chapitres
  de classe liés : **0**.
- 8 points reliés, aucun nœud archivé :

| Point        | Contenu                                                      | Nœud                                                 |
| ------------ | ------------------------------------------------------------ | ---------------------------------------------------- |
| 4-046, 4-047 | Univers, évènement ; contraire, réunion, intersection        | événements `bf76cfc3`                                |
| 4-048, 4-079 | Probabilité d'un évènement ; évènement contraire             | probabilité simple `a96ca5c4`                        |
| 4-049        | Deux épreuves                                                | Expériences aléatoires `ef42f135` (notion)           |
| 4-050, 4-051 | Distributions des fréquences, des probabilités ; fluctuation | fréquences `fee494e2`                                |
| 4-068        | Écrire un programme simple                                   | Variables et instructions `506c3771` (Algorithmique) |

- BO (`cycle-4/4-donnees.md`) : ni démonstration, ni prolongement.

## Inventaire (prod, publiés, 2026-12-23)

`question:specs` : tous verts. Aucun Cours ni Méthode de 4e.

| Modèle     | Var. | Point | Contenu                          | Sans erreur prévue (numéros depuis 0) |
| ---------- | ---- | ----- | -------------------------------- | ------------------------------------- |
| `4d716358` | 4    | 4-046 | Décrire une expérience aléatoire | v0, v1, v2                            |
| `abd1eeb7` | 5    | 4-047 | Contraire, réunion, intersection | v0, v3                                |
| `e73b947f` | 5    | 4-048 | Probabilité d'un évènement       | —                                     |
| `247fddd1` | 7    | 4-079 | Évènement contraire              | —                                     |
| `b28ed4fa` | 9    | 4-049 | Deux épreuves                    | —                                     |
| `bb4dc318` | 3    | 4-050 | Fréquences et probabilités       | —                                     |
| `17a469bb` | 3    | 4-051 | Fluctuation des fréquences       | — (choix)                             |

`f91149f2` et `81bacf03` (4-068) : rien d'aléatoire, non repris.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-23)

Données : [`questions/series-4e-probabilites-composition.py`](questions/series-4e-probabilites-composition.py) (`--total`).
Page unique : https://claude.ai/artifact/AyH2qLbw24QnpYiD2QC43H

| Partie                    | Groupe                           | Notion                    | Types                                       |
| ------------------------- | -------------------------------- | ------------------------- | ------------------------------------------- |
| Décrire le hasard         | Univers et évènements            | événements                | Cours · Applications                        |
| Décrire le hasard         | Contraire, réunion, intersection | événements                | Cours · Méthodes · Applications · Problèmes |
| Décrire le hasard         | —                                | événements                | Bilan                                       |
| Calculer une probabilité  | Probabilité d'un évènement       | probabilité simple        | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | Évènement contraire              | probabilité simple        | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | Deux épreuves                    | Expériences aléatoires    | Cours · Méthodes · Applications · Problèmes |
| Calculer une probabilité  | —                                | Expériences aléatoires    | Bilan                                       |
| Répéter l'expérience      | Fréquences et probabilités       | fréquences                | Cours · Méthodes · Applications             |
| Répéter l'expérience      | Fluctuation des fréquences       | fréquences                | Cours · Applications                        |
| Répéter l'expérience      | —                                | fréquences                | Bilan                                       |
| Programmer une simulation | Simuler avec un programme        | Variables et instructions | Algorithmes                                 |

27 séries du bloc et 1 de Préparation. 26 modèles à écrire : 7 cartes, 7 vrai/faux, 5 Méthodes, 2 Applications,
2 Problèmes, 3 Algorithmes.

### Questions posées à David

1. Quatre parties, un bilan pour chacune des trois premières ? Recommandation : oui.
2. Programmes Scratch à compléter, à lire et à ranger, sans attendre l'outil n° 125 ? Recommandation : oui.
3. Préparation « Le hasard en 5e » (3 cartes, 5 questions), `niveauxPreparation: ["5"]` ? Recommandation : oui.
4. Erreurs prévues de `4d716358` (v0 à v2) et `abd1eeb7` (v0, v3) dans le même lot ? Recommandation : oui.

### Réponse de David (2026-12-23)

« je valide » : découpage et composition validés tels que proposés sur la page, avec les quatre recommandations
(**1.** quatre parties, un bilan pour les trois premières ; **2.** programmes Scratch à compléter, à lire et à ranger,
sans attendre l'outil n° 125 ; **3.** Préparation « Le hasard en 5e », `niveauxPreparation: ["5"]` ; **4.** erreurs
prévues de `4d716358` v0 à v2 et `abd1eeb7` v0, v3 dans le lot).

## Journal

- 2026-12-23 : chapitre retrouvé (8 points, 0 classe liée), inventaire, découpage et composition proposés.
- 2026-12-23 : découpage et composition validés par David (« je valide »), recommandations comprises.
