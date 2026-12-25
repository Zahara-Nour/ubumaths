First check that some known functions work. Then a constant quantity, ~E~, proves that there is no other solution.

1. Let $h(t)=A\cos(\omega t)+B\sin(\omega t)$. Differentiate twice using the reminders:

   $$h'(t)=-A\omega\sin(\omega t)+B\omega\cos(\omega t)$$

   $$\begin{align*} h''(t) &= -A\omega^2\cos(\omega t)-B\omega^2\sin(\omega t) \\ &= -\omega^2h(t) \end{align*}$$

   So $h''(t)+\omega^2h(t)=0$ for every real number ~t~: the function ~h~ is a **solution**.

2.
   a. The function ~y~ is twice differentiable, so ~E~ is differentiable. The derivative of $(y')^2$ is $2y'y''$ and that of $y^2$ is $2yy'$:

      $$\begin{align*} E' &= 2y'y''+2\omega^2yy' \\ &= 2y'(y''+\omega^2y) \\ &= 0 \end{align*}$$

      because ~y~ is a solution. **So the function ~E~ is constant on $\mathbb{R}$.**

      If $y(0)=0$ and $y'(0)=0$, then $E(0)=0$, so $E(t)=0$ for every real number ~t~:

      $$\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2=0$$

      A sum of two numbers that are positive or zero is zero only if both are zero. Since $\omega\neq0$, we get $y(t)=0$: **~y~ is the zero function**.

   b. **The function ~u~ is a solution.** Let $h(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$. By question 1), ~h~ is a solution. Now ~u=y-h~, so:

      $$\begin{align*} u''+\omega^2u &= (y''+\omega^2y)-(h''+\omega^2h) \\ &= 0 \end{align*}$$

      **Its initial values are zero.** First, $u(0)=y(0)-y(0)=0$. Next:

      $$u'(t)=y'(t)+\omega y(0)\sin(\omega t)-y'(0)\cos(\omega t)$$

      so $u'(0)=y'(0)-y'(0)=0$.

      **Conclusion.** By question a), ~u~ is the zero function. For every real number ~t~:

      $$y(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$$

      So every solution has the form studied in question 1), and all the functions of this form are solutions. **The solutions are the functions $t\mapsto A\cos(\omega t)+B\sin(\omega t)$, where ~A~ and ~B~ are two real numbers.**

3.
   a. We have $\omega=\sqrt{\dfrac{20}{0.2}}=\sqrt{100}=10$. With $y(0)=3$ and $\dfrac{y'(0)}{\omega}=\dfrac{40}{10}=4$:

      $$\mathbf{y(t)=3\cos(10t)+4\sin(10t)}$$

   b. By the formula in the reminders:

      $$\begin{align*} &R\cos(10t-c) \\ &= R\cos(c)\cos(10t)+R\sin(c)\sin(10t) \end{align*}$$

      So it is enough to have $R\cos(c)=3$ and $R\sin(c)=4$. Adding the squares, since $\cos^2(c)+\sin^2(c)=1$, we get $R^2=3^2+4^2=25$, so ~R=5~. It remains to find ~c~ such that $\cos(c)=\dfrac{3}{5}$ and $\sin(c)=\dfrac{4}{5}$.

      Such a real number exists: since $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=1$, the point $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$ is on the unit circle. We choose ~c~ between ~0~ and $\dfrac{\pi}{2}$; a calculator gives $c\approx0.927$.

      So **$y(t)=5\cos(10t-c)$, with $\cos(c)=\dfrac{3}{5}$, $\sin(c)=\dfrac{4}{5}$ and $c\approx0.927$**.

   c. A cosine lies between ~-1~ and ~1~, so $-5\leqslant y(t)\leqslant5$. The displacement is ~5~ when $\cos(10t-c)=1$, that is, when $10t-c=2n\pi$, where ~n~ is an integer:

      $$t=\dfrac{c+2n\pi}{10}$$

      Since $0<c<\dfrac{\pi}{2}$, this number is negative if $n\leqslant-1$ and positive if $n\geqslant0$. So the maximum displacement, **~5~ cm**, is first reached for ~n=0~, at time **$\dfrac{c}{10}\approx0.093$ s**.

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

4. **All the solutions.** Let $T=\dfrac{2\pi}{\omega}$. Let $y(t)=A\cos(\omega t)+B\sin(\omega t)$ be a solution. We have:

   $$\omega(t+T)=\omega t+2\pi$$

   The cosine and sine functions are periodic with period $2\pi$, so **$y(t+T)=y(t)$** for every real number ~t~.

   **This spring.** With $\omega=10$, **$T=\dfrac{2\pi}{10}=\dfrac{\pi}{5}\approx0.63$ s**. This number depends only on $\omega$, so on the mass and the spring: it **does not depend** on the initial position or the initial velocity.

   **A mass four times as large.** The coefficient $\omega$ becomes:

   $$\sqrt{\dfrac{k}{4m}}=\dfrac{1}{2}\sqrt{\dfrac{k}{m}}=\dfrac{\omega}{2}$$

   The period becomes $\dfrac{2\pi}{\omega/2}=2T$: it is **doubled**. Here, it becomes $\dfrac{2\pi}{5}\approx1.26$ s.
