The idea: the equation is new, but the reciprocal ~z~ of the solution satisfies a very simple equation.

1.
   a. The function ~y~ is differentiable and never zero on ~I~, so its reciprocal ~z~ is differentiable on ~I~. Since $y'=y^2$:

      $$z'=-\dfrac{y'}{y^2}=-\dfrac{y^2}{y^2}=-1$$

   b. On the interval ~I~, ~z~ is an antiderivative of the constant function ~-1~. So there is a real number ~C~ such that ~z(t)=-t+C~ for every ~t~ in ~I~. But $y=\dfrac{1}{z}$, so **$y(t)=\dfrac{1}{C-t}$**. In particular, ~C-t~ is never zero on ~I~: the real number ~C~ is not in ~I~.
   c. Let $y(t)=\dfrac{1}{C-t}$ on an interval that does not contain ~C~. On this interval, the function $t\mapsto C-t$ is differentiable, never zero, and its derivative is ~-1~. So:

      $$y'(t)=-\dfrac{-1}{(C-t)^2}=\dfrac{1}{(C-t)^2}=y(t)^2$$

      **This is indeed a solution of $(E)$.** The derivative of the zero function is ~0~, which is also its square: **the zero function is a solution**.

2.
   a. By question 1), there is a real number ~C~ such that $f(t)=\dfrac{1}{C-t}$. The condition ~f(0)=1~ gives $\dfrac{1}{C}=1$, so ~C=1~. On $]-\infty\,;1[$, the number ~1-t~ is never zero, and the converse in question 1) c) applies: **$f(t)=\dfrac{1}{1-t}$**.
   b. As ~t~ tends to ~1~ with ~t<1~, ~1-t~ tends to ~0~ while remaining strictly positive. So:

      $$\lim\limits_{t \to 1,\ t<1} f(t)=+\infty$$

      **The line with equation ~t=1~ is a vertical asymptote to the curve of ~f~.**
   c. The solutions of $y'=y$ are the functions $t\mapsto Ce^t$, where ~C~ is a real number. The condition ~g(0)=1~ gives ~C=1~: **$g(t)=e^t$**. As ~t~ tends to $+\infty$, ~g(t)~ tends to $+\infty$: it **exceeds any number fixed in advance**. But it is defined and has a finite value at every time: **it never blows up**.

3.
   a. For every $t\geqslant0$, $y'(t)=y(t)^2\geqslant0$: **~y~ is increasing on $[0\,;+\infty[$**. So, for every $t\geqslant0$, $y(t)\geqslant y(0)=1$. **The function ~y~ is never zero.**
   b. By question 1), applied on the interval $[0\,;+\infty[$, ~z(t)=-t+C~. But $z(0)=\dfrac{1}{y(0)}=1$, so ~C=1~ and ~z(t)=1-t~ for every $t\geqslant0$. Hence **~z(1)=0~**.

      This is impossible: ~z(1)~ is the reciprocal of the number ~y(1)~, and a reciprocal is never zero. **No solution of $(E)$ defined on $[0\,;+\infty[$ is equal to ~1~ at time ~0~.**

4.
   a. By question 1), $y(t)=\dfrac{1}{C-t}$. The condition ~y(0)=A~ gives $C=\dfrac{1}{A}$. We multiply top and bottom by ~A~:

      $$y(t)=\dfrac{1}{C-t}=\dfrac{A}{1-At}$$

      This function is a solution on $\left]-\infty\,;\dfrac{1}{A}\right[$, and ~0~ is in this interval because ~A>0~. As ~t~ tends to $\dfrac{1}{A}$ from below, ~1-At~ tends to ~0~ while remaining strictly positive, so ~y(t)~ tends to $+\infty$. **The solution blows up at time $\dfrac{1}{A}$.** If ~A~ is doubled, the time becomes $\dfrac{1}{2A}$: **the blow-up comes twice as early**.
   b. This time, $\dfrac{1}{C}=-1$, so ~C=-1~ and **$y(t)=-\dfrac{1}{1+t}$**. For $t\geqslant0$, we have $1+t\geqslant1$: the denominator is never zero, and the function is indeed a solution on $[0\,;+\infty[$. As ~t~ tends to $+\infty$, ~1+t~ tends to $+\infty$, so **~y(t)~ tends to ~0~**. It exists at every time: **it does not blow up**.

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

5.
   a. The step is ~1/n~. At each pass, ~y~ is replaced by $y+\dfrac{1}{n}\times y^2$.

      ```python
      def euler(n):
          y = 1
          for i in range(n):
              y = y + y**2 / n
          return y
      ```

   b. **No**: the program always returns a number, although the solution has no value at time ~1~. But when we increase ~n~, the result should settle down. Here, on the contrary, it seems to grow without limit: ~6.13~, then ~30.4~, then ~193~. **This is what gives the blow-up away.** A single run is not enough: we must start again with a smaller step.

6.
   a. On $]-\infty\,;2027[$, the function $t\mapsto2027-t$ is differentiable, never zero, and its derivative is ~-1~. So ~P~ is differentiable and:

      $$\begin{align*} P'(t) &= \dfrac{200}{(2027-t)^2} \\ \dfrac{1}{200}P(t)^2 &= \dfrac{1}{200}\times\dfrac{200^2}{(2027-t)^2} \\ &= \dfrac{200}{(2027-t)^2} \end{align*}$$

      **The two expressions are equal: ~P~ is a solution of $y'=\dfrac{1}{200}y^2$.**
   b. For example, we calculate $P(1960)=\dfrac{200}{67}\approx2.99$.

      | Year | Model | Observed |
      | --- | --- | --- |
      | $1700$ | $0.61$ | $0.6$ |
      | $1800$ | $0.88$ | $1.0$ |
      | $1900$ | $1.57$ | $1.6$ |
      | $1960$ | $2.99$ | $3.0$ |
      | $2000$ | $7.41$ | $6.1$ |
      | $2020$ | $28.57$ | $7.8$ |

      **The model is good until 1960, the year of the article, then it becomes wrong**: in 2020, it gives more than three times the observed population. Population growth has slowed down.
   c. We look for the length of time ~d~ such that ~P(t+d)=2P(t)~, with ~t+d<2027~:

      $$\begin{align*} \dfrac{200}{2027-t-d} &= \dfrac{400}{2027-t} \\ 2027-t &= 2(2027-t-d) \\ 2d &= 2027-t \\ d &= \dfrac{2027-t}{2} \end{align*}$$

      This length of time is less than ~2027-t~, so the year ~t+d~ is indeed before 2027. Starting from 1700, we find $\dfrac{327}{2}=163.5$ years; starting from 1960, $\dfrac{67}{2}=33.5$ years.

      **The doubling time keeps getting shorter. For exponential growth, it is constant**: if $y(t)=Ce^{kt}$ with ~k>0~, the value doubles over every period of length $\dfrac{\ln 2}{k}$, whatever the starting time.
