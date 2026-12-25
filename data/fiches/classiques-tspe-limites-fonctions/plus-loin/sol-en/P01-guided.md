An asymptote is recognised by a gap that tends to ~0~. To find it, first look for its gradient with the quotient $\dfrac{u(x)}{x}$, then for its ~y~-intercept with the difference ~u(x)-ax~.

1.
   a. Start from the right-hand side and use a common denominator, for $x\neq-1$:

      $$\begin{align*} 2x+1-\dfrac{2}{x+1} &= \dfrac{(2x+1)(x+1)-2}{x+1} \\ &= \dfrac{2x^2+3x+1-2}{x+1} \\ &= \dfrac{2x^2+3x-1}{x+1} \end{align*}$$

      This is indeed ~f(x)~.

   b. The gap between the curve and the line with equation ~y=2x+1~ is:

      $$f(x)-(2x+1)=-\dfrac{2}{x+1}$$

      As ~x~ tends to $+\infty$ or to $-\infty$, ~x+1~ has an infinite limit. By quotient, the gap tends to ~0~. So the line with equation **~y=2x+1~** is an oblique asymptote to the curve of ~f~ **at $+\infty$ and at $-\infty$**.

   c. The gap $-\dfrac{2}{x+1}$ has the opposite sign to ~x+1~.

      - If ~x>-1~, the gap is strictly negative: the curve is **below** the asymptote.
      - If ~x< -1~, the gap is strictly positive: the curve is **above** the asymptote.

   d. As ~x~ tends to ~-1~, ~2x+1~ tends to ~-1~.

      **From the right.** If ~x>-1~, the denominator ~x+1~ tends to ~0~ while remaining strictly positive, so $\dfrac{2}{x+1}$ tends to $+\infty$. By difference:

      $$\lim\limits_{x \to -1,\ x>-1} f(x)=-\infty$$

      **From the left.** If ~x< -1~, the denominator ~x+1~ tends to ~0~ while remaining strictly negative, so $\dfrac{2}{x+1}$ tends to $-\infty$. By difference:

      $$\lim\limits_{x \to -1,\ x<-1} f(x)=+\infty$$

      The line with equation **~x=-1~** is a **vertical asymptote** to the curve of ~f~.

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

2.
   a. By definition of ~d(x)~, we have ~u(x)=ax+b+d(x)~. Divide by ~x~, which is not zero since $x\geqslant c>0$:

      $$\dfrac{u(x)}{x}=a+\dfrac{b}{x}+\dfrac{d(x)}{x}$$

      The line is an asymptote at $+\infty$, so ~d(x)~ tends to ~0~. Then $\dfrac{b}{x}$ and $\dfrac{d(x)}{x}$ tend to ~0~ by quotient. By sum:

      $$\lim\limits_{x \to +\infty} \dfrac{u(x)}{x}=a$$

      Moreover ~u(x)-ax=b+d(x)~. By sum again:

      $$\lim\limits_{x \to +\infty} (u(x)-ax)=b$$

   b. Write the gap in the form:

      $$u(x)-(ax+b)=(u(x)-ax)-b$$

      Since ~u(x)-ax~ tends to ~b~, this gap tends to ~b-b=0~ by difference. By definition, **the line with equation ~y=ax+b~ is an asymptote** to the curve of ~u~ at $+\infty$.

