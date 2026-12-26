The curve of the exponential function is above its tangent line at ~0~. We apply this inequality to ~n~ well-chosen numbers, then we multiply: the exponents cancel out.

1. The exponential function is equal to its second derivative, which is strictly positive: it is convex on $\mathbb{R}$. So its curve is above its tangent lines. At the point with ~x~-coordinate ~0~, the tangent line has equation ~y=1+x~. So, for every real number ~x~, **~e^x>=1+x~**.

   **Equality case.** Let ~f(x)=e^x-1-x~. We have ~f'(x)=e^x-1~, strictly negative if ~x<0~ and strictly positive if ~x>0~. So the function ~f~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$. Since ~f(0)=0~, we have ~f(x)>0~ for every non-zero ~x~: **equality holds only for ~x=0~**.

2. The numbers $a_i$ are strictly positive, so ~m>0~. For each ~i~, let $x_i=\dfrac{a_i}{m}-1$; we apply question 1) to $x_i$. Since $1+x_i=\dfrac{a_i}{m}$, we obtain:

   $$e^{x_i}\geqslant\dfrac{a_i}{m}$$

   Both sides of these ~n~ inequalities are strictly positive: **we can multiply them side by side**.

   On the left, we obtain the exponential of the sum of the exponents. Now $a_1+a_2+\ldots+a_n=nm$, so this sum is:

   $$\dfrac{a_1+a_2+\ldots+a_n}{m}-n=n-n=0$$

   So the left-hand side is $e^0=1$. On the right, the product of the quotients $\dfrac{a_i}{m}$ is $\dfrac{P}{m^n}$. Thus $1\geqslant\dfrac{P}{m^n}$ and, since $m^n>0$, **$P\leqslant m^n$**.

3. If all the numbers $a_i$ are equal to ~m~, then $P=m^n$.

   Conversely, if one of them, denoted by $a_k$, is different from ~m~, then $x_k\neq0$. By question 1), the corresponding inequality is strict. Since all the sides are strictly positive, the product of the ~n~ inequalities gives a strict inequality: $1>\dfrac{P}{m^n}$, so $P<m^n$.

   **Thus, $P=m^n$ if and only if all the numbers $a_i$ are equal to ~m~.**

4.
   a. Let ~u~, ~v~ and ~w~ be the lengths of the edges (in cm) and ~V~ the volume (in cm³). The total area is ~2(u v+v w+w u)=24~, so ~u v+v w+w u=12~. The three strictly positive numbers ~u v~, ~v w~ and ~w u~ have mean ~4~. Now ~V=u v w~, so:

      $$V^2=(uv)\times(vw)\times(wu)\leqslant4^3$$

      Thus ~V^2<=64~ and, since ~V>0~, ~V<=8~. By question 3), equality holds if and only if ~u v=v w=w u=4~. From ~u v=v w~, we get ~u=w~; from ~v w=w u~, we get ~v=u~. Then ~u^2=4~, so ~u=v=w=2~. **The greatest volume is ~8~ cm³, and only the cube with edge ~2~ cm reaches it.**

   b. For ~x>0~, we write $x^2+\dfrac{2}{x}=x^2+\dfrac{1}{x}+\dfrac{1}{x}$. This is the sum of three strictly positive numbers whose product is ~1~. So their mean ~m~ satisfies ~m^3>=1~, hence ~m>=1~. Their sum ~3m~ is greater than or equal to ~3~.

      Equality holds if and only if ~m=1~, so if and only if $P=m^3$. By question 3), this happens when $x^2=\dfrac{1}{x}$, that is ~x^3=1~, so ~x=1~. **The minimum is ~3~, reached only at ~x=1~.**
