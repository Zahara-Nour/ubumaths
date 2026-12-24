**Partie A**

1. Pour tout $x>0$ :

   $$g'(x)=-\dfrac{2}{x^2}+\dfrac{2}{x^3}+\dfrac{1}{x}$$

   On réduit au même dénominateur $x^3$ :

   $$g'(x)=\dfrac{x^2-2x+2}{x^3}$$

   Comme $x>0$, on a $x^3>0$. Donc $g'(x)$ a le signe du trinôme $x^2-2x+2$.
2. Le discriminant de $x^2-2x+2$ est $\Delta=(-2)^2-4\times1\times2=-4$. Il est strictement négatif, donc le trinôme garde le signe du coefficient de $x^2$ : il est strictement positif pour tout réel $x$.

   Ainsi $g'(x)>0$ pour tout $x>0$ : la fonction $g$ est strictement croissante sur $]0\,;\,+\infty[$.
3. Sur l'intervalle $[0{,}5\,;\,1]$ :

   - la fonction $g$ est continue, car elle est dérivable ;
   - la fonction $g$ est strictement croissante ;
   - $g(0{,}5)=4-4+\ln(0{,}5)=-\ln2$, qui est strictement négatif ;
   - $g(1)=2-1+\ln1=1$, qui est strictement positif.

   Le nombre $0$ est compris entre $g(0{,}5)$ et $g(1)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ dans $[0{,}5\,;\,1]$.
4. La fonction $g$ est strictement croissante sur $]0\,;\,+\infty[$ et $g(\alpha)=0$. Donc :

   - si $0<x<\alpha$, alors $g(x)<g(\alpha)$, c'est-à-dire $g(x)<0$ ;
   - si $x>\alpha$, alors $g(x)>g(\alpha)$, c'est-à-dire $g(x)>0$.

   La double barre sous $0$ indique que $g$ n'est pas définie en $0$. On retrouve bien le tableau donné.

**Partie B**

1. On dérive $f'$ comme un produit $u\times v$, avec $u(x)=\mathrm{e}^{x}$ et $v(x)=\dfrac{1}{x}+\ln x$. On a $u'(x)=\mathrm{e}^{x}$ et $v'(x)=-\dfrac{1}{x^2}+\dfrac{1}{x}$. Pour tout $x>0$ :

   $$f''(x)=\mathrm{e}^{x}\left(\dfrac{1}{x}+\ln x\right)+\mathrm{e}^{x}\left(-\dfrac{1}{x^2}+\dfrac{1}{x}\right)$$

   On factorise par $\mathrm{e}^{x}$ :

   $$f''(x)=\mathrm{e}^{x}\left(\dfrac{2}{x}-\dfrac{1}{x^2}+\ln x\right).$$
2. Cette question est une remarque, utile pour la suite. La parenthèse est égale à $g(x)$, donc $f''(x)=\mathrm{e}^{x}\times g(x)$ pour tout $x>0$.
3.
   1. Pour tout $x>0$, $\mathrm{e}^{x}>0$. Donc $f''(x)$ a le même signe que $g(x)$, étudié dans la partie A :

      ```variation
      variable: x
      domain: ]0, \alpha, +inf

      sign: f''(x)
        0: ||
        0,\alpha: -
        \alpha: z
        \alpha,+inf: +
      ```
   2. Un point d'inflexion correspond à un changement de signe de $f''$. Or $f''$ s'annule en changeant de signe en $\alpha$, et seulement en $\alpha$. La courbe $\mathcal{C}_f$ admet donc un unique point d'inflexion $A$, d'abscisse $\alpha$.
   3. D'après le signe de $f''$ :

      – sur $]0\,;\,\alpha]$, $f''(x)\leqslant0$, donc $f$ est concave ;

      – sur $[\alpha\,;\,+\infty[$, $f''(x)\geqslant0$, donc $f$ est convexe.
4.
   1. **Limite en $0$.** On a $\lim\limits_{x\to0}\mathrm{e}^{x}=1$ et $\lim\limits_{x\to0}\ln x=-\infty$. Par produit :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$

      **Limite en $+\infty$.** On a $\lim\limits_{x\to+\infty}\mathrm{e}^{x}=+\infty$ et $\lim\limits_{x\to+\infty}\ln x=+\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
   2. Par définition de $\alpha$, $g(\alpha)=0$, donc :

      $$\ln\alpha=\dfrac{1}{\alpha^2}-\dfrac{2}{\alpha}$$

      On remplace dans $\dfrac{1}{\alpha}+\ln\alpha$ :

      $$\dfrac{1}{\alpha}+\ln\alpha=\dfrac{1}{\alpha^2}-\dfrac{1}{\alpha}=\dfrac{1-\alpha}{\alpha^2}$$

      Comme $f'(\alpha)=\mathrm{e}^{\alpha}\left(\dfrac{1}{\alpha}+\ln\alpha\right)$, on obtient :

      $$f'(\alpha)=\dfrac{\mathrm{e}^{\alpha}}{\alpha^2}(1-\alpha).$$
   3. On sait que $\alpha$ appartient à $[0{,}5\,;\,1]$ et que $g(1)=1$, qui n'est pas nul : $\alpha$ est différent de $1$. Donc $\alpha<1$ et $1-\alpha>0$. Comme $\mathrm{e}^{\alpha}>0$ et $\alpha^2>0$, on a $f'(\alpha)>0$.

      D'après le signe de $f''$, la fonction $f'$ est décroissante sur $]0\,;\,\alpha]$ et croissante sur $[\alpha\,;\,+\infty[$. Elle admet donc un minimum en $\alpha$. Pour tout $x>0$ :

      $$f'(x)\geqslant f'(\alpha)>0$$

      Donc $f'(x)$ est strictement positif pour tout $x$ de $]0\,;\,+\infty[$.
   4. La dérivée $f'$ est strictement positive, donc $f$ est strictement croissante sur $]0\,;\,+\infty[$. Avec les limites de la question 4.a) :

      ```variation
      variable: x
      domain: ]0, +inf

      sign: f'(x)
        0: ||
        0,+inf: +

      variation: f(x)
        0: ||, right, -inf, bottom
        +inf: +inf, top
      ```
