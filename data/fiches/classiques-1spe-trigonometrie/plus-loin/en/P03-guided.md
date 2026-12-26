How can $\sin0.5$ be calculated with only additions, multiplications and divisions? We replace the sine function with **polynomials**, sums of terms such as ~x~, ~x^3~ or ~x^5~. In India, the Kerala school already knew these sums, attributed to Madhava (around 1400), more than two centuries before Newton. All angles are in radians unless stated otherwise.

Source: K. Plofker, Mathematics in India, 2009.

**What we assume.** The sine and cosine functions are differentiable on $\mathbb{R}$. The derivative of the sine function is the cosine function; the derivative of the cosine function is the **opposite** of the sine function.

*Example.* If $f(x)=3\sin x+\cos x$, then $f'(x)=3\cos x-\sin x$.

**A principle**, proved in question 1) b). If ~f~ is differentiable on $[0\,;+\infty[$, if ~f(0)=0~ and if ~f'(x)>=0~ for every ~x>=0~, then ~f(x)>=0~ for every ~x>=0~.

1. The tools.
   a. To practise: differentiate $u(x)=x-\sin x$ and $v(x)=\cos x+x^2$.
   b. Prove the principle, using the variations of ~f~.
2. The staircase. Each inequality is used to prove the next one. In this question, ~x>=0~. In the figure, $C$ is the curve of the sine function; $C_1$, $C_3$ and $C_5$ are those of the polynomials ~x~, $x-\dfrac{x^3}{6}$ and $x-\dfrac{x^3}{6}+\dfrac{x^5}{120}$.

   ```courbe
   x: 0 ; 4
   y: -2 ; 3
   grille: 1 ; 1
   f(x) = sin(x)   bleu   nom=C
   g(x) = x   vert pointillé   nom=C_1
   h(x) = x - x^3/6   orange   nom=C_3
   k(x) = x - x^3/6 + x^5/120   violet pointillé   nom=C_5
   taille: moyenne
   description: For x between 0 and 4, the curve of the sine function (blue) and those of three polynomials: x (green), x − x³/6 (orange) and x − x³/6 + x⁵/120 (purple). The four curves almost coincide near 0, then move apart.
   ```

   a. Apply the principle to $f(x)=x-\sin x$. Deduce that $\sin x\leqslant x$.
   b. Apply the principle to $f(x)=\cos x-1+\dfrac{x^2}{2}$. Deduce that $\cos x\geqslant1-\dfrac{x^2}{2}$.
   c. Prove in the same way that $\sin x\geqslant x-\dfrac{x^3}{6}$.
   d. Prove that $\cos x\leqslant1-\dfrac{x^2}{2}+\dfrac{x^4}{24}$, then that:

      $$x-\dfrac{x^3}{6}\leqslant\sin x\leqslant x-\dfrac{x^3}{6}+\dfrac{x^5}{120}$$

3. Approximate values, without the sine key.
   a. Find two numbers with six decimal places between which $\sin0.5$ lies.
   b. Convert $10^\circ$ into radians, then calculate $x-\dfrac{x^3}{6}$ for this value of ~x~. Find an upper bound for the error made when $\sin10^\circ$ is replaced with this result.
4. Continuing the staircase. The first three terms are ~x~, $-\dfrac{x^3}{6}$ and $\dfrac{x^5}{120}$. We obtain all of them, and the following ones, by setting $t_0=x$ and, for every natural number ~k~:

   $$t_{k+1}=-t_k\times\dfrac{x^2}{(2k+2)(2k+3)}$$

   a. Check that this does give $t_1$ and $t_2$, then calculate $t_3$.
   b. The Python function `sinus(x, n)` must return the sum of the first ~n~ terms, from $t_0$ to $t_{n-1}$. Fill in the dots.

      ```python
      def sinus(x, n):
          t = x
          s = x
          for k in range(n - 1):
              t = ............
              s = ............
          return s
      ```

   c. **We assume** that the staircase goes on for ever: for every ~x>=0~, when we stop after ~n~ terms, the error is at most the absolute value of the first term left out, $t_n$. Calculate $t_4$ and $t_5$ for ~x=1~. How many terms are enough to guarantee $\sin1$ to within ~10^{-6}~? Give this approximate value.
   d. Explain why $\sin2=\sin(\pi-2)$. With five terms, compare the guaranteed error for ~x=2~ and for $x=\pi-2$. What is the advantage of working with a number in $\left[0\,;\dfrac{\pi}{2}\right]$?
