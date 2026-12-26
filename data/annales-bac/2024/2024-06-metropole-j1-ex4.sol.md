**Partie A**

1.
   1. **En $0$.** On a $\lim\limits_{x\to0}(x-2)=-2$ et $\lim\limits_{x\to0}\ln x=-\infty$. Par somme :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$

      **En $+\infty$.** On a $\lim\limits_{x\to+\infty}(x-2)=+\infty$ et $\lim\limits_{x\to+\infty}\ln x=+\infty$. Par somme :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
   2. Pour tout $x>0$ :

      $$f'(x)=1+\dfrac{1}{2}\times\dfrac{1}{x}=\dfrac{2x+1}{2x}.$$
   3. Pour tout $x>0$, on a $2x+1>0$ et $2x>0$, donc $f'(x)>0$. La fonction $f$ est strictement croissante sur $]0\,;\,+\infty[$.
   4. On a $f'(x)=1+\dfrac{1}{2x}$, donc pour tout $x>0$ :

      $$f''(x)=-\dfrac{1}{2x^2}$$

      Comme $f''(x)<0$, la fonction $f$ est concave sur $]0\,;\,+\infty[$.
2.
   1. La fonction $f$ est dérivable, donc continue, sur $]0\,;\,+\infty[$. Elle y est strictement croissante, sa limite en $0$ est $-\infty$ et sa limite en $+\infty$ est $+\infty$. Comme $0$ appartient à $]-\infty\,;\,+\infty[$, le corollaire du théorème des valeurs intermédiaires assure que l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $]0\,;\,+\infty[$.

      De plus, $f(1)=1-2+0=-1$ et $f(2)=\dfrac{\ln2}{2}$. Donc $f(1)<0<f(2)$, c'est-à-dire $f(1)<f(\alpha)<f(2)$. Comme $f$ est strictement croissante, $1<\alpha<2$ : $\alpha$ appartient à $[1\,;\,2]$.
   2. La fonction $f$ est strictement croissante et $f(\alpha)=0$. Donc :

      – si $0<x<\alpha$, alors $f(x)<0$ ;

      – si $x=\alpha$, alors $f(x)=0$ ;

      – si $x>\alpha$, alors $f(x)>0$.
   3. Par définition, $f(\alpha)=0$, c'est-à-dire :

      $$\alpha-2+\dfrac{1}{2}\ln(\alpha)=0$$

      On en déduit $\dfrac{1}{2}\ln(\alpha)=2-\alpha$, puis, en multipliant par $2$ :

      $$\ln(\alpha)=2(2-\alpha).$$

**Partie B**

1. On dérive $x^2\ln x$ comme un produit : sa dérivée est $2x\ln x+x^2\times\dfrac{1}{x}=2x\ln x+x$. Pour tout $x$ de $]0\,;\,1]$ :

   $$\begin{array}{rcl}g'(x)&=&-\tfrac{7}{4}x+1-\tfrac{1}{4}(2x\ln x+x)\\
   &=&1-2x-\tfrac{1}{2}x\ln x\end{array}$$

   D'autre part, $\ln\left(\dfrac{1}{x}\right)=-\ln x$, donc :

   $$\begin{array}{rcl}x\,f\left(\tfrac{1}{x}\right)&=&x\left(\tfrac{1}{x}-2-\tfrac{1}{2}\ln x\right)\\
   &=&1-2x-\tfrac{1}{2}x\ln x\end{array}$$

   Les deux expressions sont égales : $g'(x)=x\,f\left(\dfrac{1}{x}\right)$.
