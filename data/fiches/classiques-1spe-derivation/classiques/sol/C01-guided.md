On remplace la courbe par sa tangente, dont on sait calculer le point d'intersection avec l'axe des abscisses. En recommençant, on obtient une suite qui se rapproche très vite de $\sqrt[3]{2}$.

1.
   a. Pour tout ~x>0~, ~f'(x)=3x^2>0~, donc ~f~ est **strictement croissante** sur $]0\,;+\infty[$. De plus $f(\alpha)=\alpha^3-2=0$.
   b. ~f(1)=-1~ et ~f(2)=6~. Donc $f(1)<f(\alpha)<f(2)$. Comme ~f~ est strictement croissante, **$1<\alpha<2$**.

2.
   a. ~f(2)=6~ et ~f'(2)=12~. La tangente a pour équation ~y=12(x-2)+6~, soit **~y=12x-18~**. Elle coupe l'axe des abscisses quand ~12x-18=0~, c'est-à-dire $x=\dfrac{3}{2}$ : au point **$\left(\dfrac{3}{2}\,;0\right)$**.
   b. ~f(a)=a^3-2~ et ~f'(a)=3a^2~, donc la tangente a pour équation :

      $$\begin{align*} y &= f'(a)(x-a)+f(a) \\ &= 3a^2x-3a^3+a^3-2 \\ &= 3a^2x-2a^3-2 \end{align*}$$

   c. On résout ~3a^2 x-2a^3-2=0~. Comme ~a>0~, on peut diviser par ~3a^2~ : $x=\dfrac{2a^3+2}{3a^2}$. D'autre part :

      $$\begin{align*} a-\dfrac{f(a)}{f'(a)} &= a-\dfrac{a^3-2}{3a^2} \\ &= \dfrac{3a^3-a^3+2}{3a^2} \\ &= \dfrac{2a^3+2}{3a^2} \end{align*}$$

3.
   a. On calcule :

      $$\begin{align*} x_1 &= \dfrac{2\times8+2}{3\times4}=\dfrac{18}{12}=\dfrac{3}{2} \\ x_2 &= \dfrac{2\times\frac{27}{8}+2}{3\times\frac{9}{4}}=\dfrac{\frac{35}{4}}{\frac{27}{4}}=\dfrac{35}{27} \end{align*}$$

      On retrouve pour ~x_1~ le résultat de la question 2) a), et $x_2\approx1.2963$.

   b. À chaque tour, on remplace ~x~ par l'abscisse du point d'intersection suivant.

      ```python
      def newton(n):
          x = 2
          for k in range(n):
              x = (2 * x**3 + 2) / (3 * x**2)
          return x
      ```

   c. `newton(3)`, `newton(4)` et `newton(5)` donnent $x_3\approx1.260932$, $x_4\approx1.259922$ et $x_5\approx1.259921$. On conjecture que la suite est décroissante et qu'elle **se rapproche très vite de $\alpha$** : dès ~x_4~, les premières décimales ne changent presque plus.

4.
   a. On développe le membre de droite :

      $$\begin{align*} (x-a)^2(x+2a) &= (x^2-2ax+a^2)(x+2a) \\ &= x^3+2ax^2-2ax^2 \\ &\ \ \ -4a^2x+a^2x+2a^3 \\ &= x^3-3a^2x+2a^3 \end{align*}$$

      Le membre de gauche vaut ~x^3-2-3a^2 x+2a^3+2=x^3-3a^2 x+2a^3~. Les deux membres sont égaux.

   b. Pour ~x>0~ et ~a>0~, on a ~(x-a)^2>=0~ et ~x+2a>0~ : la différence est positive ou nulle. **La courbe est au-dessus de chacune de ses tangentes**, et touche chacune d'elles seulement au point de tangence.
   c. À l'abscisse ~x_{n+1}~, la tangente au point d'abscisse ~x_n~ a pour ordonnée ~0~. La courbe est au-dessus, donc ~f(x_{n+1})>=0~. Ainsi $f(x_{n+1})\geqslant f(\alpha)$ et, comme ~f~ est strictement croissante, $x_{n+1}\geqslant\alpha$. De plus $x_0=2\geqslant\alpha$. Donc **$x_n\geqslant\alpha$ pour tout entier naturel ~n~**.
   d. D'après la question 2) c) avec ~a=x_n~, $x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$, donc $x_{n+1}-x_n=-\dfrac{f(x_n)}{f'(x_n)}$. Or ~f'(x_n)>0~ et, comme $x_n\geqslant\alpha$, ~f(x_n)>=0~. Donc ~x_{n+1}-x_n<=0~ : la suite ~(x_n)~ est **décroissante**.

5. À la calculatrice, $1.25992^3\approx1.999995$ et $1.25993^3\approx2.000043$. Donc $f(1.25992)<0<f(1.25993)$ et, comme ~f~ est strictement croissante :

   $$1.25992<\alpha<1.25993$$

   De plus $x_4\geqslant\alpha>1.25992$ et $x_4<1.259922$. Donc $0\leqslant x_4-\alpha<0.000002$ : en quatre étapes, l'erreur est déjà **inférieure à ~0.000002~**.
