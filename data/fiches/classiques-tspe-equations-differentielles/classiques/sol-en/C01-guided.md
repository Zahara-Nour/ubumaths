The idea: turn a property of the tangents into a differential equation, then solve it.

1.
   a. The tangent at ~M~ has equation $y=f'(a)(x-a)+f(a)$.
   b. The point ~T~ is on the tangent and its vertical coordinate is zero. So its horizontal coordinate satisfies $f'(a)(x-a)+f(a)=0$. Since $f'(a)\neq0$:

      $$x=a-\dfrac{f(a)}{f'(a)}$$

      The points ~T~ and ~H~ are on the horizontal axis, and ~H~ has horizontal coordinate ~a~. Since ~f(a)>0~ and $f'(a)>0$, the point ~T~ is to the left of ~H~. So the distance is **$TH=\dfrac{f(a)}{f'(a)}$**.

2.
   a. The condition ~TH=2~ can be written $\dfrac{f(a)}{f'(a)}=2$, that is $f'(a)=\dfrac{1}{2}f(a)$. It is true for every real number ~a~: **~f~ is a solution of $y'=\dfrac{1}{2}y$ on $\mathbb{R}$**.
   b. The solutions of $y'=\dfrac{1}{2}y$ are the functions $x\mapsto Ce^{x/2}$, where ~C~ is a real number. The function ~f~ must be strictly positive, so ~C>0~.

      Conversely, if ~C>0~, the function ~f~ defined by $f(x)=Ce^{x/2}$ satisfies ~f(x)>0~, $f'(x)=\dfrac{1}{2}f(x)>0$ and therefore $TH=\dfrac{f(a)}{f'(a)}=2$ for every real number ~a~.

      **The suitable functions are the functions $x\mapsto Ce^{x/2}$, with ~C>0~.** The condition ~f(0)=1~ gives ~C=1~: **$f(x)=e^{x/2}$**.

3.
   a. We have $f'(x)=\dfrac{1}{2}e^{x/2}$.

      At the point with horizontal coordinate ~0~: ~f(0)=1~ and $f'(0)=\dfrac{1}{2}$. The tangent has equation **$y=\dfrac{1}{2}x+1$**. It crosses the horizontal axis at the point $(-2\,;0)$.

      At the point with horizontal coordinate ~2~: ~f(2)=e~ and $f'(2)=\dfrac{e}{2}$. The tangent has equation $y=\dfrac{e}{2}(x-2)+e$, that is **$y=\dfrac{e}{2}x$**. It passes through the origin.

      In both cases, we have indeed moved back by ~2~ from the horizontal coordinate of the point.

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

      In blue, the curve of ~f~; in orange, the tangent at ~A~; in green, the tangent at ~B~.
   b. We draw the perpendicular to the horizontal axis through ~M~: it meets the axis at ~H~. **From ~H~, we move back ~2~ units along the horizontal axis: this gives ~T~. The tangent is the line $(MT)$.**
   c. For every real number ~x~:

      $$\begin{align*} f(x+2\ln 2) &= e^{x/2+\ln 2} \\ &= e^{x/2}\times e^{\ln 2} \\ &= 2f(x) \end{align*}$$

      **Each time the horizontal coordinate increases by $2\ln 2\approx1.39$, the vertical coordinate doubles**, whatever the starting point.

4.
   a. The calculation of question 1) b) still holds, because $f'(a)\neq0$: the horizontal coordinate of ~T~ is $a-\dfrac{f(a)}{f'(a)}$. But here $\dfrac{f(a)}{f'(a)}<0$, so this coordinate is greater than ~a~. **The point ~T~ is to the right of ~H~ and $TH=-\dfrac{f(a)}{f'(a)}$.**
   b. The condition ~TH=2~, for every real number ~a~, can be written $f'(a)=-\dfrac{1}{2}f(a)$: ~f~ is a solution of $y'=-\dfrac{1}{2}y$. So there is a real number ~C~ such that $f(x)=Ce^{-x/2}$ for every real number ~x~, and ~C>0~ because ~f~ is strictly positive.

      Conversely, if ~C>0~, we have ~f(x)>0~ and $f'(x)=-\dfrac{1}{2}f(x)<0$, so ~TH=2~. **They are the functions $x\mapsto Ce^{-x/2}$, with ~C>0~.**

5.
   a. At the point with horizontal coordinate ~x~, the vertical coordinate is ~y=g(x)~ and the gradient of the tangent is $g'(x)$. The property can be written $g'(x)=\dfrac{1}{2}(x-g(x))$, so $g'(x)=-\dfrac{1}{2}g(x)+\dfrac{1}{2}x$ for every real number ~x~. **This is indeed the equation $y'=-\dfrac{1}{2}y+\dfrac{1}{2}x$.**
   b. The derivative of the function $x\mapsto x-2$ is the constant function ~1~. On the other hand:

      $$-\dfrac{1}{2}(x-2)+\dfrac{1}{2}x=1$$

      Both sides are equal for every real number ~x~: **this function is a solution**.
   c. The solutions are the sums of this particular solution and the solutions of $y'=-\dfrac{1}{2}y$, which are the functions $x\mapsto Ce^{-x/2}$. **So the suitable functions are the functions $x\mapsto x-2+Ce^{-x/2}$, where ~C~ is a real number.**

      The curve passes through the origin if and only if ~g(0)=0~, that is ~-2+C=0~, so ~C=2~: **$g(x)=x-2+2e^{-x/2}$**.

6.
   a. For every real number ~x~, $g'(x)=1-e^{-x/2}$. The exponential function is strictly increasing and ~e^0=1~, so:

      $$\begin{align*} g'(x)>0 &\iff e^{-x/2}<1 \\ &\iff -\dfrac{x}{2}<0 \\ &\iff x>0 \end{align*}$$

      In the same way, $g'(x)<0$ for ~x<0~, and $g'(0)=0$. **The function ~g~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$. Its minimum is ~0~, reached at ~0~.**
   b. We have $g(x)-(x-2)=2e^{-x/2}$. As ~x~ tends to $+\infty$, $-\dfrac{x}{2}$ tends to $-\infty$, so $e^{-x/2}$ tends to ~0~:

      $$\lim\limits_{x \to +\infty} \left(g(x)-(x-2)\right)=0$$

      Moreover, this difference is strictly positive. **The curve stays above the line with equation ~y=x-2~ and gets as close to it as we like as ~x~ tends to $+\infty$.**
   c. We place the minimum at the origin, where the tangent is horizontal, then let the line guide us.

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
