# Chantier `series-4e-calcul-litteral` — séries « Je vérifie que j'ai compris », développer et factoriser (4e)

## Reprendre ici

_Mis à jour le 2026-12-20 : découpage et composition validés._

- **État** : découpage et composition validés (« oui », recommandations 1 à 4 comprises) · **Prochaine action** :
  écrire la phase 0 du lot (14 neufs, une ligne par modèle avec son point et son nœud lus en base, erreurs prévues
  par case ; 9 publiés de 4e à compléter) et la soumettre à David · **En attente de David** : rien · **Pièges** :
  titres neufs à greper en prod ; point d'un modèle sur son nœud ou sa notion · **Worktree / branche** : aucun
  (journal sur `main`, worktree au premier fichier hors `docs/`).

---

Skill `series-chapitre`, niveau `4`, chapitre 8 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-20)

- Modèle de chapitre **« Transformer une expression : développer et factoriser »**,
  `80ac6ea5-c3cd-4dc5-8b40-c43dee7be090`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-021** (formules : pairs et impairs) et **4-075** (formules : aires), nœud « Calcul
  littéral » `ce9818ba` ; **4-022** (développer, distributivité simple), nœud « développement » `f5dfa3d0` ;
  **4-070** (factoriser), nœud « factorisation » `2c0359a2` ; **4-023** (démontrer avec le calcul algébrique,
  point de type démonstration), nœud « Calcul littéral ». Les deux sous-nœuds sont sous « Calcul littéral ».
- BO : ni démonstration listée ni approfondissement ; automatismes de 4e (3x = 3 × x, x × x = x², 3x + 2x = 5x)
  → Préparation (modèles de 5e). Aucun point de pensée informatique : pas d'Algorithmes.

## Inventaire (prod, publiés, 2026-12-20)

| Série visée             | Publiés                                                                                 | Manque                       |
| ----------------------- | --------------------------------------------------------------------------------------- | ---------------------------- |
| Développer              | `54107079` (18 var., relatifs), `32a81f6f` (16 var., positifs), 4-022                   | Cours, Méthodes              |
| Factoriser              | `3abfcd7b`, `39c5bcfa` (facteur commun), `d7f2568a`, `dac2e771`, `11607586`, `2120ce5f` | Cours, Méthodes              |
| Calculer astucieusement | —                                                                                       | tout (calcul mental, aires)  |
| Pairs, impairs et aires | `9a06de2e` (5, 4-021), `050c8807` (5, 4-075)                                            | Cours, Méthodes              |
| Démontrer               | `43c4f21f` (5, 4-023) ; `c18da717` (5e, contre-exemple)                                 | Cours, Méthodes, à ranger    |
| Préparation (5e)        | `ee9256c0`, `378f7535`, `08a3f943`, `d4679e2d`, `9231b54b`                              | Cours de 5e (ch. 11 à faire) |

Les Cours et Méthodes publiés du développement et de la factorisation sont de 3e (double distributivité, facteur
(x + 3)) : rien pour la 4e. **Aucun publié de 4e retenu n'a d'erreur prévue** (`question:specs`) : 9 à compléter
dans le lot. Toutes leurs specs vertes.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-4e-calcul-litteral-composition.py`](questions/series-4e-calcul-litteral-composition.py).
Page unique : https://claude.ai/artifact/3rYdqDwV4YzRx32o26yYuU

| Partie                   | Groupe                     | Notion          | Types                             |
| ------------------------ | -------------------------- | --------------- | --------------------------------- |
| Développer et factoriser | Développer                 | développement   | Cours · Méthodes · Applications   |
| Développer et factoriser | Factoriser                 | factorisation   | Cours · Méthodes · Applications   |
| Développer et factoriser | Calculer astucieusement    | Calcul littéral | Problèmes                         |
| Développer et factoriser | —                          | Calcul littéral | Bilan                             |
| Formules et preuves      | Pairs, impairs et aires    | Calcul littéral | Cours · Méthodes · Applications   |
| Formules et preuves      | Démontrer avec des lettres | Calcul littéral | Cours · Méthodes · Démonstrations |
| Formules et preuves      | —                          | Calcul littéral | Bilan                             |

16 séries (15 du bloc, 1 de Préparation), 89 questions et 4 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C5, C6), 3 Cours vrai/faux (C2, C4, C7), 4 Méthodes (M1 à M4), 2 Problèmes
(P1, P2), 1 Démonstrations à ranger (D1). Bilans : 12 et 8 questions, sans la série Démonstrations.

### Questions posées à David

1. Préparation « Réduire, développer et factoriser en 5e » (7 questions de 5e, sans Cours : le chapitre 11 de 5e
   n'est pas fait), `niveauxPreparation: ["5"]`, et `c18da717` (5e, contre-exemple) dans « Démontrer · Méthodes »,
   `niveauxAcceptes: ["5"]` ? Recommandation : oui.
2. Écarter `32a81f6f` et `39c5bcfa` (redisent `54107079` et `3abfcd7b`), `2120ce5f` v4–v7 et `c18da717` v0, v1 ?
   Recommandation : oui.
3. Erreurs prévues des 9 publiés de 4e repris (liste sur la page), dans le même lot ? Recommandation : oui.
4. Deux parties (transformer, puis formules et preuves), malgré le nœud commun ? Recommandation : oui (on apprend à
   transformer, puis on s'en sert pour prouver ; deux bilans courts plutôt qu'un de 20 questions sur deux sujets).

### Réponse de David (2026-12-20)

« oui » : découpage et composition validés tels que proposés sur la page, recommandations comprises
(**1.** Préparation de 5e et `c18da717`, **2.** doublons écartés, **3.** erreurs prévues des 9 publiés de 4e dans le
lot, **4.** deux parties).

## Journal

- 2026-12-20 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 7 coché (16 séries, oublié à la clôture), chapitre 8 en cours.
- 2026-12-20 : composition validée (« oui »). Prochaine étape : phase 0 du lot.
