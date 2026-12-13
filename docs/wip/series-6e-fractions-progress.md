# Chantier `series-6e-fractions` — séries « Je vérifie que j'ai compris », les fractions (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : après le « oui »
  de David, phase 0 du lot (20 modèles neufs) et des erreurs prévues (12 modèles repris) · **En attente de
  David** : validations 1 et 2, et les questions 2 à 5 ci-dessous · **Pièges en cours** : 0 chapitre de classe
  lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer ce qui ne tombe pas juste : les fractions »**, `7ee146b4-a51b-4436-8032-e03871d7ac9d`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 12 points reliés : 6-112 (arrondi de nombres non décimaux), 6-125 (fraction ↔ division), 6-126 (définition du
  quotient), 6-127 (égalités à trous multiplicatives), 6-128 (placer sur une demi-droite), 6-129 (graduer un
  segment), 6-130 (entier, décimal, non décimal), 6-132 (égalités de fractions), 6-133 (comparer), 6-203
  (encadrer), 6-134 (ordonner des fractions), 6-204 (ordonner des nombres mixtes).
- Arbre : 6-125, 6-126, 6-127 → « définition » (`b8bf2b58`) ; 6-128, 6-129 → « droite graduée » (`dca13a87`) ;
  6-130 → « forme décimale » (`7f7ee0a5`) ; 6-132 → « égalité de fractions » (`25eb2be0`) ; 6-133, 6-134, 6-203,
  6-204 → « ordre » (`de32728f`) ; tous sous « Fractions : sens et écritures » (`df0b929e`). 6-112 → « arrondis et
  ordres de grandeur » (`883b5c2e`, Décimaux : numération).
- BO (`cycle-3/6-nombres.md`) : en 6e la fraction prend le sens de **quotient** (3/4, c'est aussi le quart de 3),
  mobilisé en résolution de problèmes ; égalités à trous qui préfigurent a × x = b. Ni démonstration, ni
  algorithme, ni approfondissement (les « prolongements » historiques ne sont pas des points).

## Inventaire (prod, publiés, 2026-12-13)

22 modèles de 6e publiés sur 11 des 12 points, lus variation par variation (export dans le scratchpad).
**Aucun Cours, aucune Méthode, rien sur 6-129** (graduer un segment).

| Point | Modèles publiés (id8)                                                |
| ----- | -------------------------------------------------------------------- |
| 6-112 | 36991abb (4 var. : a/3, a/9, π, calculatrice)                        |
| 6-125 | 93147367 (3), ab257a42 (1)                                           |
| 6-126 | 6fdcdda1 (4), 3e683a73 (2)                                           |
| 6-127 | c415d81d (4)                                                         |
| 6-128 | 0a21fe2f (3), 5f9ba34d (2)                                           |
| 6-129 | —                                                                    |
| 6-130 | 5077e030 (3)                                                         |
| 6-132 | 5aa1d44c (6), 635bbc32 (4), c6fe3cbf (4), d568cedb (4), eae76a51 (2) |
| 6-133 | afebbb91 (3), 6818662d (3), 259a0b26 (1), 228b1620 (1), 727794bb (2) |
| 6-203 | 7ff1ac44 (3)                                                         |
| 6-134 | 83c835bb (5)                                                         |
| 6-204 | c360d588 (3)                                                         |

De CM2, pour la Préparation : 46b9aa11, de02429a, 0d011693, dd7db98e. Écartés : fin de la composition.

**Erreurs prévues manquantes** (`question:specs --file`, numéros de variation depuis 1), modèles retenus :
6fdcdda1 v1-2 ; c415d81d v1-2 ; 93147367 v1 ; ab257a42 v1 ; 5aa1d44c v1-4 ; c6fe3cbf v1-4 ; eae76a51 v2 (case 2) ;
7ff1ac44 v1-3 (cases 1, 2) ; Préparation : 46b9aa11 v1-3, de02429a v1-2, 0d011693 v1-4, dd7db98e v1. **12 modèles à
compléter**. Les autres retenus (placements, choix, rangements, 36991abb) : rien à compléter.

**Ergonomie relevée** (page à cocher) : 0a21fe2f a des tirages à 30 graduations (7 à 11 px entre deux graduations sur
téléphone), 5f9ba34d à 19 px. Défaut des modèles publiés, hors de ce chantier : à inscrire au registre des écarts.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-fractions-composition.py`](questions/series-6e-fractions-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/4tJP97WcvyoFqw87QRbxvQ (capacité `db`).

| Partie                      | Groupes (rangement) · types                                                                                                                                                                                                                      | Séries | À écrire |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. La fraction, un quotient | Fraction et division (définition) C M A P (3 · 2 · 9 · 2) · Entier, décimal ou non décimal (forme décimale) C M A (3 · 2 · 5) · Fractions sur une demi-droite (droite graduée) C M A (2 · 1 · 6) · Bilan (17, « Fractions : sens et écritures ») | 11     | 13       |
| 2. Comparer des fractions   | Égalités de fractions (égalité de fractions) C M A (3 · 1 · 6) · Comparer des fractions (ordre) C M A (3 · 2 · 7) · Encadrer et ranger (ordre) M A (2 · 7) · Bilan (15, « Fractions : sens et écritures »)                                       | 9      | 7        |
| Préparation                 | Les fractions au CM2 : 46b9aa11 v1, v3 ; de02429a v1 ; 0d011693 v1, v4 ; dd7db98e (6 questions)                                                                                                                                                  | 1      | 0        |

20 séries + 1 de Préparation, **104 questions** (calculées par script), **20 modèles à écrire** (`grades: ['6']`) :
4 cartes (fraction quotient, entier/décimal/non décimal, fractions égales, comparer), 5 vrai/faux, 9 Méthodes,
1 problème de partage (sens quotient, 6-125), 1 application « graduer un segment » (6-129). Tous les groupes ont
un nom de groupe (les nœuds s'affichent en minuscule). « Entier, décimal ou non décimal » emprunte 36991abb, rangé
sous les arrondis (6-112) ; sa variation π est écartée (π arrive au ch. 10).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les fractions au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 12 modèles repris (8 du chapitre, 4 de la Préparation) : les compléter dans ce chantier, en
   phase 0 à part ? Recommandation : oui.
4. 635bbc32 et d568cedb (égalités de fractions) écartés comme doublons de 5aa1d44c et c6fe3cbf ? Recommandation :
   oui.
5. Graduations trop serrées de 0a21fe2f et 5f9ba34d : inscrire un écart au registre (hors chantier) ?
   Recommandation : oui.
