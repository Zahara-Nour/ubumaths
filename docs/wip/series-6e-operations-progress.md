# Chantier `series-6e-operations` — séries « Je vérifie que j'ai compris », Opérations sur les décimaux (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés (19 séries + 1 de Préparation, 14 modèles à écrire) · **Prochaine
  action** : phase 0 du lot après la réponse de David · **En attente de David** : validations 1 et 2 réunies + 3
  questions (§ Questions posées) · **Pièges en cours** : 0 chapitre de classe lié (aucune publication tant
  qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Prévoir avant de calculer : opérations sur les décimaux »**,
  `e4e551f6-c9a3-4b9c-97ac-cd47e321a602`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 6e ».
- 11 points reliés : 6-114, 6-198, 6-115, 6-116, 6-117, 6-118, 6-119, 6-120, 6-194, 6-195, 6-210.
- Arbre : 6-114 → « addition », 6-198 → « soustraction », 6-115, 6-117, 6-118, 6-120 → « multiplication » (sous
  « Décimaux : calculs ») ; 6-116 → « Décimaux : calculs » ; 6-119 → « arrondis et ordres de grandeur » (sous
  « Décimaux : numération ») ; 6-194, 6-195, 6-210 → « Préalgorithmique » (branche Algorithmique).
- BO : multiplication de deux décimaux en trois temps (aire et conversions ; décomposer, commutativité et
  associativité ; placer la virgule) et « recours systématique à un ordre de grandeur ». Ni démonstration ni
  approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

43 modèles de 6e publiés sur les 11 points, tous lus variation par variation (export dans le scratchpad) ; aucun
brouillon. Plus, hors points du chapitre : 2aae946c et 60ad8893 (6e/5e, données inutiles), et les voisins de CM2
pour la Préparation. **Aucun Cours** (sauf e3d87166 v1, un « À savoir » à choix), **aucune Méthode** (sauf
51c8a618 et 5ae38a8a, « bien posée ? »).

| Point | Modèles publiés (id8)                                                                                                                      |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 6-114 | b586bdf8, 6adcd053, 08bbf1c6, 0a93ac99, 85c1b573, e69cfdc9, 51c8a618                                                                       |
| 6-198 | 4b0b03b7, 6a16303a, 7d57fb3b, 01bdf786, 5ae38a8a, a2ba4759                                                                                 |
| 6-115 | e1b540fa, 44d352a2, 4a097db2, bac3e110, d3348c15, 7c1f54d2                                                                                 |
| 6-116 | e3d87166                                                                                                                                   |
| 6-117 | f5651c7d                                                                                                                                   |
| 6-118 | 9826af8b, 4b543657, 918598f5, ddbce820, 571ca739, 3c40e59b, 814a46a9, 33ff7000, 341cdac0, 04586513, e8db6091, 7607426e, 6268eb21, a29bf7c7 |
| 6-119 | 7deff4e0                                                                                                                                   |
| 6-120 | 7dcb0da1, 32b7a9bc                                                                                                                         |
| 6-194 | 4aa51892                                                                                                                                   |
| 6-195 | f1295102, 4cdf6959 (robot), 363058b7 (lutin)                                                                                               |
| 6-210 | befab91c                                                                                                                                   |

**Erreurs prévues** (`question:specs --file` sur l'export) : **35 des 48 modèles retenus** ont au moins une case
sans erreur prévue : 04586513 0a93ac99 0fad085e 32b7a9bc 341cdac0 3c40e59b 4643ed4a 4a097db2 4aa51892 4b0b03b7
4b543657 571ca739 6268eb21 6a16303a 6adcd053 7607426e 7c1f54d2 7d57fb3b 814a46a9 819df2a9 85c1b573 918598f5
9826af8b a2ba4759 b586bdf8 bac3e110 d3348c15 ddbce820 e1b540fa e3d87166 e8db6091 eca617ae f1295102 f5651c7d
ff3ee576. Sans case à saisie (rien à recevoir) : e69cfdc9, 01bdf786, a29bf7c7, 34bfa4b1 (opérations posées),
befab91c (programme), 51c8a618, 5ae38a8a (choix).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-operations-composition.py`](questions/series-6e-operations-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/JHe3rarEwknT8qyYSXXWCt (capacité `db`).

| Partie                       | Groupes (rangement) · types                                                                                                                                                                    | Séries | À écrire |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Additionner et soustraire | Additionner et soustraire (Décimaux : calculs) C M A · Bilan (12)                                                                                                                              | 4      | 4        |
| 2. Multiplier                | Multiplier par 0,1 ; 0,01 ; 0,001 (Décimaux : calculs) C M A · Produit de deux décimaux (multiplication) C M A · Calculer astucieusement (multiplication) M A · Bilan (16, Décimaux : calculs) | 9      | 7        |
| 3. Contrôler et résoudre     | Ordres de grandeur (arrondis et ordres de grandeur) M A · Résoudre des problèmes (multiplication) M P · Bilan (10, Nombres et calculs)                                                         | 5      | 3        |
| 4. Programmes de calcul      | Programmes de calcul (Préalgorithmique) Algorithmes, sans bilan                                                                                                                                | 1      | 0        |
| Préparation                  | Calculer avec les décimaux au CM2 : ff3ee576, eca617ae, 819df2a9 ×2, 34bfa4b1, 0fad085e, 4643ed4a                                                                                              | 1      | 0        |

20 séries, **14 modèles à écrire** (`grades: ['6']`) : 3 cartes (poser + et −, × 0,1…, produit de deux décimaux),
3 vrai/faux, 8 Méthodes (regrouper, compenser, × 0,01, étapes d'un produit, regrouper des facteurs, par quel
calcul contrôler, résultat vraisemblable ?, choisir l'opération). Écartés : robot et lutin (au ch. 6), 08bbf1c6
(doublon à 4 termes), voisins de CM2 hors Préparation.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Partie 4 « Programmes de calcul » sans bilan, robot et lutin laissés au ch. 6 ? Recommandation : oui.
3. Préparation « Calculer avec les décimaux au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
4. Erreurs prévues des 35 modèles repris : les compléter dans ce chantier, en phase 0 à part (comme au ch. 1) ?
   Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 11 points, 48 modèles exportés et lus ; composition et page publiées.
