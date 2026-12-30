---
title: Objectifs de « Raisonner sur les entiers : multiples et diviseurs » (2de)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Raisonner sur les entiers : multiples et diviseurs » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : étapes 1 à 3 finies. Les 60 modèles, validés par David le 2026-12-30, sont publiés et rangés. Étape 4 : le
  fichier `scripts/objectifs/chapitres/2-multiples-et-diviseurs.json` (29 objectifs, 7 groupes, 110 modèles, section
  « Les exercices ») passe la simulation contre la prod.
- **En attente de David** : une fois la PR du fichier mergée, depuis le dépôt principal à jour :
  `pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/2-multiples-et-diviseurs.json --publier`.
- **Prochaine action** : contrôler les objectifs en base, puis étape 5. **David a accepté le 2026-12-30 de retirer 7
  séries** (les 6 Applications et « Problèmes sur les entiers · Problèmes ») : elles sont dans `seriesRemplacees` et ôtées du
  fichier des séries ; elles ne servent nulle part ailleurs. Il lancera `retirer-series-remplacees.ts --fichier … --publier`.
- **Ne plus relancer les générateurs `.py`** : ils effaceraient les ids des fichiers. Corriger les JSON, puis
  `create-questions.ts --mettre-a-jour`.
- **Pièges** : `5426cead`, `bed58c24`, `e05203b0`, `61d0571e`, `24fd6a10`, `f98164b1` sont aussi de 1re spé : créer à
  côté, jamais découper sur place. Les algorithmes sur les multiples sont des approfondissements : pas d'objectif.
- **Worktree / branche** : `../ubumaths-wt-objectifs-2de-multiples-et-diviseurs`, `feat/objectifs-2de-multiples-ecriture`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `f7cfea35-469c-49f7-b233-4d374430abf6`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, 21 séries : 1 Préparation, 6 Cours, 3 Méthodes, 6 Applications, 1 Démonstrations, 1 Algorithmes,
  1 Problèmes, 2 Bilans.
- 21 points du programme : 19 attendus, 2 approfondissements (2-241 et 2-242, algorithmes sur les multiples).

## Liste des objectifs (validée par David le 2026-12-29)

**Multiples et diviseurs**

1. Dire si un entier est un multiple ou un diviseur d'un autre
2. Écrire la division euclidienne d'un entier par un autre
3. Utiliser les critères de divisibilité par 2, 3, 4, 5 et 9
4. Trouver tous les diviseurs d'un entier

**Prouver avec des lettres**

5. Montrer qu'une expression comme 6n + 15 est un multiple d'un entier donné
6. Dire si une expression comme 4n + 3 est paire ou impaire
7. Montrer qu'une expression est paire ou impaire en l'écrivant 2 × (…) ou 2 × (…) + 1
8. Choisir comment prouver qu'un entier est, ou n'est pas, un multiple d'un autre
9. Compléter une démonstration sur les multiples ou sur les nombres pairs et impairs

**Nombres premiers et fractions**

10. Dire si un entier est un nombre premier
11. Décomposer un entier en produit de facteurs premiers
12. Dire si une fraction est irréductible
13. Rendre une fraction irréductible
14. ~~Calculer avec des fractions et donner le résultat sous forme irréductible~~ (retiré, fait par `2de-calcul-algebrique`)

**Problèmes sur les entiers**

15. Résoudre un problème avec le quotient et le reste d'une division
16. Résoudre un problème de partage sans reste
17. Trouver quand deux évènements réguliers se reproduisent ensemble
18. Retrouver des entiers consécutifs dont on connaît la somme

**Propositions**

19. Reconnaître une proposition mathématique
20. Traduire une phrase par une proposition avec une variable, « pour tout » ou « il existe »
21. Écrire la négation d'une proposition simple
22. Dire si une proposition avec « pour tout » ou « il existe » est vraie ou fausse

**Implications et raisonnements**

