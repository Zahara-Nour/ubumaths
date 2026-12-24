1. Dans le tableau, le quotient vaut $4$ pour $n=0$, puis il augmente de $1$ à chaque ligne. On conjecture que, pour tout entier naturel $n$ :

   $$\dfrac{4}{u_n}=n+4.$$
2. On note $\mathcal{P}(n)$ la propriété : $u_n>0$.
   - **Initialisation.** $u_0=1$ et $1>0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n>0$. Alors $4u_n>0$ et $u_n+4>0$. Le quotient de deux nombres strictement positifs est strictement positif, donc $u_{n+1}>0$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n>0$.
3. On étudie le signe de $u_{n+1}-u_n$. Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}u_{n+1}-u_n&=&\dfrac{4u_n-u_n(u_n+4)}{u_n+4}\\
   \;\\
   &=&\dfrac{-u_n^2}{u_n+4}\end{array}$$

   D'après la question **2**, $u_n>0$, donc $-u_n^2<0$ et $u_n+4>0$. Ainsi $u_{n+1}-u_n<0$ : la suite $(u_n)$ est décroissante.
4. La suite $(u_n)$ est décroissante et minorée par $0$. D'après le théorème de convergence des suites monotones, elle est convergente.
5. Pour tout entier naturel $n$, $u_{n+1}$ n'est pas nul, et :

   $$v_{n+1}=\dfrac{4}{u_{n+1}}=4\times\dfrac{u_n+4}{4u_n}=\dfrac{u_n+4}{u_n}$$

   On sépare en deux fractions :

   $$v_{n+1}=1+\dfrac{4}{u_n}=v_n+1$$

   La suite $(v_n)$ est donc arithmétique, de raison $1$ et de premier terme $v_0=\dfrac{4}{u_0}=4$.

   On en déduit que, pour tout entier naturel $n,$ $v_n=v_0+n\times1$, c'est-à-dire :

   $$v_n=n+4.$$

   La conjecture de la question **1** est démontrée.
6. Pour tout entier naturel $n$, $v_n=\dfrac{4}{u_n}$, donc $u_n=\dfrac{4}{v_n}$. D'après la question **5** :

   $$u_n=\dfrac{4}{n+4}.$$

   Or $\lim\limits_{n\to+\infty}(n+4)=+\infty$, donc, par quotient :

   $$\lim\limits_{n\to+\infty}u_n=0.$$
