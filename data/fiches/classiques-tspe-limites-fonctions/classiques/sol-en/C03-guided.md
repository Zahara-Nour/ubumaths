Very close to ~0~, the function ~f~ keeps returning to the value ~0~ and to the value ~1~: this is what prevents it from having a limit.

1.
   a. The reciprocal of $\dfrac{1}{10\pi}$ is $10\pi$, and the sine of any integer multiple of $\pi$ is zero. So:

      $$f\left(\dfrac{1}{10\pi}\right)=\sin(10\pi)=0$$

      Similarly, $f\left(\dfrac{1}{100\pi}\right)=0$ and $f\left(\dfrac{1}{1000\pi}\right)=0$. These three values **suggest that the limit is ~0~**. We shall see that this is false.
   b. For every natural number ~k~, $\dfrac{1}{b_k}=\dfrac{4k\pi+\pi}{2}=\dfrac{\pi}{2}+2k\pi$. So:

      $$f(b_k)=\sin\left(\dfrac{\pi}{2}+2k\pi\right)=\sin\left(\dfrac{\pi}{2}\right)=1$$

      As ~k~ tends to $+\infty$, the denominator $(4k+1)\pi$ tends to $+\infty$, so **~b_k~ tends to ~0~**. So there are also, very close to ~0~, real numbers where ~f~ equals ~1~.

