**Partie A**

1. Pour tout $x>-1{,}5$, $g(x)=\ln(2x+3)-1-x$.

   Quand $x$ tend vers $-1{,}5$ par valeurs supérieures, $2x+3$ tend vers $0$ en restant strictement positif. Or $\lim\limits_{X\to0}\ln X=-\infty$, donc $\ln(2x+3)$ tend vers $-\infty$ par composition.

   De plus, $-1-x$ tend vers $0{,}5$. Par somme, **$g$ a pour limite $-\infty$ en $-1{,}5$**.
2. La fonction $g$ est dérivable sur $]{-}1{,}5\,;\,+\infty[$. La dérivée de $\ln u$ est $\dfrac{u'}{u}$, avec ici $u(x)=2x+3$. Donc, pour tout $x>-1{,}5$ :

   $$g'(x)=\dfrac{2}{2x+3}-1=\dfrac{2-(2x+3)}{2x+3}$$

   c'est-à-dire

   $$g'(x)=\dfrac{-2x-1}{2x+3}$$

   Sur cet intervalle, $2x+3>0$ : $g'(x)$ a le signe de $-2x-1$. Or $-2x-1>0$ équivaut à $x<-0{,}5$.

   ```variation
   variable: x
   domain: ]-1.5, -0.5, +inf

   sign: g'(x)
     -1.5: ||
     -1.5,-0.5: +
     -0.5: z
     -0.5,+inf: -

   variation: g(x)
     -1.5: ||, right, -inf, bottom
     -0.5: g(-0.5), top
     +inf: -inf, bottom
   ```

   La fonction $g$ est strictement croissante sur $]{-}1{,}5\,;\,-0{,}5]$, puis strictement décroissante sur $[-0{,}5\,;\,+\infty[$. Son maximum est :

   $$\begin{array}{rcl}g(-0{,}5)&=&\ln(2)-1+0{,}5\\
   &=&\ln(2)-0{,}5\approx0{,}19\end{array}$$
3.
   1. Sur l'intervalle $]{-}0{,}5\,;\,+\infty[$, la fonction $g$ est continue, car dérivable, et strictement décroissante.

      De plus, $g(-0{,}5)=\ln(2)-0{,}5>0$ et $\lim\limits_{x\to+\infty}g(x)=-\infty$, donc $0$ est compris entre $g(-0{,}5)$ et la limite de $g$ en $+\infty$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ dans $]{-}0{,}5\,;\,+\infty[$.
   2. À la calculatrice, $g(0{,}25)\approx0{,}003$ et $g(0{,}26)\approx-0{,}002$. Donc $g(0{,}25)>0>g(0{,}26)$, c'est-à-dire $g(0{,}25)>g(\alpha)>g(0{,}26)$.

      Comme $g$ est strictement décroissante sur $]{-}0{,}5\,;\,+\infty[$ :

      $$0{,}25<\alpha<0{,}26.$$

**Partie B**

1. On calcule d'abord les images des bornes :
   - $f(-1)=\ln(-2+3)-1=\ln(1)-1=-1$ ;
   - $g(\alpha)=0$, c'est-à-dire $f(\alpha)-\alpha=0$, donc $f(\alpha)=\alpha$.

   Soit $x\in[-1\,;\,\alpha]$. La fonction $f$ est croissante sur $]{-}1{,}5\,;\,+\infty[$, qui contient $[-1\,;\,\alpha]$. De $-1\leqslant x\leqslant\alpha$, on déduit $f(-1)\leqslant f(x)\leqslant f(\alpha)$, c'est-à-dire :

   $$-1\leqslant f(x)\leqslant\alpha.$$

   Donc $f(x)\in[-1\,;\,\alpha]$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $-1\leqslant u_n\leqslant u_{n+1}\leqslant\alpha$.
      - **Initialisation.** $u_0=0$ et $u_1=f(0)=\ln(3)-1\approx0{,}10$, donc $-1\leqslant u_0\leqslant u_1$.

        De plus, $\alpha>0{,}25$, donc $u_0\in[-1\,;\,\alpha]$. D'après la question 1, $u_1=f(u_0)$ appartient aussi à $[-1\,;\,\alpha]$. On a donc $u_1\leqslant\alpha$, et $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $-1\leqslant u_n\leqslant u_{n+1}\leqslant\alpha$. La fonction $f$ est croissante sur $[-1\,;\,\alpha]$, donc :

        $$f(-1)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(\alpha)$$

        Or $f(-1)=-1$ et $f(\alpha)=\alpha$. On obtient $-1\leqslant u_{n+1}\leqslant u_{n+2}\leqslant\alpha$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $-1\leqslant u_n\leqslant u_{n+1}\leqslant\alpha$ pour tout entier naturel $n$.
   2. D'après la question précédente, pour tout entier naturel $n$, $u_n\leqslant u_{n+1}$ : la suite $(u_n)$ est croissante. De plus, $u_n\leqslant\alpha$ : elle est majorée par $\alpha$.

      Une suite croissante et majorée converge : la suite $(u_n)$ converge.
