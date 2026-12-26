The criterion first gives the gradient of the asymptote, with a quotient, then its ~y~-intercept, with a difference. Both limits must be finite.

1. **Rewriting ~f(x)~.** Put the suggested form over a common denominator:

   $$\begin{align*} ax+b+\dfrac{c}{x+1} &= \dfrac{(ax+b)(x+1)+c}{x+1} \\ &= \dfrac{ax^2+(a+b)x+b+c}{x+1} \end{align*}$$

   It is enough to have ~a=2~, ~a+b=3~ and ~b+c=-1~, so ~a=2~, ~b=1~ and ~c=-2~. For every $x\neq-1$:

   $$f(x)=2x+1-\dfrac{2}{x+1}$$

   **Oblique asymptote.** The gap from the line with equation ~y=2x+1~ is:

   $$f(x)-(2x+1)=-\dfrac{2}{x+1}$$

   As ~x~ tends to $+\infty$ or to $-\infty$, ~x+1~ has an infinite limit, so the gap tends to ~0~ by quotient. The line with equation **~y=2x+1~** is an oblique asymptote to the curve **at $+\infty$ and at $-\infty$**.

   **Vertical asymptote.** As ~x~ tends to ~-1~, ~2x+1~ tends to ~-1~. If ~x>-1~, ~x+1~ tends to ~0~ while remaining strictly positive, so $\dfrac{2}{x+1}$ tends to $+\infty$. If ~x< -1~, ~x+1~ tends to ~0~ while remaining strictly negative, so $\dfrac{2}{x+1}$ tends to $-\infty$. By difference:

   $$\lim\limits_{x \to -1,\ x>-1} f(x)=-\infty$$

   $$\lim\limits_{x \to -1,\ x<-1} f(x)=+\infty$$

   The line with equation **~x=-1~** is a vertical asymptote to the curve. The criterion gives only one value for ~a~ and for ~b~, and ~f~ has a finite limit at every real number other than ~-1~: there is no other asymptote.

   **Position.** The gap $-\dfrac{2}{x+1}$ has the opposite sign to ~x+1~. The curve is **below** the line with equation ~y=2x+1~ if ~x>-1~, and **above** it if ~x< -1~.

   ```courbe
   x: -6 ; 4
   y: -12 ; 10
   grille: 2 ; 2
   f(x) = 2*x+1-2/(x+1)   bleu
   t(x) = 2*x+1   orange pointillé
   asymptotes: x=-1
   taille: moyenne
   description: The curve of f in two pieces, on either side of the line x = -1. On the left it is above the line y = 2x + 1, drawn dashed; on the right it is below it.
   ```

2. **Domain.** For every real number ~x~:

   $$x^2+4x+5=(x+2)^2+1$$

   This number is greater than or equal to ~1~, so it is positive: ~g~ is defined on $\mathbb{R}$.

   **Gradient at $+\infty$.** For ~x>0~, we have $x=\sqrt{x^2}$, so:

   $$\dfrac{g(x)}{x}=\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

   Let $X=1+\dfrac{4}{x}+\dfrac{5}{x^2}$. At $+\infty$, ~X~ tends to ~1~ by sum, and $\sqrt{X}$ tends to ~1~ as ~X~ tends to ~1~. By composition, $\dfrac{g(x)}{x}$ tends to ~1~: take ~a=1~.

   **~y~-intercept at $+\infty$.** The difference ~g(x)-x~ is an indeterminate form of the type "$\infty-\infty$". For ~x>0~, ~g(x)+x~ is strictly positive. Multiply and divide by this conjugate expression:

   $$\begin{align*} g(x)-x &= \dfrac{(g(x))^2-x^2}{g(x)+x} \\ &= \dfrac{4x+5}{g(x)+x} \end{align*}$$

   Then divide the numerator and the denominator by ~x~. The numerator becomes $4+\dfrac{5}{x}$, which tends to ~4~. The denominator becomes $\dfrac{g(x)}{x}+1$, which tends to ~2~. By quotient:

   $$\lim\limits_{x \to +\infty} (g(x)-x)=2$$

   So the line with equation **~y=x+2~** is an asymptote to the curve **at $+\infty$**.

   **Gradient at $-\infty$.** For ~x<0~, we have $x=-\sqrt{x^2}$, so:

   $$\dfrac{g(x)}{x}=-\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

   In the same way, this quotient tends to ~-1~: take ~a=-1~.

   **~y~-intercept at $-\infty$.** Study ~g(x)+x~, which is again an indeterminate form. For ~x<0~, ~g(x)-x~ is strictly positive and:

   $$\begin{align*} g(x)+x &= \dfrac{(g(x))^2-x^2}{g(x)-x} \\ &= \dfrac{4x+5}{g(x)-x} \end{align*}$$

   Divide by ~x~ again. The numerator becomes $4+\dfrac{5}{x}$, which tends to ~4~. The denominator becomes $\dfrac{g(x)}{x}-1$, which tends to ~-2~. By quotient:

   $$\lim\limits_{x \to -\infty} (g(x)+x)=-2$$

   So the line with equation **~y=-x-2~** is an asymptote to the curve **at $-\infty$**.

   **Position.** For every real number ~x~, ~(g(x))^2=(x+2)^2+1~, so ~(g(x))^2>(x+2)^2~. The square root function is strictly increasing on $[0\,;+\infty[$ and ~g(x)~ is positive, so:

   $$g(x)>\sqrt{(x+2)^2}=|x+2|$$

   Now ~|x+2|~ is greater than or equal to ~x+2~ and to ~-x-2~. The curve is **above both of its asymptotes**.

   ```courbe
   x: -8 ; 4
   y: -1 ; 7
   grille: 1 ; 1
   g(x) = sqrt(x^2+4*x+5)   bleu
   t(x) = x+2   orange pointillé
   s(x) = -x-2   vert pointillé
   taille: moyenne
   description: The curve of g, above the lines y = x + 2 and y = -x - 2, drawn dashed. It gets closer to the first one on the right and to the second one on the left.
   ```

3. For ~x>0~, since $x=\sqrt{x}\times\sqrt{x}$:

   $$\dfrac{h(x)}{x}=1+\dfrac{\sqrt{x}}{x}=1+\dfrac{1}{\sqrt{x}}$$

   This quotient tends to ~1~ at $+\infty$. So the only possible gradient is ~a=1~. But:

   $$h(x)-x=\sqrt{x}$$

   This difference tends to $+\infty$: it has no finite limit. By the criterion, the curve of ~h~ has **no asymptote at $+\infty$**.

   This example shows that the first condition of the criterion **is not enough**: $\dfrac{h(x)}{x}$ has a finite limit, and yet the curve moves further and further away from every line with gradient ~1~.
