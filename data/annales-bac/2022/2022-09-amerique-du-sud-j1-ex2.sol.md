1.
   1. On applique la relation de récurrence :

      $$u_1=\dfrac{1}{5}\times4^2=\dfrac{16}{5}=3{,}2$$

      puis

      $$u_2=\dfrac{1}{5}\times3{,}2^2=\dfrac{10{,}24}{5}=2{,}048.$$
   2. La variable `u` part de $u_0=4$. Il faut appliquer $p$ fois la relation de récurrence. Or `range(1, p+1)` parcourt les entiers de $1$ à $p$, c'est-à-dire $p$ valeurs.

      ```python
      def suite_u(p):
          u = 4
          for i in range(1, p+1):
              u = u**2/5
          return u
      ```
2.
   1. On note $\mathcal{P}(n)$ la propriété : $0<u_n\leqslant4$.
      - **Initialisation.** $u_0=4$ et $0<4\leqslant4$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0<u_n\leqslant4$. La fonction carré est strictement croissante sur $[0\,;\,+\infty[$, donc $0<u_n^2\leqslant16$. On multiplie par $\dfrac{1}{5}$, qui est positif :

        $$0<u_{n+1}\leqslant3{,}2$$

        Comme $3{,}2\leqslant4$, on a $0<u_{n+1}\leqslant4$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $0<u_n\leqslant4.$
   2. Soit $n$ un entier naturel. On étudie le signe de la différence :

      $$u_{n+1}-u_n=\dfrac{1}{5}u_n^2-u_n=\dfrac{u_n(u_n-5)}{5}$$

      D'après la question précédente, $u_n>0$ et $u_n\leqslant4$, donc $u_n-5<0$. Ainsi $u_{n+1}-u_n<0$ : la suite $(u_n)$ est décroissante.
   3. La suite $(u_n)$ est décroissante et minorée par $0$. D'après le théorème de la limite monotone, elle est convergente.
3.
   1. On a $u_{n+1}=f(u_n)$, où $f$ est la fonction $x\mapsto\dfrac{1}{5}x^2$. La suite $(u_n)$ converge vers $\ell$ et $f$ est continue sur $\mathbb{R}$, donc $(f(u_n))$ converge vers $f(\ell)$. Or $(u_{n+1})$ converge aussi vers $\ell$. Par unicité de la limite :

      $$\ell=\dfrac{1}{5}\ell^2.$$
   2. On résout cette équation :

      $$\begin{array}{rcl}\ell=\dfrac{1}{5}\ell^2&\iff&\ell^2-5\ell=0\\
      &\iff&\ell(\ell-5)=0\end{array}$$

      Donc $\ell=0$ ou $\ell=5$. Or $u_n\leqslant4$ pour tout $n$, donc $\ell\leqslant4$. La valeur $5$ est exclue : $\ell=0$.
4.
   1. Soit $n$ un entier naturel. Comme $u_n>0$, on peut utiliser les propriétés du logarithme :

      $$\begin{array}{rcl}v_{n+1}&=&\ln\left(\dfrac{u_n^2}{5}\right)\\
      \;\\
      &=&\ln(u_n^2)-\ln(5)\\
      &=&2\ln(u_n)-\ln(5)\\
      &=&2v_n-\ln(5).\end{array}$$
   2. Soit $n$ un entier naturel. D'après la question précédente :

      $$\begin{array}{rcl}w_{n+1}&=&v_{n+1}-\ln(5)\\
      &=&2v_n-2\ln(5)\\
      &=&2\left(v_n-\ln(5)\right)\\
      &=&2w_n\end{array}$$

      La suite $(w_n)$ est donc géométrique de raison $2$.
   3. Son premier terme est $w_0=v_0-\ln(5)$, avec $v_0=\ln(4)$. Donc :

      $$w_0=\ln(4)-\ln(5)=\ln\left(\dfrac{4}{5}\right)$$

      Comme $(w_n)$ est géométrique de raison $2$, pour tout entier naturel $n$ :

      $$w_n=\ln\left(\dfrac{4}{5}\right)\times2^n$$

      Or $v_n=w_n+\ln(5)$, donc :

      $$v_n=\ln\left(\dfrac{4}{5}\right)\times2^n+\ln(5).$$
5. Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$. De plus, $0{,}8<1$, donc $\ln(0{,}8)<0$, c'est-à-dire $\ln\left(\tfrac{4}{5}\right)<0$. Par produit, puis par somme :

   $$\lim\limits_{n\to+\infty}v_n=-\infty.$$

   Par définition de $v_n$, on a $u_n=\mathrm{e}^{v_n}$. Or $\lim\limits_{x\to-\infty}\mathrm{e}^x=0$, donc :

   $$\lim\limits_{n\to+\infty}u_n=0.$$

   On retrouve bien $\ell=0$.
