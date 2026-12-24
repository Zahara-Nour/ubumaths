**Partie A**

1. On répète 10 fois, de façon indépendante, la même épreuve à deux issues : le client passe moins de 12 minutes à la station, avec la probabilité $0{,}25$, ou non. La variable $X$ compte le nombre de clients qui passent moins de 12 minutes. Elle suit donc la loi binomiale de paramètres $n=10$ et $p=0{,}25$.
2. « Au moins 4 clients » se traduit par $X\geqslant4$. L'évènement contraire est $X\leqslant3$. À la calculatrice :

   $$P(X\geqslant4)=1-P(X\leqslant3)\approx0{,}224.$$
3. L'espérance d'une loi binomiale est $np$, donc $E(X)=10\times0{,}25=2{,}5$.

   **Interprétation :** sur un grand nombre d'échantillons de 10 clients, il y a en moyenne $2{,}5$ clients par échantillon qui passent moins de 12 minutes à la station.

**Partie B**

1. Le troisième client attend que le premier libère la pompe, puis que le deuxième la libère, puis il alimente son véhicule. Le premier accède à la pompe au moment où le troisième arrive, donc :

   $$S=T_1+T_2+T_3.$$
2.
   1. Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(S)&=&E(T_1)+E(T_2)+E(T_3)\\
      &=&6+6+6\\
      &=&18.\end{array}$$

      **Interprétation :** dans cette situation, le troisième client passe en moyenne 18 minutes à la station.
   2. Les variables $T_1$, $T_2$ et $T_3$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

      $$\begin{array}{rcl}V(S)&=&V(T_1)+V(T_2)+V(T_3)\\
      &=&1+1+1\\
      &=&3.\end{array}$$
3. On cherche à minorer $P(14<S<22)$. Comme $14=18-4$ et $22=18+4$, l'évènement $14<S<22$ équivaut à $\left|S-18\right|<4$. Son évènement contraire est $\left|S-18\right|\geqslant4$.

   On applique l'inégalité de Bienaymé-Tchebychev à $S$, avec $E(S)=18$, $V(S)=3$ et $\delta=4$ :

   $$P\left(\left|S-18\right|\geqslant4\right)\leqslant\dfrac{V(S)}{4^2}$$

   c'est-à-dire $P\left(\left|S-18\right|\geqslant4\right)\leqslant\dfrac{3}{16}$. On passe à l'évènement contraire :

   $$P(14<S<22)\geqslant1-\dfrac{3}{16}$$

   Or $1-\dfrac{3}{16}=0{,}8125$ et $0{,}8125\geqslant0{,}81$. La probabilité que le troisième client passe entre 14 et 22 minutes à la station est donc bien supérieure ou égale à $0{,}81$.
