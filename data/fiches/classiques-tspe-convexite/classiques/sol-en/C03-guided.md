We calculate the first few derivatives to guess a formula, then we prove it by induction: going from rank ~n~ to rank ~n+1~ means differentiating once more.

1.
   a. We differentiate the product ~x e^x~: ~f'(x)=1*e^x+x e^x=(x+1)e^x~. We do the same with ~(x+1)e^x~: ~f''(x)=1*e^x+(x+1)e^x=(x+2)e^x~. Similarly, $f^{(3)}(x)=e^x+(x+2)e^x=(x+3)e^x$. So **~f'(x)=(x+1)e^x~, ~f''(x)=(x+2)e^x~ and $f^{(3)}(x)=(x+3)e^x$**.
   b. Each time we differentiate, the number added to ~x~ increases by ~1~. **We conjecture that, for every natural number ~n~, $f^{(n)}(x)=(x+n)e^x$.**
   c. For every natural number ~n~, let $P(n)$ be the statement: “for every real number ~x~, $f^{(n)}(x)=(x+n)e^x$”.

      **Base case.** $f^{(0)}(x)=f(x)=xe^x$ and ~(x+0)e^x=x e^x~. So $P(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true. The function $f^{(n+1)}$ is the derivative of $f^{(n)}$, so of $x\mapsto(x+n)e^x$. We differentiate this product:

      $$f^{(n+1)}(x)=1\times e^x+(x+n)e^x=(x+n+1)e^x$$

      So $P(n+1)$ is true.

      **Conclusion.** By induction, **for every natural number ~n~ and every real number ~x~, $f^{(n)}(x)=(x+n)e^x$**.

2.
   a. The derivative of $f^{(n)}$ is $f^{(n+1)}$, and $f^{(n+1)}(x)=(x+n+1)e^x$. Since ~e^x>0~, it has the sign of ~x+n+1~: strictly negative if ~x< -(n+1)~, zero at ~-(n+1)~, strictly positive if ~x> -(n+1)~.

      So **$f^{(n)}$ is strictly decreasing on $]-\infty\,;-(n+1)]$ and strictly increasing on $[-(n+1)\,;+\infty[$**. It has a minimum, reached only at ~-(n+1)~. This minimum is:

      $$\begin{align*} f^{(n)}(-(n+1)) &= (-(n+1)+n)e^{-(n+1)} \\ &= -e^{-(n+1)} \end{align*}$$

      **The unique lowest point of $C_n$ is $M_n\left(-(n+1)\,;-e^{-(n+1)}\right)$.**

   b. The ~x~-coordinate of $M_n$ is $x=-(n+1)$ and its ~y~-coordinate is $-e^{-(n+1)}$, that is $-e^x$. **So all the points $M_n$ lie on the curve with equation $y=-e^x$.**
   c. The second derivative of $f^{(n)}$ is $f^{(n+2)}$, and $f^{(n+2)}(x)=(x+n+2)e^x$. It has the sign of ~x+n+2~: negative before ~-(n+2)~, positive after. **So $f^{(n)}$ is concave on $]-\infty\,;-(n+2)]$ and convex on $[-(n+2)\,;+\infty[$.**

      The second derivative is zero and changes sign at ~-(n+2)~, and only there: $C_n$ has a unique point of inflection. Its ~y~-coordinate is:

      $$\begin{align*} f^{(n)}(-(n+2)) &= (-(n+2)+n)e^{-(n+2)} \\ &= -2e^{-(n+2)} \end{align*}$$

      So **$I_n\left(-(n+2)\,;-2e^{-(n+2)}\right)$**. The ~y~-coordinate of $I_n$ is $-2e^x$, where ~x~ is its ~x~-coordinate. **All the points $I_n$ lie on the curve with equation $y=-2e^x$.**

      The figure shows $C_0$, $C_1$, $C_2$, their lowest points $M_0$, $M_1$, $M_2$, and the curve ~E~ with equation $y=-e^x$. The two axes do not have the same scale.

      ```courbe
      x: -5 ; 0.6
      y: -0.5 ; 0.4
      grille: 2 ; 0.1
      f(x) = x*exp(x)   bleu   nom=C_0
      g(x) = (x+1)*exp(x)   orange   nom=C_1
      h(x) = (x+2)*exp(x)   vert   nom=C_2
      k(x) = -exp(x)   gris pointillé   nom=E
      points: M0(-1 ; f(-1)), M1(-2 ; g(-2)), M2(-3 ; h(-3))
      taille: grande
      description: The curves C_0, C_1 and C_2 go down, then up. Their lowest points M0, M1 and M2, with x-coordinates -1, -2 and -3, all lie on the curve E with equation y = -e^x, dashed in grey.
      ```

3.
   a. We write the successive derivatives. The reciprocal of $x^k$ has derivative $-\dfrac{kx^{k-1}}{x^{2k}}=-\dfrac{k}{x^{k+1}}$; we use this formula for ~k=1~, ~k=2~ and ~k=3~:

      $$g'(x)=-\dfrac{1}{x^2}$$

      $$g''(x)=-\left(-\dfrac{2}{x^3}\right)=\dfrac{2}{x^3}$$

      $$g^{(3)}(x)=2\times\left(-\dfrac{3}{x^4}\right)=-\dfrac{6}{x^4}$$

      So **$g'(x)=-\dfrac{1}{x^2}$, $g''(x)=\dfrac{2}{x^3}$ and $g^{(3)}(x)=-\dfrac{6}{x^4}$**.

   b. The sign changes each time, and ~1~, ~2~, ~6~ are the factorials of ~1~, ~2~, ~3~. **We conjecture that, for every natural number ~n~ and every ~x>0~:**

      $$g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$$

   c. For every natural number ~n~, let $Q(n)$ be the statement: “$g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$ for every ~x>0~”.

      **Base case.** $\dfrac{(-1)^0\times0!}{x^1}=\dfrac{1}{x}=g(x)$, and $g^{(0)}=g$. So $Q(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $Q(n)$ is true. We differentiate $g^{(n)}$. The number $(-1)^n\,n!$ does not depend on ~x~ and, by the formula of question 3) a) for ~k=n+1~, the reciprocal of $x^{n+1}$ has derivative $-\dfrac{n+1}{x^{n+2}}$. So:

      $$\begin{align*} g^{(n+1)}(x) &= (-1)^n\,n!\times\left(-\dfrac{n+1}{x^{n+2}}\right) \\ &= \dfrac{(-1)^{n+1}\,(n+1)!}{x^{n+2}} \end{align*}$$

      because $(n+1)\times n!=(n+1)!$. So $Q(n+1)$ is true.

      **Conclusion.** By induction, **for every natural number ~n~ and every ~x>0~, $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$**.

4.
   a. For ~x>0~, we use a common denominator:

      $$\dfrac{1}{x}-\dfrac{1}{x+1}=\dfrac{x+1-x}{x(x+1)}=\dfrac{1}{x(x+1)}$$

      So **$h(x)=\dfrac{1}{x}-\dfrac{1}{x+1}$**.

   b. If ~x>0~, then ~x+1>0~ and $g(x+1)=\dfrac{1}{x+1}=w(x)$. For every natural number ~n~, let $R(n)$ be the statement: “for every ~x>0~, $w^{(n)}(x)=g^{(n)}(x+1)$”.

      **Base case.** We have just seen that ~w(x)=g(x+1)~: $R(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $R(n)$ is true. We differentiate $x\mapsto g^{(n)}(x+1)$. It is the composition of $x\mapsto x+1$, whose derivative is ~1~, followed by $g^{(n)}$. So its derivative is $1\times g^{(n+1)}(x+1)$. Thus $w^{(n+1)}(x)=g^{(n+1)}(x+1)$: $R(n+1)$ is true.

      **Conclusion.** By induction, **for every natural number ~n~ and every ~x>0~, $w^{(n)}(x)=g^{(n)}(x+1)$**.

   c. We have ~h(x)=g(x)-w(x)~. The derivative of a difference is the difference of the derivatives; differentiating ~n~ times, we obtain $h^{(n)}(x)=g^{(n)}(x)-w^{(n)}(x)$. By questions 3) c) and 4) b), **for every ~x>0~:**

      $$h^{(n)}(x)=(-1)^n\,n!\left(\dfrac{1}{x^{n+1}}-\dfrac{1}{(x+1)^{n+1}}\right)$$

      For ~n=3~ and ~x=1~:

      $$h^{(3)}(1)=-6\left(1-\dfrac{1}{2^4}\right)=-6\times\dfrac{15}{16}$$

      So **$h^{(3)}(1)=-\dfrac{45}{8}$**.

   d. For ~x>0~, we have ~0<x<x+1~, so $0<x^{n+1}<(x+1)^{n+1}$, then $\dfrac{1}{x^{n+1}}>\dfrac{1}{(x+1)^{n+1}}$. The bracket is strictly positive, and so is ~n!~. **So $h^{(n)}(x)$ has the sign of $(-1)^n$: it is strictly positive if ~n~ is even, strictly negative if ~n~ is odd.**

      The second derivative of $h^{(n)}$ is $h^{(n+2)}$. Since ~n+2~ has the same parity as ~n~, it is positive if ~n~ is even and negative if ~n~ is odd. **The functions ~h~, ~h''~, $h^{(4)}$, … (~n~ even) are convex; the functions ~h'~, $h^{(3)}$, … (~n~ odd) are concave.**
