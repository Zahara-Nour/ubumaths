The curve of the exponential function is above its tangent line at ~0~. We apply this inequality to ~n~ well-chosen numbers, then we multiply: the exponents cancel out.

1.
   a. The exponential function is equal to its second derivative, and ~e^x>0~ for every real number ~x~: **it is convex on $\mathbb{R}$**. Since ~e^0=1~, the tangent line at the point with ~x~-coordinate ~0~ has equation ~y=1*(x-0)+1~, that is **~y=1+x~**. The curve of a differentiable convex function is above its tangent lines. So, for every real number ~x~, **~e^x>=1+x~**.
   b. We have ~f'(x)=e^x-1~. So ~f'(x)<0~ if ~x<0~, ~f'(0)=0~ and ~f'(x)>0~ if ~x>0~. **The function ~f~ is strictly decreasing on $]-\infty\,;0]$ and strictly increasing on $[0\,;+\infty[$.** Now ~f(0)=0~. So ~f(x)>0~ for every non-zero ~x~: **~e^x=1+x~ only for ~x=0~**.

2.
   a. The numbers $a_i$ are strictly positive, so ~m>0~ and the quotient $\dfrac{a_i}{m}$ exists. We apply question 1) a) to the number $x_i$. Since $1+x_i=\dfrac{a_i}{m}$, we obtain:

      $$e^{x_i}\geqslant\dfrac{a_i}{m}$$

   b. We group the terms. The sum of the ~n~ exponents is:

      $$\dfrac{a_1+a_2+\ldots+a_n}{m}-n$$

      Now $a_1+a_2+\ldots+a_n=nm$ by definition of the mean. So the sum is equal to $\dfrac{nm}{m}-n=n-n$, that is **~0~**.

   c. **Both sides of each inequality are strictly positive**: an exponential is strictly positive, and $\dfrac{a_i}{m}>0$. So we can multiply the inequalities side by side.

      On the left, the product of the exponentials is the exponential of the sum of the exponents: $e^0=1$. On the right, the product of the quotients $\dfrac{a_i}{m}$ is $\dfrac{P}{m^n}$. So $1\geqslant\dfrac{P}{m^n}$. Since $m^n>0$, we obtain **$P\leqslant m^n$**.

   d. If all the numbers $a_i$ are equal to ~m~, their product is $P=m^n$.

      Conversely, suppose that one of the numbers, denoted by $a_k$, is different from ~m~. Then $x_k\neq0$ and, by question 1) b), the inequality is strict for this number:

      $$e^{x_k}>\dfrac{a_k}{m}$$

      We multiply this strict inequality by the others. Since all the sides are strictly positive, the result is strict: $1>\dfrac{P}{m^n}$, so $P<m^n$.

      **Thus, $P=m^n$ if and only if all the numbers $a_i$ are equal to ~m~.**

3.
   a. The function $x\mapsto x^n$ is continuous and strictly increasing on $[0\,;+\infty[$. It is equal to ~0~ at ~0~ and tends to $+\infty$ at $+\infty$. Since ~P>0~, by the intermediate value theorem (strictly monotonic case), the equation $x^n=P$ has a unique solution ~g~ in $[0\,;+\infty[$. This solution is not zero, because $0^n=0$ and ~P>0~. **So there is a unique ~g>0~ such that $g^n=P$.**
   b. By question 2) c), $g^n\leqslant m^n$. If we had ~g>m~, the fact that $x\mapsto x^n$ is strictly increasing on $[0\,;+\infty[$ would give $g^n>m^n$, which is false. So **~g<=m~**: the geometric mean never exceeds the mean.
   c. We have $m=\dfrac{1+4+16}{3}=7$. Moreover, ~P=1*4*16=64=4^3~. So **~m=7~ and ~g=4~**.

4.
   a. Let ~u~, ~v~ and ~w~ be the lengths of the edges, in cm. Each one appears four times, so ~4(u+v+w)=48~ and ~u+v+w=12~. The mean of the three lengths is ~4~. By question 2) c), their product satisfies ~u v w<=4^3~. So the volume is at most **~64~ cm³**. By question 2) d), it is equal to ~64~ cm³ if and only if ~u=v=w=4~: **only for the cube with edge ~4~ cm**.
   b. The total area is ~2(u v+v w+w u)=24~, so ~u v+v w+w u=12~. Moreover, ~V=u v w~, so:

      $$V^2=(uv)\times(vw)\times(wu)$$

      The mean of the three strictly positive numbers ~u v~, ~v w~ and ~w u~ is ~4~. So ~V^2<=4^3~, that is ~V^2<=64~. Since ~V>0~, we have ~V<=8~: the volume is at most **~8~ cm³**.

      Equality holds if and only if ~u v=v w=w u=4~. From ~u v=v w~, we get ~u=w~; from ~v w=w u~, we get ~v=u~. Then ~u^2=4~, so ~u=v=w=2~. **The maximum is reached only for the cube with edge ~2~ cm.**

   c. The mean of the three rates is **zero**, because ~30-10-20=0~. The overall multiplier is ~1.3*0.9*0.8=0.936~, and ~0.936-1=-0.064~: the price has **fallen by ~6.4~%**.

      General case. Let $t_1$, …, $t_n$ be the rates, in decimal form. The multipliers are $1+t_1$, …, $1+t_n$. They are strictly positive. The mean of the rates is zero, so the mean of the multipliers is ~1~. By question 2) c), their product is less than or equal to $1^n=1$. By question 2) d), it is equal to ~1~ only if all the multipliers are equal to ~1~, that is if all the rates are zero. This case is excluded. **So the overall multiplier is strictly less than ~1~: the price falls.**

   d. For ~x>0~, $x^2+\dfrac{2}{x}$ is the sum of the three strictly positive numbers $x^2$, $\dfrac{1}{x}$ and $\dfrac{1}{x}$. Their product is:

      $$P=x^2\times\dfrac{1}{x}\times\dfrac{1}{x}=1$$

      So their mean ~m~ satisfies ~m^3>=1~, hence ~m>=1~. Their sum is ~3m~, so $x^2+\dfrac{2}{x}\geqslant3$.

      Equality holds if and only if ~m=1~, so if and only if $P=m^3$. By question 2) d), this happens when $x^2=\dfrac{1}{x}$, that is ~x^3=1~, so ~x=1~. We check: ~1^2+2/1=3~. **The minimum is ~3~, reached only at ~x=1~.**
