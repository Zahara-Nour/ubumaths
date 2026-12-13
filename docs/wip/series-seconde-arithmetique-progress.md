# Chantier `series-seconde-arithmetique` — séries « Je vérifie que j'ai compris », Multiples et diviseurs (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, composition validée._

- **État** : découpage et composition validés par David (« je valide »), les 5 recommandations comprises ·
  **Prochaine action** : écrire la phase 0 du lot (11 modèles neufs et 8 publiés à compléter, liste dans
  `questions/series-seconde-arithmetique-composition.py`, `A_COMPLETER`) et la soumettre à David · **En attente de David** :
  rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe · **Worktree / branche** : aucun
  (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Raisonner sur les entiers : multiples et diviseurs »**, `f7cfea35-469c-49f7-b233-4d374430abf6`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 21 points reliés (ADR 0055) : Arithmétique 2-235, 236, 418, 419, 237, 238 ; démonstrations 2-239, 240 ; exemples
  d'algorithme 2-241, 242 ; logique 2-208, 209, 211, 212, 214, 411, 215, 412, 216 ; instruction conditionnelle 2-221, 415.
- Arbre : Arithmétique › Divisibilité (multiples et diviseurs, pair ou impair, critères, division euclidienne) ;
  Fractions › simplification ; branche Logique (Proposition mathématique, Quantificateurs et négation, Implication et
  équivalence, Raisonnements) ; Variables et instructions › instructions conditionnelles.

## Inventaire (prod, publiés, 2026-12-13)

~50 modèles lus variation par variation (export dans le scratchpad) : 2de, 1re spé, collège. Chaque point du chapitre a
au moins un modèle publié. **Aucun modèle de Cours de 2de** sur les multiples, la parité, les propositions, les
quantificateurs, la réciproque et la contraposée ; **aucune Méthode**. Les fractions irréductibles n'ont de Cours et de
Méthodes qu'en 3e. `73bceb97` (nombre premier, décomposition) et `0bd51758` (PGCD, PPCM) n'ont pas de point.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`), à compléter dans le lot :
`83082954`, `ae8fc470` (démonstrations), `76ada660`, `2806f748`, `5bd3323d` (Python), `53c55b4a` (problèmes),
`b0c57a57` (fraction irréductible), `6cd78094` (disjonction des cas).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-arithmetique-composition.py`](questions/series-seconde-arithmetique-composition.py)
(20 séries + 1 de Préparation, modèles × quantité, à écrire, notes, écartés, questions). Page à cocher, une fiche par
série : https://claude.ai/artifact/5KRtAuX17a3JMh1KFVR1uq (capacité `db`, page brute de `page-a-cocher.ts` sur 34
modèles, regroupée par série par un script jetable du scratchpad).

| Partie                          | Groupe                              | Notion                      | Types                           |
| ------------------------------- | ----------------------------------- | --------------------------- | ------------------------------- |
| Multiples, diviseurs, fractions | Multiples et diviseurs              | multiples et diviseurs      | Cours · Méthodes · Applications |
| Multiples, diviseurs, fractions | Pair, impair                        | pair ou impair              | Cours · Applications            |
| Multiples, diviseurs, fractions | Fractions irréductibles             | simplification              | Cours · Méthodes · Applications |
| Multiples, diviseurs, fractions | Multiples et parité                 | Divisibilité                | Démonstrations                  |
| Multiples, diviseurs, fractions | Multiples en Python                 | multiples et diviseurs      | Algorithmes                     |
| Multiples, diviseurs, fractions | Problèmes sur les entiers           | Divisibilité                | Problèmes                       |
| Multiples, diviseurs, fractions | —                                   | Arithmétique                | Bilan (Q2)                      |
| Propositions et raisonnements   | Propositions                        | Proposition mathématique    | Cours                           |
| Propositions et raisonnements   | Pour tout, il existe, négation      | Quantificateurs et négation | Cours · Applications            |
| Propositions et raisonnements   | Réciproque et contraposée           | Implication et équivalence  | Cours · Applications            |
| Propositions et raisonnements   | Contre-exemple, disjonction des cas | Raisonnements               | Méthodes · Applications         |
| Propositions et raisonnements   | —                                   | Logique                     | Bilan                           |

20 séries, ~97 questions de l'existant (bilans compris) + les neufs, **11 modèles à écrire** : Cours (9 : 5 cartes —
multiples, parité, propositions, quantificateurs et négation, réciproque et contraposée — et 4 vrai/faux — multiples,
parité, quantificateurs, réciproque et contraposée), Méthodes (2 : prouver qu'un nombre est ou n'est pas un multiple ;
contre-exemple, exemple, disjonction des cas ou démonstration générale).
Préparation : « Multiples, diviseurs, critères de divisibilité » (5e, 3e), 5 questions.

### Questions posées à David

1. Emprunter des modèles de 3e (fractions irréductibles : `2e1902bf`, `37ffa268`, `cd02a2c3`, `f15363a0`,
   `c8b439d7` ; problèmes : `f4a88e1a`), `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 1 rangé sous « Arithmétique » (nœud commun à Divisibilité et à « simplification ») ?
   Recommandation : oui.
3. Série Algorithmes rangée sous « multiples et diviseurs », deux de ses modèles étant rangés sous « instructions
   conditionnelles » ? Recommandation : oui.
4. Préparation : une série du collège, `niveauxPreparation: ["5", "3"]` ? Recommandation : oui.
5. Implication (2-213, 409, 410) au chapitre 7, réciproque et contraposée (2-214, 411) ici : la carte rappelle « si P,
   alors Q ». Garder la répartition ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui reprenait la composition et les cinq recommandations : **1. oui**
(`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la partie 1 sous « Arithmétique ») ; **3. oui** (série Python sous
« multiples et diviseurs ») ; **4. oui** (`niveauxPreparation: ["5", "3"]`) ; **5. oui** (répartition gardée). Aucun
verdict dans la page à cocher : la validation porte sur toute la composition.

## Journal

- 2026-12-13 : chapitre retrouvé, 21 points relevés, ~50 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-13 : découpage et composition validés par David (« je valide »).
