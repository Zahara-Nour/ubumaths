# Chantier `series-5e-equations` — séries « Je vérifie que j'ai compris », Équations (5e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés._

- **État** : inventaire fait ; découpage et composition proposés sur une seule page (validations 1 et 2) ·
  **Prochaine action** : selon la réponse de David, phase 0 du lot (15 modèles neufs, erreurs prévues de 6 publiés) ·
  **En attente de David** : « oui » sur la composition et les 4 questions ci-dessous · **Pièges** : aucun encore ·
  **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 13 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Trouver le nombre inconnu : les équations »**, `808c66f8-4726-4552-a0a8-7cd0a8d17ab6`, grades
  `5`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 5 points reliés, tous sur la notion « Équations : premier degré » (`f4d9a099`, sous « Algèbre ») : **5-043** (lettre
  inconnue), **5-044** (modéliser x + b = c), **5-125** (modéliser ax = c), **5-045** (résoudre x + b = c), **5-126**
  (résoudre ax = c). Sous-notions de la notion : « ax = b » (`78b687d6`), « ax + b = c » (`603fba3a`), « mettre en
  équation » (`d77439a1`), « ax + b = cx + d » (`3dc5bb7e`), sans point de 5e ; un modèle peut s'y ranger avec un
  point de la notion.
- BO (`cycle-4/5-nombres.md`) : ni démonstration ni algorithme pour ce chapitre (le point « conjectures avec un
  algorithme ou un tableur » est au ch. 11) ; prolongement culturel : Al Khwarizmi, « al-jabr » et « al-hatt ».

## Inventaire (prod, publiés, 2026-12-21)

| Groupe visé          | 5e (publiés)                                                                                                    | Autres niveaux utiles                            |
| -------------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| Inconnue et solution | — (5-043 sans modèle) ; 462cc934 (méthode « tester une égalité », ch. 11)                                       | —                                                |
| Résoudre x + b = c   | b5fb27b0 (4, erreurs), 07de8610 (doublon), 2c695c23, 60274461, 91d67722, 8ad66c77 (fractions) ; à trou relatifs | —                                                |
| Résoudre ax = c      | aca32223 (2, erreurs), 1a6ff542 (x ÷ a), 59ac62a2 et 6 autres « multiplication à trou » décimales               | 1863c349 (6e, méthode facteur manquant)          |
| Mettre en équation   | 1cd9dc60 (5-044, choix), d4668b2d (5-125, choix)                                                                | —                                                |
| Préparation          | —                                                                                                               | 6661b9ae (CM2), 818d5e6b (CM2, 6), 9e0a8c36 (6e) |

**Aucun Cours ni Méthode de 5e** sur les équations. Les modèles de 4e (cartes, vrai/faux, méthodes en une étape) sont
d'un niveau postérieur et parlent de −ax = c. Specs vertes partout (`question:specs --template`, 24 modèles). **Sans
erreur prévue** parmi les retenus : 2c695c23, 60274461, 91d67722, 8ad66c77, 1a6ff542, 59ac62a2. Sans point (écartés) :
a73f55ba, c0c8920a, 3af94d7d.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-equations-composition.py`](questions/series-5e-equations-composition.py) (totaux par
script : **14 séries typées + 1 de Préparation, 58 questions + 4 cartes** dans le bloc, Préparation 5 items, **15 modèles
à écrire**). Page à cocher : https://claude.ai/artifact/V74ZjRC85jJUEyf8eDCW89.

| Partie                   | Groupes (rangement) · types                                                                                                                              | Séries |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Résoudre une équation | Inconnue et solution C M A (« Équations : premier degré ») · Résoudre x + b = c C M A (« ax + b = c ») · Résoudre ax = c C M A (« ax = b ») · Bilan (14) | 10     |
| 2. Mettre en équation    | Traduire un problème par une équation C M P (« mettre en équation ») · Bilan (6)                                                                         | 4      |
| Préparation              | « Égalités à trou et choix du calcul avant la 5e » : 6661b9ae, 818d5e6b v0 v2, 9e0a8c36 v0 v3                                                            | 1      |

**15 modèles à écrire** (`grades: ['5']`) : 4 cartes (C1, C3, C5, C7), 4 vrai/faux (C2, C4, C6, C8), 3 Méthodes (M1,
M2 opération inverse ; M3 étapes à ranger), 2 Applications (A1 solution parmi quatre nombres, 5-043 ; A2 ax = c en
fraction), 2 Problèmes (P1 addition à trou, P2 multiplication à trou). Chaque série porte le nom de son groupe.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes: ["6"]` (1863c349 dans les Méthodes de « Résoudre ax = c ») et `niveauxPreparation: ["6", "CM2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 6 publiés de 5e repris (2c695c23, 60274461, 91d67722, 8ad66c77, 1a6ff542, 59ac62a2), dans le lot
   de ce chapitre ? Recommandation : oui.
4. Le prolongement « Al Khwarizmi » : laissé de côté (pas de série « Pour aller plus loin ») ? Recommandation : oui.
