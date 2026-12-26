We draw the full table of variations, limits included: it lets us count the solutions of ~f(x)=k~ by applying the corollary of the intermediate value theorem on each interval where ~f~ is strictly monotonic.

1.
   a. We differentiate the product $u(x)v(x)$ with $u(x)=x-1$ and $v(x)=e^x$: $u'(x)=1$ and $v'(x)=e^x$.

      $$\begin{align*} f'(x) &= 1\times e^x+(x-1)e^x \\ &= (1+x-1)e^x \\ &= xe^x \end{align*}$$

      Since ~e^x>0~, ~f'(x)~ has the same sign as ~x~: ~f'(x)<0~ on $]-\infty\,;0[$, ~f'(0)=0~ and ~f'(x)>0~ on $]0\,;+\infty[$. So ~f~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$.

   b. $\lim\limits_{x\to+\infty} (x-1)=+\infty$ and $\lim\limits_{x\to+\infty} e^x=+\infty$. By product, $\lim\limits_{x\to+\infty} f(x)=+\infty$.

   c. Expanding: ~f(x)=xe^x-e^x~. Now $\lim\limits_{x\to-\infty} xe^x=0$ (comparative growth) and $\lim\limits_{x\to-\infty} e^x=0$. By difference, $\lim\limits_{x\to-\infty} f(x)=0$.

   d. ~f(0)=(0-1)e^0=-1~.

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: -
        0: z
        0,+inf: +

      variation: f(x)
        -inf: 0, top
        0: -1, bottom
        +inf: +inf, top
      ```

2.
   a. If ~x<=0~, then ~x-1<=-1<0~ and ~e^x>0~: their product ~f(x)~ is strictly negative.

   b. We reason on each of the two intervals.

      **On $]-\infty\,;0]$**, ~f~ is continuous and strictly decreasing; its values go from the limit ~0~ (never reached, by question 2) a)) down to ~f(0)=-1~: ~f~ takes each value in $[-1\,;0[$ exactly once, and no other value.

      **On $[0\,;+\infty[$**, ~f~ is continuous and strictly increasing, from ~f(0)=-1~ up to the limit ~+\infty~: ~f~ takes each value in $[-1\,;+\infty[$ exactly once.

      Hence:

      - if ~k< -1~: no solution, since ~-1~ is the minimum of ~f~;
      - if ~k=-1~: **one** solution, ~x=0~;
      - if ~-1<k<0~: **two** solutions, one in $]-\infty\,;0[$ and one in $]0\,;+\infty[$;
      - if ~k>=0~: **one** solution, in $]0\,;+\infty[$, since ~f(x)<0~ on $]-\infty\,;0]$. For example, for ~k=0~, the only solution is ~x=1~.

3.
   a. By question 2) a), the equation ~f(x)=1~ has no solution in $]-\infty\,;0]$. On $[0\,;+\infty[$:

      - ~f~ is continuous;
      - ~f~ is strictly increasing;
      - ~1~ lies between ~f(0)=-1~ and $\lim\limits_{x\to+\infty} f(x)=+\infty$.

      By the corollary of the intermediate value theorem, the equation ~f(x)=1~ has a unique solution ~\alpha~ in $[0\,;+\infty[$, hence a unique solution in $\mathbb{R}$.

   b. ~f(1)=0~ and ~f(2)=e^2~, with $e^2\approx7.39$. Since ~f(1)<1<f(2)~ and ~f~ is strictly increasing on $[0\,;+\infty[$, we get ~1<\alpha<2~: ~\alpha~ belongs to $[1\,;2]$.

   c. With a calculator: $f(1.27)\approx0.961$ is less than ~1~ and $f(1.28)\approx1.007$ is greater than ~1~. So ~1.27<\alpha<1.28~.
