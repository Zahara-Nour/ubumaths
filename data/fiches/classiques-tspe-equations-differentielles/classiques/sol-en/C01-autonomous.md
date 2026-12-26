The idea: turn a property of the tangents into a differential equation, then solve it.

1. The tangent at ~M~ has equation $y=f'(a)(x-a)+f(a)$. The point ~T~ is on the tangent and its vertical coordinate is zero. Since $f'(a)\neq0$, its horizontal coordinate is:

   $$x=a-\dfrac{f(a)}{f'(a)}$$

   The point ~H~ has horizontal coordinate ~a~. Since ~f(a)>0~ and $f'(a)>0$, the point ~T~ is to the left of ~H~ and $TH=\dfrac{f(a)}{f'(a)}$.

   So the condition ~TH=2~, for every real number ~a~, can be written $f'(a)=\dfrac{1}{2}f(a)$: ~f~ is a solution of $y'=\dfrac{1}{2}y$. The solutions of this equation are the functions $x\mapsto Ce^{x/2}$, where ~C~ is a real number. Since ~f~ is strictly positive, ~C>0~.

   Conversely, if ~C>0~ and $f(x)=Ce^{x/2}$, then ~f(x)>0~ and $f'(x)=\dfrac{1}{2}f(x)>0$, so ~TH=2~. **The suitable functions are the functions $x\mapsto Ce^{x/2}$, with ~C>0~.** The condition ~f(0)=1~ gives ~C=1~: **$f(x)=e^{x/2}$**.

   To draw the tangent at ~M~, we draw the perpendicular to the horizontal axis through ~M~, which meets the axis at ~H~. **We move back ~2~ units along the axis from ~H~: this gives ~T~, and the tangent is the line $(MT)$.** Two examples:

   ```courbe
   x: -3 ; 4
   y: -1 ; 6
   grille: 1 ; 1
   f(x) = e^(x/2)   bleu
   g(x) = 1+x/2   orange pointillé
   h(x) = e*x/2   vert pointillé
   points: A(0 ; 1), B(2 ; e)
   taille: moyenne
   description: The curve of the exponential of x/2, in blue, and its tangents at A, where x = 0, and at B, where x = 2. The first one crosses the horizontal axis at the point (-2 ; 0), the second one at the origin.
   ```

   In blue, the curve of ~f~; in orange, the tangent at ~A~, with horizontal coordinate ~0~; in green, the tangent at ~B~, with horizontal coordinate ~2~, which passes through the origin.

2. The horizontal coordinate of ~T~ is still $a-\dfrac{f(a)}{f'(a)}$, because $f'(a)\neq0$. But here $\dfrac{f(a)}{f'(a)}<0$: ~T~ is to the right of ~H~ and $TH=-\dfrac{f(a)}{f'(a)}$.

   The condition ~TH=2~, for every real number ~a~, can be written $f'(a)=-\dfrac{1}{2}f(a)$: ~f~ is a solution of $y'=-\dfrac{1}{2}y$. So there is a real number ~C~ such that $f(x)=Ce^{-x/2}$, and ~C>0~ because ~f~ is strictly positive.

   Conversely, if ~C>0~, we have ~f(x)>0~ and $f'(x)=-\dfrac{1}{2}f(x)<0$, so ~TH=2~. **They are the functions $x\mapsto Ce^{-x/2}$, with ~C>0~.**

3. At the point with horizontal coordinate ~x~, the vertical coordinate is ~g(x)~ and the gradient of the tangent is $g'(x)$. The property can be written, for every real number ~x~:

   $$g'(x)=-\dfrac{1}{2}g(x)+\dfrac{1}{2}x$$

   The derivative of the function $x\mapsto x-2$ is the constant function ~1~, and $-\dfrac{1}{2}(x-2)+\dfrac{1}{2}x=1$. **It is suitable.**

   The solutions of $y'=-\dfrac{1}{2}y+\dfrac{1}{2}x$ are the sums of this particular solution and the solutions of $y'=-\dfrac{1}{2}y$, which are the functions $x\mapsto Ce^{-x/2}$. **The suitable functions are the functions $x\mapsto x-2+Ce^{-x/2}$, where ~C~ is a real number.**

   The curve passes through the origin if and only if ~g(0)=0~, that is ~-2+C=0~, so ~C=2~: **$g(x)=x-2+2e^{-x/2}$**.

4. For every real number ~x~, $g'(x)=1-e^{-x/2}$. The exponential function is strictly increasing and ~e^0=1~, so:

   $$\begin{align*} g'(x)>0 &\iff e^{-x/2}<1 \\ &\iff -\dfrac{x}{2}<0 \\ &\iff x>0 \end{align*}$$

   In the same way, $g'(x)<0$ for ~x<0~, and $g'(0)=0$. **The function ~g~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$. Its minimum is ~0~, reached at ~0~.**

   We have $g(x)-(x-2)=2e^{-x/2}$. As ~x~ tends to $+\infty$, $-\dfrac{x}{2}$ tends to $-\infty$, so $e^{-x/2}$ tends to ~0~:

   $$\lim\limits_{x \to +\infty} \left(g(x)-(x-2)\right)=0$$

   Moreover, this difference is strictly positive. **The curve stays above the line with equation ~y=x-2~ and gets as close to it as we like as ~x~ tends to $+\infty$.**

   ```courbe
   x: -2 ; 6
   y: -3 ; 5
   grille: 1 ; 1
   f(x) = x-2+2*e^(-x/2)   bleu
   g(x) = x-2   orange pointillé
   taille: moyenne
   description: The curve, in blue, goes down to the origin and then up; it gets closer to the line y = x - 2, dotted in orange, while staying above it.
   ```

   In blue, the curve of ~g~; in dotted orange, the line with equation ~y=x-2~.
