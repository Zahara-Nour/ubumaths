As close as we like to any real number, there are rational numbers and irrational numbers. So the function ~D~ keeps jumping from ~1~ to ~0~ there, and we prove it with well-chosen sequences.

1.
   a. The number $\dfrac{1}{3}$ is rational, so **$D\left(\dfrac{1}{3}\right)=1$**. We have $0.75=\dfrac{3}{4}$, so **~D(0.75)=1~**. The number $\sqrt{2}$ is irrational, so **$D(\sqrt{2})=0$**.

   b. Suppose that $1+\sqrt{2}$ is rational. Subtracting the rational number ~1~ from it, we obtain a rational number. But $(1+\sqrt{2})-1=\sqrt{2}$, which is irrational: this is a contradiction. So $1+\sqrt{2}$ is irrational, and **$D(1+\sqrt{2})=0$**.

2.
   a. We have $\lim\limits_{n \to +\infty} \dfrac{\sqrt{2}}{n}=0$. By addition, **the sequence ~(u_n)~ converges to ~r~**.

   b. We have $u_n-r=\dfrac{\sqrt{2}}{n}$, so, multiplying by ~n~:

      $$\sqrt{2}=n\times(u_n-r)$$

      Suppose that ~u_n~ is rational. Since ~r~ is rational, the difference ~u_n-r~ is rational. So is its product by the integer ~n~. Then $\sqrt{2}$ would be rational, which is false. So **~u_n~ is irrational**, for every integer ~n>=1~.

   c. For every integer ~n>=1~, ~u_n~ is irrational, so ~D(u_n)=0~: the sequence ~(D(u_n))~ converges to ~0~. But ~r~ is rational, so ~D(r)=1~. The sequence ~(u_n)~ converges to ~r~, but ~(D(u_n))~ does not converge to ~D(r)~: **~D~ is not continuous at ~r~**.

3.
   a. The number ~d_n~ is the quotient of the integer $⌊10^n\times x⌋$ by the integer ~10^n~, which is greater than or equal to ~1~: **~d_n~ is rational**.

      We apply the inequalities for the integer part to $y=10^n\times x$:

      $$⌊10^n\times x⌋\leqslant 10^n\times x$$

      $$10^n\times x-1<⌊10^n\times x⌋$$

      We divide by ~10^n~, which is strictly positive:

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Now $\lim\limits_{n \to +\infty} \dfrac{1}{10^n}=0$, so:

      $$\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$$

      By the squeeze theorem, **the sequence ~(d_n)~ converges to ~x~**.

   b. For every natural number ~n~, ~d_n~ is rational, so ~D(d_n)=1~: the sequence ~(D(d_n))~ converges to ~1~. But ~x~ is irrational, so ~D(x)=0~. The sequence ~(d_n)~ converges to ~x~, but ~(D(d_n))~ does not converge to ~D(x)~: **~D~ is not continuous at ~x~**.

   c. A real number is either rational or irrational. By questions 2) c) and 3) b), **the function ~D~ is not continuous at any real number**.

      All the points of its graph lie on the lines with equations ~y=0~ and ~y=1~. As close as we like to each real number, ~D~ takes both values. So, to the eye, we would see two solid lines, whereas each of them has infinitely many holes, and there is only one point for each horizontal coordinate. **No drawing can show this graph.**

4.
   a. If ~x~ is rational, then ~x+T~ is rational, as the sum of two rational numbers. Conversely, if ~x+T~ is rational, then ~x=(x+T)-T~ is rational, as the difference of two rational numbers. So **~x+T~ is rational if and only if ~x~ is rational**.

      Let ~x~ be a real number. If it is rational, so is ~x+T~, and ~D(x+T)=1=D(x)~. If it is irrational, so is ~x+T~, and ~D(x+T)=0=D(x)~. In all cases, ~D(x+T)=D(x)~: **~T~ is a period of ~D~**.

   b. **No.** Let ~T~ be any strictly positive period. Since $\lim\limits_{n \to +\infty} \dfrac{1}{n}=0$, there is an integer ~n>=1~ such that $\dfrac{1}{n}<T$. The number $\dfrac{1}{n}$ is a strictly positive rational number: by question 4) a), it is a period of ~D~, smaller than ~T~. So no strictly positive period is the smallest one.

5.
   a. Let ~x~ be a real number. If ~x~ is rational, ~f(x)=x~, so $|f(x)|=|x|$. If ~x~ is irrational, ~f(x)=0~, so $|f(x)|=0\leqslant|x|$. In both cases, **$|f(x)|\leqslant|x|$**, that is:

      $$-|x|\leqslant f(x)\leqslant|x|$$

      Now $\lim\limits_{x \to 0} |x|=0$ and $\lim\limits_{x \to 0} (-|x|)=0$. By the squeeze theorem, $\lim\limits_{x \to 0} f(x)=0$. Since $f(0)=0\times D(0)=0$, **the function ~f~ is continuous at ~0~**.

   b. **At a non-zero rational number ~r~.** The sequence ~(u_n)~ from question 2) converges to ~r~ and its terms are irrational. So ~f(u_n)=0~, and the sequence ~(f(u_n))~ converges to ~0~. But ~f(r)=r~, which is not zero: ~f~ is not continuous at ~r~.

      **At an irrational number ~x~.** The real number ~x~ is not zero, because ~0~ is rational. The sequence ~(d_n)~ from question 3) converges to ~x~ and its terms are rational. So ~f(d_n)=d_n~, and the sequence ~(f(d_n))~ converges to ~x~. But ~f(x)=0~, and ~x~ is not zero: ~f~ is not continuous at ~x~.

      **So the function ~f~ is continuous at ~0~, and only at ~0~.**

6.
   a. We have $g(0)=0^2\times D(0)=0$. For every non-zero real number ~h~:

      $$\begin{align*} \dfrac{g(h)-g(0)}{h} &= \dfrac{h^2\times D(h)}{h} \\ &= h\times D(h) \\ &= f(h) \end{align*}$$

      By question 5) a), $\lim\limits_{h \to 0} f(h)=0$. So the rate of change of ~g~ at ~0~ has a finite limit, equal to ~0~: **~g~ is differentiable at ~0~, and ~g'(0)=0~**.

   b. A function that is differentiable at a real number is continuous at that number. So it is enough to prove that ~g~ is not continuous at any non-zero real number.

      **At a non-zero rational number ~r~.** The terms of the sequence ~(u_n)~ are irrational, so ~g(u_n)=0~, and the sequence ~(g(u_n))~ converges to ~0~. But ~g(r)=r^2~, which is not zero: ~g~ is not continuous at ~r~.

      **At an irrational number ~x~.** The terms of the sequence ~(d_n)~ are rational, so ~g(d_n)=d_n^2~. By the product of limits, the sequence ~(g(d_n))~ converges to ~x^2~, which is not zero. But ~g(x)=0~: ~g~ is not continuous at ~x~.

      **So the function ~g~ is differentiable at ~0~, and only at ~0~.**

With functions like these, the picture of "drawing without lifting the pencil" is no longer any use: continuity has to be defined by limits. This is what allows us to say that a function is continuous at a point, and at that point only.
