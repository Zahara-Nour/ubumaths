We draw the full table of variations, limits included: it lets us count the solutions of ~f(x)=k~ by applying the corollary of the intermediate value theorem on each interval where ~f~ is strictly monotonic.

1. ~f'(x)=1*e^x+(x-1)e^x=xe^x~. Since ~e^x>0~, ~f'(x)~ has the same sign as ~x~: ~f~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$, with ~f(0)=-1~.

   At ~+\infty~: $\lim\limits_{x\to+\infty} (x-1)=+\infty$ and $\lim\limits_{x\to+\infty} e^x=+\infty$, so by product $\lim\limits_{x\to+\infty} f(x)=+\infty$.

   At ~-\infty~: ~f(x)=xe^x-e^x~, with $\lim\limits_{x\to-\infty} xe^x=0$ and $\lim\limits_{x\to-\infty} e^x=0$, so $\lim\limits_{x\to-\infty} f(x)=0$.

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

2. If ~x<=0~, then ~x-1<0~ and ~e^x>0~, so ~f(x)<0~: the limit ~0~ at ~-\infty~ is never reached.

   On $]-\infty\,;0]$, ~f~ is continuous and strictly decreasing: it takes each value in $[-1\,;0[$ exactly once. On $[0\,;+\infty[$, ~f~ is continuous and strictly increasing: it takes each value in $[-1\,;+\infty[$ exactly once. Hence:

   - if ~k< -1~: no solution;
   - if ~k=-1~: one solution, ~x=0~;
   - if ~-1<k<0~: two solutions, one on each side of ~0~;
   - if ~k>=0~: one solution, in $]0\,;+\infty[$ (for ~k=0~, it is ~x=1~).

3. ~f(x)<0~ on $]-\infty\,;0]$: the equation ~f(x)=1~ has no solution in this interval. On $[0\,;+\infty[$, ~f~ is continuous and strictly increasing, and ~1~ lies between ~f(0)=-1~ and $\lim\limits_{x\to+\infty} f(x)=+\infty$: by the corollary of the intermediate value theorem, the equation ~f(x)=1~ has a unique solution ~\alpha~ in $\mathbb{R}$.

   ~f(1)=0<1~ and ~f(2)=e^2>1~, so ~1<\alpha<2~. With a calculator, $f(1.27)\approx0.961<1$ and $f(1.28)\approx1.007>1$: ~1.27<\alpha<1.28~.
