Looking for a fixed point of ~f~ means looking for a real number where the function $x\mapsto f(x)-x$ is zero. We apply the intermediate value theorem to this function.

1.
   a. The equality ~f(c)=c~ means that **the point ~c~ of the crumpled ribbon is exactly above the mark ~c~ of the flat ribbon**. Then ~g(c)=f(c)-c=0~.
   b. The values of ~f~ are in $[0\,;1]$.

      - $g(0)=f(0)-0=f(0)$, so **$g(0)\geqslant0$**.
      - ~g(1)=f(1)-1~ and $f(1)\leqslant1$, so **$g(1)\leqslant0$**.

   c. The function ~g~ is continuous on $[0\,;1]$, as the difference of two continuous functions: ~f~ and $x\mapsto x$. Moreover, $g(1)\leqslant0\leqslant g(0)$, so ~0~ lies between ~g(0)~ and ~g(1)~. By the intermediate value theorem, there is a real number ~c~ in $[0\,;1]$ such that ~g(c)=0~, that is, ~f(c)=c~.

      **~f~ has at least one fixed point**: a point of the crumpled ribbon is exactly above its own mark.

   d. A fixed point is the ~x~-coordinate of a common point of the curve of ~f~ and the line with equation ~y=x~. The curve starts from a point on or above this line, for ~x=0~, and ends at a point on or below this line, for ~x=1~. **Since the curve is continuous, it meets the line.** Here is an example.

      ```courbe
      x: -0.1 ; 1.1
      y: -0.1 ; 1.1
      grille: 0.2 ; 0.2
      f(x) = 0.6+0.3*cos(4*x) sur [0 ; 1]   bleu   nom=C_f
      d(x) = x sur [0 ; 1]   orange pointillé   nom=d
      points: c(0.488 ; 0.488)
      taille: moyenne
      description: For x between 0 and 1, the curve of a continuous function with values between 0 and 1 (blue) and the line d with equation y = x (dashed orange). The curve is above the line for x = 0, below it for x = 1, and meets it at the point with coordinates (c ; c).
      ```

2.
   a. If $0\leqslant x<\dfrac{1}{2}$, then $\dfrac{1}{2}\leqslant f(x)<1$. If $\dfrac{1}{2}\leqslant x\leqslant1$, then $0\leqslant f(x)\leqslant\dfrac{1}{2}$. The values of ~f~ are indeed in $[0\,;1]$. Moreover, ~f(x)-x~ is equal to $\dfrac{1}{2}$ or $-\dfrac{1}{2}$, never to ~0~: there is no fixed point.

      When ~x~ tends to $\dfrac{1}{2}$ from below, ~f(x)~ tends to ~1~, whereas $f\left(\dfrac{1}{2}\right)=0$. **The function is not continuous at $\dfrac{1}{2}$**: this is the missing assumption.

   b. This function is continuous on $]0\,;1[$ and takes its values in $]0\,;1[$. The equation ~x^2=x~ can be written ~x(x-1)=0~: its solutions are ~0~ and ~1~, which are not in $]0\,;1[$. There is no fixed point. **The endpoints are missing: the interval is not of the form $[a\,;b]$.**
   c. This function is continuous on $\mathbb{R}$ and takes its values in $\mathbb{R}$. For every real number ~x~, ~f(x)-x=1~, so there is no fixed point. **The interval $\mathbb{R}$ is not of the form $[a\,;b]$**: it has no endpoints at which to compare ~f(x)~ and ~x~.

3. Let ~x~ and ~y~ be two real numbers in $[0\,;1]$ such that ~x<y~. Since ~f~ is decreasing, $f(x)\geqslant f(y)$. Moreover, ~-x>-y~. We add: ~f(x)-x>f(y)-y~, that is, ~g(x)>g(y)~. **The function ~g~ is strictly decreasing on $[0\,;1]$.**

   By question 1) c), ~g~ is zero at least once. Since it is strictly monotonic, it is zero at most once. **So ~f~ has a unique fixed point.**

