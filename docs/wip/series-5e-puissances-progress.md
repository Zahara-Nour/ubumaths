# Chantier `series-5e-puissances` — séries « Je vérifie que j'ai compris », Carrés et cubes (5e)

## Reprendre ici

_Mis à jour le 2026-12-20, découpage et composition proposés._

- **État** : découpage + composition proposés (validations 1 et 2 réunies), page à cocher en artefact.
- **Prochaine action** : réponse de David aux quatre questions ci-dessous, puis phase 0 du lot (17 modèles).
- **En attente de David** : « oui » au découpage et à la composition (questions 1 à 4).
- **Pièges** : modèle de chapitre sans chapitre de classe lié (séries publiées nulle part tant qu’une classe n’est pas
  liée) ; 4e empruntés (3fe98dd9, d9f2003b, dfe8ca79) restreints aux exposants 2 et 3.
- **Worktree** : aucun (journal sur `main`).

---

Skill `series-chapitre`, niveau `5`, chapitre 10 du [journal d'année](cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-20)

- Modèle de chapitre **« Écrire un produit répété : carrés et cubes »**, `6d31ea5a-b58e-4d68-8347-31c41253108a`, grades `5`,
  `draft`, six sections dont « Préparation » (`0c5ca1af`). Chapitres de classe liés : **0**. Aucune série rattachée.
- 5 points reliés. Arbre (`curriculum_points.node_id`) : 5-028, 5-031 → « définition » (`9ab3a0d8`, sous Puissances : sens
  et écritures) ; 5-029 → « carrés » (`bb441284`, sous Entiers : multiplication) ; 5-030 → « puissances de 10 »
  (`ba16f838`, sous Puissances : sens et écritures) ; 5-032 → « Puissances : calculs » (`0440f40d`). Nœud commun de
  « définition » et « carrés » : « Nombres et calculs ». 5-033 (expression littérale avec un carré) est au ch. 11.
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : tables de multiplication, unités d’aire et
  de volume.

## Inventaire (prod, publiés, 2026-12-20)

Export dans le scratchpad, lu variation par variation ; `question:specs --file` sur 3fe98dd9, d9f2003b, 3107454a,
5edc1514 : code 0, specs vertes.

| Point | 5e (publiés)                                                         |
| ----- | -------------------------------------------------------------------- |
| 5-028 | 3107454a (calculer un carré, 1 à 15)                                 |
| 5-029 | be35cd63 (carrés de 0 à 12, erreurs prévues)                         |
| 5-030 | 7b08589b (10³, 2 var.)                                               |
| 5-031 | 5edc1514 (?² = 81)                                                   |
| 5-032 | 9d9b2301 (k × b² − c ; (a × b)² − c ; a² + b³ ; a + b × c² : 4 var.) |

**Aucun Cours ni Méthode de 5e.** En 4e (exposant quelconque) : 3fe98dd9 v0, v1 et d9f2003b v0, v1 (carré et cube,
bases entières, avec erreurs prévues), dfe8ca79 v1 (lire « au carré », « au cube ») ; le reste de la 4e (a⁰, négatifs,
exposants 4 et plus) est hors 5e.

**Erreurs prévues manquantes** (cases à saisie retenues) : 7b08589b v0 · 5edc1514 v0 · 9d9b2301 v0–v3.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-5e-puissances-composition.py`](questions/series-5e-puissances-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/FWfRhpWKAqBXGrMfPQDLwH.

| Partie                                   | Groupes (rangement) · types                                                                                                                                     | Séries | À écrire |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Carrés et cubes                       | Carré et cube d’un nombre C M A P (« définition ») · Les carrés de 0 à 12 C A P (« carrés ») · Bilan (14, « Nombres et calculs »)                               | 8      | 10       |
| 2. Calculer avec des carrés et des cubes | Calculer avec des carrés et des cubes C M A P · Bilan (8) ; « Puissances : calculs »                                                                            | 5      | 7        |
| Préparation                              | Multiplier et calculer une aire avant la 5e : 50a9d91c ×2, 7caa084f (v6, v9, v11), 819df2a9 v0 (CM), 1cc0d48a (carte), 6243c462 (v0, v1, CM2), 650dcfc6 v3 (6e) | 1      | 0        |

13 séries typées + 1 de Préparation, **70 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 6
questions + 1 carte. **17 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 4 Méthodes, 3 Applications,
4 Problèmes. Empruntés à la 4e dans le bloc : 3fe98dd9 v0, v1 ; d9f2003b v0, v1 ; dfe8ca79 v1.

Écartés : 3107454a (doublon de be35cd63) ; 4e hors carré et cube ; 9f660581, 745b874b (carré d’un négatif : 4e) ;
e1f18ff5, 027d1e21, 7410800b (littéral : ch. 11) ; 0761124d (volume : ch. 15) ; aire du carré de 6e (P2 et la
Préparation la couvrent).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6", "CM2", "CM1"]`, et `niveauxAcceptes: ["4"]` pour les emprunts du bloc ?
   Recommandation : oui.
3. Erreurs prévues des 3 publiés de 5e repris (7b08589b, 5edc1514, 9d9b2301) dans ce chantier ? Recommandation : oui.
4. Bilan de la partie 1 à 14 questions (deux groupes, une question par geste) : le garder entier ? Recommandation : oui.
