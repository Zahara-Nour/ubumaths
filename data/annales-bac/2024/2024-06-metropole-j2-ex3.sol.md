**Partie A**

1. Le point $B$ de la courbe $\mathcal{C}_f$ a pour abscisse $-1$ et pour ordonnée $-2$, donc $f(-1)=-2$.

   Le nombre $f'(-1)$ est le coefficient directeur de la tangente $T$, qui passe par $A(0\,;\,-1)$ et $B(-1\,;\,-2)$ :

   $$f'(-1)=\dfrac{-1-(-2)}{0-(-1)}=1.$$
2. Si $f$ était convexe sur $]-2\,;\,+\infty[$, sa courbe serait au-dessus de toutes ses tangentes. Or, à gauche du graphique, pour les abscisses proches de $-1{,}8$, la courbe $\mathcal{C}_f$ est en dessous de la tangente $T$.

   La fonction $f$ n'est donc pas convexe sur son ensemble de définition.
3. La courbe $\mathcal{C}_f$ coupe l'axe des abscisses en un seul point. On conjecture que l'équation $f(x)=0$ admet une unique solution, environ égale à $0{,}1$.

**Partie B**

1. On a $\lim\limits_{x\to-2}(x^2+2x-1)=4-4-1=-1$.

   Quand $x$ tend vers $-2$ par valeurs supérieures, $x+2$ tend vers $0$ par valeurs positives. Or $\lim\limits_{X\to0}\ln X=-\infty$, donc $\lim\limits_{x\to-2}\ln(x+2)=-\infty$. Par somme :

   $$\lim\limits_{x\to-2}f(x)=-\infty.$$

   **Interprétation :** la droite d'équation $x=-2$ est une asymptote verticale à la courbe $\mathcal{C}_f$.
2. La dérivée de $x\mapsto\ln(x+2)$ est $x\mapsto\dfrac{1}{x+2}$. Pour tout $x>-2$ :

   $$f'(x)=2x+2+\dfrac{1}{x+2}$$

   On réduit au même dénominateur. Comme $(2x+2)(x+2)=2x^2+6x+4$ :

   $$f'(x)=\dfrac{2x^2+6x+4+1}{x+2}=\dfrac{2x^2+6x+5}{x+2}.$$
3. Pour tout $x>-2$, $x+2>0$, donc $f'(x)$ a le signe du trinôme $2x^2+6x+5$. Son discriminant est :

   $$\Delta=6^2-4\times2\times5=-4$$

   Comme $\Delta<0$, le trinôme n'a pas de racine réelle : il garde le signe de son coefficient $2$, qui est positif. Donc $f'(x)>0$ et la fonction $f$ est strictement croissante sur $]-2\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]-2, +inf

   sign: f'(x)
     -2: ||
     -2,+inf: +

   variation: f(x)
     -2: ||, right, -inf, bottom
     +inf: +inf, top
   ```
4. La fonction $f$ est dérivable, donc continue, sur $]-2\,;\,+\infty[$. Elle y est strictement croissante, sa limite en $-2$ est $-\infty$ et sa limite en $+\infty$ est $+\infty$. Comme $0$ appartient à $]-\infty\,;\,+\infty[$, le corollaire du théorème des valeurs intermédiaires assure que l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $]-2\,;\,+\infty[$.

   À la calculatrice, $f(0{,}115)\approx-0{,}008$ et $f(0{,}125)\approx0{,}019$. Donc $0{,}115<\alpha<0{,}125$, et la valeur arrondie de $\alpha$ à $10^{-2}$ près est :

   $$\alpha\approx0{,}12.$$
5. La fonction $f$ est strictement croissante sur $]-2\,;\,+\infty[$ et $f(\alpha)=0$. Donc :

   – si $-2<x<\alpha$, alors $f(x)<0$ ;

   – si $x=\alpha$, alors $f(x)=0$ ;

   – si $x>\alpha$, alors $f(x)>0$.
6. On dérive l'expression $f'(x)=2x+2+\dfrac{1}{x+2}$. Pour tout $x>-2$ :

   $$f''(x)=2-\dfrac{1}{(x+2)^2}=\dfrac{2(x+2)^2-1}{(x+2)^2}$$

   Le dénominateur est strictement positif, donc $f''(x)$ a le signe de $2(x+2)^2-1$. Comme $x+2>0$ :

   $$\begin{array}{rcl}2(x+2)^2-1>0&\iff&(x+2)^2>\tfrac{1}{2}\\
   &\iff&x+2>\tfrac{\sqrt{2}}{2}\\
   &\iff&x>-2+\tfrac{\sqrt{2}}{2}\end{array}$$

   De même, $f''(x)=0$ seulement pour $x=-2+\dfrac{\sqrt{2}}{2}$, et $f''(x)<0$ avant cette valeur.

   La dérivée seconde $f''$ s'annule et change de signe une seule fois. La courbe $\mathcal{C}_f$ admet donc un unique point d'inflexion, d'abscisse $-2+\dfrac{\sqrt{2}}{2}$, soit environ $-1{,}29$.

**Partie C**

1. Le repère est orthonormé, avec $J(0\,;\,1)$ et $M(x\,;\,\ln(x+2))$. Pour tout $x>-2$ :

   $$\begin{array}{rcl}h(x)&=&JM^2\\
   &=&(x-0)^2+\left(\ln(x+2)-1\right)^2\\
   &=&x^2+\left[\ln(x+2)-1\right]^2.\end{array}$$
2.
   1. Pour tout $x>-2$, on a $x+2>0$, donc $h'(x)$ a le même signe que $f(x)$, étudié à la question **5** de la partie B.

      ```variation
      variable: x
      domain: ]-2, \alpha, +inf

      sign: h'(x)
        -2: ||
        -2,\alpha: -
        \alpha: z
        \alpha,+inf: +

      variation: h(x)
        -2: ||, right, , top
        \alpha: h(\alpha), bottom
        +inf: , top
      ```
   2. D'après ce tableau, la fonction $h$ admet un minimum, atteint seulement en $\alpha$.

      Or $JM=\sqrt{h(x)}$, et la fonction racine carrée est strictement croissante sur $[0\,;\,+\infty[$. La distance $JM$ est donc minimale en même temps que $h(x)$, c'est-à-dire pour $x=\alpha$.
3.
   1. Par définition de $\alpha$, $f(\alpha)=0$, c'est-à-dire :

      $$\alpha^2+2\alpha-1+\ln(\alpha+2)=0$$

      Donc $\ln(\alpha+2)=1-2\alpha-\alpha^2$.
   2. **Tangente.** On a $g'(x)=\dfrac{1}{x+2}$. La tangente à $\mathcal{C}_g$ au point $M_{\alpha}$ a donc pour coefficient directeur :

      $$m_1=g'(\alpha)=\dfrac{1}{\alpha+2}$$

      **Droite $(JM_{\alpha})$.** Elle passe par $J(0\,;\,1)$ et $M_{\alpha}(\alpha\,;\,\ln(\alpha+2))$. Comme $f(0)=-1+\ln2$ n'est pas nul, $\alpha$ n'est pas nul. Le coefficient directeur de cette droite est donc :

      $$m_2=\dfrac{\ln(\alpha+2)-1}{\alpha-0}$$

      D'après la question précédente, $\ln(\alpha+2)-1=-2\alpha-\alpha^2$, donc :

      $$m_2=\dfrac{-\alpha(2+\alpha)}{\alpha}=-(\alpha+2)$$

      **Produit.** On calcule :

      $$m_1\times m_2=\dfrac{1}{\alpha+2}\times\left(-(\alpha+2)\right)=-1$$

      La tangente à $\mathcal{C}_g$ au point $M_{\alpha}$ et la droite $(JM_{\alpha})$ sont donc perpendiculaires.
