Very close to ~0~, the function ~f~ keeps returning to the value ~0~ and to the value ~1~: this is what prevents it from having a limit.

1. The sine of any integer multiple of $\pi$ is zero. So, when $\dfrac{1}{x}$ is $10\pi$, $100\pi$ or $1000\pi$, **~f(x)=0~**. More generally, for every integer $k\geqslant1$, let $a_k=\dfrac{1}{k\pi}$: we have ~f(a_k)=0~.

   The sine equals ~1~ at $\dfrac{\pi}{2}$, and it takes this value again every $2\pi$. For every integer $k\geqslant1$, we therefore choose ~b_k~ such that $\dfrac{1}{b_k}=\dfrac{\pi}{2}+2k\pi$, that is $b_k=\dfrac{2}{(4k+1)\pi}$. Then:

   $$f(b_k)=\sin\left(\dfrac{\pi}{2}+2k\pi\right)=1$$

   As ~k~ tends to $+\infty$, the denominators tend to $+\infty$, so ~a_k~ and ~b_k~ tend to ~0~. **As close to ~0~ as we like, there are real numbers where ~f~ equals ~0~ and others where ~f~ equals ~1~.**

   **No finite limit.** Suppose that the limit of ~f~ at ~0~ is a real number $\ell$. By definition, the open interval $\left]\ell-\dfrac{1}{2}\,;\ell+\dfrac{1}{2}\right[$ contains ~f(x)~ for every real number ~x>0~ close enough to ~0~. So, for ~k~ large enough, it contains ~f(a_k)=0~ and ~f(b_k)=1~. But this interval is open and has length ~1~: the difference between two of its numbers is always strictly less than ~1~. This is a contradiction, because the difference between ~0~ and ~1~ is ~1~.

   **No infinite limit.** For every ~x>0~, $-1\leqslant f(x)\leqslant1$. So ~f(x)~ never exceeds ~1~ and is never less than ~-1~: the limit can be neither $+\infty$ nor $-\infty$.

   So **~f~ has no limit at ~0~**.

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

2. Let ~x>0~. We apply the accepted inequalities to $t=\dfrac{1}{x}$:

   $$\dfrac{1}{x}-\dfrac{1}{6x^3}\leqslant f(x)\leqslant\dfrac{1}{x}$$

   As ~x~ tends to $+\infty$, both outer expressions tend to ~0~. By the squeeze theorem, **the limit of ~f~ at $+\infty$ is ~0~**. The ~x~-axis is a horizontal asymptote to the curve of ~f~ at $+\infty$.

   For ~g~, we have an indeterminate form of the type “$\infty\times0$”. We multiply the inequalities by ~x~, which is positive:

   $$1-\dfrac{1}{6x^2}\leqslant g(x)\leqslant1$$

   As ~x~ tends to $+\infty$, $1-\dfrac{1}{6x^2}$ tends to ~1~. By the squeeze theorem, **the limit of ~g~ at $+\infty$ is ~1~**. The line with equation ~y=1~ is a horizontal asymptote to the curve of ~g~ at $+\infty$.

3. For every ~x>0~, we have $-1\leqslant\sin\left(\dfrac{1}{x}\right)\leqslant1$. We multiply by ~x~, which is positive:

   $$-x\leqslant g(x)\leqslant x$$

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

4. We study, for ~x>0~, the rates of change between ~0~ and ~x~.

   **For ~g~:**

   $$\dfrac{g(x)-g(0)}{x-0}=\dfrac{g(x)}{x}=\sin\left(\dfrac{1}{x}\right)$$

   This is ~f(x)~, which has no limit at ~0~ by question 1). So **~g~ is not differentiable at ~0~**.

   **For ~h~:**

   $$\dfrac{h(x)-h(0)}{x-0}=\dfrac{h(x)}{x}=x\sin\left(\dfrac{1}{x}\right)$$

   This is ~g(x)~, which tends to ~0~ by question 3). So **~h~ is differentiable at ~0~ and ~h'(0)=0~**. The curve of ~h~ has a horizontal tangent at the origin, even though it oscillates infinitely many times near this point, between the curves of ~-x^2~ and ~x^2~.
