**Partie A**

1.
   1. Quand $x$ tend vers $-\infty$, $2x$ tend vers $-\infty$, donc $\lim\limits_{x\to-\infty}\mathrm{e}^{2x}=0$. De plus, $\lim\limits_{x\to-\infty}(-2x-3)=+\infty$. Par somme :

      $$\lim\limits_{x\to-\infty}g(x)=+\infty.$$
   2. En $+\infty$, $3\,\mathrm{e}^{2x}$ tend vers $+\infty$ et $-2x-3$ tend vers $-\infty$ : c'est une forme indéterminée. Pour $x>0$, on factorise par $x$ :

      $$g(x)=x\left(3\times\dfrac{\mathrm{e}^{2x}}{x}-2-\dfrac{3}{x}\right)$$

      Comme $\dfrac{\mathrm{e}^{2x}}{x}=2\times\dfrac{\mathrm{e}^{2x}}{2x}$, on obtient par croissances comparées $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{2x}}{x}=+\infty$. De plus, $\lim\limits_{x\to+\infty}\dfrac{3}{x}=0$. La parenthèse tend donc vers $+\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}g(x)=+\infty.$$
2.
   1. La dérivée de $x\mapsto\mathrm{e}^{2x}$ est $x\mapsto2\,\mathrm{e}^{2x}$. Pour tout réel $x$ :

      $$g'(x)=3\times2\,\mathrm{e}^{2x}-2=6\,\mathrm{e}^{2x}-2.$$
   2. On résout l'inéquation $g'(x)>0$, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}6\,\mathrm{e}^{2x}-2>0&\iff&\mathrm{e}^{2x}>\tfrac{1}{3}\\
      &\iff&2x>\ln\left(\tfrac{1}{3}\right)\\
      &\iff&2x>-\ln(3)\\
      &\iff&x>-\tfrac{\ln(3)}{2}\end{array}$$

      On note $m=-\dfrac{\ln(3)}{2}$. Alors $g'(x)$ est strictement négatif sur $]{-}\infty\,;\,m[$, nul en $m$ et strictement positif sur $]m\,;\,+\infty[$.
   3. On en déduit le tableau de variations de $g$, avec $m=-\dfrac{\ln(3)}{2}$ :

      ```variation
      variable: x
      domain: -inf, m, +inf

      sign: g'(x)
        -inf,m: -
        m: z
        m,+inf: +

      variation: g(x)
        -inf: +inf, top
        m: \ln(3)-2, bottom
        +inf: +inf, top
      ```

      La fonction $g$ admet donc un minimum en $m$. Comme $2m=-\ln(3)$, on a $\mathrm{e}^{2m}=\dfrac{1}{\mathrm{e}^{\ln(3)}}=\dfrac{1}{3}$. Donc :

      $$g(m)=3\times\dfrac{1}{3}+\ln(3)-3=\ln(3)-2.$$
3.
   1. $g(0)=3\,\mathrm{e}^{0}-2\times0-3=3-3=0$ : le nombre $0$ est solution de l'équation $g(x)=0$.
   2. On étudie l'équation sur chacun des deux intervalles où $g$ est monotone. On remarque que $\ln(3)-2\approx-0{,}9$ : le minimum de $g$ est strictement négatif.

      **Sur $]{-}\infty\,;\,m]$.** La fonction $g$ est continue, car dérivable, et strictement décroissante. Sa limite en $-\infty$ est $+\infty$ et $g(m)<0$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ dans cet intervalle. Comme $m<0$, $\alpha$ n'est pas nul.

      **Sur $[m\,;\,+\infty[$.** La fonction $g$ est strictement croissante, donc elle ne s'annule qu'une fois au plus. On connaît déjà cette solution : c'est $0$.

      L'équation $g(x)=0$ admet donc exactement deux solutions, $\alpha$ et $0$.

      **Encadrement.** À la calculatrice, $g(-1{,}5)\approx0{,}15$ et $g(-1{,}4)\approx-0{,}02$. Ces deux nombres sont de signes contraires, donc :

      $$-1{,}5<\alpha<-1{,}4.$$
4. La fonction $g$ décroît strictement sur $]{-}\infty\,;\,m]$ et s'annule en $\alpha$, puis croît strictement sur $[m\,;\,+\infty[$ et s'annule en $0$. Donc :

   - $g(x)>0$ si $x<\alpha$ ou si $x>0$ ;
   - $g(x)<0$ si $\alpha<x<0$ ;
   - $g(x)=0$ si $x=\alpha$ ou si $x=0$.

**Partie B**

1. On dérive une somme et un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&3\,\mathrm{e}^{3x}-\left(2\,\mathrm{e}^{x}+(2x+1)\,\mathrm{e}^{x}\right)\\
   &=&3\,\mathrm{e}^{3x}-(2x+3)\,\mathrm{e}^{x}\\
   &=&\mathrm{e}^{x}\left(3\,\mathrm{e}^{2x}-2x-3\right)\\
   &=&\mathrm{e}^{x}g(x).\end{array}$$
2. Pour tout réel $x$, $\mathrm{e}^{x}>0$, donc $f'(x)$ a le signe de $g(x)$, trouvé à la question **4** de la partie A.

   ```variation
   variable: x
   domain: -inf, \alpha, 0, +inf

   sign: f'(x)
     -inf,\alpha: +
     \alpha: z
     \alpha,0: -
     0: z
     0,+inf: +

   variation: f(x)
     -inf: \;, bottom
     \alpha: f(\alpha), top
     0: 0, bottom
     +inf: \;, top
   ```

   La fonction $f$ est croissante sur $]{-}\infty\,;\,\alpha]$, décroissante sur $[\alpha\,;\,0]$, puis croissante sur $[0\,;\,+\infty[$. De plus, $f(0)=\mathrm{e}^{0}-\mathrm{e}^{0}=0$.
3. Une fonction dérivable est convexe sur $\mathbb{R}$ lorsque sa dérivée est croissante sur $\mathbb{R}$.

   Or $f'(-2)>0$, car $-2<\alpha$, et $f'(-1)<0$, car $\alpha<-1<0$. Ainsi $-2<-1$, mais $f'(-2)>f'(-1)$ : la dérivée $f'$ n'est pas croissante sur $\mathbb{R}$. La fonction $f$ n'est donc pas convexe sur $\mathbb{R}$.
