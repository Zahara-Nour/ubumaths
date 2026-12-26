We trap the solution in intervals that are half as long at each step. Their endpoints converge to the same real number, and continuity forces the function to be zero there.

1. We work out the image of the midpoint at each step.

   - $m_0=\dfrac{3}{2}$ and $f\left(\dfrac{3}{2}\right)=\dfrac{11}{8}>0$, so $[a_1\,;b_1]=\left[1\,;\dfrac{3}{2}\right]$.
   - $m_1=\dfrac{5}{4}$ and $f\left(\dfrac{5}{4}\right)=-\dfrac{3}{64}<0$, so $[a_2\,;b_2]=\left[\dfrac{5}{4}\,;\dfrac{3}{2}\right]$.
   - $m_2=\dfrac{11}{8}$ and $f\left(\dfrac{11}{8}\right)\approx0.600$, positive, so $[a_3\,;b_3]=\left[\dfrac{5}{4}\,;\dfrac{11}{8}\right]$.
   - $m_3=\dfrac{21}{16}$ and $f\left(\dfrac{21}{16}\right)\approx0.261$, positive, so $[a_4\,;b_4]=\left[\dfrac{5}{4}\,;\dfrac{21}{16}\right]$.

2. **First step: the endpoints stay where they should.** For every natural number ~n~, let ~P(n)~ be the statement "$a\leqslant a_n\leqslant b_n\leqslant b$ and $f(a_n)\leqslant0\leqslant f(b_n)$".

   **Base case.** We have ~a_0=a~ and ~b_0=b~, with ~a<b~ and, by hypothesis, $f(a)\leqslant0\leqslant f(b)$: ~P(0)~ is true.

   **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. The number ~m_n~ is the midpoint of $[a_n\,;b_n]$, so $a\leqslant a_n\leqslant m_n\leqslant b_n\leqslant b$.

   - If $f(m_n)\leqslant0$, then ~a_{n+1}=m_n~ and ~b_{n+1}=b_n~. So $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$, $f(a_{n+1})\leqslant0$ and $f(b_{n+1})\geqslant0$.
   - Otherwise, ~f(m_n)>0~, and ~a_{n+1}=a_n~, ~b_{n+1}=m_n~. So $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$, $f(a_{n+1})\leqslant0$ and $f(b_{n+1})>0$.

   In both cases, ~P(n+1)~ is true.

   **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: it is true for every natural number ~n~.

   **Second step: the gap tends to ~0~.** Depending on the case, ~b_{n+1}-a_{n+1}~ is equal to ~b_n-m_n~ or to ~m_n-a_n~. Since ~m_n~ is the midpoint, both of these numbers are equal to $\dfrac{b_n-a_n}{2}$. So the sequence with general term ~b_n-a_n~ is geometric, with common ratio $\dfrac{1}{2}$ and first term ~b-a~. For every natural number ~n~:

   $$b_n-a_n=\dfrac{b-a}{2^n}$$

   **Third step: a common limit.** The number ~a_{n+1}~ is equal to ~a_n~ or to ~m_n~, and $m_n\geqslant a_n$: the sequence ~(a_n)~ is increasing. It is bounded above by ~b~, so it converges to a real number ~c~. Taking limits in $a\leqslant a_n\leqslant b$, we obtain $a\leqslant c\leqslant b$. Moreover:

   $$b_n=a_n+\dfrac{b-a}{2^n}$$

   Now $\lim\limits_{n \to +\infty} \dfrac{b-a}{2^n}=0$, so, by addition, the sequence ~(b_n)~ also converges to ~c~.

   **Fourth step: continuity.** The function ~f~ is continuous at ~c~, and the sequences ~(a_n)~ and ~(b_n)~ converge to ~c~. The image of a convergent sequence under a continuous function gives:

   $$\lim\limits_{n \to +\infty} f(a_n)=f(c)$$

   $$\lim\limits_{n \to +\infty} f(b_n)=f(c)$$

   For every ~n~, $f(a_n)\leqslant0$, so, taking limits, $f(c)\leqslant0$. Similarly, $f(b_n)\geqslant0$, so $f(c)\geqslant0$. Therefore **~f(c)=0~**, with ~c~ in $[a\,;b]$.

3. We go back to the value ~0~ with a function ~h~.

   **If $f(a)\leqslant k\leqslant f(b)$**, we let ~h(x)=f(x)-k~. The function ~h~ is continuous on $[a\,;b]$, as a difference of continuous functions, with $h(a)\leqslant0$ and $h(b)\geqslant0$.

   **If $f(b)\leqslant k\leqslant f(a)$**, we let ~h(x)=k-f(x)~. The function ~h~ is again continuous on $[a\,;b]$, with $h(a)=k-f(a)\leqslant0$ and $h(b)=k-f(b)\geqslant0$.

   In both cases, question 2), applied to ~h~, gives a real number ~c~ in $[a\,;b]$ such that ~h(c)=0~, that is, **~f(c)=k~**. The intermediate value theorem is proved.

4.
   a. We have ~u(0)=-1~ and ~u(1)=1~: the construction is possible. The first three steps of the proof do not use continuity, so ~(a_n)~ and ~(b_n)~ converge to the same real number ~c~.

      For every natural number ~n~, $u(a_n)\leqslant0$. But ~u~ only takes the values ~-1~ and ~1~, so ~u(a_n)=-1~ and $a_n<\dfrac{1}{3}$. Similarly, ~u(b_n)=1~ and $b_n\geqslant\dfrac{1}{3}$. Taking limits, $c\leqslant\dfrac{1}{3}$ and $c\geqslant\dfrac{1}{3}$. So **$c=\dfrac{1}{3}$**.

      The sequence ~(u(a_n))~, which is constant, converges to ~-1~, whereas $u\left(\dfrac{1}{3}\right)=1$. **It is the fourth step that is no longer true**: the limit of ~(u(a_n))~ is not ~u(c)~, because ~u~ is not continuous at $\dfrac{1}{3}$. The conclusion is false too: the function ~u~ is never zero.

   b. The function ~v~ is continuous on $[1\,;2]$, because it is a polynomial, with ~v(1)=-1~ and ~v(2)=2~. By question 2), the two sequences converge to a real number ~c~ in $[1\,;2]$ such that ~c^2=2~. Since ~c>0~, **their limit is $\sqrt{2}$**.

      However, all the numbers ~a_n~ and ~b_n~ are rational. Indeed, ~a_0=1~ and ~b_0=2~ are rational. And if ~a_n~ and ~b_n~ are rational, then so is their midpoint ~m_n~, hence so are ~a_{n+1}~ and ~b_{n+1}~, which are chosen among these three numbers: the property is true for every ~n~, by induction.

      So someone who only knows rational numbers can work out all the terms. But, in their world, the sequence ~(a_n)~, which is increasing and bounded above by ~2~, has no limit, since $\sqrt{2}$ is not rational. **It is the third step that is no longer true**: it relies on the theorem "every increasing sequence that is bounded above converges", which needs all the real numbers. In fact, for this person, the equation ~v(x)=0~ has no solution between ~1~ and ~2~, although ~v~ changes sign.
