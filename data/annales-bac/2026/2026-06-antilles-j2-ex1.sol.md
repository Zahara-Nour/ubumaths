**Partie A**

1. L'énoncé donne $P(A_1)=0{,}96$. Un message reçu sans erreur est transmis sans erreur avec la probabilité $0{,}94$. Un message reçu avec des erreurs est corrigé avec la probabilité $0{,}35$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A_1:0.96
     A_2:0.94
     \overline{A_2}:0.06
   \overline{A_1}:0.04
     A_2:0.35
     \overline{A_2}:0.65
   ```
2. Les évènements $A_1$ et $\overline{A_1}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(A_2)&=&P(A_1\cap A_2)+P\left(\overline{A_1}\,\cap\,A_2\right)\\
   &=&0{,}96\times0{,}94+0{,}04\times0{,}35\\
   &=&0{,}9024+0{,}014\\
   &=&0{,}9164.\end{array}$$
3. On applique la définition d'une probabilité conditionnelle :

   $$P_{A_2}\left(\overline{A_1}\right)=\dfrac{P\left(\overline{A_1}\,\cap\,A_2\right)}{P(A_2)}=\dfrac{0{,}014}{0{,}9164}$$

   Donc $P_{A_2}\left(\overline{A_1}\right)\approx0{,}0153$.

   **Interprétation :** parmi les messages reçus sans erreur par le deuxième relai, environ 1,53 % comportaient des erreurs à leur arrivée au premier relai.

**Partie B**

1. La variable aléatoire $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}04$.
   1. On cherche $P(X=4)$ :

      $$P(X=4)=\dbinom{50}{4}\times0{,}04^4\times0{,}96^{46}$$

      À la calculatrice, $P(X=4)\approx0{,}09$.
   2. L'évènement contraire de « au moins un test est positif » est « aucun test n'est positif », c'est-à-dire $X=0$. Donc :

      $$P(X\geqslant1)=1-P(X=0)=1-0{,}96^{50}$$

      À la calculatrice, $P(X\geqslant1)\approx0{,}87$.
   3. D'après les formules de la loi binomiale :

      $$E(X)=np=50\times0{,}04=2$$

      et la variance vaut :

      $$V(X)=np(1-p)=2\times0{,}96=1{,}92.$$
2.
   1. On note $S=X_1+X_2+\cdots+X_{25}$, de sorte que $M=\dfrac{1}{25}S$.

      Par linéarité de l'espérance, $E(S)=25\times2=50$, donc :

      $$E(M)=\dfrac{1}{25}E(S)=\dfrac{50}{25}=2.$$

      Les $25$ variables sont indépendantes, donc la variance de leur somme est la somme de leurs variances : $V(S)=25\times1{,}92=48$. Comme $V(aS)=a^2V(S)$ :

      $$V(M)=\dfrac{1}{25^2}V(S)=\dfrac{48}{625}=0{,}0768.$$
   2. D'après l'indication, on minore $P(-3<M<7)$. L'intervalle $]{-}3\,;\,7[$ est centré en $2$, qui est l'espérance de $M$. L'évènement $-3<M<7$ s'écrit donc $\left|M-2\right|<5$, et son évènement contraire est $\left|M-2\right|\geqslant5$.

      On applique l'inégalité de Bienaymé-Tchebychev à $M$, avec $\delta=5$ :

      $$P\left(\left|M-2\right|\geqslant5\right)\leqslant\dfrac{V(M)}{5^2}$$

      Or $\dfrac{V(M)}{5^2}=\dfrac{0{,}0768}{25}=0{,}003\,072$. En passant à l'évènement contraire :

      $$\begin{array}{rcl}P(M<7)&=&P\left(\left|M-2\right|<5\right)\\
      &\geqslant&1-0{,}003\,072\\
      &\geqslant&0{,}996\,928\end{array}$$

      La probabilité que la moyenne des tests positifs soit strictement inférieure à $7$ est donc bien supérieure à $0{,}99$.

**Partie C**

1. On note $\mathcal{P}(n)$ la propriété : $p_{n+1}\leqslant p_n$.
   - **Initialisation.** $p_2=0{,}59\times0{,}96+0{,}35=0{,}9164$ et $p_1=0{,}96$. Donc $p_2\leqslant p_1$ : $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $p_{n+1}\leqslant p_n$. On multiplie par $0{,}59$, qui est positif, puis on ajoute $0{,}35$ :

     $$0{,}59\,p_{n+1}+0{,}35\leqslant0{,}59\,p_n+0{,}35$$

     Donc $p_{n+2}\leqslant p_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier $n\geqslant1$, $p_{n+1}\leqslant p_n$.
2. D'après la question précédente, la suite $(p_n)$ est décroissante. De plus, $p_n$ est une probabilité, donc $p_n\geqslant0$ : la suite est minorée par $0$. Toute suite décroissante et minorée converge, donc $(p_n)$ est convergente.
3. On note $\ell$ la limite de $(p_n)$. La suite $(p_{n+1})$ converge aussi vers $\ell$, et $0{,}59\,p_n+0{,}35$ tend vers $0{,}59\,\ell+0{,}35$. Par unicité de la limite :

   $$\begin{array}{rcl}\ell=0{,}59\,\ell+0{,}35&\iff&0{,}41\,\ell=0{,}35\\
   &\iff&\ell=\dfrac{0{,}35}{0{,}41}\end{array}$$

   La limite de la suite $(p_n)$ est $\ell=\dfrac{35}{41}$, soit environ $0{,}85$.