23. Trouver la réciproque d'une implication
24. Trouver la contraposée d'une implication
25. Dire si une implication et sa réciproque sont vraies ou fausses
26. Donner un contre-exemple pour montrer qu'une proposition est fausse
27. Choisir le raisonnement qui prouve qu'une proposition est vraie ou fausse
28. Compléter un raisonnement par disjonction des cas

**Conditions en Python**

29. Trouver le résultat d'un programme Python qui contient if et else
30. Écrire une fonction Python avec if et else

### Points du programme

| Point(s)                                     | Objectifs                                                 |
| -------------------------------------------- | --------------------------------------------------------- |
| 2-236, 2-418 multiple, diviseur              | 1 à 5, 8                                                  |
| 2-419 pair, impair                           | 6, 7                                                      |
| 2-239, 2-240 démonstrations                  | 9                                                         |
| 2-238 fractions irréductibles                | 10 à 13                                                   |
| 2-237 problèmes                              | 15 à 18                                                   |
| 2-208                                        | 19                                                        |
| 2-209, 2-215, 2-412                          | 20, 22                                                    |
| 2-211                                        | 21                                                        |
| 2-214 ; 2-411                                | 23, 25 ; 24                                               |
| 2-212 ; 2-216                                | 26, 27 ; 28, 27                                           |
| 2-221, 2-415 instruction conditionnelle      | 29, 30                                                    |
| 2-235 notations ℕ et ℤ                       | aucun : une notation ; la série de Cours la travaille     |
| 2-241, 2-242 algorithmes (approfondissement) | aucun : jamais un objectif ; la série d'algorithmes reste |

L'implication (2-213), l'équivalence (2-409, 2-410) et l'absurde (2-217) sont reliés à d'autres chapitres de 2de.

## Les deux paquets de chaque objectif (étape 2)

**Multiples et diviseurs : validé par David le 2026-12-29.** 8 modèles à créer.

1. Multiple ou diviseur
   - M'entraîner : `faf57d3b` (5e), `9c69a637` (CM2), `c05f73ee` (5e, choisir la démarche), et les deux modèles neufs.
   - Me tester, à créer : cocher les multiples d'un nombre à deux chiffres (un intrus est un diviseur) ; cocher les
     diviseurs d'un nombre (un intrus est un multiple).
2. Division euclidienne
   - M'entraîner : `c04b78f8` (6e), et les deux modèles neufs.
   - Me tester, à créer : écrire l'égalité en entier, n = b × q + r ; donner quotient et reste à partir d'une égalité
     juste dont le « reste » est trop grand (87 = 6 × 13 + 9).
3. Critères de divisibilité
   - M'entraîner : `e81493f7` (5e), `f7d51551` (3e), `943033bf`.
   - Me tester, à créer : cocher parmi 2, 3, 4, 5, 9 (tous les profils) ; cocher tous les chiffres qui rendent un nombre
     divisible par 3 ou par 9.
4. Tous les diviseurs
   - M'entraîner : `8cf8128d` et `815f1426` (5e), `5e6ce5a3` (le nombre de diviseurs est donné).
   - Me tester, à créer, sans dire combien il y en a (case ensemble, `answerKind: intervalles`) : nombre ordinaire ;
     carré parfait (la paire de deux nombres égaux).

Sans le niveau 2de : `faf57d3b`, `c05f73ee`, `e81493f7`, `8cf8128d`, `815f1426` (5e), `c04b78f8` (6e), `9c69a637` (CM2),
`f7d51551` (3e). `fa65910d` et `2be2c495` mélangent plusieurs objectifs : dans aucun paquet du groupe, ils restent au Bilan.

**Prouver avec des lettres : validé par David le 2026-12-29.** 13 modèles à créer.

5. Expression multiple d'un entier donné
   - M'entraîner : à créer, cocher les expressions toujours multiples de 3 (intrus 3n + 4) ; et les deux modèles de
     « Me tester ».
   - Me tester, à créer : compléter 6n + 15 = 3 × (…) ; même chose avec une somme à réduire d'abord, (4n + 1) + (2n + 5).
