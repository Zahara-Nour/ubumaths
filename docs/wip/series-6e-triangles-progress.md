# Chantier `series-6e-triangles` — séries « Je vérifie que j'ai compris », les triangles (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, composition proposée._

- **État** : découpage et composition proposés ensemble (validations 1 et 2), page à cocher publiée · **Prochaine
  action** : lire la réponse de David, puis phase 0 du lot (23 modèles neufs) et des erreurs prévues (8 cases) ·
  **En attente de David** : les 4 questions ci-dessous · **Pièges en cours** : 0 chapitre de classe lié (séries
  publiées nulle part tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Calculer un angle sans le mesurer : les triangles »**, `87350288-4554-4b59-8749-ea25ba527b62`,
  grades `6`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 7 points reliés : 6-173 (construire des triangles), 6-174 (propriétés angulaires des triangles particuliers), 6-175
  (somme des angles), 6-176 (l'utiliser : calculs, constructions, problèmes), 6-177 (médiatrices concourantes),
  6-178 (cercle circonscrit), 6-207 (construire le cercle circonscrit).
- Arbre : tous sur « Géométrie › Figures planes › triangles » (`892e4d01`), nœud sans enfant. Toutes les séries ont
  cette notion ; chaque groupe a un nom de groupe.
- BO (`cycle-3/6-espace.md`, « Triangles ») : positions variées ; « à l'aide du compas, l'élève remarque que la donnée
  de trois longueurs ne permet pas toujours de construire un triangle ». Ni démonstration (somme des angles démontrée
  en 5e), ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

7 modèles de 6e publiés, un par point, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf des « À savoir » : 4e98c2d6 v1, e4b77481 v2, v3, v7, c199bf10, ec11ca90 v1), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                    |
| ----- | ------------------------------------------------------------------------ |
| 6-173 | f06e45e8 (12 var. : 9 constructions, 3 « trois longueurs, un triangle ») |
| 6-174 | e4b77481 (7, angles des triangles particuliers)                          |
| 6-175 | 4e98c2d6 (2, la somme vaut 180°, trois mesures possibles ?)              |
| 6-176 | 7a3e2bc9 (5, calculer un angle)                                          |
| 6-177 | c199bf10 (2, troisième médiatrice, vrai ou faux)                         |
| 6-178 | ec11ca90 (2, centre, OB et OC d'après OA)                                |
| 6-207 | 0ecb0f0e (1, construire le cercle circonscrit)                           |

Préparation, de CM1-CM2 : 20907b18 v3 (isocèle, côté de même longueur), 6108cc4c v3 (codes de longueur), 5834743b v2
(codes d'angle), 5f2c283f v4 (nature d'après les longueurs), 3a888b08 (construire un triangle rectangle). Écartés : les
modèles « nommer une figure » qui mélangent triangles et quadrilatères ; les modèles de 5e.

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : 8 cases retenues sans erreur
prévue : e4b77481 v1, v2, v4 ; 7a3e2bc9 v1, v2, v3 ; ec11ca90 v2 (2 cases). Les modèles de la Préparation retenus en
ont (5c13d53e v4 et 6108cc4c v2 n'en ont pas, mais ne sont pas retenues). Les autres cases sont à choix ou à
construire.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-triangles-composition.py`](questions/series-6e-triangles-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/9qDEp99brpzgFRjjJgbb1B (capacité `db`).

| Partie                      | Groupes · types                                                                                                      | Séries | À écrire |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Construire un triangle   | Construire un triangle C M A · Trois longueurs, un triangle ? C M A · Bilan (8)                                      | 7      | 8        |
| 2. Les angles d'un triangle | Somme des angles d'un triangle C M A · Angles des triangles particuliers C M A · Problèmes d'angles M P · Bilan (15) | 9      | 11       |
| 3. Le cercle circonscrit    | Médiatrices et cercle circonscrit C M A P · Bilan (6)                                                                | 5      | 4        |
| Préparation                 | Les triangles au CM1 et au CM2 : 20907b18 v3 · 6108cc4c v3 · 5834743b v2 · 5f2c283f v4 · 3a888b08                    | 1      | 0        |

22 séries, 89 questions (comptées par le script de la composition ; cartes pour 0). **23 modèles à écrire**
(`grades: ['6']`) : 4 cartes (construire un triangle, somme des angles, triangles particuliers, cercle circonscrit),
4 vrai/faux, 11 Méthodes (instruments, étapes des deux constructions, trois longueurs, troisième angle, trois mesures,
isocèle, rectangle, construction après calcul, étapes du cercle circonscrit, nombre de médiatrices), 4 Problèmes (toit,
deux triangles côte à côte, maison, à égale distance de trois maisons).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Les triangles au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 8 cases des modèles repris : les écrire dans ce chantier, avec une phase 0 à part ?
   Recommandation : oui.
4. Méthode M4 « comparer la plus grande longueur à la somme des deux autres » : le BO de 6e en fait une remarque au
   compas (l'inégalité triangulaire est énoncée en 5e), mais f06e45e8 v8 la fait déjà dire (« KL est trop long »).
   La garder ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 7 points, 7 modèles de 6e et 8 de CM exportés et lus ; composition et page publiées.
