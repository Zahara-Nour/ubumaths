# Chantier `series-6e-division` — séries « Je vérifie que j'ai compris », la division (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : après le « oui » de
  David, phase 0 du lot (13 modèles neufs) et des erreurs prévues (8 modèles repris) · **En attente de David** :
  validation 1-2 (composition) et les questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié ·
  **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Faire des parts égales : la division »**, `b4817adc-7ae3-4f6c-b9e6-04fd00c67251`, grades
  `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 4 points reliés : 6-121 (diviser un décimal par un entier < 10), 6-122 (problèmes de divisions décimales), 6-123
  (division euclidienne par un entier < 100), 6-124 (problèmes de divisions euclidiennes).
- Arbre : 6-123, 6-124 → « division euclidienne » (`52e22cd5`, Nombres et calculs › Entiers : division) ; 6-121,
  6-122 → « division » (`c1a01819`, Nombres et calculs › Décimaux : calculs).
- BO (`cycle-3/6-nombres.md`) : « division partition pour calculer la valeur d'une part et division quotition pour
  calculer le nombre de parts égales », mobilisés en résolution de problèmes, avec la division posée (euclidienne et
  décimale) dans des cas simples. Ni démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

6 modèles de 6e publiés sur les 4 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf c04b78f8 v2, « que représente ce nombre ? », un « À savoir » à choix), **aucune Méthode**.

| Point | Modèles publiés (id8)                                                         |
| ----- | ----------------------------------------------------------------------------- |
| 6-121 | 7f0fbff0 (1 var., de tête), 26aceb03 (3 : décimal, quotient décimal, arrondi) |
| 6-122 | 87cfa41b (5 var.)                                                             |
| 6-123 | c04b78f8 (3 : égalité, égalité à corriger, vocabulaire), 3c9284c5 (3, posée)  |
| 6-124 | 3f4bacc6 (6 var.)                                                             |

Hors points du chapitre : de CM2, d6415687 et dfb52584 (division décimale **posée**, diviseur à un chiffre : les
seules dans le bloc « operation », cas du programme de 6e) ; de CM1-CM2 pour la Préparation : e55366fc, b3771f79,
4b666c28, 1f2d5097, 3437286f. Écartés : voir la fin de la composition.

**Erreurs prévues** (`question:specs --file` sur l'export, numéros de variation depuis 1) : 7f0fbff0 v1 ; 26aceb03
v1-3 ; 87cfa41b v1-3 ; 3f4bacc6 v1 (cases 1, 2), v2, v3 (cases 1, 2) ; Préparation : e55366fc v1-3, b3771f79 v1-3,
1f2d5097 v1-3, 3437286f v1-3. Leurs specs ont déjà des réponses fausses étiquetées (« Erreur : … ») : à reprendre
comme `expectedErrors`. c04b78f8, 3c9284c5, d6415687, dfb52584, 4b666c28 : rien à compléter.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-division-composition.py`](questions/series-6e-division-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/TAnJCdmyDdU7R8EzE9YaA6 (capacité `db`).

| Partie                  | Groupes (rangement) · types                                                                                             | Séries | À écrire |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Division euclidienne | Division euclidienne C M A (5) · Problèmes de division euclidienne M P (6) · Bilan (10) — tous « division euclidienne » | 6      | 6        |
| 2. Division décimale    | Diviser un décimal par un entier C M A (7) · Problèmes de division décimale M P (5) · Bilan (12) — tous « division »    | 6      | 7        |
| Préparation             | La division au CM1 et au CM2 : e55366fc v2-3, b3771f79 v1, 4b666c28, 1f2d5097, 3437286f (numérotation depuis 1)         | 1      | 0        |

Ordre : euclidienne d'abord (entiers, reste), puis décimale (on continue après la virgule au lieu de garder le
reste). 12 séries + 1 de Préparation, **13 modèles à écrire** (`grades: ['6']`) : 2 cartes (division euclidienne,
diviser un décimal par un entier), 2 vrai/faux, 9 Méthodes (nombre de chiffres du quotient, vérifier une division
euclidienne, que répondre : quotient / quotient + 1 / reste, quelle division faire, continuer après la virgule,
étapes de 9,6 ÷ 4, vérifier par une multiplication, euclidienne ou décimale ?, division ou multiplication ?).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. d6415687 et dfb52584 (divisions décimales posées, CM2) dans la série Applications de 6e, `niveauxAcceptes:
["CM2"]` ? Recommandation : oui (aucune division décimale posée de 6e ; hors bilan).
3. Préparation « La division au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
4. Erreurs prévues des 8 modèles repris (4 du chapitre, 4 de la Préparation) : les compléter dans ce chantier, en
   phase 0 à part ? Recommandation : oui.