3.
   a. For every real number ~x~:

      $$\begin{align*} (x+2)^2+1 &= x^2+4x+4+1 \\ &= x^2+4x+5 \end{align*}$$

      A square is positive or zero, so $(x+2)^2+1\geqslant1>0$. The number under the root is always positive: ~g~ is **defined on $\mathbb{R}$**.

   b. For ~x>0~, we have $x=\sqrt{x^2}$. So:

      $$\begin{align*} \dfrac{g(x)}{x} &= \sqrt{\dfrac{x^2+4x+5}{x^2}} \\ &= \sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}} \end{align*}$$

      Let $X=1+\dfrac{4}{x}+\dfrac{5}{x^2}$. As ~x~ tends to $+\infty$, ~X~ tends to ~1~ by sum. Now $\sqrt{X}$ tends to ~1~ as ~X~ tends to ~1~. By composition:

      $$\lim\limits_{x \to +\infty} \dfrac{g(x)}{x}=1$$

      So if the asymptote exists, its gradient is ~a=1~.

   c. Since ~x^2+4x+5=(x+2)^2+1~ tends to $+\infty$, ~g(x)~ tends to $+\infty$. The difference ~g(x)-x~ is an indeterminate form of the type "$\infty-\infty$".

      For ~x>0~, ~g(x)+x~ is strictly positive, so it is not zero. Multiply and divide by this number:

      $$\begin{align*} g(x)-x &= \dfrac{(g(x)-x)(g(x)+x)}{g(x)+x} \\ &= \dfrac{(g(x))^2-x^2}{g(x)+x} \\ &= \dfrac{4x+5}{g(x)+x} \end{align*}$$

   d. For ~x>0~, divide by ~x~ both terms of the quotient found in c). The numerator becomes $4+\dfrac{5}{x}$, which tends to ~4~. The denominator becomes $\dfrac{g(x)}{x}+1$, which tends to ~1+1=2~ by question b). By quotient:

      $$\lim\limits_{x \to +\infty} (g(x)-x)=2$$

      By the criterion, with ~a=1~ and ~b=2~, the line with equation **~y=x+2~** is an asymptote to the curve of ~g~ **at $+\infty$**.

   e. **The gradient.** For ~x<0~, we have $x=-\sqrt{x^2}$, so:

      $$\dfrac{g(x)}{x}=-\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

      The number under the root still tends to ~1~ at $-\infty$. By composition, $\dfrac{g(x)}{x}$ tends to ~-1~: take ~a=-1~ and study ~g(x)-ax=g(x)+x~.

      **The ~y~-intercept.** At $-\infty$, ~g(x)~ tends to $+\infty$ and ~x~ tends to $-\infty$: this is an indeterminate form. For ~x<0~, ~g(x)-x~ is strictly positive. Multiply and divide by this number:

      $$\begin{align*} g(x)+x &= \dfrac{(g(x))^2-x^2}{g(x)-x} \\ &= \dfrac{4x+5}{g(x)-x} \end{align*}$$

      Then divide the numerator and the denominator by ~x~. The numerator becomes $4+\dfrac{5}{x}$, which tends to ~4~. The denominator becomes $\dfrac{g(x)}{x}-1$, which tends to ~-1-1=-2~. By quotient:

      $$\lim\limits_{x \to -\infty} (g(x)+x)=-2$$

      By the criterion, with ~a=-1~ and ~b=-2~, the line with equation **~y=-x-2~** is an asymptote to the curve of ~g~ **at $-\infty$**.

   f. By question 3) a):

      $$(g(x))^2-(x+2)^2=1$$

      So ~(g(x))^2>(x+2)^2~. The square root function is strictly increasing on $[0\,;+\infty[$ and ~g(x)~ is positive, so:

      $$g(x)>\sqrt{(x+2)^2}=|x+2|$$

      Now ~|x+2|~ is greater than or equal to ~x+2~ and to its opposite ~-x-2~. So, for every real number ~x~, ~g(x)>x+2~ and ~g(x)>-x-2~: the curve is **above both of its asymptotes**.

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

4. Apply the criterion of question 2).
   a. For ~x>0~, $\dfrac{x^2}{x}=x$, which tends to $+\infty$. The quotient has no finite limit: the curve of the square function has **no asymptote** at $+\infty$.

   b. For ~x>0~, since $x=\sqrt{x}\times\sqrt{x}$:

      $$\dfrac{h(x)}{x}=1+\dfrac{\sqrt{x}}{x}=1+\dfrac{1}{\sqrt{x}}$$

      This quotient tends to ~1~. So the only possible gradient is ~a=1~. But:

      $$h(x)-x=\sqrt{x}$$

      This difference tends to $+\infty$: it has no finite limit. The curve of ~h~ has **no asymptote** at $+\infty$, even though $\dfrac{h(x)}{x}$ has a finite limit.

   c. For ~x>0~, $\dfrac{k(x)}{x}=1+\dfrac{\sin(x)}{x}$. Since $-1\leqslant\sin(x)\leqslant1$:

      $$-\dfrac{1}{x}\leqslant\dfrac{\sin(x)}{x}\leqslant\dfrac{1}{x}$$

      Both bounds tend to ~0~. By the squeeze theorem, $\dfrac{\sin(x)}{x}$ tends to ~0~, so $\dfrac{k(x)}{x}$ tends to ~1~. The only possible gradient is ~a=1~, and we must study $k(x)-x=\sin(x)$.

      Suppose that $\sin(x)$ has a limit $\ell$ at $+\infty$, finite or infinite. The sequences with general terms $n\pi$ and $\dfrac{\pi}{2}+2n\pi$ tend to $+\infty$. By composition, the two sequences below would both have limit $\ell$:

      $$\begin{align*} \sin(n\pi) &= 0 \\ \sin\left(\dfrac{\pi}{2}+2n\pi\right) &= 1 \end{align*}$$

      We would have both $\ell=0$ and $\ell=1$: this is impossible. So ~k(x)-x~ has no limit, and the curve of ~k~ has **no asymptote** at $+\infty$. It oscillates around the line with equation ~y=x~ without getting closer to it.

5. Consider the curve of a function ~u~ at $+\infty$.

   **Step 1.** Look for the limit of $\dfrac{u(x)}{x}$.

   - If it is infinite or does not exist, there is no asymptote. Example: the square function.
   - If it is a real number ~a~, go on to step 2.

   **Step 2.** Look for the limit of ~u(x)-ax~.

   - If it is a real number ~b~, the line with equation ~y=ax+b~ is an asymptote. Examples: ~f~, with ~a=2~ and ~b=1~; ~g~, with ~a=1~ and ~b=2~.
   - If it is infinite, there is no asymptote. Example: ~h~.
   - If it does not exist, there is no asymptote. Example: ~k~.

   So knowing the gradient is not enough: the second limit decides. The method is the same at $-\infty$, where the asymptote may be different, as it is for ~g~.
