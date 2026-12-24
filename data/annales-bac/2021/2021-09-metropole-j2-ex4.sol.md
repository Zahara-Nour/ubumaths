1. Avec $u_0=16$ et $v_0=5$ :

   $$u_1=\dfrac{3\times16+2\times5}{5}=\dfrac{58}{5}=11{,}6$$

   et

   $$v_1=\dfrac{16+5}{2}=\dfrac{21}{2}=10{,}5.$$
2.
   1. Soit $n$ un entier naturel. On réduit au même dénominateur :

      $$\begin{array}{rcl}w_{n+1}&=&u_{n+1}-v_{n+1}\\
      \;\\
      &=&\dfrac{3u_n+2v_n}{5}-\dfrac{u_n+v_n}{2}\\
      \;\\
      &=&\dfrac{6u_n+4v_n-5u_n-5v_n}{10}\\
      \;\\
      &=&\dfrac{u_n-v_n}{10}\\
      \;\\
      &=&0{,}1\,w_n\end{array}$$

      La suite $(w_n)$ est donc géométrique de raison $0{,}1$. Son premier terme est $w_0=16-5=11$.

      Pour tout entier naturel $n$, $w_n=11\times0{,}1^n$.
   2. Pour tout entier naturel $n$, $0{,}1^n>0$, donc $w_n>0$ : la suite $(w_n)$ est strictement positive.

      Comme $-1<0{,}1<1$, $\lim\limits_{n\to+\infty}0{,}1^n=0$. Par produit :

      $$\lim\limits_{n\to+\infty}w_n=0.$$
3.
   1. Soit $n$ un entier naturel :

      $$\begin{array}{rcl}u_{n+1}-u_n&=&\dfrac{3u_n+2v_n-5u_n}{5}\\
      \;\\
      &=&\dfrac{-2(u_n-v_n)}{5}\\
      \;\\
      &=&-0{,}4\,w_n.\end{array}$$
   2. Pour tout entier naturel $n$, $w_n>0$ d'après la question 2.b, donc $-0{,}4\,w_n<0.$ Ainsi $u_{n+1}-u_n<0$ : la suite $(u_n)$ est décroissante.
   3. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant5$.

      **Initialisation.** $u_0=16$ et $16\geqslant5$, donc $\mathcal{P}(0)$ est vraie.

      **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant5$. D'après le résultat admis à la question b, on a aussi $v_n\geqslant5.$ On en déduit :

      $$3u_n+2v_n\geqslant3\times5+2\times5=25$$

      On divise par $5$ et on obtient $u_{n+1}\geqslant5$. La propriété $\mathcal{P}(n+1)$ est vraie.

      **Conclusion.** Pour tout entier naturel $n,$ $u_n\geqslant5$.

      **Convergence.** La suite $(u_n)$ est décroissante et minorée par $5$. D'après le théorème de convergence des suites monotones, elle converge.
4.
   1. Pour tout entier naturel $n$, $w_n=u_n-v_n$. Les suites $(u_n)$ et $(v_n)$ convergent vers $\ell$ et $\ell'$, donc, par différence, $(w_n)$ converge vers $\ell-\ell'$.

      Or $(w_n)$ converge vers $0$, d'après la question 2.b. La limite d'une suite est unique, donc $\ell-\ell'=0$, c'est-à-dire $\ell=\ell'$.
   2. Soit $n$ un entier naturel. On remplace $u_{n+1}$ et $v_{n+1}$ par leurs expressions :

      $$\begin{array}{rcl}c_{n+1}&=&5u_{n+1}+4v_{n+1}\\
      &=&(3u_n+2v_n)+2(u_n+v_n)\\
      &=&5u_n+4v_n\\
      &=&c_n\end{array}$$

      La suite $(c_n)$ est donc constante, égale à son premier terme :

      $$c_0=5\times16+4\times5=80+20=100$$

      Pour tout entier naturel $n$, $c_n=100$.
   3. Pour tout entier naturel $n$, $5u_n+4v_n=100$. Le membre de gauche a pour limite $5\ell+4\ell'$, donc $5\ell+4\ell'=100$. Or $\ell=\ell'$, donc $9\ell=100$ et :

      $$\ell=\ell'=\dfrac{100}{9}.$$

      *Vérification :* $\dfrac{100}{9}\approx11{,}11$, et à la calculatrice $u_3=11{,}116$ et $v_3=11{,}105$.
