**Partie A**

1. Le nombre $f'(1)$ est le coefficient directeur de la tangente $(T)$ au point $A$ d'abscisse $1.$ La droite $(T)$ passe par $A(1\,;\,-1)$ et $B(0\,;\,-4)$, donc :

   $$f'(1)=\dfrac{-1-(-4)}{1-0}=3.$$

   L'ordonnée à l'origine de $(T)$ est celle de $B,$ soit $-4$. L'équation réduite de $(T)$ est donc $y=3x-4$.
2. Sur $]0\,;\,1]$, la courbe semble située sous ses tangentes : $f$ semble concave. Sur $[1\,;\,+\infty[\,,$ la courbe semble située au-dessus de ses tangentes : $f$ semble convexe.

   Au point $A$, la courbe traverse sa tangente : $A$ semble être un point d'inflexion de $(\mathcal{C}_f)$.

**Partie B**

1. **Limite en $+\infty$.** On a $\lim\limits_{x\to+\infty}x^2=+\infty$ et $\lim\limits_{X\to+\infty}\ln(X)=+\infty$, donc par composition $\lim\limits_{x\to+\infty}\ln\left(x^2\right)=+\infty$. Par produit, $\lim\limits_{x\to+\infty}x\ln\left(x^2\right)=+\infty$. De plus, $\lim\limits_{x\to+\infty}\dfrac{1}{x}=0$. Par différence :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$

   **Limite en $0$.** Pour tout $x>0$, $\ln\left(x^2\right)=2\ln(x),$ donc :

   $$f(x)=2x\ln(x)-\dfrac{1}{x}$$

   Quand $x$ tend vers $0$ par valeurs positives, $x\ln(x)$ tend vers $0$ par croissances comparées, et $\dfrac{1}{x}$ tend vers $+\infty$. Par différence :

   $$\lim\limits_{\begin{array}{c}x\to0\\x>0\end{array}}f(x)=-\infty.$$
2.
   1. On utilise l'écriture $f(x)=2x\ln(x)-\dfrac{1}{x}$, valable pour tout $x>0$. On dérive le produit $2x\ln(x)$, et la dérivée de $x\mapsto\dfrac{1}{x}$ est $x\mapsto-\dfrac{1}{x^2}$ :

      $$f'(x)=2\ln(x)+2x\times\dfrac{1}{x}+\dfrac{1}{x^2}$$

      Donc :

      $$f'(x)=2\ln(x)+2+\dfrac{1}{x^2}.$$
   2. On dérive $f'$. La dérivée de $x\mapsto\dfrac{1}{x^2}$ est $x\mapsto-\dfrac{2}{x^3}$. Pour tout $x>0$ :

      $$f''(x)=\dfrac{2}{x}-\dfrac{2}{x^3}=\dfrac{2\left(x^2-1\right)}{x^3}$$

      Or $x^2-1=(x+1)(x-1)$, donc :

      $$f''(x)=\dfrac{2(x+1)(x-1)}{x^3}.$$
3.
   1. Pour $x>0$, les nombres $2$, $x+1$ et $x^3$ sont strictement positifs. Donc $f''(x)$ a le signe de $x-1$ : négatif sur $]0\,;\,1[$, nul en $1$, positif sur $]1\,;\,+\infty[$.

      La fonction $f$ est donc concave sur $]0\,;\,1]$ et convexe sur $[1\,;\,+\infty[$. La dérivée seconde s'annule en $1$ en changeant de signe : le point $A$ est bien un point d'inflexion.
   2. La fonction $f''$ est la dérivée de $f'$. D'après son signe :

      ```variation
      variable: x
      domain: ]0, 1, +inf

      sign: f''(x)
        0: ||
        0,1: -
        1: z
        1,+inf: +

      variation: f'(x)
        0: ||, right, \;, top
        1: 3, bottom
        +inf: \;, top
      ```

      La fonction $f'$ est décroissante sur $]0\,;\,1]$, puis croissante sur $[1\,;\,+\infty[$. Elle admet donc un minimum en $1$, égal à :

      $$f'(1)=2\ln(1)+2+\dfrac{1}{1^2}=3$$

      Pour tout $x>0$, $f'(x)\geqslant3$, donc $f'(x)>0$.

      La fonction $f$ est donc strictement croissante sur $]0\,;\,+\infty[$.
4.
   1. La fonction $f$ est dérivable, donc continue, sur $]0\,;\,+\infty[$. Elle y est strictement croissante. Sa limite en $0$ est $-\infty$ et sa limite en $+\infty$ est $+\infty$.

      Le nombre $0$ est compris entre ces deux limites. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $]0\,;\,+\infty[$.
   2. À la calculatrice, $f(1{,}325)\approx-0{,}009$ et $f(1{,}335)\approx0{,}022$. Donc $1{,}325<\alpha<1{,}335$, et l'arrondi au centième est $\alpha\approx1{,}33$.

      De plus, $f(\alpha)=0$ s'écrit :

      $$\alpha\ln\left(\alpha^2\right)=\dfrac{1}{\alpha}$$

      On divise les deux membres par $\alpha$, qui n'est pas nul :

      $$\ln\left(\alpha^2\right)=\dfrac{1}{\alpha^2}$$

      On applique la fonction exponentielle aux deux membres. Comme $\alpha^2>0$, $\exp\left(\ln\left(\alpha^2\right)\right)=\alpha^2$, donc :

      $$\alpha^2=\exp\left(\dfrac{1}{\alpha^2}\right).$$
