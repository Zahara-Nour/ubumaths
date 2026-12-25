The idea: the equation is new, but the reciprocal of the solution satisfies a very simple equation.

1. Let ~y~ be a solution that is never zero on ~I~. Then $z=\dfrac{1}{y}$ is differentiable on ~I~ and, since $y'=y^2$:

   $$z'=-\dfrac{y'}{y^2}=-\dfrac{y^2}{y^2}=-1$$

   So, on the interval ~I~, ~z~ is an antiderivative of the constant function ~-1~: there is a real number ~C~ such that ~z(t)=C-t~ for every ~t~ in ~I~. Since $y=\dfrac{1}{z}$, we obtain $y(t)=\dfrac{1}{C-t}$, and ~C~ is not in ~I~.

   Conversely, on an interval that does not contain ~C~, the function $t\mapsto\dfrac{1}{C-t}$ is differentiable, never zero, and its derivative is:

   $$-\dfrac{-1}{(C-t)^2}=\dfrac{1}{(C-t)^2}=\left(\dfrac{1}{C-t}\right)^2$$

   **The solutions that are never zero on ~I~ are the functions $t\mapsto\dfrac{1}{C-t}$, where ~C~ is a real number that is not in ~I~.**

2. The condition ~y(0)=A~ can be written $\dfrac{1}{C}=A$, so $C=\dfrac{1}{A}$. We multiply top and bottom by ~A~:

   $$y(t)=\dfrac{1}{C-t}=\dfrac{A}{1-At}$$

   The interval must contain ~0~, but not $\dfrac{1}{A}$.

   **If ~A>0~**, the largest possible interval is $\left]-\infty\,;\dfrac{1}{A}\right[$. As ~t~ tends to $\dfrac{1}{A}$ from below, ~1-At~ tends to ~0~ while remaining strictly positive, so ~y(t)~ tends to $+\infty$. **The solution blows up at time $\dfrac{1}{A}$**: the larger the starting value, the sooner the blow-up.

   **If ~A<0~**, the largest possible interval is $\left]\dfrac{1}{A}\,;+\infty\right[$. As ~t~ tends to $+\infty$, ~1-At~ tends to $+\infty$, because ~A<0~, so ~y(t)~ tends to ~0~. **The solution exists at every time $t\geqslant0$ and does not blow up.** For example, for ~A=-1~, we find $y(t)=-\dfrac{1}{1+t}$.

   For ~A=1~, we have $y(t)=\dfrac{1}{1-t}$ on $]-\infty\,;1[$, and the line with equation ~t=1~ is a vertical asymptote to its curve. The solution of the equation $y'=y$ that is equal to ~1~ at time ~0~ is the function $t\mapsto e^t$. It also tends to $+\infty$, but as ~t~ tends to $+\infty$: **it exceeds any number fixed in advance, without ever blowing up**.

   ```courbe
   x: -3 ; 4
   y: -2 ; 8
   grille: 1 ; 1
   f(x) = 1/(1-x) sur [-10 ; 1[   bleu
   g(x) = e^x   orange pointillé
   k(x) = -1/(1+x) sur [0 ; 10]   vert
   asymptotes: x=1
   axes: x = t
   taille: moyenne
   description: Three curves. In blue, 1/(1 - t) climbs along the vertical line t = 1. In dotted orange, the exponential climbs without any vertical asymptote. In green, -1/(1 + t) starts from -1 and gets closer to 0.
   ```

   In blue, $t\mapsto\dfrac{1}{1-t}$; in dotted orange, $t\mapsto e^t$; in green, $t\mapsto-\dfrac{1}{1+t}$ on $[0\,;+\infty[$.

3. Suppose that there is a solution ~y~ of $(E)$ on $[0\,;+\infty[$ such that ~y(0)=1~. To apply question 1), we must first check that ~y~ is never zero. For every $t\geqslant0$, $y'(t)=y(t)^2\geqslant0$, so ~y~ is increasing and $y(t)\geqslant y(0)=1$. It is never zero.

   By question 1), its reciprocal satisfies ~z(t)=C-t~ for every $t\geqslant0$, and ~z(0)=1~ gives ~C=1~. Then ~z(1)=0~. This is impossible: ~z(1)~ is the reciprocal of the number ~y(1)~, and a reciprocal is never zero.

   **No solution of $(E)$ defined on $[0\,;+\infty[$ is equal to ~1~ at time ~0~.**

4. On $]-\infty\,;2027[$, the function ~P~ is differentiable and:

   $$\begin{align*} P'(t) &= \dfrac{200}{(2027-t)^2} \\ P(t)^2 &= \dfrac{40\,000}{(2027-t)^2} \end{align*}$$

   So $P'(t)=\dfrac{1}{200}P(t)^2$: **~P~ is a solution of $y'=\dfrac{1}{200}y^2$**.

   We compare the model with the observations, to two decimal places:

   | Year | Model | Observed |
   | --- | --- | --- |
   | $1700$ | $0.61$ | $0.6$ |
   | $1800$ | $0.88$ | $1.0$ |
   | $1900$ | $1.57$ | $1.6$ |
   | $1960$ | $2.99$ | $3.0$ |
   | $2000$ | $7.41$ | $6.1$ |
   | $2020$ | $28.57$ | $7.8$ |

   **The model is good until 1960, the year of the article, then it becomes wrong**: in 2020, it gives more than three times the observed population. Population growth has slowed down.

   Finally, we look for the length of time ~d~ such that ~P(t+d)=2P(t)~, with ~t+d<2027~:

   $$\begin{align*} \dfrac{200}{2027-t-d} &= \dfrac{400}{2027-t} \\ 2027-t &= 2(2027-t-d) \\ d &= \dfrac{2027-t}{2} \end{align*}$$

   This length of time is less than ~2027-t~, so the year ~t+d~ is indeed before 2027. **The population of the year ~t~ doubles in $\dfrac{2027-t}{2}$ years**: $163.5$ years starting from 1700, but only $33.5$ years starting from 1960.

   The doubling time keeps getting shorter. **For exponential growth, it is constant**: if $y(t)=Ce^{kt}$ with ~k>0~, the value doubles over every period of length $\dfrac{\ln 2}{k}$, whatever the starting time.
