A single idea, repeated: a function that is zero at ~0~ and has a positive derivative stays positive. Each inequality gives the sign of the next derivative, and the sine ends up trapped between two polynomials.

1.
   a. By the assumed derivatives, $u'(x)=1-\cos x$ and $v'(x)=-\sin x+2x$.

   b. The derivative of ~f~ is positive or zero on $[0\,;+\infty[$, so ~f~ is increasing on this interval. So for every ~x>=0~, we have ~f(x)>=f(0)~, that is, **~f(x)>=0~**.

2. At each step, we check that ~f(0)=0~, then study the sign of ~f'(x)~.
   a. $f(0)=0-\sin0=0$ and $f'(x)=1-\cos x$. A cosine is at most ~1~, so ~f'(x)>=0~. By the principle, $x-\sin x\geqslant0$, that is, **$\sin x\leqslant x$**.

   b. $f(0)=\cos0-1+0=0$ and $f'(x)=-\sin x+x$, which is positive or zero by question a). So $\cos x-1+\dfrac{x^2}{2}\geqslant0$, that is, **$\cos x\geqslant1-\dfrac{x^2}{2}$**.

   c. Let $f(x)=\sin x-x+\dfrac{x^3}{6}$. We have ~f(0)=0~ and:

      $$f'(x)=\cos x-1+\dfrac{x^2}{2}$$

      This derivative is positive or zero by question b). So ~f(x)>=0~, that is, **$\sin x\geqslant x-\dfrac{x^3}{6}$**.

   d. Let $g(x)=1-\dfrac{x^2}{2}+\dfrac{x^4}{24}-\cos x$. We have ~g(0)=1-1=0~ and:

      $$g'(x)=-x+\dfrac{x^3}{6}+\sin x$$

      This derivative is positive or zero by question c). So ~g(x)>=0~: the inequality for the cosine is proved.

      Finally, let $h(x)=x-\dfrac{x^3}{6}+\dfrac{x^5}{120}-\sin x$. We have ~h(0)=0~ and:

      $$h'(x)=1-\dfrac{x^2}{2}+\dfrac{x^4}{24}-\cos x$$

      This is ~g(x)~, which is positive or zero. So ~h(x)>=0~, which gives the right-hand inequality. The left-hand one is question c).

3.
   a. For ~x=0.5~:

      $$\begin{align*} x-\dfrac{x^3}{6} &= \dfrac{23}{48}\approx0.4791667 \\ x-\dfrac{x^3}{6}+\dfrac{x^5}{120} &= \dfrac{1841}{3840}\approx0.4794271 \end{align*}$$

      Round the first number down and the second one up: **$0.479166<\sin0.5<0.479428$**.

   b. $10^\circ$ corresponds to $x=10\times\dfrac{\pi}{180}=\dfrac{\pi}{18}$ radians, and $x-\dfrac{x^3}{6}\approx$ **~0.173647~**.

      By the double inequality of question 2) d), $\sin x$ exceeds this number by at most $\dfrac{x^5}{120}$. But $\dfrac{x^5}{120}\approx1.35\times10^{-6}$: the error is **less than $1.4\times10^{-6}$**.

4.
   a. Take ~k=0~, ~k=1~, then ~k=2~:

      $$\begin{align*} t_1 &= -x\times\dfrac{x^2}{2\times3}=-\dfrac{x^3}{6} \\ t_2 &= \dfrac{x^3}{6}\times\dfrac{x^2}{4\times5}=\dfrac{x^5}{120} \\ t_3 &= -\dfrac{x^5}{120}\times\dfrac{x^2}{6\times7}=-\dfrac{x^7}{5040} \end{align*}$$

   b. Calculate the next term with the formula, then add it to the sum:

      ```python
      def sinus(x, n):
          t = x
          s = x
          for k in range(n - 1):
              t = -t * x**2 / ((2*k+2) * (2*k+3))
              s = s + t
          return s
      ```

      The loop adds ~n-1~ terms to the first one: this does make ~n~ terms.

   c. For ~x=1~, $t_3=-\dfrac{1}{5040}$. So:

      $$\begin{align*} t_4 &= \dfrac{1}{5040\times8\times9}=\dfrac{1}{362880}\approx2.8\times10^{-6} \\ t_5 &= -\dfrac{1}{362880\times10\times11}\approx-2.5\times10^{-8} \end{align*}$$

      With four terms, the first term left out is $t_4$: it is greater than ~10^{-6}~, so the accuracy is not guaranteed. With **five terms**, the error is at most $2.5\times10^{-8}$. We calculate:

      $$1-\dfrac{1}{6}+\dfrac{1}{120}-\dfrac{1}{5040}+\dfrac{1}{362880}=\dfrac{305353}{362880}$$

      `sinus(1, 5)` gives this number: **$\sin1\approx0.841471$**.

   d. On the unit circle, the points corresponding to ~2~ and $\pi-2$ are symmetrical about the ~y~-axis: they have the same ~y~-coordinate, so $\sin2=\sin(\pi-2)$.

      With five terms, the error is at most the absolute value of $t_5$, that is, $\dfrac{x^{11}}{39916800}$. This gives about $5.1\times10^{-5}$ for ~x=2~, but about $1.1\times10^{-7}$ for $x=\pi-2\approx1.14$.

      For the same amount of work, the result is much more accurate. **The smaller ~x~ is, the faster the terms decrease.** The symmetries of the circle and complete turns always bring the calculation of a sine back to a number in $\left[0\,;\dfrac{\pi}{2}\right]$, up to a sign.
