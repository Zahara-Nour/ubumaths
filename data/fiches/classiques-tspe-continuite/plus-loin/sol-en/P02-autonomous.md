Step by step, relation (E) fixes the images of the integers, then those of the fractions. Continuity then fixes those of all the other real numbers.

1. **Linear functions are solutions.** Let ~a~ be a real number and let ~f~ be the function defined by ~f(x)=ax~. It is continuous on $\mathbb{R}$ and, for all real numbers ~x~ and ~y~, ~f(x+y)=a(x+y)=ax+ay~, that is, ~f(x)+f(y)~.

   Conversely, let ~f~ be a function that is continuous on $\mathbb{R}$ and satisfies (E). Let ~a=f(1)~.

   **Zero and opposites.** With ~x=y=0~ in (E), ~f(0)=2f(0)~, so ~f(0)=0~. With ~y=-x~, we obtain ~f(0)=f(x)+f(-x)~, so ~f(-x)=-f(x)~ for every real number ~x~.

   **Integer multiples.** Let ~x~ be a real number. For every natural number ~n~, let ~P(n)~ be the statement "$f(n\times x)=n\times f(x)$".

   **Base case.** We have $f(0\times x)=f(0)=0$ and $0\times f(x)=0$: ~P(0)~ is true.

   **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. We apply (E) to the real numbers $n\times x$ and ~x~, then ~P(n)~:

   $$\begin{align*} f((n+1)\times x) &= f(n\times x)+f(x) \\ &= n\times f(x)+f(x) \\ &= (n+1)\times f(x) \end{align*}$$

   ~P(n+1)~ is true.

   **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: it is true for every natural number ~n~, and this holds for every real number ~x~.

   **Integers.** With ~x=1~, we obtain ~f(n)=an~ for every natural number ~n~. If ~p~ is a strictly negative integer, ~-p~ is a natural number, so ~f(-p)=-ap~, then ~f(p)=-f(-p)=ap~. So ~f(p)=ap~ for every integer ~p~.

   **Rational numbers.** Let ~p~ be an integer and let ~q~ be an integer greater than or equal to ~1~. We apply the property of integer multiples to the integer ~q~ and the real number $\dfrac{p}{q}$:

   $$\begin{align*} q\times f\left(\dfrac{p}{q}\right) &= f\left(q\times\dfrac{p}{q}\right) \\ &= f(p) \\ &= ap \end{align*}$$

   Dividing by ~q~, which is not zero:

   $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

   **Real numbers.** Let ~x~ be a real number. The number ~d_n~ is the quotient of an integer by the integer ~10^n~, which is greater than or equal to ~1~: it is rational. The inequalities for the integer part, applied to $y=10^n\times x$, give:

   $$⌊10^n\times x⌋\leqslant 10^n\times x$$

   $$10^n\times x-1<⌊10^n\times x⌋$$

   We divide by ~10^n~, which is strictly positive:

   $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

   Now $\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$. By the squeeze theorem, the sequence ~(d_n)~ converges to ~x~.

   For every natural number ~n~, ~d_n~ is rational, so $f(d_n)=a\times d_n$. On the one hand, this sequence converges to ~ax~. On the other hand, ~f~ is continuous at ~x~, so ~(f(d_n))~ converges to ~f(x)~. By uniqueness of the limit, ~f(x)=ax~, and this holds for every real number ~x~.

   **The functions that are continuous on $\mathbb{R}$ and satisfy (E) are exactly the linear functions, of the form $x\mapsto ax$.**

2. We prove that ~f~ is continuous on the whole of $\mathbb{R}$. The equality ~f(0)=0~ comes from (E) alone, without continuity. Since ~f~ is continuous at ~0~, $\lim\limits_{h \to 0} f(h)=f(0)=0$.

   Let ~x~ be a real number. For every real number ~h~, ~f(x+h)=f(x)+f(h)~. By addition:

   $$\lim\limits_{h \to 0} f(x+h)=f(x)+0=f(x)$$

   So the function ~f~ is continuous at ~x~, and this holds for every real number ~x~. By question 1), **~f~ is a linear function**.

3. Let ~u~ be a function that is continuous on $\mathbb{R}$ and satisfies the relation. Let ~b=u(0)~ and ~v(x)=u(x)-b~.

   **The function ~v~ satisfies the same relation**, with ~v(0)=0~:

   $$\begin{align*} v\left(\dfrac{x+y}{2}\right) &= \dfrac{u(x)+u(y)}{2}-b \\ &= \dfrac{(u(x)-b)+(u(y)-b)}{2} \\ &= \dfrac{v(x)+v(y)}{2} \end{align*}$$

   **It also satisfies (E).** With ~y=0~, we obtain $v\left(\dfrac{x}{2}\right)=\dfrac{v(x)}{2}$ for every real number ~x~. We apply this equality to the real number ~x+y~:

   $$\dfrac{v(x+y)}{2}=v\left(\dfrac{x+y}{2}\right)=\dfrac{v(x)+v(y)}{2}$$

   Multiplying by ~2~, ~v(x+y)=v(x)+v(y)~.

   The function ~v~ is continuous on $\mathbb{R}$, as a difference of continuous functions. By question 1), there is a real number ~a~ such that ~v(x)=ax~ for every real number ~x~. So ~u(x)=ax+b~.

   **Conversely**, if ~u(x)=ax+b~, then ~u~ is continuous on $\mathbb{R}$ and, for all real numbers ~x~ and ~y~:

   $$\begin{align*} \dfrac{u(x)+u(y)}{2} &= \dfrac{ax+ay+2b}{2} \\ &= a\times\dfrac{x+y}{2}+b \\ &= u\left(\dfrac{x+y}{2}\right) \end{align*}$$

   **The functions we are looking for are exactly the functions of the form $x\mapsto ax+b$, whose graphs are straight lines.**

4. The equality ~(x+y)^2=x^2+y^2+2xy~ shows that the square function satisfies the relation. So we subtract a square from ~w~: let ~w~ be a function that is continuous on $\mathbb{R}$ and satisfies the relation, and let ~g~ be the function defined by ~g(x)=w(x)-x^2~. For all real numbers ~x~ and ~y~:

   $$\begin{align*} g(x+y) &= w(x+y)-(x+y)^2 \\ &= w(x)+w(y)-x^2-y^2 \\ &= g(x)+g(y) \end{align*}$$

   The terms ~2xy~ have cancelled out. The function ~g~ is continuous on $\mathbb{R}$, as a difference of continuous functions, and it satisfies (E). By question 1), there is a real number ~a~ such that ~g(x)=ax~ for every real number ~x~. So ~w(x)=x^2+ax~.

   **Conversely**, if ~w(x)=x^2+ax~, then ~w~ is continuous on $\mathbb{R}$ and, for all real numbers ~x~ and ~y~:

   $$\begin{align*} w(x+y) &= (x+y)^2+a(x+y) \\ &= x^2+ax+y^2+ay+2xy \\ &= w(x)+w(y)+2xy \end{align*}$$

   **The functions we are looking for are exactly the functions ~w~ of the form ~w(x)=x^2+ax~, where ~a~ is a real number.**

Without any continuity hypothesis, relation (E) has other solutions, which are very irregular (we accept this): it is indeed continuity that rules them out.
