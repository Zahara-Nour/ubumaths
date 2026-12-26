# Les Péages — journal

## Reprendre ici

_Mis à jour le 2026-12-26 : chantier ouvert, relevé fait, phase 0 de l'étape 1 commencée._

- **État** : étape 1 (le bloc), phase 0. Rien n'est codé.
- **Prochaine action** : poser les questions Q7 et Q8 une par une (Q1 à Q6 tranchées), puis écrire les comportements (nominal, limite,
  erreur) et attendre la validation de David avant tout code.
- **En attente de David** : Q7, le nom du bloc et l'énoncé.
- **Maquette jouable** (page privée de David) : <https://claude.ai/artifact/XbpcLkrpgbyKQHQrq8Qxs8>.
- **Pièges** : `pnpm test:verifs <sujet>` dans un worktree du même nom joue toute la suite : écrire
  `'verifs/<fichier>\.spec'`.
- **Worktree** : `../ubumaths-wt-peages`, branche `feat/peages`.

Démarche : [nouveau-defi.md](../pratiques/nouveau-defi.md) · piste 2 de
[jeux-mathematiques-idees.md](jeux-mathematiques-idees.md).

## L'idée

Un nombre part d'une valeur donnée et traverse des guichets. Certains le **transforment** (« + 5 », « × (−2) »,
« au carré »), d'autres le **filtrent** (« passe si > 3 »). L'élève trouve le chemin qui donne la valeur demandée à la
sortie.

## Relevé (2026-12-26)

- **Patron le plus proche** : le labyrinthe de nombres (` ```labyrinthe `). Il donne déjà la grille HTML où l'élève
  touche des cases voisines, l'effacement de la dernière, la graine, le chemin écrit en réponse, le corrigé et le PDF.
- **Différence de fond** : dans le labyrinthe, une case est bonne ou mauvaise en soi. Ici, elle dépend du nombre qui
  arrive, donc du chemin : il faut un solveur.

### Salles à solution unique (essai jetable, non commité)

Guichets tirés au hasard, 400 à 1 500 salles par ligne, valeurs entre −200 et 200, un guichet pris au plus une fois. Part des
salles où au moins une valeur de sortie n'est atteinte que par un seul chemin, selon les opérations tirées :

| Forme de la salle                      | Chemins | Salles utilisables |
| -------------------------------------- | ------- | ------------------ |
| Quadrillage 3 × 3, d'un coin à l'autre | 12      | 71 à 84 %          |
| Quadrillage 4 × 3                      | 38      | 72 à 86 %          |
| Quadrillage 4 × 4                      | 184     | 72 à 87 %          |
| 3 rangées de 3, un guichet par rangée  | 27      | 90 à 95 %          |
| 4 rangées de 3                         | 81      | 89 à 93 %          |
| 4 guichets à mettre dans l'ordre       | 24      | 12 à 24 %          |
| 5 guichets à mettre dans l'ordre       | 120     | 8 à 14 %           |

Chercher toutes les solutions d'une salle prend moins de 0,1 ms en Python. Pas mesuré : si ces salles sont
**intéressantes** (détour utile, filtre qui sert, valeurs calculables de tête).

### Salles qui tiennent les règles de Q2 et Q3 (essai jetable, 2026-12-26)

Relatifs entiers, un quart de filtres, au plus 100 sur le bon chemin, 1 200 à 3 000 salles par ligne. « Détour » : le bon
chemin est plus long que le plus court.

| Salle | Une seule solution | et un filtre utile | et un détour |
| ----- | ------------------ | ------------------ | ------------ |
| 3 × 3 | 65 à 72 %          | 25 à 27 %          | 6 à 7 %      |
| 4 × 3 | 63 à 74 %          | 40 à 45 %          | 21 à 29 %    |
| 4 × 4 | 63 à 74 %          | 52 à 62 %          | 40 à 51 %    |

## Phase 0 de l'étape 1 (le bloc)

Questions à David, une par une :

- **Q1** : la forme de la salle ? → **Un quadrillage (David, 2026-12-26)** : entrée en haut à gauche, sortie en bas à
  droite, de case voisine en case voisine, chaque case une fois au plus.
- **Q2** : les nombres, les opérations et le niveau visé d'abord ? → **Relatifs entiers, + − × et carré (David,
  2026-12-26)**, dès la 4e ; la même salle sert en 2de par ses filtres. Aucune valeur au-delà de 100 (en distance à 0)
  sur le bon chemin. Fractions, racines et logarithmes : plus tard.
- **Q3** : les filtres du premier lot ? → **Comparaison, distance (`|x − 2| < 5`) et multiple (pair compris), au choix
  de l'auteur (David, 2026-12-26)**. Au moins un filtre sert vraiment : sans les filtres, un autre chemin donnerait
  aussi la bonne valeur.
- **Q4** : une seule solution, ou tout chemin juste accepté ? → **Une seule solution au tirage, et un juge qui refait
  le calcul (David, 2026-12-26)** : il suit le chemin de l'élève et dit où il casse (filtre qui bloque, avec la valeur ;
  valeur obtenue à la sortie).
- **Q5** : l'élève voit-il la valeur changer pendant qu'il avance ? → **Non, il calcule seul (David, 2026-12-26, après
  avoir reçu la maquette)**. Le corrigé montre la valeur case par case. À reposer pour la récréation.
- **Q6** : salle tirée par le bloc, ou écrite par l'auteur ? → **Tirée par le bloc (David, 2026-12-26)**, d'après les
  réglages de l'auteur ; chaque élève a la sienne. Pas d'éditeur de salles pour l'instant. Avant les modèles, regarder un
  échantillon de salles pour écarter les réglages qui donnent des énigmes plates.
- **Q7** : le nom du bloc ?
- **Q8** : le découpage ?
