First check that some known functions work. Then a constant quantity, ~E~, proves that there is no other solution.

1.
   a. Let $f(t)=\cos(\omega t)$ and $g(t)=\sin(\omega t)$. Differentiate twice using the reminders:

      $$f'(t)=-\omega\sin(\omega t)$$

      $$f''(t)=-\omega^2\cos(\omega t)=-\omega^2f(t)$$

      $$g'(t)=\omega\cos(\omega t)$$

      $$g''(t)=-\omega^2\sin(\omega t)=-\omega^2g(t)$$

      So $f''+\omega^2f=0$ and $g''+\omega^2g=0$: **both functions are solutions**.

   b. Let $h(t)=A\cos(\omega t)+B\sin(\omega t)$, that is, $h=Af+Bg$. Then $h''=Af''+Bg''$, and:

      $$\begin{align*} h''+\omega^2h &= A(f''+\omega^2f)+B(g''+\omega^2g) \\ &= A\times0+B\times0 \\ &= 0 \end{align*}$$

      So the function ~h~ is a **solution**, whatever the real numbers ~A~ and ~B~.

2.
   a. The function ~y~ is twice differentiable, so ~E~ is differentiable. The derivative of $(y')^2$ is $2y'y''$ and that of $y^2$ is $2yy'$:

      $$\begin{align*} E' &= 2y'y''+2\omega^2yy' \\ &= 2y'(y''+\omega^2y) \end{align*}$$

      Since ~y~ is a solution, $y''+\omega^2y=0$, so $E'(t)=0$ for every real number ~t~. **The function ~E~ is constant on $\mathbb{R}$.**

   b. Since ~E~ is constant, it keeps its initial value. For every real number ~t~:

      $$E(t)=E(0)=0^2+\omega^2\times0^2=0$$

      So $\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2=0$. A sum of two numbers that are positive or zero is zero only if both are zero. So $\omega^2\left(y(t)\right)^2=0$ and, since $\omega\neq0$, $y(t)=0$. **The function ~y~ is zero.**

      For the spring: a mass placed at equilibrium with no velocity stays there.

3.
   a. By question 1) b), with $A=-y(0)$ and $B=-\dfrac{y'(0)}{\omega}$, the function $h=A f+B g$ is a solution. Now ~u=y+h~, so:

      $$\begin{align*} u''+\omega^2u &= (y''+\omega^2y)+(h''+\omega^2h) \\ &= 0 \end{align*}$$

      The function ~u~ is a **solution**. Since $\cos(0)=1$ and $\sin(0)=0$:

      $$u(0)=y(0)-y(0)=0$$

      For every real number ~t~:

      $$u'(t)=y'(t)+\omega y(0)\sin(\omega t)-y'(0)\cos(\omega t)$$

      So **$u'(0)=y'(0)-y'(0)=0$**.

   b. The function ~u~ is a solution with $u(0)=0$ and $u'(0)=0$. By question 2) b), it is zero. So, for every real number ~t~:

      $$y(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$$

      So every solution has the form found in question 1) b), and all the functions of this form are solutions. **The solutions are the functions $t\mapsto A\cos(\omega t)+B\sin(\omega t)$, where ~A~ and ~B~ are two real numbers.**

      In the expression above, everything is known as soon as $y(0)$ and $y'(0)$ are: so the initial position and the initial velocity determine a single solution.

4.
   a. We have $\omega=\sqrt{\dfrac{20}{0.2}}=\sqrt{100}=10$. With $y(0)=3$ and $y'(0)=40$, question 3) b) gives $\dfrac{y'(0)}{\omega}=\dfrac{40}{10}=4$ and:

      $$\mathbf{y(t)=3\cos(10t)+4\sin(10t)}$$

   b. The function ~E~ is constant, so, for every real number ~t~:

      $$\begin{align*} E(t) &= E(0) \\ &= 40^2+100\times3^2 \\ &= 2500 \end{align*}$$

      Now $\left(y'(t)\right)^2\geqslant0$, so $100\left(y(t)\right)^2\leqslant2500$, then $\left(y(t)\right)^2\leqslant25$. So **$-5\leqslant y(t)\leqslant5$**.

   c. Calculate $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=\dfrac{9+16}{25}=1$. So the point with coordinates $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$ is on the unit circle: it is the point associated with a real number ~c~, and **$\cos(c)=\dfrac{3}{5}$, $\sin(c)=\dfrac{4}{5}$**.

      Use the formula in the reminders with ~a=10t~ and ~b=c~:

      $$\begin{align*} &5\cos(10t-c) \\ &= 5\cos(10t)\times\dfrac{3}{5}+5\sin(10t)\times\dfrac{4}{5} \\ &= 3\cos(10t)+4\sin(10t) \\ &= y(t) \end{align*}$$

   d. The displacement is ~5~ when $\cos(10t-c)=1$, that is, when $10t-c=2n\pi$, where ~n~ is an integer:

      $$t=\dfrac{c+2n\pi}{10}$$

      Since $0<c<\dfrac{\pi}{2}$, this number is negative if $n\leqslant-1$ and positive if $n\geqslant0$. The first time corresponds to ~n=0~: **$t=\dfrac{c}{10}\approx0.093$ s**. So the maximum displacement, ~5~ cm, is indeed reached: it is the **amplitude** of the motion.

      ```courbe
      x: 0 ; 1.35
      y: -6 ; 6
      grille: 0.2 ; 1
      f(x) = 3*cos(10*x)+4*sin(10*x)   bleu
      g(x) = 5   orange pointillé
      h(x) = -5   orange pointillé
      points: M(0.0927 ; 5)
      axes: x = t (s) ; y = y (cm)
      taille: grande
      description: The curve of y oscillates regularly between the horizontal lines at heights 5 and -5. It starts at height 3, goes up, and touches the line at height 5 for the first time at the point M, where t is approximately 0.093.
      ```

5.
   a. By question 3) b), $y(t)=A\cos(\omega t)+B\sin(\omega t)$, where ~A~ and ~B~ are two real numbers. Now:

      $$\omega(t+T)=\omega t+\omega\times\dfrac{2\pi}{\omega}=\omega t+2\pi$$

      The cosine and sine functions are periodic with period $2\pi$, so $\cos(\omega(t+T))=\cos(\omega t)$ and $\sin(\omega(t+T))=\sin(\omega t)$. So **$y(t+T)=y(t)$**.

   b. Here $\omega=10$, so **$T=\dfrac{2\pi}{10}=\dfrac{\pi}{5}\approx0.63$ s**. This number depends only on $\omega$, so on the mass and the spring. It **does not change** if the initial position or the initial velocity is changed: a large oscillation takes as long as a small one.

   c. The mass becomes ~4m~. The new coefficient is:

      $$\sqrt{\dfrac{k}{4m}}=\dfrac{1}{2}\sqrt{\dfrac{k}{m}}=\dfrac{\omega}{2}$$

      The new period is $\dfrac{2\pi}{\omega/2}=2\times\dfrac{2\pi}{\omega}=2T$: **the period is doubled**. Here, it becomes $\dfrac{2\pi}{5}\approx1.26$ s.
