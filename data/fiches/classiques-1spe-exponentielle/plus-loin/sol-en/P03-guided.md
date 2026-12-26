We trap the exponential between two polynomials that get closer and closer together. At each step, the sign of a derivative is given by the inequality from the previous step.

1.
   a. $5!=5\times4!=120$. We add up:

      $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ S_5 &= \dfrac{65}{24}+\dfrac{1}{120}=\dfrac{326}{120}=\dfrac{163}{60} \end{align*}$$

   b. We differentiate term by term:

      $$\begin{align*} P_4(x) &= 1+x+\dfrac{x^2}{2}+\dfrac{x^3}{6}+\dfrac{x^4}{24} \\ P_4'(x) &= 0+1+\dfrac{2x}{2}+\dfrac{3x^2}{6}+\dfrac{4x^3}{24} \\ &= 1+x+\dfrac{x^2}{2}+\dfrac{x^3}{6} \end{align*}$$

      This is indeed $P_3(x)$.

   c. Since $n!=n\times(n-1)!$, we cancel ~n~:

      $$\dfrac{n}{n!}=\dfrac{n}{n\times(n-1)!}=\dfrac{1}{(n-1)!}$$

      So for every integer ~k~ from ~1~ to ~n~, the term $\dfrac{x^k}{k!}$ has derivative $\dfrac{k\,x^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$: this is the previous term. The first term, ~1~, has derivative ~0~. The terms of degree ~0~ to ~n-1~ are left:

      $$P_n'(x)=1+x+\ldots+\dfrac{x^{n-1}}{(n-1)!}=P_{n-1}(x)$$

2.
   a. For ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1$ because the exponential is increasing. Now $P_0(x)=1$: the inequality is true for ~n=0~.

   b. By question 1) c), $D_n'(x)=\mathrm{e}^x-P_{n-1}(x)$. By hypothesis, this number is greater than or equal to ~0~ for ~x>=0~, so $D_n$ is increasing on $[0\,;+\infty[$. Moreover $P_n(0)=1$, so $D_n(0)=1-1=0$. So for ~x>=0~, we have $D_n(x)\geqslant D_n(0)=0$, that is $\mathrm{e}^x\geqslant P_n(x)$.

      The inequality is true for ~n=0~ and it passes from one integer to the next: step by step, **$\mathrm{e}^x\geqslant P_n(x)$ for every ~x>=0~ and every natural number ~n~**.

3.
   a. For ~n=0~, $P_0(x)=1$ and $1!=1$: the inequality is $\mathrm{e}^x\leqslant1+3x$.

      We have $g'(x)=\mathrm{e}^x-3$. On $[0\,;1]$, $\mathrm{e}^x\leqslant\mathrm{e}^1=\mathrm{e}<3$, so ~g'(x)<0~: ~g~ is decreasing. So ~g(x)<=g(0)=0~, that is $\mathrm{e}^x\leqslant1+3x$.

   b. We have $Q_n(x)=P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$. The last term has derivative:

      $$\dfrac{3(n+1)x^n}{(n+1)!}=\dfrac{3x^n}{n!}$$

      So $Q_n'(x)=P_{n-1}(x)+\dfrac{3x^n}{n!}=Q_{n-1}(x)$.

      Let ~n>=1~. We suppose that $\mathrm{e}^x\leqslant Q_{n-1}(x)$ for every ~x~ in $[0\,;1]$. The function $x\mapsto\mathrm{e}^x-Q_n(x)$ has derivative $\mathrm{e}^x-Q_{n-1}(x)$, which is less than or equal to ~0~: this function is decreasing on $[0\,;1]$. Its value at ~0~ is $\mathrm{e}^0-Q_n(0)=1-1=0$. So it is less than or equal to ~0~ on $[0\,;1]$: $\mathrm{e}^x\leqslant Q_n(x)$.

      The inequality is true for ~n=0~ by a), and it passes from one integer to the next. Step by step, **the upper bound is true for every natural number ~n~**.

      The graph shows the exponential and two of the polynomials that are lower bounds for it when ~x>=0~:

      ```courbe
      x: 0 ; 3
      y: 0 ; 12
      grille: 0.5 ; 2
      f(x) = exp(x)   bleu   nom=C
      p(x) = 1+x   gris pointillé   nom=P_1
      q(x) = 1+x+x^2/2   orange pointillé   nom=P_2
      taille: moyenne
      description: Curve C of the exponential and, below it, the curves of P_1 and P_2, the second one closer to it.
      ```

4.
   a. For ~x=1~, the upper bound gives $\mathrm{e}\leqslant S_n+\dfrac{3}{(n+1)!}$, so $\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$.

      The lower bound, applied to the integer ~n+1~, gives $\mathrm{e}\geqslant S_{n+1}$. Now $S_{n+1}=S_n+\dfrac{1}{(n+1)!}>S_n$. So $\mathrm{e}>S_n$. Finally:

      $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   b. We look for ~n~ such that $\dfrac{3}{(n+1)!}\leqslant10^{-6}$. This quotient decreases as ~n~ increases, and:

      - for ~n=8~: $\dfrac{3}{9!}=\dfrac{3}{362880}\approx8.3\times10^{-6}$, too large;
      - for ~n=9~: $\dfrac{3}{10!}=\dfrac{3}{3628800}\approx8.3\times10^{-7}$.

      The smallest integer that works is **~n=9~**.

   c. To go from the reciprocal of $(k-1)!$ to that of ~k!~, we divide by ~k~:

      ```python
      def somme(n):
          s = 1
          t = 1
          for k in range(1, n + 1):
              t = t / k
              s = s + t
          return s
      ```

      `somme(10)` returns approximately **~2.718281801~**. Now $\mathrm{e}\approx2.718281828$: the difference is less than ~3*10^{-8}~.

   d. For ~n=10^6~, $\left(1+\dfrac{1}{n}\right)^n\approx2.718280469$: the difference from $\mathrm{e}$ is about $1.36\times10^{-6}$. With one million, we have not yet reached an accuracy of ~10^{-6}~, whereas the sum $S_n$ reaches it as soon as ~n=9~, with nine divisions and nine additions. **The sum of reciprocals of factorials is much faster.**
