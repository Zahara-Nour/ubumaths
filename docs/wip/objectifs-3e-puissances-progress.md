---
title: Objectifs de « Écrire l'infiniment grand et petit : les puissances » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Écrire l'infiniment grand et petit : les puissances » (3e)

## Reprendre ici

- **État** : étape 1 validée (21 objectifs) ; étape 2 : paquets du groupe 1 sur 4 validés.
- **Prochaine action** : étape 2, les paquets du groupe « Calculer avec des puissances ».
- **En attente de David** : la validation des paquets « Calculer avec des puissances ».
- **Pièges** : plusieurs modèles servent aussi en 4e, en 2de et en 1re générale (`78029184`, `2e9b26b0`, `bb9cff7b`,
  `15368b02`, `58e55361`…) : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-puissances`, branche `feat/objectifs-3e-puissances`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre en 3e : `b2604d73-b9ca-4269-9411-52d42af5529d`, en brouillon, aucune classe liée, aucun
  document, aucun objectif. Section « Les exercices » présente.
- 5 points du programme, tous attendus, aucun approfondissement.
- 15 séries : [`3-puissances.json`](../../scripts/series/chapitres/3-puissances.json).

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Exposants négatifs**

1. Calculer une puissance d'exposant négatif ou nul
2. Calculer l'inverse d'un nombre écrit avec l'exposant −1
3. Écrire une fraction sous la forme d'une puissance d'exposant négatif
4. Passer d'une puissance de 10 à l'écriture décimale, et inversement
5. Dire si une puissance est un nombre positif ou négatif

**Calculer avec des puissances**

6. Multiplier des puissances d'un même nombre
7. Diviser des puissances d'un même nombre
8. Multiplier des puissances qui ont le même exposant
9. Écrire un calcul plus long sous la forme d'une seule puissance
10. Choisir la règle de calcul qui convient, ou dire qu'il n'y en a pas
11. Calculer une expression qui mélange des puissances et d'autres opérations

**Notation scientifique**

12. Reconnaître un nombre écrit en notation scientifique
13. Écrire un nombre décimal en notation scientifique
14. Donner l'écriture décimale d'un nombre écrit en notation scientifique
15. Mettre en notation scientifique un nombre déjà écrit avec une puissance de 10
16. Comparer des nombres écrits en notation scientifique
17. Calculer un produit ou un quotient de nombres en notation scientifique

**Problèmes**

18. Convertir une grandeur avec les préfixes, de nano à giga
19. Choisir l'opération qui résout un problème avec des puissances de 10
20. Calculer combien de fois une grandeur est plus grande qu'une autre
21. Résoudre un problème avec de très grands ou de très petits nombres

### Points du programme

| Objectifs | Points (3-)                                                    |
| --------- | -------------------------------------------------------------- |
| 1 à 5     | 004                                                            |
| 6         | 005                                                            |
| 7         | 052                                                            |
| 8         | 005, et automatisme de 3e                                      |
| 9, 10     | 005, 052                                                       |
| 11        | automatisme de 3e (expression avec des puissances), sans point |
| 12 à 15   | 006                                                            |
| 16, 17    | 006, 007                                                       |
| 18 à 21   | 007                                                            |

Laissés de côté, car ils sont des points de 2de : puissance d'une puissance (2-260), ordre de grandeur (2-502).

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Exposants négatifs : validé par David le 2026-12-31.** 10 modèles à créer.

1. Calculer une puissance d'exposant négatif ou nul
   - M'entraîner : `62ffdd2e`, et les trois modèles neufs.
   - Me tester, à créer : nombre positif (2⁻³ ; erreurs : −8, −6, 1/6) ; nombre négatif ((−2)⁻³, (−3)⁻² ; erreur de
     signe) ; exposant 0 (7⁰, (−7)⁰ ; erreurs : 0, 7).
2. Inverse d'un nombre écrit avec l'exposant −1
   - M'entraîner : `65110463`, et les deux modèles neufs.
   - Me tester, à créer : nombre entier (5⁻¹ ; erreur : −5) ; fraction ((2/3)⁻¹, (1/4)⁻¹ ; erreur : −2/3).
3. Écrire une fraction comme une puissance d'exposant négatif
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : le dénominateur est une puissance ou un produit (1/5³, 1/(5 × 5 × 5)) ; le dénominateur est
     calculé, base donnée (1/8 = 2 puissance ?).
4. Puissance de 10 et écriture décimale
   - M'entraîner : `9fd3475d`, `2d8e7948` (exposants positifs), et les deux modèles neufs.
   - Me tester, à créer : 10⁻⁴ → écriture décimale ; 0,0001 → puissance de 10 (erreur : un zéro de trop ou de moins).
5. Signe d'une puissance
   - M'entraîner : `f6d63dfa`, et le modèle neuf.
   - Me tester, à créer : parmi quatre puissances, cocher les nombres négatifs (3⁻², (−3)⁻², (−3)⁻³, −3²).

Sans `3` dans leurs niveaux : `2d8e7948` (4e), `f6d63dfa` (2de).

Écartés : `15368b02` (mêle 1 et 3, et sert en 2de ; reste dans les Bilans) ; `747d5773` (2de, mêle entiers, décimaux et
fractions).
