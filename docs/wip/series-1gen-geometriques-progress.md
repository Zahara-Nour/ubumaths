# Chantier `series-1gen-geometriques` — séries « Je vérifie que j'ai compris », les suites géométriques (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-16, découpage et composition proposés._

- **État** : inventaire fait (81 modèles exportés, 46 retenus, specs et tirages verts) ; découpage et composition
  proposés, page à cocher par série : https://claude.ai/artifact/75oDeLFni2TKtkU2b4ArNe (capacité `db`) ·
  **Prochaine action** : après le « oui », phases 0 du lot (8 neufs) et des erreurs prévues (15 publiés) ·
  **En attente de David** : les 4 questions ci-dessous · **Pièges** : modèle de chapitre en brouillon, lié à 0
  chapitre de classe ; titres de groupes déjà pris au ch. 1 → partie courte dans les titres · **Worktree** : aucun
  (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Évoluer au même taux : les suites géométriques »**, `c26b9e6b-1987-47a0-bb5f-8656d2a41e23`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 12 points reliés. Arbre : Suites (bfe69202) › Suites géométriques (c90700c5) : 030, 039, 057 ; › définition
  (4ed9009f) : 028 ; › terme général (c89e6615) : 029 ; Suites › Généralités sur les suites › représentation graphique
  (320aaed2) : 031, 041, 058 ; Suites › Modèles d'évolution (2e8fffa8) › seuil (a751dbea) : 044, 061 ; Fonctions ›
  Fonction exponentielle › croissance et décroissance exponentielles (9e567f65) : 038, 056.
- BO (`1_GEN.md`, « Variation exponentielle », partie discrète) : suites géométriques **à termes strictement
  positifs** (récurrence, terme de rang n, sens de variation, représentation) ; ni démonstration ni algorithme ; seuil
  par le calcul (termes successifs, pas de logarithme) ou avec un outil numérique (tableur). Notation u(n) avant u_n.
  Situations : élimination d'une substance, Sierpinski, intérêts composés, emprunt, dette, Malthus, rumeur, R0.
- Chapitre voisin : `1_SPE-suites.json` (partie géométrique de 1re spé), et le ch. 1 de 1re G (variation linéaire),
  dont on garde la structure (suites, représentation, modéliser + seuil).

## Inventaire (prod, publiés, 2026-12-16)

81 candidats exportés (1re G, 1re spé, 1re techno, Tle techno, 2de) et lus variation par variation (scratchpad) ;
46 retenus, `question:specs` sur chacun : specs et tirages tous verts.

**Erreurs prévues absentes** (15 modèles retenus, variations retenues, à compléter dans le lot) : 0b5c3db6 (v1 à v4),
1a82af47 (v3), 27d77564 (v1, v2), 5394f049 (v1, v2), 727fb88a (v1), 7314d829 (v1 à v3), 92120570 (v2), aeb1389d
(v3, v4), b6753dff (v1, v2), c4887e49 (v1 à v3), cf51cb93 (v1), e0f3ac2f (v1, v2), e8f08a19 (v1 cases 1 et 2, v2,
v5, v6), f15045ec (v1, v2), fc921674 (v1).

Manquent : les Méthodes (raison, terme de rang donné, arithmétique ou géométrique, seuil en étapes), le Cours de la
représentation graphique, un vrai/faux de la croissance exponentielle, un seuil nu par les termes successifs, un
problème sur les situations du BO (Sierpinski, rumeur, R0).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-16)

Données : [`questions/series-1gen-geometriques-composition.py`](questions/series-1gen-geometriques-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/75oDeLFni2TKtkU2b4ArNe (capacité `db`).

| Partie                                    | Groupes · types (questions)                                                                                                                                            | Séries | À écrire |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Suites géométriques                    | Définition et sens de variation C (7 + carte) M (6) A (10) · Terme de rang n C (4 + carte) M (3) A (11) · Représentation graphique des termes C (3) A (8) · Bilan (18) | 9      | 3        |
| 2. Modéliser une croissance exponentielle | Reconnaître et modéliser C (6 + carte) M (6) P (11) · Seuil M (3) A (6) P (4) · Bilan (16)                                                                             | 7      | 5        |
| Préparation                               | Évolutions en pourcentage : c42c5055 (carte) · ab45b11e ×2 · c4372fd8 ×2 · 8b59ca4b ×2 · 8f3f3640 · 36abc642 (2de)                                                     | 1      | 0        |

17 séries, 130 questions (script de la composition ; 4 cartes non comptées). **8 modèles à écrire** (`grades:
['1_GEN']`) : M1 trouver la raison, quel calcul ; M2 terme de rang donné, quel calcul ; C1 représentation graphique
d'une suite géométrique ; C2 croissance exponentielle vrai/faux ; M3 arithmétique ou géométrique, quelle raison ;
P1 motifs, rumeur et épidémie ; M4 seuil d'une suite géométrique (étapes) ; A1 seuil par les termes successifs.

Titres : les groupes du ch. 1 portent les mêmes noms (« Définition et sens de variation », « Seuil »…) → titre
`1ère G · <partie courte> · <groupe> · <type>`, parties courtes « Géométriques » et « Croissance exponentielle ».

Rangement : Définition et sens de variation → Suites géométriques ; Terme de rang n → terme général ; Représentation
→ représentation graphique ; bilan 1 → Suites (nœud commun, lu en base). Reconnaître et modéliser → Modèles
d'évolution (proposé, question 4 : son nœud naturel, croissance et décroissance exponentielles, est sous Fonctions et
n'a aucun ancêtre commun avec seuil) ; Seuil → seuil ; bilan 2 → Modèles d'évolution.

Écartés : exponentielle e^(kt) (1re spé) ; fonctions a^x, ordres de grandeur, taux moyen (ch. 6) ; sommes de termes ;
démonstrations et algorithmes ; raisons négatives ; seuil par le logarithme ; doublons de 1re spé.

### Questions posées à David (2026-12-16)

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `T_TECHNO`, `2` ; Préparation `niveauxPreparation: ["2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 15 modèles publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Reconnaître et modéliser » rangé sous « Modèles d'évolution » (comme au ch. 1), pour que le bilan 2 ait une
   notion ? Recommandation : oui.

## Journal

- 2026-12-16 : chapitre retrouvé (12 points, 0 série, 0 chapitre lié) ; 81 modèles exportés et lus, 46 retenus, specs
  vertes ; composition et page à cocher publiées.
