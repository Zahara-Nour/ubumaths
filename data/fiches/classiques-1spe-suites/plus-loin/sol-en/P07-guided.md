The fixed points point to the right auxiliary sequence: with two fixed points, we get a geometric sequence; with only one, an arithmetic sequence.

1.
   a. $u_1=\dfrac{4\times3-2}{3+1}=\dfrac{10}{4}=\dfrac{5}{2}$.

      For ~u_2~, the numerator is $4\times\dfrac{5}{2}-2=8$ and the denominator is $\dfrac{5}{2}+1=\dfrac{7}{2}$. So:

      $$u_2=8\times\dfrac{2}{7}=\dfrac{16}{7}$$

   b. $$\begin{align*} u_{n+1}-1 &= \dfrac{4u_n-2-(u_n+1)}{u_n+1} \\ &= \dfrac{3u_n-3}{u_n+1} \\ &= \dfrac{3(u_n-1)}{u_n+1} \end{align*}$$

      For the first term, ~u_0=3>1~. If ~u_n>1~ for some ~n~, then ~u_n-1>0~ and ~u_n+1>0~, so ~u_{n+1}-1>0~, that is ~u_{n+1}>1~. Step by step (this is a proof by induction), **~u_n>1~ for every natural number ~n~**.

      So the denominator ~u_n+1~ is always greater than ~2~: it is never zero, and each term lets us work out the next one. The sequence is well defined.

2.
   a. For ~x!=-1~, we multiply both sides by ~x+1~:

      $$\begin{align*} 4x-2 &= x(x+1) \\ x^2-3x+2 &= 0 \end{align*}$$

      The discriminant is $\Delta=9-8=1$. The solutions are $\dfrac{3-1}{2}=1$ and $\dfrac{3+1}{2}=2$, both different from ~-1~: the fixed points are **~1~ and ~2~**.

   b. Since ~u_n>1~, the denominator ~u_n-1~ is not zero: ~v_n~ exists. We first work out:

      $$\begin{align*} u_{n+1}-2 &= \dfrac{4u_n-2-2(u_n+1)}{u_n+1} \\ &= \dfrac{2(u_n-2)}{u_n+1} \end{align*}$$

      We divide by ~u_{n+1}-1~, found in question 1) b); the denominators ~u_n+1~ cancel out:

      $$v_{n+1}=\dfrac{2(u_n-2)}{3(u_n-1)}=\dfrac{2}{3}v_n$$

      The sequence ~(v_n)~ is geometric with common ratio $\dfrac{2}{3}$ and first term $v_0=\dfrac{3-2}{3-1}=\dfrac{1}{2}$. So:

      $$v_n=\dfrac{1}{2}\times\left(\dfrac{2}{3}\right)^n$$

   c. We start from the definition of ~v_n~ and make ~u_n~ the subject:

      $$\begin{align*} v_n(u_n-1) &= u_n-2 \\ v_n\times u_n-v_n &= u_n-2 \\ 2-v_n &= u_n(1-v_n) \end{align*}$$

      Now $0<v_n\leqslant\dfrac{1}{2}$, so ~1-v_n~ is not zero and $u_n=\dfrac{2-v_n}{1-v_n}$.

      Since $0<\dfrac{2}{3}<1$, ~v_n~ gets closer and closer to ~0~ as ~n~ becomes large. The numerator approaches ~2~ and the denominator approaches ~1~: **~u_n~ approaches ~2~**, one of the two fixed points. The graph shows this: the staircase drawn between the curve of $f(x)=\dfrac{4x-2}{x+1}$ and the line with equation ~y=x~ goes down towards their intersection point with ~x~-coordinate ~2~.

      ```courbe
      x: 1.5 ; 3.25
      y: 1.5 ; 3.25
      grille: 0.5 ; 0.5
      taille: grande
      u(0) = 3 ; u(n+1) = (4*u(n)-2)/(u(n)+1) pour n de 0 à 3   orange   escalier   termes
      description: Staircase diagram of the sequence: starting from u0 = 3, the terms u1 = 2.5, u2 ≈ 2.29 and u3 ≈ 2.17 go down towards 2, the x-coordinate of an intersection point of the curve and the line y = x.
      ```

3.
   a. For ~x!=-1~, the equation $\dfrac{x}{1+x}=x$ is equivalent to ~x=x+x^2~, that is ~x^2=0~. The only fixed point is ~0~.

      For the first term, ~w_0=1>0~. If ~w_n>0~ for some ~n~, then ~1+w_n>0~ and ~w_{n+1}~ is the quotient of two strictly positive numbers, so ~w_{n+1}>0~. Step by step, ~w_n>0~ for every natural number ~n~.

   b. Since ~w_n~ is never zero, we can work out its reciprocal:

      $$\dfrac{1}{w_{n+1}}=\dfrac{1+w_n}{w_n}=\dfrac{1}{w_n}+1$$

      The sequence with general term $\dfrac{1}{w_n}$ is arithmetic with common difference ~1~ and first term $\dfrac{1}{w_0}=1$. So $\dfrac{1}{w_n}=n+1$ and, for every natural number ~n~:

      $$w_n=\dfrac{1}{n+1}$$
