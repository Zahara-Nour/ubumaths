# Chantier `series-5e-priorites` — séries « Je vérifie que j'ai compris », Priorités opératoires (5e)

## Reprendre ici

_Mis à jour le 2026-12-18, découpage et composition proposés._

- **État** : découpage et composition proposés à David (validations 1 et 2 réunies), page à cocher en ligne ·
  **Prochaine action** : après le « oui », phase 0 du lot (17 modèles neufs) et phase 0 des erreurs prévues (16 ou
  17 modèles repris) · **En attente de David** : les 5 questions de la composition · **Pièges** : 0 chapitre de
  classe lié (aucune publication tant qu'une classe n'est pas liée) · **Worktree** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Calculer dans le bon ordre : les priorités opératoires »**,
  `408d79e6-9957-4925-9077-c3815ef8d912`, grades `5`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « 5e ».
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-001, 5-002 → « Décimaux : calculs » (notion) ; 5-003 →
  « division » (sous « Décimaux : calculs ») ; 5-004, 5-007 → « Entiers : priorités opératoires » (notion) ; 5-005,
  5-116, 5-117, 5-006, 5-118 → « écriture d'une expression » (sous les priorités) ; 5-008 → « distributivité » (sous
  « Entiers : multiplication ») ; 5-011, 5-100, 5-104 → « Variables et instructions » (Algorithmique).
- BO : ni démonstration ni approfondissement ; prolongement possible (nombres premiers) hors chapitre.

## Inventaire (prod, publiés, 2026-12-18)

25 modèles de 5e publiés sur les 14 points, tous lus variation par variation (export dans le scratchpad), aucun
brouillon. **Aucun Cours, aucune Méthode** au sens du bloc (ab4cf356, eb5ecee6, 60ad8893 sont des choix sans
calcul, rangés en Méthodes). Voisins : 25c02016 et 78feafed (4e, écriture d'une expression) ; 6e et CM pour la
Préparation.

| Point | Modèles publiés (id8)                                  |
| ----- | ------------------------------------------------------ |
| 5-001 | eb5ecee6, c241cf63, 2aae946c (6e/5e), 60ad8893 (6e/5e) |
| 5-002 | ab4cf356                                               |
| 5-003 | 49e31496, 9c7978da                                     |
| 5-004 | 5007877e, 8e571049                                     |
| 5-005 | d9811133                                               |
| 5-116 | c7fc49c4                                               |
| 5-117 | 091c2784                                               |
| 5-006 | 2f1657b0                                               |
| 5-118 | 8df8ba2b                                               |
| 5-007 | e5cf940b, 7d004582, 2250fe9f                           |
| 5-008 | 2de1b93d, 294c4316, 053391dc, 98c41bde, a869c2c1       |
| 5-011 | d01396e6                                               |
| 5-100 | 5768bed7                                               |
| 5-104 | 55615796                                               |

**Erreurs prévues** (`question:specs --file` sur l'export, toutes les specs vertes) : sans erreur prévue, parmi les
modèles retenus : 053391dc 091c2784 2250fe9f 2de1b93d 49e31496 5007877e 55615796 7d004582 8e571049 98c41bde
9c7978da a869c2c1 c241cf63 c7fc49c4 d9811133 e5cf940b (16 de 5e) et 78feafed (4e). Choix sans case à saisie
(rien à recevoir) : 2f1657b0, 8df8ba2b, 25c02016, ab4cf356, eb5ecee6, 60ad8893 ; 5768bed7 (tortue).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-5e-priorites-composition.py`](questions/series-5e-priorites-composition.py). Page à
cocher par série : https://claude.ai/artifact/Dt3hmqSHTtBYquvcnz2T5J (capacité `db`).

| Partie                         | Groupes (rangement) · types                                                                                                                          | Séries | À écrire |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Priorités opératoires       | Calculer avec les priorités (Entiers : priorités opératoires) C M A · Écrire un calcul en une ligne (écriture d'une expression) C M A P · Bilan (18) | 8      | 9        |
| 2. Distributivité              | Distributivité (distributivité) C M A · Bilan (10)                                                                                                   | 4      | 5        |
| 3. Problèmes avec des décimaux | Diviser par un décimal (division) C M A · Choisir et contrôler (Décimaux : calculs) M P · Bilan (13)                                                 | 6      | 5        |
| 4. Programmes                  | Programmes (Variables et instructions) Algorithmes, sans bilan                                                                                       | 1      | 0        |
| Préparation                    | Calculer avec des parenthèses en 6e : e0f6b04e ×2, 6ca011c9, 26d4c7c5, bf774c82, 571ca739, 26aceb03                                                  | 1      | 0        |

20 séries, **121 questions** dans le bloc (compte du script), plus 4 cartes ; **17 modèles à écrire**
(`grades: ['5']`) : 4 cartes (priorités, nommer un calcul, distributivité, diviser par un décimal), 3 vrai/faux,
7 Méthodes, 3 Applications (parenthèses et priorités mêlées ; développer pour calculer ; diviser par un décimal).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. 25c02016 et 78feafed (4e) dans des séries de 5e, `niveauxAcceptes: ["4"]` ? Recommandation : oui.
3. d01396e6 (diviseurs et multiples avec un programme, 5-011) laissé au ch. 5 ? Recommandation : oui.
4. Erreurs prévues des 16 modèles de 5e repris (et 78feafed) : les compléter dans ce chantier, phase 0 à part ?
   Recommandation : oui.
5. Préparation « Calculer avec des parenthèses en 6e », `niveauxPreparation: ["6"]` ? Recommandation : oui.
