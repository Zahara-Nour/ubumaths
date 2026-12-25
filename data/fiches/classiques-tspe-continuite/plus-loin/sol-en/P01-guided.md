We trap the solution in intervals that are half as long at each step. Their endpoints converge to the same real number, and continuity forces the function to be zero there.

1.
   a. We have ~g(1)=1-2=-1~ and ~g(2)=8-2=6~. At the midpoint:

      $$g\left(\dfrac{3}{2}\right)=\dfrac{27}{8}-2=\dfrac{11}{8}$$

      This image is strictly positive, so we keep the left-hand half: $\left[1\,;\dfrac{3}{2}\right]$.

   b. **Second step.** The midpoint is $\dfrac{5}{4}$:

      $$g\left(\dfrac{5}{4}\right)=\dfrac{125}{64}-2=-\dfrac{3}{64}$$

      The image is negative, so we keep the right-hand half: $\left[\dfrac{5}{4}\,;\dfrac{3}{2}\right]$.

      **Third step.** The midpoint is $\dfrac{11}{8}$, and $g\left(\dfrac{11}{8}\right)\approx0.600$. The image is strictly positive, so we keep the left-hand half: $\left[\dfrac{5}{4}\,;\dfrac{11}{8}\right]$.

      **Fourth step.** The midpoint is $\dfrac{21}{16}$, and $g\left(\dfrac{21}{16}\right)\approx0.261$. The image is strictly positive, so we keep the left-hand half: $\left[\dfrac{5}{4}\,;\dfrac{21}{16}\right]$.

   c. The length of this interval is:

      $$\dfrac{21}{16}-\dfrac{20}{16}=\dfrac{1}{16}$$

      The starting interval had length ~1~, and this length has been divided by ~2~ four times.

2.
   a. For every natural number ~n~, let ~P(n)~ be the statement "$a\leqslant a_n\leqslant b_n\leqslant b$ and $f(a_n)\leqslant0\leqslant f(b_n)$".

      **Base case.** We have ~a_0=a~ and ~b_0=b~, with ~a<b~ and, by hypothesis, $f(a)\leqslant0\leqslant f(b)$: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. The number ~m_n~ is the midpoint of $[a_n\,;b_n]$, so $a_n\leqslant m_n\leqslant b_n$.

      - If $f(m_n)\leqslant0$, then ~a_{n+1}=m_n~ and ~b_{n+1}=b_n~. We have $a\leqslant a_n\leqslant m_n\leqslant b_n\leqslant b$, so $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$. Moreover, $f(a_{n+1})=f(m_n)\leqslant0$ and $f(b_{n+1})=f(b_n)\geqslant0$.
      - Otherwise, ~f(m_n)>0~, and ~a_{n+1}=a_n~, ~b_{n+1}=m_n~. Again we have $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$. Moreover, $f(a_{n+1})=f(a_n)\leqslant0$ and $f(b_{n+1})=f(m_n)>0$.

      In both cases, ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **it is true for every natural number ~n~**.

   b. At each step, we keep one half of the interval. In the first case:

      $$\begin{align*} b_{n+1}-a_{n+1} &= b_n-\dfrac{a_n+b_n}{2} \\ &= \dfrac{b_n-a_n}{2} \end{align*}$$

      In the second case:

      $$\begin{align*} b_{n+1}-a_{n+1} &= \dfrac{a_n+b_n}{2}-a_n \\ &= \dfrac{b_n-a_n}{2} \end{align*}$$

      So the sequence with general term ~b_n-a_n~ is geometric, with common ratio $\dfrac{1}{2}$ and first term ~b_0-a_0=b-a~. For every natural number ~n~:

      $$b_n-a_n=\dfrac{b-a}{2^n}$$

3.
   a. Let ~n~ be a natural number. The number ~a_{n+1}~ is equal to ~a_n~ or to ~m_n~, and $m_n\geqslant a_n$. In both cases, $a_{n+1}\geqslant a_n$: the sequence ~(a_n)~ is **increasing**.

      By question 2) a), it is bounded above by ~b~. Every increasing sequence that is bounded above converges: **~(a_n)~ converges to a real number ~c~**.

      For every natural number ~n~, $a\leqslant a_n\leqslant b$. Taking limits in these inequalities, $a\leqslant c\leqslant b$: the real number ~c~ belongs to $[a\,;b]$.

   b. By question 2) b), for every natural number ~n~:

      $$b_n=a_n+\dfrac{b-a}{2^n}$$

      Now $\lim\limits_{n \to +\infty} \dfrac{b-a}{2^n}=0$, because $\lim\limits_{n \to +\infty} 2^n=+\infty$. By addition, $\lim\limits_{n \to +\infty} b_n=c+0=c$: **the sequence ~(b_n)~ also converges to ~c~**.

