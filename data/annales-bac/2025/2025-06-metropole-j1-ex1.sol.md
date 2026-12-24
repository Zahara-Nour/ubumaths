1. Les quatre groupes se partagent toute la population : $P(O)=1-0{,}45-0{,}1-0{,}03=0{,}42$. Pour chaque groupe, la probabilité de $\overline{R}$ s'obtient en retranchant à $1$ celle de $R$.

   ```probtree
   A:0.45
     R:0.85
     \overline{R}:0.15
   B:0.1
     R:0.84
     \overline{R}:0.16
   AB:0.03
     R:0.82
     \overline{R}:0.18
   O:0.42
     R:\;
     \overline{R}:\;
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P(B\cap R)&=&P(B)\times P_B(R)\\
   &=&0{,}1\times0{,}84\\
   &=&0{,}084.\end{array}$$

   **Interprétation :** 8,4 % des individus de la population française sont du groupe B avec un rhésus positif.
3. Les évènements $A$, $B$, $AB$ et $O$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(R)&=&P(A\cap R)+P(B\cap R)\\
   &&{}+P(AB\cap R)+P(O\cap R)\end{array}$$

   On calcule les deux probabilités qui manquent :

   - $P(A\cap R)=0{,}45\times0{,}85=0{,}3825$ ;
   - $P(AB\cap R)=0{,}03\times0{,}82=0{,}0246$.

   La somme des trois premiers termes vaut $0{,}3825+0{,}084+0{,}0246=0{,}4911$, donc :

   $$P(O\cap R)=0{,}8397-0{,}4911=0{,}3486$$

   On en déduit :

   $$P_O(R)=\dfrac{P(O\cap R)}{P(O)}=\dfrac{0{,}3486}{0{,}42}=0{,}83.$$
4. Un donneur universel est du groupe O et de rhésus négatif. On cherche donc $P\left(O\cap\overline{R}\right)$. Comme $P_O\left(\overline{R}\right)=1-0{,}83=0{,}17$ :

   $$\begin{array}{rcl}P\left(O\cap\overline{R}\right)&=&P(O)\times P_O\left(\overline{R}\right)\\
   &=&0{,}42\times0{,}17\\
   &=&0{,}0714.\end{array}$$
5.
   1. Choisir une personne est une épreuve de Bernoulli : le succès est « la personne est un donneur universel », de probabilité $0{,}0714$.

      On répète cette épreuve 100 fois. Le choix est assimilé à un tirage avec remise, donc les épreuves sont identiques et indépendantes. La variable $X$ compte les succès : elle suit la loi binomiale de paramètres $n=100$ et $p=0{,}0714$.
   2. « Au plus 7 » se traduit par $X\leqslant7$. À la calculatrice, $P(X\leqslant7)\approx0{,}577$.
   3. Pour une loi binomiale, $E(X)=np$ et $V(X)=np(1-p)$ :

      $$E(X)=100\times0{,}0714=7{,}14$$

      $$V(X)=7{,}14\times(1-0{,}0714)=6{,}630\,204$$

      La variance est donc égale à $6{,}63$ à $10^{-2}$ près.
6.
   1. $M_N$ est la moyenne des nombres de donneurs universels obtenus dans les échantillons des $N$ villes. Elle représente le nombre moyen de donneurs universels par échantillon de 100 personnes.
   2. Par linéarité de l'espérance :

      $$E(M_N)=\dfrac{1}{N}\left(E(X_1)+\ldots+E(X_N)\right)$$

      Chacune de ces $N$ espérances est égale à $7{,}14$, donc :

      $$E(M_N)=\dfrac{1}{N}\times N\times7{,}14=7{,}14.$$
   3. Les variables $X_1$, …, $X_N$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

      $$V(X_1+\ldots+X_N)=N\times6{,}63$$

      De plus, $V(aY)=a^2\,V(Y)$ pour tout réel $a$ et toute variable aléatoire $Y$. Avec $a=\dfrac{1}{N}$ :

      $$V(M_N)=\dfrac{1}{N^2}\times N\times6{,}63=\dfrac{6{,}63}{N}.$$
   4. L'intervalle $]7\,;\,7{,}28[$ est centré en $7{,}14=E(M_N)$, et chacune de ses bornes est à la distance $0{,}14$ du centre. Donc :

      $$P(7<M_N<7{,}28)=P\left(\left|M_N-7{,}14\right|<0{,}14\right)$$

      L'inégalité de Bienaymé-Tchebychev, avec $\delta=0{,}14$, donne une majoration de la probabilité de l'évènement contraire :

      $$P\left(\left|M_N-7{,}14\right|\geqslant0{,}14\right)\leqslant\dfrac{6{,}63}{N\times0{,}14^2}$$

      On en déduit :

      $$P(7<M_N<7{,}28)\geqslant1-\dfrac{6{,}63}{0{,}0196\,N}$$

      Cette inégalité permet d'affirmer que la probabilité est au moins égale à $0{,}95$ lorsque :

      $$\dfrac{6{,}63}{0{,}0196\,N}\leqslant0{,}05\iff N\geqslant\dfrac{6{,}63}{0{,}0196\times0{,}05}$$

      Or $\dfrac{6{,}63}{0{,}0196\times0{,}05}\approx6\,765{,}3$. La plus petite valeur de $N$ est donc $6\,766$.
