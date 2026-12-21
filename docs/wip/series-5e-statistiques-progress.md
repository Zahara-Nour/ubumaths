# Chantier `series-5e-statistiques` — séries « Je vérifie que j'ai compris », Statistiques et probabilités (5e)

## Reprendre ici

_Mis à jour le 2026-12-21 : découpage et composition proposés._

- **État** : découpage et composition proposés (page à cocher), rien d'écrit hors `docs/` · **Prochaine action** :
  phase 0 du lot (24 modèles neufs, erreurs prévues de 11 publiés) après la réponse de David · **En attente de
  David** : les quatre questions de « Découpage et composition » · **Pièges** : 6e et 5e partagent presque tout le
  programme de probabilités ; titres de 6e à ne pas reprendre (« Problème : quel sac choisir ? ») · **Worktree /
  branche** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 12 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Résumer des données et prévoir le hasard : statistiques et probabilités »**,
  `033b3463-da20-4af4-ae33-d30e08a0f462`, grades `5`, six sections dont « Préparation » (`bde86226`). Chapitres de
  classe liés : **0**. Aucune série rattachée.
- 21 points reliés. Arbre (`curriculum_points.node_id`) : sous « Statistiques › Représenter des données »
  (`d5f49f81`) : 5-075 sur la notion ; 5-076, 5-134 → « effectifs et fréquences » (`e1dc7fcc`) ; 5-109, 5-136, 5-078 →
  « tableaux » (`5b23f7ba`) ; 5-110, 5-137, 5-112 → « diagrammes en barres » (`47f43989`) ; 5-111, 5-138, 5-113 →
  « diagrammes circulaires » (`c128fb52`) ; 5-077, 5-135, 5-114 → « courbes et repères » (`01588967`) ; 5-079 →
  « choisir une représentation » (`ef6c2622`). Sous « Statistiques › Indicateurs » : 5-080, 5-139 → « moyenne »
  (`7855ef87`). Sous « Probabilités › Expériences aléatoires » (`ef42f135`) : 5-082 → « événements » (`bf76cfc3`) ;
  5-083 → « équiprobabilité » (`52f15108`) ; 5-084 → « fréquences » (`fee494e2`).
- BO : ni démonstration ni algorithme (le tableur-grapheur n'est pas un programme) ; prolongement culturel
  (diagrammes de Florence Nightingale) ; automatismes de probabilités (échelle de 0 à 1, formes d'une probabilité,
  « une chance sur quatre »).

## Inventaire (prod, publiés, 2026-12-21)

Export dans le scratchpad, lu variation par variation.

| Groupe visé                | 5e (publiés)                                           | Autres niveaux utiles                                               |
| -------------------------- | ------------------------------------------------------ | ------------------------------------------------------------------- |
| Effectifs et fréquences    | 273050b8 (2), 21ebfb57 (5), d85ade81 (2, 5-078)        | —                                                                   |
| Moyenne                    | c73289f0 (2), 087c7c9c (2), 8190200a (3, choix)        | 4e : moyenne pondérée, hors 5e                                      |
| Lire une donnée            | c5aa0dd9 (2), eeba38c7 (2), 593cb70b (3), 06c07f43 (2) | 8435e844 (carte), bc331c81 (V/F), df574c92 (méthode) : CM2, 6       |
| Interpréter des données    | 446c1b41 (3), 98db0948 (6), 86e43598 (4), 927b676b (2) | —                                                                   |
| Représenter des données    | 79b46762 (2), 324e90e2 (2) (gestes de construction)    | 9852d62c (angle d'un secteur, 1re spé : écarté)                     |
| Choisir une représentation | ccb8407b (5, choix)                                    | —                                                                   |
| Expérience, issue, évène.  | 0d7dca16 (4)                                           | 4d716358 (4e)                                                       |
| Calculer une probabilité   | 5d0dc0e5 (3), f4f0d076 (2)                             | 6e : 218e78e9, dc2b10dc (méthodes), 78dcb478 (échelle), cartes, V/F |
| Répéter une expérience     | —                                                      | 6e : 06af6d1b (V/F), 818ef381 (méthode), eab9c477 (problème)        |

**Aucun Cours ni Méthode de 5e.** **Points sans modèle** : 5-075 (recueillir), 5-084 (répéter une expérience) ;
5-113 (diagramme circulaire) n'a qu'un modèle de 1re. **11 publiés de 5e retenus sans erreur prévue** sur des cases à
saisie (liste `SANS_ERREUR` de la composition). Tous les publiés de 5e ont un point.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-statistiques-composition.py`](questions/series-5e-statistiques-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/RvjPRGjMoPtWLH6evUqCHh.

| Partie                              | Groupes (rangement) · types                                                                                                                                                                           | Séries |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Effectifs, fréquences et moyenne | Effectifs et fréquences C M A P (« effectifs et fréquences ») · Moyenne C M A P (« moyenne ») · Bilan (13, « Statistiques »)                                                                          | 9      |
| 2. Lire et représenter des données  | Lire une donnée C M A · Interpréter des données C M A · Représenter des données C M A (les trois : « Représenter des données ») · Choisir une représentation C A (« choisir… ») · Bilan (18)          | 12     |
| 3. Probabilités                     | Expérience, issue, évènement C A (« événements ») · Calculer une probabilité C M A P (« équiprobabilité ») · Répéter une expérience C M A P (« fréquences ») · Bilan (13, « Expériences aléatoires ») | 11     |
| Préparation                         | « Lire des données et calculer une probabilité en 6e » : c382e240 v0, 9d601156 v0, d8a1484c v0, 4e196673, c1da3261 (carte), 101cd4bd v0 v2, 4290259a v1                                               | 1      |

32 séries typées + 1 de Préparation, **150 questions + 9 cartes** dans le bloc (compte du script) ; Préparation
8 items. **24 modèles à écrire** (`grades: ['5']`) : 8 cartes, 6 vrai/faux, 4 Méthodes, 2 Applications (angle d'un
secteur, 5-113 ; tableau d'effectifs et de fréquences, 5-084), 3 Problèmes (comparer deux groupes, dépouiller une
enquête 5-075, raisonner avec une moyenne) et 1 Problème de probabilités (comparer deux sacs). Chaque série porte le
nom de son groupe.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxPreparation: ["6", "CM2"]`, et `niveauxAcceptes: ["6", "CM2"]` pour les modèles de 6e repris dans le bloc
   (cartes et méthode de lecture 8435e844, bc331c81, df574c92 ; méthodes et problèmes de probabilités 218e78e9,
   dc2b10dc, 78dcb478 v2 v3, 06af6d1b, 818ef381, eab9c477), plutôt que de les réécrire en 5e ? Recommandation : oui.
3. Erreurs prévues des 11 publiés de 5e repris, dans le lot de ce chapitre ? Recommandation : oui.
4. Le prolongement « diagrammes de Florence Nightingale » : laissé de côté (pas de série « Pour aller plus loin ») ?
   Recommandation : oui.