6. Expression paire ou impaire
   - M'entraîner et Me tester, à créer (tirés de `d264f7aa`) : n quelconque, « toujours paire / toujours impaire / selon
     n » (v1) ; n pair ou impair donné, n² + 1, 3n + 1… (v5).
7. Écrire 2 × (…) ou 2 × (…) + 1
   - M'entraîner : à créer, produit pair (v4 de `d264f7aa`) ; et les deux modèles de « Me tester ».
   - Me tester, à créer : montrer que c'est pair (v2) ; montrer que c'est impair (v3).
8. Choisir comment prouver
   - M'entraîner : `6ca8d5f8`.
   - Me tester, à créer, mêmes quatre choix partout (factoriser, poser la division euclidienne, donner un contre-exemple,
     vérifier pour trois valeurs de n) : « pour tout n », vrai ; « pour tout n », faux ; deux nombres donnés.
9. Compléter une démonstration
   - M'entraîner : `83082954`, `ae8fc470`.
   - Me tester, à créer, toutes les étapes à trous dans une seule question : somme de deux multiples de a ; carré d'un
     nombre impair.

`d264f7aa` mélange les objectifs 6 et 7 : dans aucun paquet, il reste au Bilan.

**Nombres premiers et fractions : validé par David le 2026-12-29.** 5 modèles à créer.

10. Nombre premier
    - M'entraîner : `415db113`, `2539c3fc`, `00f35c55` (3e).
    - Me tester, à créer : cocher les nombres premiers (pièges 1, 51, 57, 87, 91) ; un nombre entre 100 et 200, premier ou
      divisible par 7, 11 ou 13 (v3 de `415db113`).
