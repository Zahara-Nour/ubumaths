A quantity ~y~ depends on the time ~t~, and the larger it is, the faster it grows: its rate of growth is equal to its square. So we study the differential equation $(E)$: $y'=y^2$. A solution is a differentiable function on an interval ~I~, and it satisfies the equality for every ~t~ in ~I~.


1. Solving the equation $(E)$. Let ~y~ be a solution that is never zero on ~I~. Let $z=\dfrac{1}{y}$.
   a. Justify that ~z~ is differentiable on ~I~ and show that $z'=-1$.
   b. Deduce that there is a real number ~C~ such that, for every ~t~ in ~I~, $y(t)=\dfrac{1}{C-t}$.
   c. Conversely, let ~C~ be a real number. Check that the function $t\mapsto\dfrac{1}{C-t}$ is a solution of $(E)$ on every interval that does not contain ~C~. Is the zero function also a solution?
2. A blow-up.
   a. Determine the solution ~f~ of $(E)$ that is never zero, defined on $]-\infty\,;1[$ and such that ~f(0)=1~.
   b. Determine the limit of ~f(t)~ as ~t~ tends to ~1~, with ~t<1~. Interpret this graphically. We say that the solution blows up at time ~1~.
   c. Let ~g~ be the solution on $\mathbb{R}$ of the equation $y'=y$ such that ~g(0)=1~. Determine ~g~. Does it exceed any number fixed in advance? Does it blow up at a certain time?
3. A solution for ever? Suppose that there is a solution ~y~ of $(E)$ on $[0\,;+\infty[$ such that ~y(0)=1~.
   a. Determine whether ~y~ is increasing or decreasing. Deduce that ~y~ is never zero.
   b. Let $z=\dfrac{1}{y}$. Calculate ~z(t)~ for every $t\geqslant0$, then ~z(1)~. Conclude.
4. Changing the starting value.
   a. Let ~A>0~. At what time does the solution that is never zero and is equal to ~A~ at time ~0~ blow up? What happens to this time when ~A~ is doubled?
   b. Determine the solution on $[0\,;+\infty[$ that is never zero and is equal to ~-1~ at time ~0~. Determine its limit at $+\infty$. Does it blow up?
5. What a program sees. When ~h~ is small, $y(t+h)$ is close to $y(t)+h\,y'(t)$, that is to $y(t)+h\,y(t)^2$. Euler's method starts from ~y(0)=1~ and repeats this calculation ~n~ times with the step $h=\dfrac{1}{n}$, to go from time ~0~ to time ~1~.
   a. Copy and complete the function, which returns the value obtained at time ~1~.

      ```python
      def euler(n):
          y = 1
          for i in range(n):
              y = ...
          return y
      ```

   b. `euler(10)` returns about ~6.13~, `euler(100)` about ~30.4~ and `euler(1000)` about ~193~. Does the program report the blow-up? What gives it away?
6. “Doomsday”. In 1960, in the journal Science, the researchers von Foerster, Mora and Amiot set it on 13 November 2026: they had noticed that the world population almost follows an equation of the type $y'=ky^2$. Here is a simplified model. For the year ~t~, with ~t<2027~, the population, in billions of people, is $P(t)=\dfrac{200}{2027-t}$.
   a. Check that ~P~ is a solution of the equation $y'=\dfrac{1}{200}y^2$ on $]-\infty\,;2027[$.
   b. Copy and complete the table. Round to two decimal places. Until when is the model good?

      | Year | Model | Observed |
      | --- | --- | --- |
      | $1700$ | $0.61$ | $0.6$ |
      | $1800$ | … | $1.0$ |
      | $1900$ | … | $1.6$ |
      | $1960$ | … | $3.0$ |
      | $2000$ | … | $6.1$ |
      | $2020$ | … | $7.8$ |

   c. Show that, in this model, the population of the year ~t~ has doubled after $\dfrac{2027-t}{2}$ years. Calculate this length of time starting from 1700, then from 1960. How is this different from exponential growth?
