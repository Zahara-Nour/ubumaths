**Partie A**

Un jeu proposé dans une fête foraine consiste à effectuer trois tirs successivement sur une cible mouvante.

On a constaté que :

- si le joueur atteint la cible lors d'un tir, alors il ne l'atteint pas lors du tir suivant dans $65\,\%$ des cas ;
- si le joueur n'atteint pas la cible lors d'un tir, alors il l'atteint lors du tir suivant dans $50\,\%$ des cas.

La probabilité qu'un joueur atteigne la cible lors de son premier tir est de $0{,}6.$

*Pour tout évènement $A$, on note $p(A)$ sa probabilité et $\overline{A}$ l'évènement contraire de $A$.*

On choisit au hasard un joueur à ce jeu de tirs.

On considère les évènements suivants :

- $A_1$ : « Le joueur atteint la cible lors du $1^{\text{er}}$ tir » ;
- $A_2$ : « Le joueur atteint la cible lors du $2^{\text{e}}$ tir » ;
- $A_3$ : « Le joueur atteint la cible lors du $3^{\text{e}}$ tir ».

1. Recopier et compléter, avec les probabilités correspondantes sur chaque branche, l'arbre pondéré ci-dessous modélisant la situation.

   ```probtree
   A_1:0.6
     A_2:\;
       A_3:\;
       \overline{A_3}:\;
     \overline{A_2}:\;
       A_3:\;
       \overline{A_3}:\;
   \overline{A_1}:\;
     A_2:\;
       A_3:\;
       \overline{A_3}:\;
     \overline{A_2}:\;
       A_3:\;
       \overline{A_3}:\;
   ```

   Soit $X$ la variable aléatoire qui donne le nombre de fois où le joueur atteint sa cible au cours des trois tirs.
2. Montrer que la probabilité que le joueur atteigne exactement deux fois la cible au cours des trois tirs est égale à $0{,}4015.$
3. L'objectif de cette question est de calculer l'espérance de la variable aléatoire $X$, notée $E(X).$
   1. Recopier et compléter le tableau ci-dessous donnant la loi de probabilité de la variable aléatoire $X.$

      | $X=x_i$ | $0$ | $1$ | $2$ | $3$ |
      | :-: | :-: | :-: | :-: | :-: |
      | $p(X=x_i)$ | $0{,}1$ | … | … | $0{,}0735$ |

   2. Calculer $E(X).$
   3. Interpréter le résultat précédent dans le contexte de l'exercice.

**Partie B**

On considère $N$, un entier naturel supérieur ou égal à $1.$

Un groupe de $N$ personnes se présente à ce stand pour jouer à ce jeu dans des conditions identiques et indépendantes.

Un joueur est déclaré gagnant lorsqu'il atteint trois fois la cible.

On note $Y$ la variable aléatoire qui compte parmi les $N$ personnes le nombre de joueurs déclarés gagnants.

1. Dans cette question, $N=15.$
   1. Justifier que $Y$ suit une loi binomiale dont on déterminera les paramètres.
   2. Donner la probabilité, arrondie à $10^{-3}$, qu'exactement $5$ joueurs soient gagnants à ce jeu.
2. Par la méthode de votre choix, que vous expliciterez, déterminer le nombre minimum de personnes qui doivent se présenter à ce stand pour que la probabilité qu'il y ait au moins un joueur gagnant soit supérieure ou égale à $0{,}98.$
