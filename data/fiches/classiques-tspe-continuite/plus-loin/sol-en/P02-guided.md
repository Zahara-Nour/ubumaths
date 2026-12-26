Step by step, relation (E) fixes the images of the integers, then those of the fractions. Continuity then fixes those of all the other real numbers.

1.
   a. For all real numbers ~x~ and ~y~:

      $$\begin{align*} f(x+y) &= a(x+y) \\ &= ax+ay \\ &= f(x)+f(y) \end{align*}$$

      So the linear function ~f~ satisfies relation (E).

   b. We take ~x=0~ and ~y=0~ in (E): ~f(0)=f(0)+f(0)~. Subtracting ~f(0)~ from both sides, we obtain **~f(0)=0~**.

   c. Let ~x~ be a real number. We replace ~y~ by ~-x~ in (E):

      $$f(x+(-x))=f(x)+f(-x)$$

      The left-hand side is ~f(0)=0~. So ~f(x)+f(-x)=0~, that is, **~f(-x)=-f(x)~**.

2.
   a. The real number ~x~ is fixed. For every natural number ~n~, let ~P(n)~ be the statement "$f(n\times x)=n\times f(x)$".

      **Base case.** We have $f(0\times x)=f(0)=0$ and $0\times f(x)=0$: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. We apply (E) to the real numbers $n\times x$ and ~x~, then ~P(n)~:

      $$\begin{align*} f((n+1)\times x) &= f(n\times x+x) \\ &= f(n\times x)+f(x) \\ &= n\times f(x)+f(x) \\ &= (n+1)\times f(x) \end{align*}$$

      ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **it is true for every natural number ~n~**. The real number ~x~ was arbitrary, so it is true for every real number ~x~.

   b. We take ~x=1~ in question 2) a). For every natural number ~n~:

      $$f(n)=n\times f(1)=an$$

      Let ~p~ be an integer. If $p\geqslant0$, this is the previous equality. If ~p<0~, then ~-p~ is a natural number, so ~f(-p)=-ap~. By question 1) c), ~f(p)=-f(-p)=ap~. In both cases, **~f(p)=ap~**.

   c. On the one hand, $q\times\dfrac{p}{q}=p$, so, by question 2) b):

      $$f\left(q\times\dfrac{p}{q}\right)=f(p)=ap$$

      On the other hand, ~q~ is a natural number. By question 2) a), with $x=\dfrac{p}{q}$:

      $$f\left(q\times\dfrac{p}{q}\right)=q\times f\left(\dfrac{p}{q}\right)$$

      So $q\times f\left(\dfrac{p}{q}\right)=ap$. Dividing by ~q~, which is not zero:

      $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

3.
   a. We work out the integer part of $10^n\times\sqrt{2}$, then divide by ~10^n~.

      - $⌊\sqrt{2}⌋=1$, so **~d_0=1~**.
      - $10\sqrt{2}\approx14.1$, so **~d_1=1.4~**.
      - $100\sqrt{2}\approx141.4$, so **~d_2=1.41~**.
      - $1000\sqrt{2}\approx1414.2$, so **~d_3=1.414~**.

   b. The number ~d_n~ is the quotient of the integer $⌊10^n\times x⌋$ by the integer ~10^n~, which is greater than or equal to ~1~: **~d_n~ is rational**.

      We apply the inequalities for the integer part to $y=10^n\times x$:

      $$⌊10^n\times x⌋\leqslant 10^n\times x$$

      $$10^n\times x-1<⌊10^n\times x⌋$$

      We divide by ~10^n~, which is strictly positive:

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Now $\lim\limits_{n \to +\infty} \dfrac{1}{10^n}=0$, so:

      $$\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$$

      By the squeeze theorem, **the sequence ~(d_n)~ converges to ~x~**.

   c. The number ~d_n~ is rational, so, by question 2) c), $f(d_n)=a\times d_n$ for every natural number ~n~. We work out the limit of the sequence ~(f(d_n))~ in two ways.

      On the one hand, ~(d_n)~ converges to ~x~, so $a\times d_n$ tends to ~ax~.

      On the other hand, ~f~ is continuous at ~x~ and ~(d_n)~ converges to ~x~, so ~f(d_n)~ tends to ~f(x)~.

      By uniqueness of the limit, **~f(x)=ax~**, and this holds for every real number ~x~.

      So a continuous function that satisfies (E) is linear. Conversely, every linear function is continuous on $\mathbb{R}$ and satisfies (E), by question 1) a). **The functions that are continuous on $\mathbb{R}$ and satisfy (E) are exactly the linear functions, of the form $x\mapsto ax$.**

4.
   a. By (E), ~f(x+h)=f(x)+f(h)~, so **~f(x+h)-f(x)=f(h)~**.

   b. The function ~f~ is continuous at ~0~ and ~f(0)=0~, so $\lim\limits_{h \to 0} f(h)=0$. Let ~x~ be a real number. For every real number ~h~, ~f(x+h)=f(x)+f(h)~, so, by addition:

      $$\lim\limits_{h \to 0} f(x+h)=f(x)+0=f(x)$$

      The function ~f~ is continuous at ~x~. The real number ~x~ was arbitrary, so **~f~ is continuous on $\mathbb{R}$**. By question 3), **~f~ is still a linear function**: continuity at a single point is enough.

5.
   a. For all real numbers ~x~ and ~y~:

      $$\begin{align*} v\left(\dfrac{x+y}{2}\right) &= \dfrac{u(x)+u(y)}{2}-b \\ &= \dfrac{(u(x)-b)+(u(y)-b)}{2} \\ &= \dfrac{v(x)+v(y)}{2} \end{align*}$$

      **The function ~v~ satisfies (M).** Moreover, ~v(0)=u(0)-b=0~.

   b. We take ~y=0~ in relation (M) for ~v~. Since ~v(0)=0~:

      $$v\left(\dfrac{x}{2}\right)=\dfrac{v(x)+v(0)}{2}=\dfrac{v(x)}{2}$$

      Let ~x~ and ~y~ be two real numbers. We work out the image of $\dfrac{x+y}{2}$ under ~v~ in two ways. The previous equality, applied to the real number ~x+y~, gives $\dfrac{v(x+y)}{2}$. Relation (M) gives $\dfrac{v(x)+v(y)}{2}$. So:

      $$\dfrac{v(x+y)}{2}=\dfrac{v(x)+v(y)}{2}$$

      Multiplying by ~2~, ~v(x+y)=v(x)+v(y)~: **the function ~v~ satisfies (E)**.

   c. The function ~v~ is continuous on $\mathbb{R}$, as a difference of continuous functions, and it satisfies (E). By question 3), there is a real number ~a~ such that ~v(x)=ax~ for every real number ~x~. So ~u(x)=ax+b~: the graph of ~u~ is a straight line.

      Conversely, let ~a~ and ~b~ be two real numbers and let ~u~ be the function defined by ~u(x)=ax+b~. It is continuous on $\mathbb{R}$ and, for all real numbers ~x~ and ~y~:

      $$\begin{align*} \dfrac{u(x)+u(y)}{2} &= \dfrac{ax+ay+2b}{2} \\ &= a\times\dfrac{x+y}{2}+b \\ &= u\left(\dfrac{x+y}{2}\right) \end{align*}$$

      **The functions that are continuous on $\mathbb{R}$ and preserve midpoints are exactly the functions of the form $x\mapsto ax+b$.**

Without any continuity hypothesis, relation (E) has other solutions, which are very irregular (we accept this): it is indeed continuity that rules them out.
