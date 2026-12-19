# Chantier `series-5e-relatifs-calculs` — séries « Je vérifie que j'ai compris », Addition et soustraction des relatifs (5e)

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher créée · **Prochaine
  action** : après le « oui » de David, phase 0 du lot (21 modèles neufs) et des erreurs prévues (12 publiés repris) ·
  **En attente de David** : les trois questions de « Découpage et composition » · **Pièges en cours** : 0 chapitre de
  classe lié ; 6 modèles de 4e sur ces nœuds, non empruntés (niveau suivant) · **Worktree / branche** : aucun (ouvert
  au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Calculer sous zéro : additionner et soustraire des relatifs »**,
  `14fc8659-c9c9-4a82-8028-5a3627fb067c`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 7 points reliés. Arbre (`curriculum_points.node_id`) : 5-018, 5-019 → « sommes » ; 5-020 → « différences » ;
  5-021, 5-022, 5-023 → « sommes algébriques » ; 5-024 → « Relatifs : calculs » (notion, parent des trois).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongement historique (Brahmagupta). Automatismes
  (additionner, soustraire des décimaux ; addition à trou par une soustraction) → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

28 modèles publiés sur les quatre nœuds, tous exportés et lus variation par variation (`question:specs --file`,
28/28 code 0, specs vertes ; tirages des expressions générées : entiers de 1 à 9). 22 de 5e, 6 de 4e (enchaînements
avec produits et quotients, opposés). **Aucun Cours ni Méthode de 5e** ; décimaux presque absents (d5d1f676 et les
demis de 5b53b1be seulement).

| Nœud               | Modèles publiés de 5e (id8)                                                                         |
| ------------------ | --------------------------------------------------------------------------------------------------- |
| sommes             | 32469cec, 31144f5f, 3c0464a3, fd2c3e4b, b896b6ce, 6e44d741, b92b4b51, d5d1f676                      |
| différences        | 1b866448, 1d41e370, 26cfe6ef, a7ba721b, 0a34e472, 347eb0d0, db4f1dde, 5b53b1be (ces trois : + et −) |
| sommes algébriques | 7f9d7df5, 8c7942e4, abc5d417                                                                        |
| Relatifs : calculs | 469f1c9d, 0b491d0e                                                                                  |

4e (non empruntés) : 9f2b3bdf, a4b9d310, 003813b8, 50d4e1d8, bd299659, 0726bbf4, 92be516e.

**Erreurs prévues** : retenus sans erreur prévue : 0b491d0e, 1b866448, 26cfe6ef, 31144f5f, 347eb0d0, 3c0464a3,
469f1c9d, 5b53b1be, abc5d417, b896b6ce, d5d1f676, et 6661b9ae (Préparation, CM2). Choix sans case à saisie :
6e44d741, 7f9d7df5.

Préparation (6e, CM2) : e5f7989a (carte), a8565b30, b586bdf8, 4b0b03b7, 7d57fb3b, 6a16303a, 6661b9ae.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-relatifs-calculs-composition.py`](questions/series-5e-relatifs-calculs-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/GVfHRUCwgphSVNZeeMvgpa (capacité `db`).

| Partie                       | Groupes (rangement) · types                                                                                                                                                                                                   | Séries | À écrire |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Additionner et soustraire | Additionner deux relatifs (sommes) C M A · Additionner plusieurs relatifs (sommes) M A · Soustraire un relatif (différences) C M A · Bilan (Relatifs : calculs, 15)                                                           | 9      | 12       |
| 2. Enchaîner les calculs     | Parenthèses et écriture simplifiée (sommes algébriques) C M A · Enchaîner additions et soustractions (sommes algébriques) M A · Calculer des écarts et des variations (Relatifs : calculs) P · Bilan (Relatifs : calculs, 14) | 7      | 9        |
| Préparation                  | Additionner et soustraire des décimaux en 6e : e5f7989a (carte), a8565b30 ×2, b586bdf8 ×2 (v0, v1), 4b0b03b7 ×2 (v0, v1), 7d57fb3b, 6a16303a, 6661b9ae (CM2)                                                                  | 1      | 0        |

16 séries typées + 1 de Préparation, **108 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 9
questions + 1 carte. **21 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 8 Méthodes, 5 Applications
en décimaux, 2 Problèmes (solde d'un compte, dates avant notre ère). Chaque groupe a un nom de groupe. 6e44d741
(signe d'une somme) placé en Méthodes : première étape de la méthode, sans calcul. Écartés : 0a34e472, db4f1dde
(doublons de 347eb0d0), fd2c3e4b, a7ba721b (couverts par 3c0464a3, 26cfe6ef), les 6 de 4e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Additionner et soustraire des décimaux en 6e », `niveauxPreparation: ["6", "CM2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 12 modèles publiés repris qui n'en ont pas (11 du bloc + 6661b9ae de la Préparation) : dans ce
   chantier, phase 0 à part ? Recommandation : oui.