4.
   a. When ~x~ increases from ~0~ to ~1~, the point of the unit circle corresponding to ~x~ starts from the point with coordinates $(1\,;0)$ and turns anticlockwise. Since $1<\dfrac{\pi}{2}$, it stays in the first quarter of the circle: its ~x~-coordinate $\cos(x)$ decreases and stays positive. **So, on $[0\,;1]$, the cosine function is decreasing, and $0\leqslant\cos(x)\leqslant1$.**
   b. The cosine function is continuous on $[0\,;1]$, takes its values in $[0\,;1]$ and is decreasing. By question 3), it has a unique fixed point: **the equation $\cos(x)=x$ has a unique solution ~c~ in $[0\,;1]$**.

      We calculate $\cos(0.73)-0.73\approx0.0152$ and $\cos(0.74)-0.74\approx-0.0015$. The function $x\mapsto\cos(x)-x$ is continuous and changes sign between ~0.73~ and ~0.74~. **So $0.73<c<0.74$.**

5.
   a. The calculator, in radians, gives:

      | $u_1$ | $u_2$ | $u_3$ | $u_4$ | $u_5$ |
      | --- | --- | --- | --- | --- |
      | $1$ | $0.5403$ | $0.8576$ | $0.6543$ | $0.7935$ |

   b. For every natural number ~n~, let $P(n)$ be the statement: “$0\leqslant u_n\leqslant1$”.

      **Base case.** $u_0=0$, so $P(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true. Then ~u_n~ is in $[0\,;1]$. Now the cosine of a real number in $[0\,;1]$ is in $[0\,;1]$, so $0\leqslant\cos(u_n)\leqslant1$, that is, $0\leqslant u_{n+1}\leqslant1$: $P(n+1)$ is true.

      **Conclusion.** By induction, **$0\leqslant u_n\leqslant1$ for every natural number ~n~**.

   c. We assume that ~(u_n)~ converges to a real number $\ell$. Since $0\leqslant u_n\leqslant1$ for every natural number ~n~, taking the limit gives $0\leqslant\ell\leqslant1$.

      The cosine function is continuous at $\ell$, so the sequence with general term $\cos(u_n)$ converges to $\cos(\ell)$. Now $\cos(u_n)=u_{n+1}$, and the sequence with general term ~u_{n+1}~ also converges to $\ell$. A sequence has only one limit, so $\cos(\ell)=\ell$.

      So $\ell$ is a solution of the equation $\cos(x)=x$ in $[0\,;1]$. This equation has only one: **$\ell=c$**.

   d. We calculate the terms one by one, as long as the distance from ~c~ is strictly greater than $10^{-6}$.

      ```python
      from math import cos

      c = 0.7390851332
      u = 0
      n = 0
      while abs(u-c) > 10**(-6):
          u = cos(u)
          n = n + 1
      print(n, u)
      ```

      The program displays ~n=33~ and $u_{33}\approx0.7390860$. **The first suitable integer is ~33~.**

      **We have not proved that the sequence converges.** The program only shows that one term is very close to ~c~: it says nothing about the following terms. We observe the convergence, we do not prove it.

6. The function ~f~ takes the values ~0~ and ~1~: there are two real numbers ~a~ and ~b~ in $[0\,;1]$ such that ~f(a)=0~ and ~f(b)=1~. They are different, because $0\neq1$. For every ~x~ in $[0\,;1]$, again let ~g(x)=f(x)-x~.

   - ~g(a)=0-a=-a~ and $a\geqslant0$, so $g(a)\leqslant0$.
   - ~g(b)=1-b~ and $b\leqslant1$, so $g(b)\geqslant0$.

   The function ~g~ is continuous on $[0\,;1]$, as a difference of continuous functions, so it is continuous on the interval whose endpoints are ~a~ and ~b~. Moreover, ~0~ lies between ~g(a)~ and ~g(b)~. By the intermediate value theorem, ~g~ is zero at a real number ~c~ in this interval, and ~f(c)=c~.

   **~f~ still has at least one fixed point.**
