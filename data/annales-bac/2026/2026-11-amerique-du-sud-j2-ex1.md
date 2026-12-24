Un sac opaque contient dix boules indiscernables au toucher et numérotées de $0$ à $9$.

Une partie d'un jeu consiste à tirer deux boules dans ce sac, successivement et sans remise, pour former un nombre à deux chiffres dont le premier chiffre est le numéro de la première boule tirée et le deuxième chiffre est le numéro de la deuxième boule tirée.

Par exemple, si l'on tire successivement la boule $6$ puis la boule $2$, le nombre formé est $62$.

**Partie A**

1. Justifier que l'on peut former $90$ nombres différents à l'aide de ce processus.
2. Pour gagner à ce jeu il faut réaliser l'évènement $S$ : « le nombre à deux chiffres ainsi formé contient deux chiffres tous deux inférieurs ou égaux à $5$ ».
   1. Combien de nombres gagnants sont possibles à l'issue de ce jeu ? Justifier.
   2. On note $P(S)$ la probabilité de l'évènement $S$.

      Montrer que $P(S)=\dfrac{1}{3}$.
3. Parmi tous les nombres à deux chiffres que l'on peut former en jouant à ce jeu, combien ont au moins un des deux chiffres le composant qui soit supérieur ou égal à $8$ ?

**Partie B**

Un joueur joue successivement $5$ parties de ce jeu, en remettant entre chaque partie les deux boules tirées dans le sac.

On note alors $X$ la variable aléatoire égale au nombre de parties gagnées par ce joueur, c'est-à-dire le nombre de fois où il réalise l'évènement $S$.

On rappelle que $P(S)=\dfrac{1}{3}$.

1. On admet que la variable aléatoire $X$ suit une loi binomiale.

   Préciser les paramètres de cette loi.
2. Déterminer, à $10^{-3}$ près, la probabilité que ce joueur gagne exactement deux parties.
3. Déterminer l'espérance de $X$ et interpréter le résultat dans le contexte de l'exercice.
4. Soit $n$ un entier naturel non nul.

   On considère ici que le joueur joue $n$ parties de ce jeu, en remettant entre chaque partie les deux boules tirées dans le sac, et on note $Y$ la variable aléatoire égale au nombre de parties gagnées par ce joueur.

   1. Montrer que $P(Y\geqslant1)=1-\left(\dfrac{2}{3}\right)^n$.
   2. Combien de parties ce joueur doit-il jouer au minimum pour que la probabilité qu'il en gagne au moins une soit supérieure ou égale à $0{,}99$ ?

**Partie C**

*Cette partie est indépendante des parties* **A** *et* **B**.

On note $Z$ la variable aléatoire qui à une partie de ce jeu associe le nombre à deux chiffres obtenu après une partie.

Dans la suite on admet que : $E(Z)=49{,}5$ et $V(Z)=815$.

1. En utilisant l'inégalité de Bienaymé-Tchebychev, montrer que l'on a :

   $$P\left(\left|Z-49{,}5\right|\geqslant40\right)\leqslant0{,}51$$
2. En déduire que le nombre à deux chiffres obtenu à ce jeu a au moins $49\,\%$ de chances d'être compris entre $10$ et $89$.
