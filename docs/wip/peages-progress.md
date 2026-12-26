# Les Péages — journal

## Reprendre ici

_Mis à jour le 2026-12-26 : chantier ouvert, relevé fait, phase 0 de l'étape 1 commencée._

- **État** : étape 1 (le bloc), phase 0. Rien n'est codé.
- **Prochaine action** : poser les questions Q3 à Q8 une par une (Q1 et Q2 tranchées), puis écrire les comportements (nominal, limite,
  erreur) et attendre la validation de David avant tout code.
- **En attente de David** : Q3, les filtres.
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

## Phase 0 de l'étape 1 (le bloc)

Questions à David, une par une :

- **Q1** : la forme de la salle ? → **Un quadrillage (David, 2026-12-26)** : entrée en haut à gauche, sortie en bas à
  droite, de case voisine en case voisine, chaque case une fois au plus.
- **Q2** : les nombres, les opérations et le niveau visé d'abord ? → **Relatifs entiers, + − × et carré (David,
  2026-12-26)**, dès la 4e ; la même salle sert en 2de par ses filtres. Aucune valeur au-delà de 100 (en distance à 0)
  sur le bon chemin. Fractions, racines et logarithmes : plus tard.
- **Q3** : les filtres : lesquels, et dès le premier lot ?
- **Q4** : une seule solution, ou tout chemin juste accepté ?
- **Q5** : l'élève voit-il la valeur changer pendant qu'il avance, ou calcule-t-il seul ?
- **Q6** : salle tirée par le bloc, ou écrite par l'auteur (éditeur de salles) ?
- **Q7** : le nom du bloc ?
- **Q8** : le découpage ?