2.
   1. Soit $x$ tel que $0<x<\dfrac{1}{\alpha}$. La fonction inverse est strictement décroissante sur $]0\,;\,+\infty[$, donc $\dfrac{1}{x}>\alpha$.

      D'après la question **2.b)** de la partie A, $f$ est strictement positive sur $]\alpha\,;\,+\infty[$. Donc $f\left(\dfrac{1}{x}\right)>0$.
   2. Sur $]0\,;\,1]$, $x>0$, donc $g'(x)=x\,f\left(\dfrac{1}{x}\right)$ a le même signe que $f\left(\dfrac{1}{x}\right)$. On en déduit :

      ```variation
      variable: x
      domain: ]0, \frac{1}{\alpha}, 1

      sign: g'(x)
        0: ||
        0,\frac{1}{\alpha}: +
        \frac{1}{\alpha}: z
        \frac{1}{\alpha},1: -

      variation: g(x)
        0: ||, right, , bottom
        \frac{1}{\alpha}: , top
        1: , bottom
      ```

      La fonction $g$ est croissante sur $\left]0\,;\,\dfrac{1}{\alpha}\right]$ et décroissante sur $\left[\dfrac{1}{\alpha}\,;\,1\right]$.

**Partie C**

1.
   1. On étudie le signe de la différence. Pour tout $x$ de $]0\,;\,1]$ :

      $$g(x)-\left(-\tfrac{7}{8}x^2+x\right)=-\tfrac{1}{4}x^2\ln x$$

      Comme $0<x\leqslant1$, on a $\ln x\leqslant0$. De plus $x^2>0$, donc $-\dfrac{1}{4}x^2\ln x\geqslant0$.

      La courbe $\mathcal{C}_g$ est donc au-dessus de la parabole $\mathcal{P}$ sur $]0\,;\,1]$. Les deux courbes se rejoignent seulement au point d'abscisse $1$, où $\ln x=0$.
   2. On intègre par parties sur $\left[\dfrac{1}{\alpha}\,;\,1\right]$. On pose :

      $$u(x)=\ln x\quad\text{et}\quad v'(x)=x^2$$

      donc

      $$u'(x)=\dfrac{1}{x}\quad\text{et}\quad v(x)=\dfrac{x^3}{3}$$

      Les fonctions $u$ et $v$ sont dérivables et leurs dérivées sont continues sur cet intervalle. On note $I$ l'intégrale cherchée :

      $$I=\left[\dfrac{x^3}{3}\ln x\right]_{\frac{1}{\alpha}}^{1}-\displaystyle\int_{\frac{1}{\alpha}}^{1}\dfrac{x^2}{3}\,\mathrm{d}x$$

      **Le crochet.** Comme $\ln1=0$ et $\ln\left(\dfrac{1}{\alpha}\right)=-\ln(\alpha)$, il vaut :

      $$0-\dfrac{1}{3\alpha^3}\times(-\ln(\alpha))=\dfrac{\ln(\alpha)}{3\alpha^3}$$

      **L'intégrale restante.** Une primitive de $x\mapsto\dfrac{x^2}{3}$ est $x\mapsto\dfrac{x^3}{9}$. Elle vaut donc :

      $$\dfrac{1}{9}-\dfrac{1}{9\alpha^3}=\dfrac{\alpha^3-1}{9\alpha^3}$$

      **Conclusion.** On réduit au même dénominateur :

      $$I=\dfrac{3\ln(\alpha)-\alpha^3+1}{9\alpha^3}$$

      Or $\ln(\alpha)=2(2-\alpha)$, donc $3\ln(\alpha)=12-6\alpha$. On obtient :

      $$I=\dfrac{-\alpha^3-6\alpha+13}{9\alpha^3}.$$
2. Sur $\left[\dfrac{1}{\alpha}\,;\,1\right]$, la courbe $\mathcal{C}_g$ est au-dessus de $\mathcal{P}$. L'aire $\mathcal{A}$ est donc l'intégrale de la différence calculée à la question **1.a)** :

   $$\mathcal{A}=\displaystyle\int_{\frac{1}{\alpha}}^{1}-\dfrac{1}{4}x^2\ln x\,\mathrm{d}x$$

   Par linéarité de l'intégrale, $\mathcal{A}=-\dfrac{1}{4}I$, donc :

   $$\mathcal{A}=\dfrac{\alpha^3+6\alpha-13}{36\alpha^3}$$

   en unités d'aire.

   *Vérification :* à la calculatrice, $\alpha\approx1{,}727$, donc $\mathcal{A}\approx0{,}014$ unité d'aire.
