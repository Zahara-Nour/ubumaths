# Chantier `series-6e-pourcentages` — séries « Je vérifie que j'ai compris », fractions et pourcentages (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : après la réponse de
  David, phases 0 du lot (24 modèles) et des erreurs prévues (31 modèles repris) · **En attente de David** : les 4
  questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié · **Worktree / branche** : aucun (journal sur
  `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Calculer une part : fractions et pourcentages »**, `5a022c1f-1ca8-4c19-8430-22ef04eee701`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 6e ».
- 11 points reliés : 6-105 (définition d'un pourcentage), 6-106 (écritures : virgule, fraction, mixte, %), 6-131
  (appliquer une fraction à un entier), 6-135 / 6-205 (additionner / soustraire), 6-136 (fraction × entier), 6-137
  (problèmes), 6-138 (inventer des problèmes), 6-139 (sens d'un %), 6-140 (proportion en %), 6-141 (appliquer un %).
- Arbre : « Nombres et calculs › Fractions : calculs » (`20b2daba`, 6-137, 6-138) › « fraction d'une quantité »
  (`30897b1d`, 6-131), « multiplication » (`ba8077bb`, 6-136), « addition et soustraction » (`bd15426a`, 6-135,
  6-205) ; « Proportionnalité › Pourcentages » › « définition » (`eca7dd32`, 6-105, 6-139), « calculs de
  pourcentages » (`a013145c`, 6-140, 6-141) ; 6-106 sous « Nombres et calculs › Décimaux : numération », ses modèles
  sous « forme fractionnaire » (`1756bff9`).
- BO (`cycle-3/6-nombres.md`) : additionner et soustraire avec un dénominateur multiple de l'autre (2/3 + 1/6) ;
  fraction opérateur sur un entier (le quart de 7 = 1/4 × 7) ; pourcentages « dans des cas simples » ; ni
  démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-14)

43 modèles exportés (scratchpad) et lus variation par variation : 31 de 6e sur les points, 10 de CM1-CM2, 2 de 5e.
**Aucun Cours** (sauf deux « À savoir » : ece43e92, f9e9637c v1), **aucune Méthode** de 6e. 6-138 n'a aucun modèle.

| Point        | Modèles publiés de 6e (id8, variations)                                                                         |
| ------------ | --------------------------------------------------------------------------------------------------------------- |
| 6-131        | c9c3a8a3 (2), 0be55013 (3), 8ffdbdb1 (2), 9293eb9a (2), ece43e92 (1, choix « de » = ×)                          |
| 6-136        | 378aa770 (2), 53045ec4 (1), 5af91ef2 (1)                                                                        |
| 6-135, 6-205 | 58bbee5d (3), c99be374 (2), ddf5d292 (3), 2ff6e717 (1)                                                          |
| 6-137        | 5cd25c2b (6)                                                                                                    |
| 6-105, 6-139 | 62590cd3 (1), 8fd459da (2), f9e9637c (5)                                                                        |
| 6-106        | 81a64b0a, c1a83c8f (1, doublons), 000368e1 (3), 5d7726eb (1), a2ae7206 (7), a153437d (5), c178356b (2)          |
| 6-140, 6-141 | 35754c24 (1), 5c8a6da6 (2), 0e4284e3, 625ef069, 75b46e1c, 892540a1, ab9fa42c, fc34853f (1 chacun), f2ffb9fd (3) |
| CM1-CM2      | ef1ed0ce, cf85bd1b, c257a672, 13ccf7b1, a14767bc, 1170d061 (Préparation) ; acfdddb3, 884908d3, edb7fca8         |

**Erreurs prévues** (`question:specs --file` sur l'export) : 31 modèles retenus, 39 variations sans erreur prévue
(liste `ERREURS_A_ECRIRE` du fichier de composition). Avec leurs erreurs : a153437d, a2ae7206, c178356b, f2ffb9fd,
000368e1 v1-v2, 8fd459da v1, 58bbee5d v1-v2, 0be55013 v1-v2, 5cd25c2b v4-v5, f9e9637c v3-v4, 5c8a6da6 v1.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-pourcentages-composition.py`](questions/series-6e-pourcentages-composition.py).
Page à cocher par série : https://claude.ai/artifact/3zDdnsNqAhJk88yx6c5PMb (capacité `db`).

| Partie                                     | Groupes · types (rangement)                                                                                                                                                                                                | Séries | À écrire |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Appliquer une fraction                  | Fraction d'un nombre C M A (fraction d'une quantité) · Multiplier une fraction par un entier C A (multiplication) · Bilan (11, Fractions : calculs)                                                                        | 6      | 6        |
| 2. Additionner et soustraire des fractions | Additionner et soustraire C M A (addition et soustraction) · Problèmes de fractions M P (Fractions : calculs) · Bilan (11, Fractions : calculs)                                                                            | 6      | 6        |
| 3. Les pourcentages                        | Sens d'un pourcentage C A (définition) · Virgule, fraction, pourcentage C M A (forme fractionnaire) · Appliquer un pourcentage C M A · Exprimer une proportion en pourcentage C M A (calculs de pourcentages) · Bilan (18) | 12     | 12       |
| Préparation                                | Calculer avec des fractions au CM1 et au CM2 : ef1ed0ce v1 · cf85bd1b v1 · c257a672 · 13ccf7b1 v1 · a14767bc · 1170d061 v1                                                                                                 | 1      | 0        |

25 séries, 134 questions (compte par script). **24 modèles à écrire** (`grades: ['6']`) : 7 cartes, 7 vrai/faux, 10
Méthodes (diviser d'abord, résultat non entier, même dénominateur ×2, entier − fraction, quel calcul pour un
problème, quel énoncé pour un calcul, fraction → %, décimal → %, p % de N de tête, proportion → %). Ni
Démonstrations ni Algorithmes. Écartés : doublons (81a64b0a, 000368e1 v1, f2ffb9fd v2), a2ae7206 (automatisme du
ch. 1), dénominateurs quelconques (c99be374 v2, ddf5d292 v3 : 5e), pourcentages de 5e (ade95ae4, 950cfa36),
Méthodes de 3e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 3 sous « Pourcentages » (« forme fractionnaire » est sous « Décimaux : numération », aucun
   nœud commun) ? Recommandation : oui.
3. Préparation « Calculer avec des fractions au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, et erreurs
   prévues des 31 modèles repris (39 variations) écrites dans ce chantier (phase 0 à part) ? Recommandation : oui.
4. 6-138 « Inventer des problèmes » couvert par M6 (« quel énoncé se résout par ce calcul ? », choix) ?
   Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 11 points, 43 modèles exportés et lus ; composition et page publiées.
