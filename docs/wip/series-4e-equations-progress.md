# Chantier `series-4e-equations` — séries « Je vérifie que j'ai compris », équations du premier degré (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés, validation demandée._

- **État** : chapitre relevé (4 points), 31 modèles exportés et lus (15 retenus), page unique créée · **Prochaine
  action** : réponse de David → phase 0 du lot (22 modèles neufs, 9 publiés à compléter) · **En attente de David** :
  « oui » (ou corrections) sur la page et les 5 questions ci-dessous · **Pièges** : aucun · **Worktree / branche** :
  aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `4`, chapitre 10 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Trouver l'inconnue : les équations du premier degré »**,
  `3e0374bf-1041-440b-a4ff-581188f879b6`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés, sous « Équations : premier degré » (`f4d9a099`, sous « Algèbre ») : **4-024** (ax + b = c ; nœud
  « ax + b = c » `603fba3a`), **4-025** et **4-071** (ax + b = cx + d, mettre en équation ; « ax + b = cx + d »
  `3dc5bb7e`), **4-026** (conjecturer avec un algorithme ou un tableur ; sur « Équations : premier degré »).
- BO de 4e (`cycle-4/4-nombres.md`, calcul littéral) : automatismes « résoudre ax = c et x + b = c » et « tester si un
  nombre vérifie une égalité » (sans point : groupes « Équations en une étape » et « Solution d'une équation ») ; ni
  démonstration ni approfondissement ; 4-026 parle d'algorithme : une série Algorithmes.

## Inventaire (prod, publiés, 2026-12-21)

| Série visée                | Publiés                                                                          | Manque                     |
| -------------------------- | -------------------------------------------------------------------------------- | -------------------------- |
| Solution d'une équation    | `fd20acd6` (3e, 2 var., tester, erreurs prévues)                                 | Cours, choisir la solution |
| Équations en une étape     | `53b5e68d` (4), `6a60ed10` (2), `4466d293` (2), `d80e2e02` (2), tous 4-024       | Cours, Méthodes            |
| Résoudre ax + b = c        | `c81c5852` (4, erreurs), `dcf060e6` (8)                                          | Cours, Méthodes            |
| Résoudre ax + b = cx + d   | `779ee55a` (3, erreurs), `8c173562` (1)                                          | Cours, Méthodes            |
| Mettre en équation         | `5e2db3d1` (5, 4-071 : 2 choix, 3 à résoudre), `bf8a9d2d` (6, 4e et 3e, erreurs) | Cours, Méthodes            |
| Tableur, programme (4-026) | —                                                                                | tout                       |
| Préparation (5e)           | `b5fb27b0` (x + a = b), `aca32223` (ax = b), `1cd9dc60`, `d4668b2d` (traduire)   | Cours de 5e (aucun)        |

Aucun Cours ni Méthode d'équation en 4e ni en 5e ; ceux de 2de (`1474f433`, `bb72d7d0`, `70e48e00`) parlent
d'ensemble de solutions et d'équivalence. Specs vertes partout (`question:specs --template`). Sans erreur prévue sur
les variations retenues : `53b5e68d`, `6a60ed10`, `4466d293`, `d80e2e02`, `dcf060e6`, `8c173562`, `5e2db3d1` (v1, v3,
v4) ; Préparation `b5fb27b0`, `aca32223` → complétés dans le lot. Les choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-equations-composition.py`](questions/series-4e-equations-composition.py)
(`--total` : 97 questions et 5 cartes, 19 séries dont 1 de Préparation, 22 modèles à écrire).
Page unique : https://claude.ai/artifact/RhuHtGv5NiPvRsqa3kqGBH

| Partie                            | Groupe                                 | Notion                    | Types                           |
| --------------------------------- | -------------------------------------- | ------------------------- | ------------------------------- |
| Résoudre une équation             | Solution d'une équation                | Équations : premier degré | Cours · Applications            |
| Résoudre une équation             | Équations en une étape                 | ax + b = c                | Cours · Méthodes · Applications |
| Résoudre une équation             | Résoudre ax + b = c                    | ax + b = c                | Cours · Méthodes · Applications |
| Résoudre une équation             | Résoudre ax + b = cx + d               | ax + b = cx + d           | Cours · Méthodes · Applications |
| Résoudre une équation             | —                                      | Équations : premier degré | Bilan (15 q.)                   |
| Mettre en équation et conjecturer | Mettre en équation                     | ax + b = cx + d           | Cours · Méthodes · Problèmes    |
| Mettre en équation et conjecturer | Conjecturer avec le tableur            | Équations : premier degré | Applications                    |
| Mettre en équation et conjecturer | Chercher une solution par un programme | Équations : premier degré | Algorithmes (hors bilan)        |
| Mettre en équation et conjecturer | —                                      | Équations : premier degré | Bilan (9 q.)                    |

**22 modèles à écrire** (`grades: ['4']`) : 5 cartes (C1 solution, C3 une étape, C5 ax + b = c, C7 ax + b = cx + d, C9
mettre en équation), 5 vrai/faux (C2, C4, C6, C8, C10), 7 Méthodes (M1 à M7), 1 Application (A1 choisir la solution),
2 tableur (T1, T2), 2 Algorithmes (AL1, AL2). Préparation « Équations et égalités à trou de 5e » (5 questions de 5e).

### Questions posées à David

1. Deux parties (résoudre ; mettre en équation et conjecturer), bilans de 15 et 9 questions ? Recommandation : oui.
2. Reprendre `fd20acd6` (« Tester si un nombre est solution », **de 3e**, déjà rangé sous « Équations : premier
   degré », erreurs prévues) en Applications de « Solution d'une équation », avec `niveauxAcceptes: ["3"]` ? C'est
   l'automatisme du BO de 4e mot pour mot. Recommandation : oui (sinon un modèle de 4e de plus à écrire).
3. Un groupe « Équations en une étape » à part (automatismes ax = c, x + b = c ; 4 publiés de 4e en Applications) ?
   Recommandation : oui.
4. 4-026 : une série Applications au tableur (T1, T2, gardée dans le bilan) et une série Algorithmes (programme en
   pseudo-code qui essaie x = 0, 1, 2…, comme les Algorithmes de 4e ; hors bilan) ? Recommandation : oui.
5. Préparation de 5e (`niveauxPreparation: ["5"]`), et erreurs prévues des 9 publiés repris qui n'en ont pas (liste
   sur la page), dans le même lot ? Recommandation : oui.

## Journal

- 2026-12-21 : chapitre retrouvé, 4 points relevés, 31 modèles exportés et lus (15 retenus) ; erreurs prévues
  manquantes relevées ; page unique créée, validation demandée.