11. Décomposer en facteurs premiers
    - M'entraîner : `afe95ea0`, `6458af89`, `77ab770d` (3e).
    - Me tester : `1550954d` (3e, réponse libre avec puissances, jusqu'à 2 500).
12. Fraction irréductible ou non
    - M'entraîner : `37ffa268`, `f15363a0` (3e).
    - Me tester, à créer : cocher les fractions irréductibles (pièges 91/65, 51/34 ; deux impairs, deux nombres dont un
      premier).
13. Rendre une fraction irréductible
    - M'entraîner : `9ffa1a39`, `cd02a2c3`, `90dca27a` (3e), `b0c57a57` (2de).
    - Me tester, à créer (tirés de `b0c57a57`) : facteurs communs 2 et 3 ; facteurs communs cachés, 7, 11 ou 13.
14. Calculer avec des fractions : **retiré, accord de David le 2026-12-29**. Double les objectifs 15 à 17 de « Choisir la bonne écriture : le
    calcul algébrique » (`2de-calcul-algebrique`, liste validée). `c8b439d7` reste au Bilan.

Tous les modèles de 3e cités n'ont pas le niveau 2de ; `37ffa268`, `f15363a0` et `cd02a2c3` sont déjà dans les séries du chapitre.

**Problèmes sur les entiers : validé par David le 2026-12-29.** 10 modèles à créer.

15. Quotient et reste
    - M'entraîner : `1f76360a`, `3f4bacc6` (6e), `1c7a2f93` (3e).
    - Me tester, à créer : le quotient et le reste (équipes complètes, élèves sans équipe) ; le quotient plus 1 (cars à
      réserver) ; le reste seul (quel jour de la semaine dans 100 jours).
16. Partage sans reste
    - M'entraîner : `57519bba` (5e), `49a3d8ad` (3e).
    - Me tester, à créer : le plus grand nombre de lots identiques et le contenu d'un lot ; cocher tous les nombres de lots
      possibles parmi cinq.
17. Deux évènements qui se reproduisent ensemble
    - M'entraîner : `967a9f5b` (5e), `f4a88e1a` (3e, déjà dans les séries du chapitre).
    - Me tester, à créer : au bout de combien de temps ; à quelle heure.
18. Entiers consécutifs
    - M'entraîner, à créer : écrire la somme de n, n + 1 et n + 2 en fonction de n ; et les deux modèles de « Me tester ».
    - Me tester, à créer (tirés de `53c55b4a`) : trois entiers consécutifs ; deux nombres pairs ou deux impairs consécutifs.

Les mots PGCD et PPCM ne sont pas dans le programme de 2de : les modèles neufs parlent de diviseur commun et de multiple
commun. `0bd51758` et `53c55b4a` mélangent plusieurs objectifs : dans aucun paquet.

**Propositions : validé par David le 2026-12-29.** 8 modèles à créer.

19. Proposition mathématique ou non
    - M'entraîner : `fa39b703`.
    - Me tester, à créer : cocher les propositions parmi cinq écritures tirées dans une réserve (proposition vraie,
      proposition fausse, expression, consigne).
20. Traduire une phrase
    - M'entraîner : `9207c6e6` ; `25449f2b` (1re spé, « pour tout » ou « il existe » caché dans une phrase).
    - Me tester, à créer : phrase → proposition « pour tout » ; phrase → proposition « il existe » ; proposition → phrase.
21. Négation d'une proposition simple
    - M'entraîner : `c4e19f99`.
    - Me tester, à créer : une inégalité ; une phrase (pair, multiple, parallèles, rectangle).
22. Vraie ou fausse
    - M'entraîner : `61d0571e`, `24fd6a10` (aussi dans les objectifs des suites de 1re spé : ne pas modifier).
    - Me tester, à créer, cocher toutes les propositions vraies (« vrai ou faux » se devine une fois sur deux) : quatre
      « pour tout » ; quatre « il existe ».

La négation d'un « pour tout » ou d'un « il existe » est de 1re spé (le BO de 2de dit « sans implication ni
quantificateurs ») : ni `cf2473fc`, ni `8020090c`, ni `0ab3faa5`.

**Implications et raisonnements : validé par David le 2026-12-29.** 12 modèles à créer.

23. Réciproque
    - M'entraîner : `5426cead`.
    - Me tester, à créer : implication sur des nombres (v1 de `5426cead`) ; implication de géométrie.
24. Contraposée
    - M'entraîner : `bed58c24`, et le modèle neuf.
    - Me tester : `bed58c24` (nombres, 2de et 1re spé) ; à créer : implication de géométrie.
25. Implication et réciproque, vraies ou fausses
    - M'entraîner : `e05203b0`, et les deux modèles neufs.
    - Me tester, à créer, mêmes quatre choix : multiples (v2 de `5426cead`) ; égalités et inégalités.
26. Contre-exemple
    - M'entraîner : `f98164b1`, `5be54667` (1re spé).
    - Me tester, à créer, l'élève écrit le nombre : « pour tout réel x, … » (v1 de `f98164b1`) ; « si …, alors … » sur des
      entiers (v3).
27. Choisir le raisonnement
    - M'entraîner : `8f161127`.
    - Me tester, à créer, mêmes quatre choix partout (donner un exemple, donner un contre-exemple, démontrer pour un nombre
      quelconque, vérifier sur quelques valeurs) : « il existe » vraie ; « pour tout » fausse ; « pour tout » vraie.
28. Disjonction des cas
    - M'entraîner : `6cd78094`.
    - Me tester, à créer : choisir les cas à distinguer ; compléter les deux cas, n pair et n impair.

**Conditions en Python : validé par David le 2026-12-29.** 4 modèles à créer.

29. Résultat d'un programme avec if et else
    - M'entraîner : `8b6f9e98` (4e, en langage naturel), `5bd3323d`.
    - Me tester, à créer : if / else, valeur égale au seuil comprise ; deux seuils, if / elif / else.
30. Écrire une fonction Python avec if et else
    - M'entraîner : `6c9c9649` (4e), `e2cc8a48`.
    - Me tester, à créer, l'élève écrit la fonction (bloc `python-a-ecrire`) : un seuil ; deux seuils.

Pas de test « a est multiple de b » dans « Me tester » : c'est l'algorithme 2-241, un approfondissement. Une case Python
n'est jamais tirée dans un contrôle (jugée dans le navigateur) ; elle marche dans un objectif, comme en 1re spé (« Quantifier le hasard »).
