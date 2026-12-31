---
title: Objectifs de « Écrire l'infiniment grand et petit : les puissances » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Écrire l'infiniment grand et petit : les puissances » (3e)

## Reprendre ici

- **État** : étapes 1 et 2 validées ; étape 3 : les 41 modèles neufs sont en brouillon en prod et rangés (#4951, #4954,
  migration `20261231132054` appliquée le 2026-12-31, 41/41 contrôlés en base).
- **Prochaine action** : après la relecture, corriger s'il le faut (JSON, puis `create-questions --mettre-a-jour` par David),
  simuler `publier-lot.ts` pour chacun des quatre dossiers `scripts/questions/3e-objectifs-puissances-*`, David publie ;
  ensuite étape 4 (fichier des objectifs, généré depuis les paquets ci-dessous).
- **En attente de David** : la relecture des 41 brouillons dans `/dev/modeles` (points 3-004, 3-005, 3-052, 3-006, 3-007 ;
  objectif 11 sans point : recherche par titre « Calculer une expression avec des puissances »).
- **Pièges** : plusieurs modèles servent aussi en 4e, en 2de et en 1re générale (`78029184`, `2e9b26b0`, `bb9cff7b`,
  `15368b02`, `58e55361`…) : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-puissances`, retiré après #4954 ; en rouvrir un pour la suite.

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

**Calculer avec des puissances : validé par David le 2026-12-31.** 11 modèles à créer.

6. Multiplier des puissances d'un même nombre
   - M'entraîner : `27d0361f` (exposants positifs), `5b627bb7`, `bb9cff7b`, et les deux modèles neufs.
   - Me tester, à créer, puissance entière à écrire : deux exposants dont un négatif (3⁵ × 3⁻² ; erreurs : 3⁻¹⁰, 9³) ; un
     facteur sans exposant (5 × 5⁻³ ; erreur : 5⁻³).
7. Diviser des puissances d'un même nombre
   - M'entraîner : `8b213d74`, `743c0809`, `18761148`, et les deux modèles neufs.
   - Me tester, à créer : exposants positifs, résultat d'exposant parfois négatif (2³/2⁷ ; erreur : 2⁴) ; exposant négatif
     au dénominateur (3⁴/3⁻² ; erreur : 3²).
8. Multiplier des puissances de même exposant
   - M'entraîner : `2e9b26b0`, `58e55361`, et les deux modèles neufs.
   - Me tester, à créer : écrire une seule puissance (2⁵ × 3⁵ ; erreurs : 6¹⁰, 5⁵) ; calculer sans calculatrice
     (2⁴ × 5⁴, 4³ × 25³).
9. Calcul plus long, une seule puissance
   - M'entraîner : `69b33e85`, `8ac99be4`, `dc68386c`, et les deux modèles neufs.
   - Me tester, à créer : produit et quotient ((3⁵ × 3⁻²)/3⁴) ; un nombre à écrire d'abord comme une puissance
     ((2⁵ × 8)/2⁴).
10. Choisir la règle
    - M'entraîner : `78029184`, `31f959ed`, et le modèle neuf.
    - Me tester, à créer : associer quatre calculs tirés au sort à « ajouter les exposants », « soustraire les exposants »,
      « multiplier les bases », « aucune règle » (2³ + 2⁵, 2³ × 3²).
11. Expression qui mélange des puissances et d'autres opérations
    - M'entraîner : `9d9b2301`, `fbb2d0da`, et les deux modèles neufs.
    - Me tester, à créer : priorités (3 + 2 × (−3)² ; erreur : calculer 2 × (−3) d'abord) ; exposant négatif ou nul
      (6 × 2⁻¹ + 5⁰).

Sans `3` dans leurs niveaux : `27d0361f`, `2e9b26b0` (4e), `9d9b2301` (5e), `fbb2d0da` (2de).

Écartés : `1db08bdc` (fait double emploi avec `743c0809`) ; `d27844d5`, `bfcb17aa`, `634b55b8` (2de ; les modèles neufs
couvrent ces cas). Valeur d'une expression littérale : laissée au chapitre de calcul littéral.

**Notation scientifique : validé par David le 2026-12-31.** 11 modèles à créer.

12. Reconnaître une notation scientifique
    - M'entraîner : `dfc9a8af`, et le modèle neuf.
    - Me tester, à créer : parmi cinq écritures, cocher les notations scientifiques (3,2 × 10⁻⁵ et 7 × 10⁴, mais ni
      12 × 10³, ni 0,5 × 10⁶, ni 3,2 × 5⁴).
13. Nombre décimal → notation scientifique
    - M'entraîner : `cbae3564`, `953574d4`, et les deux modèles neufs.
    - Me tester, à créer : un grand nombre (45 200) ; un petit nombre (0,00032 ; erreurs : 10⁴, 10⁻⁵).
14. Notation scientifique → écriture décimale
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : exposant positif (3,2 × 10⁴ ; erreur : ajouter quatre zéros) ; exposant négatif (3,2 × 10⁻⁴).
15. Nombre déjà écrit avec une puissance de 10
    - M'entraîner : `70a2f308`, `75d8ec92`, `9f380957`, et les deux modèles neufs.
    - Me tester, à créer : le nombre devant est trop grand (45 × 10³) ; trop petit (0,6 × 10⁻²) ; erreurs : garder
      l'exposant, le corriger dans le mauvais sens.
16. Comparer
    - M'entraîner : `35e876ec`, et les deux modèles neufs.
    - Me tester, à créer : deux nombres, où le nombre devant trompe (3,2 × 10⁻⁵ et 9,8 × 10⁻⁶) ; ranger quatre nombres.
17. Produit ou quotient
    - M'entraîner : `73bf119c`, `37adfa34`, et les deux modèles neufs.
    - Me tester, à créer, résultat en notation scientifique : un produit, nombre devant à corriger
      ((4 × 10⁵) × (6 × 10⁻²)) ; un quotient, nombre devant à corriger ((3 × 10²)/(6 × 10⁵)).

Sans `3` dans leurs niveaux : `73bf119c`, `37adfa34` (2de).

Écartés : `a80f1a52` (2de, mêle 13 et 14) ; `41ede90b` (2de, fait double emploi avec 13) ; `0369c9ac` (2de, mêle tout) ;
`8a868817` (carte de cours).

**Problèmes : validé par David le 2026-12-31.** 9 modèles à créer.

18. Convertir avec les préfixes, de nano à giga
    - M'entraîner : `9530b38d`, `c3f8e006`, et les deux modèles neufs.
    - Me tester, à créer : vers l'unité de base, en notation scientifique (45 MW = 4,5 × 10⁷ W) ; de l'unité de base vers
      le préfixe (3,2 × 10⁻⁸ m = 32 nm).
19. Choisir l'opération
    - M'entraîner : `1d09df98`, `36de0e53`, et les deux modèles neufs.
    - Me tester, à créer, choix entre A × B, A ÷ B, B ÷ A et A + B : une situation de produit ; une situation de quotient
      (erreur : diviser dans le mauvais sens).
20. Combien de fois plus grand
    - M'entraîner : `f0ad3ff0`, et les deux modèles neufs.
    - Me tester, à créer : même unité (6 × 10⁻⁵ m et 2 × 10⁻⁷ m) ; unités différentes (0,1 mm et 100 nm).
21. Résoudre un problème
    - M'entraîner : `3a27da01`, `d95b5eff`, `65d05984`, et les trois modèles neufs.
    - Me tester, à créer : un total (produit) ; un nombre d'objets ou une durée (quotient) ; un problème où il faut d'abord
      mettre les grandeurs dans la même unité.

Sans `3` dans leurs niveaux : `9530b38d`, `c3f8e006` (2de).

Écartés : `35f82aad` (mêle 18 et 21 ; reste dans le Bilan) ; `204ac445` (2de, va jusqu'à téra) ; `0fe6015f` (4e, point de 4e).

**Total : 41 modèles à créer.**

## Étape 3 : les modèles neufs

- Scripts : `docs/wip/questions/objectifs-3e-puissances/g1.py` à `g4.py`. Une fois les `id` écrits dans les JSON,
  corriger le JSON, ne plus relancer les scripts.
- Espace insécable devant « : » partout (fonction `insecable` de `commun.py`) : sinon il passe seul à la ligne sur téléphone.
- Rangement : O10 sur « produit de puissances » (3-005), comme son voisin publié `78029184` ; O11 sur la notion
  « Puissances : calculs », sans point ; O9 sur « quotient » (3-052), O16 en 3-006, O17 en 3-007 (un seul point par modèle).
- La forme demandée est dite quand elle est exigée (« Écris le résultat sans puissance », « (nombre entier) »,
  « en notation scientifique »). Une forme différente mais égale est signalée comme telle, pas comptée fausse.
