1. Avec $u_0=2$ :

   $$u_1=\dfrac{2\times2+1}{2+2}=\dfrac{5}{4}.$$
2.
   1. $a_0=\dfrac{u_0}{u_0-1}=\dfrac{2}{1}=2$.

      Comme $u_1-1=\dfrac{1}{4}$, on a $a_1=\dfrac{u_1}{u_1-1}=\dfrac{5}{4}\times4=5$.
   2. Soit $n$ un entier naturel. On calcule d'abord $u_{n+1}-1$ :

      $$u_{n+1}-1=\dfrac{2u_n+1-(u_n+2)}{u_n+2}=\dfrac{u_n-1}{u_n+2}$$

      Or $a_{n+1}=\dfrac{u_{n+1}}{u_{n+1}-1}$, donc :

      $$a_{n+1}=\dfrac{2u_n+1}{u_n+2}\times\dfrac{u_n+2}{u_n-1}=\dfrac{2u_n+1}{u_n-1}$$

      D'autre part :

      $$3a_n-1=\dfrac{3u_n-(u_n-1)}{u_n-1}=\dfrac{2u_n+1}{u_n-1}$$

      Donc $a_{n+1}=3a_n-1$.
   3. On note $\mathcal{P}(n)$ la propriété : $a_n\geqslant3n-1$.
      - **Initialisation.** $a_1=5$ et $3\times1-1=2$. Comme $5\geqslant2$, $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $a_n\geqslant3n-1$. Alors :

        $$\begin{array}{rcl}a_{n+1}&=&3a_n-1\\
        &\geqslant&3(3n-1)-1\\
        &=&9n-4\end{array}$$

        On veut obtenir $a_{n+1}\geqslant3(n+1)-1$, c'est-à-dire $a_{n+1}\geqslant3n+2$. Or $(9n-4)-(3n+2)=6n-6\geqslant0$, car $n\geqslant1$. Donc $a_{n+1}\geqslant9n-4\geqslant3n+2$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant1$, $a_n\geqslant3n-1$.
   4. $\lim\limits_{n\to+\infty}(3n-1)=+\infty$ et $a_n\geqslant3n-1$ pour tout $n\geqslant1$. Par comparaison :

      $$\lim\limits_{n\to+\infty}a_n=+\infty.$$
3.
   1. Soit $n$ un entier naturel. On part de la définition de $a_n$ :

      $$a_n-1=\dfrac{u_n-(u_n-1)}{u_n-1}=\dfrac{1}{u_n-1}$$

      Ce nombre n'est pas nul, donc on peut diviser par $a_n-1$ :

      $$\dfrac{a_n}{a_n-1}=\dfrac{u_n}{u_n-1}\times(u_n-1)=u_n.$$
   2. Quand $n$ tend vers $+\infty$, le quotient $\dfrac{a_n}{a_n-1}$ est une forme indéterminée. On le transforme :

      $$u_n=\dfrac{(a_n-1)+1}{a_n-1}=1+\dfrac{1}{a_n-1}$$

      Comme $\lim\limits_{n\to+\infty}a_n=+\infty$, on a $\lim\limits_{n\to+\infty}\dfrac{1}{a_n-1}=0$, donc :

      $$\lim\limits_{n\to+\infty}u_n=1.$$
4.
   1. La boucle calcule les termes de la suite tant que $u_n-1>p$. La valeur `n` renvoyée est donc le plus petit entier $n$ tel que $u_n-1\leqslant p$, et `u` est la valeur de $u_n$ correspondante.

      La suite décroît vers $1$ : à partir de ce rang, l'écart entre $u_n$ et sa limite $1$ est inférieur ou égal à $p$.
   2. Pour $p=0{,}001$, on trouve $n=6$.

      *Vérification :* $u_n-1=\dfrac{1}{a_n-1}$, avec $a_5=365$ et $a_6=1094$.
      - Pour $n=5$ : $u_5-1=\dfrac{1}{364}\approx0{,}0027$, plus grand que $p$.
      - Pour $n=6$ : $u_6-1=\dfrac{1}{1093}\approx0{,}0009$, plus petit que $p$.