2.
   a. Let ~x>0~. The sine of a real number is zero if and only if this number is an integer multiple of $\pi$. So ~f(x)=0~ is equivalent to $\dfrac{1}{x}=k\pi$, where ~k~ is an integer. Since $\dfrac{1}{x}>0$, we need $k\geqslant1$. **The solutions are the numbers $\dfrac{1}{k\pi}$, where ~k~ is an integer greater than or equal to ~1~.**
   b. For every integer $k\geqslant1$, we have $k\pi>1$, so $\dfrac{1}{k\pi}<1$. Moreover:

      $$\dfrac{1}{k\pi}\geqslant0.001\iff k\pi\leqslant1000\iff k\leqslant\dfrac{1000}{\pi}$$

      But $\dfrac{1000}{\pi}\approx318.3$. The suitable integers go from ~1~ to ~318~: **there are ~318~ solutions in $[0.001\,;1]$**.

      Every integer $k\geqslant319$ gives a solution in $]0\,;0.001[$: **there are infinitely many of them**.

3.
   a. The interval ~J~ is an open interval that contains $\ell$. By the definition of the limit, **~J~ contains ~f(x)~ for every real number ~x>0~ close enough to ~0~**. In other words, there is a real number ~r>0~ such that, if ~0<x<r~, then ~f(x)~ is in ~J~.
   b. As ~k~ tends to $+\infty$, the numbers $\dfrac{1}{k\pi}$ and ~b_k~ tend to ~0~. So we can choose an integer $k\geqslant1$ such that both these numbers are in $]0\,;r[$. Their images under ~f~ are in ~J~. But these images are ~0~ and ~1~: ~0~ and ~1~ are both in ~J~.

      But ~J~ is an open interval of length ~1~: the difference between two numbers in ~J~ is always strictly less than ~1~. Yet the difference between ~0~ and ~1~ is equal to ~1~. This is a contradiction. **The function ~f~ has no finite limit at ~0~.**
   c. **No.** For every ~x>0~, $-1\leqslant f(x)\leqslant1$. If the limit of ~f~ at ~0~ were $+\infty$, we would have ~f(x)>1~ for every ~x~ close enough to ~0~, which is impossible. Similarly, the limit cannot be $-\infty$, because ~f(x)~ is never less than ~-1~.

      Finally, **~f~ has no limit at ~0~**. A few well-chosen values prove nothing.

      ```courbe
      x: 0 ; 0.7
      y: -1.5 ; 1.5
      grille: 0.1 ; 0.5
      f(x) = sin(1/x) sur [1/(8*pi) ; 1/(4*pi)]   bleu
      g(x) = sin(1/x) sur [1/(4*pi) ; 1/pi]   bleu
      h(x) = sin(1/x) sur [1/pi ; 1]   bleu
      description: The curve of f oscillates between -1 and 1, faster and faster as x approaches 0. Three zeros are marked; the plot starts at the first one, at about x = 0.04.
      ```

      The marked points are three of the zeros of ~f~, with ~x~-coordinates $\dfrac{1}{8\pi}$, $\dfrac{1}{4\pi}$ and $\dfrac{1}{\pi}$. The plot starts at the first one: closer to ~0~, the oscillations are too tightly packed to be drawn.

4.
   a. Let ~x>0~. We apply the accepted inequalities to $t=\dfrac{1}{x}$:

      $$\dfrac{1}{x}-\dfrac{1}{6x^3}\leqslant f(x)\leqslant\dfrac{1}{x}$$

      As ~x~ tends to $+\infty$, both outer expressions tend to ~0~. By the squeeze theorem:

      $$\lim\limits_{x \to +\infty} f(x)=0$$

      **The ~x~-axis is a horizontal asymptote to the curve of ~f~ at $+\infty$.**
   b. At $+\infty$, the product $x\sin\left(\dfrac{1}{x}\right)$ is an indeterminate form of the type “$\infty\times0$”. We multiply the previous inequalities by ~x~, which is positive:

      $$1-\dfrac{1}{6x^2}\leqslant g(x)\leqslant1$$

      As ~x~ tends to $+\infty$, $1-\dfrac{1}{6x^2}$ tends to ~1~. By the squeeze theorem:

      $$\lim\limits_{x \to +\infty} g(x)=1$$

      The line with equation ~y=1~ is a horizontal asymptote to the curve of ~g~ at $+\infty$.

5.
   a. For every ~x>0~, we have $-1\leqslant\sin\left(\dfrac{1}{x}\right)\leqslant1$. We multiply by ~x~, which is positive: $-x\leqslant g(x)\leqslant x$.

      As ~x~ tends to ~0~, ~-x~ and ~x~ tend to ~0~. By the squeeze theorem:

      $$\lim\limits_{x \to 0,\ x>0} g(x)=0$$

      ```courbe
      x: 0 ; 0.4
      y: -0.4 ; 0.4
      grille: 0.1 ; 0.1
      f(x) = x*sin(1/x) sur [1/(16*pi) ; 1/(8*pi)]   bleu
      g(x) = x*sin(1/x) sur [1/(8*pi) ; 1/(4*pi)]   bleu
      h(x) = x*sin(1/x) sur [1/(4*pi) ; 1]   bleu
      u(x) = x   rouge pointillé
      v(x) = -x   rouge pointillé
      description: The curve of g oscillates between the lines y = x and y = -x, and the oscillations are squashed near the origin. The plot starts at about x = 0.02.
      ```

      In blue, the curve of ~g~, plotted from about ~x=0.02~ onwards (the marked points are zeros of ~g~); in dotted red, the lines with equations ~y=x~ and ~y=-x~.

   b. For ~x>0~, the rate of change of ~g~ between ~0~ and ~x~ is:

      $$\dfrac{g(x)-g(0)}{x-0}=\dfrac{g(x)}{x}=\sin\left(\dfrac{1}{x}\right)$$

      This is ~f(x)~. By question 3), it has no limit as ~x~ tends to ~0~. So **~g~ is not differentiable at ~0~**. On the graph, the line joining the origin to a point of the curve swings endlessly between the lines with equations ~y=-x~ and ~y=x~.
   c. For ~x>0~, the rate of change of ~h~ between ~0~ and ~x~ is:

      $$\dfrac{h(x)-h(0)}{x-0}=\dfrac{h(x)}{x}=x\sin\left(\dfrac{1}{x}\right)$$

      This is ~g(x)~. By question 5) a), it tends to ~0~. So **~h~ is differentiable at ~0~ and ~h'(0)=0~**.

      The curve of ~h~ also oscillates infinitely many times near ~0~, between those of ~-x^2~ and ~x^2~. But these two curves are tangent to the ~x~-axis at the origin: the oscillations are squashed enough for the curve of ~h~ to have a horizontal tangent too.
