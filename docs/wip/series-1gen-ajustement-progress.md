# Chantier `series-1gen-ajustement` — séries « Je vérifie que j'ai compris », l'ajustement affine (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (page à cocher publiée) · **Prochaine action** :
  phases 0 du lot (9 modèles neufs) et des erreurs prévues (9 publiés + énoncé de `ffabe2ce`) · **En attente de
  David** : les quatre questions ci-dessous · **Pièges** : `ffabe2ce` (Tle comp.) n'affiche pas l'année (V307) ·
  **Worktree** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Prévoir à partir de données : l'ajustement affine »**, `d2bf309e-47fa-4bb4-a7b5-f1a09ba978f5`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 9 points reliés : 001 (Tableaux croisés), 006 (Représenter des données), 002 (nuage de points), 004, 008 (point
  moyen), 003, 005, 007, 045 (ajustement affine). Arbre : Statistiques (e00fbb8a) › Tableaux croisés (6924738e) ›
  tableau croisé d'effectifs (20901f3c), › fréquences marginales et conditionnelles (794d04f6) ; Statistiques ›
  Représenter des données (d5f49f81) ; Statistiques › Statistique à deux variables (492d0ee4) › nuage de points
  (e3b66731), point moyen (18fac696), ajustement affine (61aaeaa9).
- BO (`1_GEN.md`, « Analyse de l'information chiffrée ») : ni démonstration ni algorithme ; deux caractères
  qualitatifs (tableau croisé, diagrammes) puis deux caractères quantitatifs (nuage, point moyen, ajustement affine,
  interpolation, extrapolation) ; tableur ; « au jugé, droite de Mayer, moindres carrés, mais aucune connaissance
  théorique n'est attendue ».
- Chapitre voisin déjà fait : `T_COMP-ajustement.json` (Tle comp.), dont on reprend les Cours et Méthodes sans théorie.

## Inventaire (prod, publiés, 2026-12-15)

Chaque point a au moins un modèle publié `1_GEN` (10 modèles). 40 candidats exportés et lus variation par variation
(scratchpad) ; specs et tirages tous verts (`question:specs --template`).

**Erreurs prévues absentes** (9 modèles retenus, à compléter dans le lot) : 2405ca31 (v1 à v3, 4 cases), 3fec6b41
(v1, v2, v6), 62105594, 89e928a4, 9852d62c (v1, v2), 9bedbaf4 (v1, v4), b6ab5599, eb0dcd85, ed96107e.

**Défaut relevé** : `ffabe2ce` « Problème : extrapoler avec un ajustement affine » (Tle comp., publié) écrit `${Y}$`
au lieu de `{{Y}}` : l'élève lit « Estime le loyer moyen en $Y$ ». Écart **V307** ; proposé : le corriger dans le lot.

Manquent : les Cours du tableau croisé, des fréquences et de la comparaison de deux groupes ; un Cours d'ajustement
sans théorie ; la Méthode de Mayer ; un problème de comparaison par tableau croisé et un problème « ajuster puis
prévoir » dans les contextes du BO.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-ajustement-composition.py`](questions/series-1gen-ajustement-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/DdefkkjqewNE93Wh1zxSMk (capacité `db`).

| Partie                          | Groupes · types (questions)                                                                                                                                                               | Séries | À écrire |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Deux caractères qualitatifs  | Tableau croisé d'effectifs C (4) A (9) · Fréquences marginales et conditionnelles C (3) M (6) A (4) · Comparer deux groupes C (3) A (5) P (4) · Tableur A (4) · Bilan (17)                | 10     | 5        |
| 2. Deux caractères quantitatifs | Nuage de points C (3 + carte) A (4) · Point moyen C (2 + carte) A (5) · Ajustement affine C (3 + carte) M (2) A (7) · Interpoler, extrapoler C (3 + carte) M (2) A (3) P (7) · Bilan (14) | 12     | 4        |
| Préparation                     | Proportions et moyennes : 45a3c8bd (carte) · 526af634 · 5b3bef9f ×2 · d751d7b3 · 8a679d73 · c2497d96                                                                                      | 1      | 0        |

23 séries, 120 questions (script de la composition ; 5 cartes non comptées). **9 modèles à écrire** (`grades:
['1_GEN']`) : C1 tableau croisé vrai/faux, C2 fréquence marginale ou conditionnelle, M1 quelle fréquence pour
comparer, C3 comparer deux groupes vrai/faux, P1 comparer deux groupes par un tableau croisé, C4 carte « ajuster un
nuage par une droite », C5 ajustement affine vrai/faux, M2 droite de Mayer (étapes), P2 ajuster par Mayer puis
prévoir.

Rangement : chaque série a la notion de son groupe ; « Comparer deux groupes » → Tableaux croisés ; « Tableur » →
Représenter des données ; « Interpoler, extrapoler » → ajustement affine (nom de groupe) ; bilans : Statistiques,
Statistique à deux variables.

Écartés : la droite des moindres carrés et sa formule (BO : aucune théorie), corrélation et changement de variable
(Tle), `387e71e4` v3 (ln), les programmes Python de 2de, les diagrammes à un seul caractère (cycle 3, 5e).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `2`, `4`, `1_TECHNO`, et **`T_COMP`** (une année _postérieure_ : cartes du nuage, du point
   moyen, de l'interpolation, `a625b2ba`, `387e71e4`, `ffabe2ce`, au contenu identique au BO de 1re G) ; Préparation
   `niveauxPreparation: ["2", "4"]` ? Recommandation : oui.
3. Erreurs prévues des 9 modèles publiés repris, et l'énoncé de `ffabe2ce` (V307) : dans ce chantier, avec une
   phase 0 à part ? Recommandation : oui.
4. « Tableur » en série à part (4 questions, `2e898e54`), ou ses questions dans les Applications du tableau croisé ?
   Recommandation : à part (capacité du BO à elle seule, rangée sous un autre nœud).

## Journal

- 2026-12-15 : chapitre retrouvé, 9 points, 40 modèles exportés et lus ; défaut de `ffabe2ce` inscrit (V307) ;
  composition et page publiées.
