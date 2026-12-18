# Chantier `series-4e-relatifs` — séries « Je vérifie que j'ai compris », Relatifs (4e)

## Reprendre ici

_Mis à jour le 2026-12-18._

- **État** : découpage et composition proposés sur une seule page (artefact ci-dessous) · **Prochaine action** :
  après le « oui » de David, phase 0 du lot (14 modèles neufs + erreurs prévues de 9 publiés) · **En attente de
  David** : validation du découpage, de la composition et des 4 questions · **Pièges en cours** : modèle de
  chapitre en `draft`, 0 chapitre de classe lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Prévoir le signe : multiplier et diviser les relatifs »**,
  `d309350c-7716-4447-9b15-158a947ef82e`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **4-082** (somme des opposés, « sommes »), **4-001** (multiplier, « produit »), **4-002** (diviser,
  « quotient »), **4-003** (enchaînement, notion « Relatifs : calculs » `d56d6f94`), **4-004** et **4-073**
  (vocabulaire, « écriture d'une expression » `e1e716d6`, sous « Entiers : priorités opératoires »), **4-065**
  (conditions simples, « instructions conditionnelles » `195147df`, branche « Algorithmique »).
- BO : « grâce à la distributivité, dans le cas où les deux facteurs sont négatifs » → une démonstration. Aucun
  prolongement → pas de « Pour aller plus loin ».

## Inventaire (prod, publiés, 2026-12-18)

13 modèles de 4e : 4-001 → `2da974f7`, `ace89247`, `4bee24f9` ; 4-002 → `995bd551`, `4d13f5d6`, `4b07cd65` ;
4-003 → `74a31e06`, `aa8d6e3b` (deux « signe d'un produit », aucun calcul d'enchaînement) ; 4-004 → `25c02016` ;
4-073 → `78feafed` ; 4-082 → `92be516e` ; 4-065 → `6c9c9649`, `c3db6174`. Sans point : `5d515eb1` (une seule
opération). 4-066 (`8b6f9e98`, `81ab97a2`) : chapitre 7. **Aucun Cours, aucune Méthode, aucun calcul
d'enchaînement avec des relatifs, aucun problème.** Aucun modèle de calcul n'a d'erreur prévue. Modèles de 5e
(sommes, différences, priorités) lus pour la Préparation ; aucun Cours de 5e (chapitres de 5e pas encore faits).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-4e-relatifs-composition.py`](questions/series-4e-relatifs-composition.py).
Page unique : https://claude.ai/artifact/MD3LEKKYjCcebYJ3EmywEk (découpage et composition en tête, puis les 18
modèles publiés retenus).

| Partie                | Groupe                   | Notion                       | Types                                            |
| --------------------- | ------------------------ | ---------------------------- | ------------------------------------------------ |
| Multiplier et diviser | Multiplier               | produit                      | Cours · Méthodes · Démonstrations · Applications |
| Multiplier et diviser | Diviser                  | quotient                     | Cours · Applications                             |
| Multiplier et diviser | Somme de deux opposés    | sommes                       | Cours · Applications                             |
| Multiplier et diviser | Tester un signe          | instructions conditionnelles | Algorithmes                                      |
| Multiplier et diviser | —                        | Relatifs : calculs           | Bilan                                            |
| Enchaîner des calculs | Enchaîner des opérations | Relatifs : calculs           | Cours · Méthodes · Applications · Problèmes      |
| Enchaîner des calculs | Lire et écrire un calcul | écriture d'une expression    | Cours · Méthodes · Applications                  |
| Enchaîner des calculs | —                        | Nombres et calculs           | Bilan                                            |

20 séries (18 du bloc, 2 de Préparation), 97 questions et 2 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 2 cartes, 5 Cours, 3 Méthodes, 1 Démonstration, 1 Algorithme, 1 Application, 1 Problème.
Bilans : 13 et 11 questions, sans D1 ni Algorithmes.

### Questions posées à David

1. Démonstration D1 (« pourquoi (−3) × (−4) = 12 », étapes à ranger, par la distributivité) : la faire ?
   Recommandation : oui, c'est le seul raisonnement que le BO demande ici.
2. Préparation : deux séries de 5e (« Additionner et soustraire des relatifs », 6 q. ; « Priorités opératoires »,
   2 q.), `niveauxPreparation: ["5"]` ? Recommandation : oui.
3. Erreurs prévues des 5 modèles de 5e de la Préparation, dans le même lot ? Recommandation : oui.
4. `5d515eb1` (traduire une phrase à une seule opération, sans point) écarté ? Recommandation : oui.
