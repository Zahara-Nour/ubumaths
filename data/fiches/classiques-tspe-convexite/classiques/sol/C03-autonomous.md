On calcule les premières dérivées pour deviner chaque formule, puis on la démontre par récurrence : passer du rang ~n~ au rang ~n+1~, c'est dériver une fois de plus.

1. On dérive un produit à chaque fois : ~f'(x)=e^x+x e^x=(x+1)e^x~, puis ~f''(x)=(x+2)e^x~, puis $f^{(3)}(x)=(x+3)e^x$. On conjecture que $f^{(n)}(x)=(x+n)e^x$. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « pour tout réel ~x~, $f^{(n)}(x)=(x+n)e^x$ ».

   **Initialisation.** $f^{(0)}(x)=f(x)=(x+0)e^x$ : $P(0)$ est vraie.

   **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie. On dérive $f^{(n)}(x)=(x+n)e^x$ :

   $$f^{(n+1)}(x)=1\times e^x+(x+n)e^x=(x+n+1)e^x$$

   Donc $P(n+1)$ est vraie.

   **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout réel ~x~, $f^{(n)}(x)=(x+n)e^x$**.

   **Le point le plus bas.** La dérivée de $f^{(n)}$ est $f^{(n+1)}$, et $f^{(n+1)}(x)=(x+n+1)e^x$ a le signe de ~x+n+1~. Donc $f^{(n)}$ est strictement décroissante sur $]-\infty\,;-(n+1)]$, puis strictement croissante sur $[-(n+1)\,;+\infty[$. Son minimum est atteint seulement en ~-(n+1)~ et vaut :

   $$(-(n+1)+n)e^{-(n+1)}=-e^{-(n+1)}$$

   L'unique point le plus bas est $M_n\left(-(n+1)\,;-e^{-(n+1)}\right)$. Son ordonnée est $-e^x$, où ~x~ est son abscisse. **Tous les points $M_n$ sont sur la courbe d'équation $y=-e^x$.**

2. On dérive un produit à chaque fois :

   $$\begin{align*} k'(x) &= 2xe^x+x^2e^x=(x^2+2x)e^x \\ k''(x) &= (x^2+4x+2)e^x \\ k^{(3)}(x) &= (x^2+6x+6)e^x \\ k^{(4)}(x) &= (x^2+8x+12)e^x \end{align*}$$

   Le coefficient de ~x~ est ~2n~. Les constantes ~0~, ~2~, ~6~, ~12~ sont ~1*0~, ~2*1~, ~3*2~, ~4*3~, donc ~n(n-1)~. On note $Q(n)$ la propriété : « pour tout réel ~x~, $k^{(n)}(x)=\left(x^2+2nx+n(n-1)\right)e^x$ ».

   **Initialisation.** Pour ~n=0~, la formule donne $x^2e^x=k(x)$ : $Q(0)$ est vraie.

   **Hérédité.** Soit ~n~ un entier naturel tel que $Q(n)$ est vraie. On dérive $k^{(n)}$ :

   $$k^{(n+1)}(x)=\left(2x+2n+x^2+2nx+n(n-1)\right)e^x$$

   Dans la parenthèse, le coefficient de ~x~ est ~2n+2=2(n+1)~, et la constante est ~2n+n(n-1)=n^2+n=(n+1)n~. Donc :

   $$k^{(n+1)}(x)=\left(x^2+2(n+1)x+(n+1)n\right)e^x$$

   C'est la formule au rang ~n+1~ : $Q(n+1)$ est vraie.

   **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout réel ~x~, $k^{(n)}(x)=\left(x^2+2nx+n(n-1)\right)e^x$**.

   **Les points sur l'axe.** Soit ~n>=1~. Comme ~e^x>0~, $k^{(n)}(x)=0$ si et seulement si ~x^2+2n x+n(n-1)=0~. Le discriminant est :

   $$(2n)^2-4n(n-1)=4n^2-4n^2+4n=4n$$

   Il est strictement positif : l'équation a deux solutions distinctes. Comme $\sqrt{4n}=2\sqrt{n}$, ce sont $\dfrac{-2n-2\sqrt{n}}{2}$ et $\dfrac{-2n+2\sqrt{n}}{2}$. **La courbe de $k^{(n)}$ coupe l'axe des abscisses en exactement deux points, d'abscisses $-n-\sqrt{n}$ et $-n+\sqrt{n}$.**

3.
   a. On trouve $g'(x)=-\dfrac{1}{x^2}$, $g''(x)=\dfrac{2}{x^3}$ et $g^{(3)}(x)=-\dfrac{6}{x^4}$. Le signe change à chaque fois, et ~1~, ~2~, ~6~ sont les factorielles de ~1~, ~2~, ~3~. On note $R(n)$ la propriété : « $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$ pour tout ~x>0~ ».

      **Initialisation.** $\dfrac{(-1)^0\times0!}{x^1}=\dfrac{1}{x}=g^{(0)}(x)$ : $R(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $R(n)$ est vraie. L'inverse de $x^{n+1}$ a pour dérivée $-\dfrac{(n+1)x^n}{x^{2n+2}}=-\dfrac{n+1}{x^{n+2}}$. Donc :

      $$\begin{align*} g^{(n+1)}(x) &= (-1)^n\,n!\times\left(-\dfrac{n+1}{x^{n+2}}\right) \\ &= \dfrac{(-1)^{n+1}\,(n+1)!}{x^{n+2}} \end{align*}$$

      Donc $R(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout ~x>0~, $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$**.

   b. Pour ~x>0~ :

      $$\dfrac{1}{x}-\dfrac{1}{x+1}=\dfrac{x+1-x}{x(x+1)}=h(x)$$

      Ainsi ~h(x)=g(x)-g(x+1)~. La fonction $x\mapsto x+1$ a pour dérivée ~1~ : par composition, chaque fois qu'on dérive $x\mapsto g^{(n)}(x+1)$, on obtient $x\mapsto g^{(n+1)}(x+1)$. La dérivée ~n~-ième de $x\mapsto g(x+1)$ est donc $x\mapsto g^{(n)}(x+1)$. Ainsi $h^{(n)}(x)=g^{(n)}(x)-g^{(n)}(x+1)$. **Pour tout entier naturel ~n~ et tout ~x>0~ :**

      $$h^{(n)}(x)=(-1)^n\,n!\left(\dfrac{1}{x^{n+1}}-\dfrac{1}{(x+1)^{n+1}}\right)$$

      Comme ~0<x<x+1~, on a $\dfrac{1}{x^{n+1}}>\dfrac{1}{(x+1)^{n+1}}$ : la parenthèse est strictement positive. Donc $h^{(n)}(x)$ a le signe de $(-1)^n$.

      La dérivée seconde de $h^{(n)}$ est $h^{(n+2)}$, qui a le signe de $(-1)^{n+2}$, c'est-à-dire de $(-1)^n$. Si ~n~ est pair, elle est strictement positive et $h^{(n)}$ est convexe. Si ~n~ est impair, elle est strictement négative et $h^{(n)}$ n'est pas convexe : elle est concave. **La fonction $h^{(n)}$ est convexe si et seulement si ~n~ est pair.**