4.
   a. The sequences ~(a_n)~ and ~(b_n)~ have their terms in $[a\,;b]$ and converge to ~c~, which belongs to $[a\,;b]$. The function ~f~ is continuous on $[a\,;b]$, hence at ~c~. The image of a convergent sequence under a continuous function gives:

      $$\lim\limits_{n \to +\infty} f(a_n)=f(c)$$

      $$\lim\limits_{n \to +\infty} f(b_n)=f(c)$$

   b. For every natural number ~n~, $f(a_n)\leqslant0$. Taking limits, $f(c)\leqslant0$. Similarly, $f(b_n)\geqslant0$ for every ~n~, so $f(c)\geqslant0$.

      The only number that is both less than or equal to zero and greater than or equal to zero is ~0~. So **~f(c)=0~**, with ~c~ in $[a\,;b]$: existence is proved.

5.
   a. The function ~h~ is continuous on $[a\,;b]$, as a difference of continuous functions. Moreover, $h(a)=f(a)-k\leqslant0$ and $h(b)=f(b)-k\geqslant0$. By question 4) b), applied to ~h~, there is a real number ~c~ in $[a\,;b]$ such that ~h(c)=0~, that is, **~f(c)=k~**.

   b. We choose the function ~h~ defined by **~h(x)=k-f(x)~**. It is continuous on $[a\,;b]$, with $h(a)=k-f(a)\leqslant0$ and $h(b)=k-f(b)\geqslant0$. So there is a real number ~c~ in $[a\,;b]$ such that ~h(c)=0~, that is, **~f(c)=k~**.

      The intermediate value theorem is completely proved: a function that is continuous on $[a\,;b]$ takes every value between ~f(a)~ and ~f(b)~.

6.
   a. We have ~u(0)=-1~ and ~u(1)=1~, so $u(0)\leqslant0\leqslant u(1)$: the construction is possible. Questions 2) and 3) do not use continuity, so their results remain true for ~u~.

      For every natural number ~n~, $u(a_n)\leqslant0$. But ~u~ only takes the values ~-1~ and ~1~, so ~u(a_n)=-1~, which means that $a_n<\dfrac{1}{3}$. Similarly, $u(b_n)\geqslant0$, so ~u(b_n)=1~ and $b_n\geqslant\dfrac{1}{3}$.

      The two sequences converge to the same real number ~c~. Taking limits in these inequalities, $c\leqslant\dfrac{1}{3}$ and $c\geqslant\dfrac{1}{3}$. So **$c=\dfrac{1}{3}$**.

      For every ~n~, ~u(a_n)=-1~, so the sequence ~(u(a_n))~ converges to ~-1~. However, $u\left(\dfrac{1}{3}\right)=1$. **It is question 4) a) that is no longer true**: the limit of ~(u(a_n))~ is not ~u(c)~, because ~u~ is not continuous at $\dfrac{1}{3}$. The conclusion is false too: the function ~u~ is never zero.

   b. For every natural number ~n~, let ~Q(n)~ be the statement "~a_n~ and ~b_n~ are rational".

      **Base case.** ~a_0=1~ and ~b_0=2~ are rational: ~Q(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~Q(n)~ is true. The sum of two rational numbers is rational, and so is half of it: ~m_n~ is rational. Now ~a_{n+1}~ and ~b_{n+1}~ are chosen among ~a_n~, ~b_n~ and ~m_n~, so they are rational: ~Q(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **all the numbers ~a_n~ and ~b_n~ are rational**.

      The function ~v~ is continuous on $[1\,;2]$, because it is a polynomial, and ~v(1)=-1~, ~v(2)=2~. By questions 3) and 4), the two sequences converge to a real number ~c~ in $[1\,;2]$ such that ~v(c)=0~, that is, ~c^2=2~. Since ~c>0~, **their limit is $\sqrt{2}$**, which is not rational.

   c. The only real numbers whose square is ~2~ are $\sqrt{2}$ and $-\sqrt{2}$. So, between ~1~ and ~2~, the only solution of the equation ~v(x)=0~ is $\sqrt{2}$, which is not rational. For someone who only knows rational numbers, **it has no solution**, although ~v~ changes sign.

      In their world, the sequence ~(a_n)~ is increasing and bounded above by ~2~, but it has no limit, since $\sqrt{2}$ does not exist for them. So the theorem that becomes false is: **"every increasing sequence that is bounded above converges"**. This is where the proof needs all the real numbers.
