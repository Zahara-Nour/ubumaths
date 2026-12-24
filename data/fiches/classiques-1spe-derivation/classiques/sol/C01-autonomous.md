On remplace la courbe par sa tangente, dont on sait calculer le point d'intersection avec l'axe des abscisses, puis on recommence.

1. Pour tout ~x>0~, ~f'(x)=3x^2>0~ : ~f~ est **strictement croissante** sur $]0\,;+\infty[$. De plus ~f(1)=-1~, $f(\alpha)=0$ et ~f(2)=6~, donc $f(1)<f(\alpha)<f(2)$. Comme ~f~ est strictement croissante, **$1<\alpha<2$**.

   Au point d'abscisse ~a~, la tangente a pour équation :

   $$\begin{align*} y &= f'(a)(x-a)+f(a) \\ &= 3a^2(x-a)+a^3-2 \\ &= 3a^2x-2a^3-2 \end{align*}$$

   Elle coupe l'axe des abscisses quand ~3a^2 x=2a^3+2~. Comme ~3a^2>0~, on obtient $x=\dfrac{2a^3+2}{3a^2}$.

2. D'après la question 1), ~x_0=2~ et $x_{n+1}=\dfrac{2x_n^3+2}{3x_n^2}$.

   ```python
   def newton(n):
       x = 2
       for k in range(n):
           x = (2 * x**3 + 2) / (3 * x**2)
       return x
   ```

   On obtient :

   | $n$ | $x_n\approx$ |
   | --- | --- |
   | $1$ | $1.5$ |
   | $2$ | $1.296296$ |
   | $3$ | $1.260932$ |
   | $4$ | $1.259922$ |
   | $5$ | $1.259921$ |

   On conjecture que la suite est décroissante et qu'elle **se rapproche très vite de $\alpha$**.

3. On développe :

   $$\begin{align*} (x-a)^2(x+2a) &= (x^2-2ax+a^2)(x+2a) \\ &= x^3-3a^2x+2a^3 \end{align*}$$

   Or ~f(x)-(3a^2 x-2a^3-2)=x^3-3a^2 x+2a^3~. La différence entre la courbe et la tangente est donc ~(x-a)^2 (x+2a)~, qui est positive ou nulle pour ~x>0~ et ~a>0~ : **la courbe est au-dessus de chacune de ses tangentes**.

   Au point d'abscisse ~x_{n+1}~, la tangente a pour ordonnée ~0~ et la courbe est au-dessus : ~f(x_{n+1})>=0~, c'est-à-dire $f(x_{n+1})\geqslant f(\alpha)$. Comme ~f~ est strictement croissante, $x_{n+1}\geqslant\alpha$. De plus $x_0=2\geqslant\alpha$. Donc **$x_n\geqslant\alpha$ pour tout ~n~**.

   Enfin, on calcule :

   $$\begin{align*} x_{n+1}-x_n &= \dfrac{2x_n^3+2-3x_n^3}{3x_n^2} \\ &= -\dfrac{x_n^3-2}{3x_n^2} \\ &= -\dfrac{f(x_n)}{3x_n^2} \end{align*}$$

   Comme $x_n\geqslant\alpha$, on a ~f(x_n)>=0~, donc ~x_{n+1}-x_n<=0~ : la suite ~(x_n)~ est **décroissante**.

4. On a $x_4\approx1.259922$ : on essaie ~1.25992~ et ~1.25993~. À la calculatrice, $1.25992^3\approx1.999995$ et $1.25993^3\approx2.000043$. Donc $f(1.25992)<0<f(1.25993)$ et, comme ~f~ est strictement croissante, **$1.25992<\alpha<1.25993$**.
