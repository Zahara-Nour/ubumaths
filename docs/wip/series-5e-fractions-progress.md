# Chantier `series-5e-fractions` — séries « Je vérifie que j'ai compris », Fractions (5e)

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher en ligne.
- **Prochaine action** : à la réponse de David, phase 0 du lot (21 modèles neufs + erreurs prévues de 4 publiés).
- **En attente de David** : les 4 questions de « Découpage et composition ».
- **Pièges** : `7abb09ef` a ses variables hors de l'export (`export-question-templates`), il n'est pas cassé : la page à
  cocher le rend juste.
- **Worktree** : aucun encore (on l'ouvre au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Ajouter des parts différentes : les fractions »**, `9fdd8984-fa1b-4662-93e1-5c26be7d421a`,
  grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 4 points reliés. Arbre (`curriculum_points.node_id`) : 5-025 (comparer) → « ordre » (`de32728f`), sous « Fractions :
  sens et écritures » ; 5-026 (additionner, dénominateurs quelconques), 5-123 (soustraire), 5-027 (problèmes) →
  « addition et soustraction » (`bd15426a`), sous « Fractions : calculs ». Aucun autre point de 5e sous ces deux
  notions.
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : fractions égales (2/3 = …/15),
  comparer (2/7 et 5/7 ; 8/12 et 8/21 ; 3/4 et 7/18 ; 8/3 et 6/7), 17/5 = 3 + 2/5, 3/5 + 4/5 ; 1 − 2/3 ; 4/7 − 2/21 ;
  3 + 2/5 ; 2/5 + 1/4.

## Inventaire (prod, publiés, 2026-12-19)

Modèles publiés des nœuds « ordre », « addition et soustraction », « égalité de fractions », « simplification »
(6e à 3e), exportés et lus variation par variation ; `question:specs --file` sur les 13 de 5e : code 0, specs vertes.

| Nœud                     | 5e                                                                                                                                                                                                              | 6e (empruntables)                                                                                                                                   |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| ordre                    | 7abb09ef (comparer à 1, choix), 514dab07 (dénominateurs multiples, choix)                                                                                                                                       | cartes a913a8ff ; ded942cf (V/F) ; afcce2a3 (Méthode) ; afebbb91, 6818662d, 259a0b26, 228b1620 (signe) ; 83c835bb, c360d588 (ranger) ; 7ff1ac44, …  |
| égalité de fractions     | —                                                                                                                                                                                                               | carte e4a21734 ; 7e9646e1 (V/F) ; 7760e9be (Méthode) ; 5aa1d44c, c6fe3cbf, 635bbc32, d568cedb ; eae76a51 (même dénominateur, v1 quelconques)        |
| addition et soustraction | même dénominateur : ae988cc8, 2af592ca, 7d12a172, f92d63a6, 4e1ed43e ; multiples : 71ee6212, e100ea6c, 79a9aaa1 ; entier : 176e619d ; problèmes : a6e5acf2 (multiples), b30d199c (quelconques, erreurs prévues) | carte eff1e5f7 ; ec3a7e7d (V/F) ; ed1681f3, fabab9f8, c848b5a4, 8a1aa881 (Méthodes) ; 58bbee5d, c99be374, ddf5d292, 2ff6e717 ; 5cd25c2b (problèmes) |

**Aucun Cours ni Méthode de 5e.** Le seul geste propre à la 5e, les **dénominateurs quelconques** (multiple commun,
ch. 5), n'a qu'un modèle de 5e (b30d199c, problèmes) ; la 6e en a deux variations sans erreur prévue (c99be374 v1,
ddf5d292 v2).

**Erreurs prévues** : 11 des 13 modèles de 5e n'en ont pas. Retenus sans erreur, à compléter dans le lot :
**71ee6212** (2 var.), **e100ea6c**, **176e619d** (2 var.), **79a9aaa1** (2 var.). Les autres retenus en ont, ou sont
des choix.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-fractions-composition.py`](questions/series-5e-fractions-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/YMkZgYWorV9LQtmhEGERen.

| Partie                                     | Groupes (rangement) · types                                                                                                                                           | Séries | À écrire |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Comparer des fractions                  | Mettre deux fractions au même dénominateur C M A · Comparer des fractions C M A P · Bilan (14) ; tous rangés sous « ordre »                                           | 8      | 12       |
| 2. Additionner et soustraire des fractions | Additionner et soustraire des fractions C M A · Problèmes d'addition et de soustraction de fractions M P · Bilan (14) ; tous rangés sous « addition et soustraction » | 6      | 9        |
| Préparation                                | Fractions égales, comparer et additionner en 6e : e4a21734 (carte), c6fe3cbf v0, afebbb91 v0, 228b1620, 7ff1ac44 v0, 58bbee5d v0, c99be374 v0, ddf5d292 v0            | 1      | 0        |

14 séries typées + 1 de Préparation, **93 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 7
questions + 1 carte. **21 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 6 Méthodes (dont 3 étapes à
ranger), 6 Applications (dont 1 au signe, 1 à ranger), 3 Problèmes. Chaque groupe a un nom de groupe. Empruntés à la
6e dans le bloc : 7e9646e1 v0, 7760e9be, 5aa1d44c v0, eae76a51 v1, ded942cf v0 et v1, afcce2a3, afebbb91 v1, 6818662d
v0, 259a0b26, 83c835bb v1, ec3a7e7d v0 et v2, ed1681f3, fabab9f8, 2ff6e717, c848b5a4 v1 et v2, 8a1aa881 v1.

Écartés : les 5 modèles de 5e à même dénominateur (niveau 6e, sans erreur prévue), a6e5acf2 (b30d199c le couvre en
dénominateurs quelconques), 7abb09ef (comparaison à 1, couverte par 6818662d), c99be374 v1 et ddf5d292 v2 (A5, A6
neufs, avec erreurs prévues), les cartes de 6e a913a8ff et eff1e5f7 (sans le cas quelconque).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation :
   oui.
3. Erreurs prévues des 4 publiés de 5e repris (71ee6212, e100ea6c, 176e619d, 79a9aaa1) dans ce chantier ?
   Recommandation : oui.
4. Applications de « Comparer des fractions » à 10 questions : chacune est un exemple du BO ou un cas que la 6e ne
   fait pas (même numérateur, comparer à 1, multiples, quelconques, ranger) ; les garder ? Recommandation : oui.
