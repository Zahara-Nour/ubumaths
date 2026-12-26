We replace the curve with its tangent at the point with ~x~-coordinate ~1~: the calculation becomes very simple, and the error is controlled using the conjugate expression.

1.
   a. $f(1)=\sqrt{1}=1$. For ~x>0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$, so $f'(1)=\dfrac{1}{2}$.
   b. For ~h~ close to ~0~, ~f(1+h)~ is close to ~f(1)+f'(1)h~, that is $\sqrt{1+h}\approx1+\dfrac{h}{2}$.
   c. With ~h=0.02~: $\sqrt{1.02}\approx1+0.01$, so **$\sqrt{1.02}\approx1.01$**. With ~h=-0.02~: $\sqrt{0.98}\approx1-0.01$, so **$\sqrt{0.98}\approx0.99$**.

2.
   a. $\left(1+\dfrac{h}{2}\right)^2=1+h+\dfrac{h^2}{4}$. Since $\dfrac{h^2}{4}\geqslant0$, we have $\left(1+\dfrac{h}{2}\right)^2\geqslant1+h$. The numbers $1+\dfrac{h}{2}$ and ~1+h~ are positive and the square root function is increasing, so $1+\dfrac{h}{2}\geqslant\sqrt{1+h}$.
   b. We use $(A-B)(A+B)=A^2-B^2$ with $A=1+\dfrac{h}{2}$ and $B=\sqrt{1+h}$. The sum ~A+B~ is strictly positive, so:

      $$\begin{align*} d &= \dfrac{(A-B)(A+B)}{A+B} \\ &= \dfrac{\left(1+\frac{h}{2}\right)^2-(1+h)}{1+\frac{h}{2}+\sqrt{1+h}} \\ &= \dfrac{\frac{h^2}{4}}{1+\frac{h}{2}+\sqrt{1+h}} \\ &= \dfrac{h^2}{4\left(1+\frac{h}{2}+\sqrt{1+h}\right)} \end{align*}$$

   c. Since ~h>=0~, we have $1+\dfrac{h}{2}\geqslant1$ and $\sqrt{1+h}\geqslant1$, so their sum is greater than or equal to ~2~. The denominator of ~d~ is therefore greater than or equal to ~8~, and the numerator ~h^2~ is positive or zero. Hence **$0\leqslant d\leqslant\dfrac{h^2}{8}$**.
   d. With ~h=0.02~: $\dfrac{h^2}{8}=\dfrac{0.0004}{8}=0.00005$. The value ~1.01~ is greater than $\sqrt{1.02}$ by **at most ~0.00005~**.

3.
   a. $50=49\left(1+\dfrac{1}{49}\right)$, so $\sqrt{50}=\sqrt{49}\times\sqrt{1+\dfrac{1}{49}}=7\sqrt{1+\dfrac{1}{49}}$. The formula with $h=\dfrac{1}{49}$ gives:

      $$\sqrt{50}\approx7\left(1+\dfrac{1}{98}\right)=7+\dfrac{1}{14}$$

      So **$\sqrt{50}\approx7.0714$**. The error on $\sqrt{1+\dfrac{1}{49}}$ is at most $\dfrac{1}{8}\times\left(\dfrac{1}{49}\right)^2$. We multiplied by ~7~, so the error on $\sqrt{50}$ is at most:

      $$7\times\dfrac{1}{8\times49^2}=\dfrac{1}{8\times343}=\dfrac{1}{2744}$$

      The error is therefore **less than ~0.0004~**.

   b. $\sqrt{26}=\sqrt{25}\times\sqrt{1.04}=5\sqrt{1.04}$. With ~h=0.04~: $\sqrt{26}\approx5\times1.02$, so **$\sqrt{26}\approx5.1$**. The error is at most $5\times\dfrac{0.04^2}{8}=5\times0.0002$, that is **~0.001~**.
   c. For ~h=3~, the formula gives $1+\dfrac{3}{2}=2.5$, whereas $\sqrt{1+3}=\sqrt{4}=2$. The error is ~0.5~, which is huge. The number ~3~ is not close to ~0~; far from the point with ~x~-coordinate ~1~, the curve has moved away from its tangent. **The formula is only useful when ~h~ is small.**

4.
   a. ~g'(x)=3x^2~, so ~g(1)=1~ and ~g'(1)=3~. For ~h~ close to ~0~, ~g(1+h)~ is close to ~g(1)+g'(1)h~, that is **$(1+h)^3\approx1+3h$**.
   b. We use the function ~u~ defined by $u(x)=\dfrac{1}{x}$. We have $u'(x)=-\dfrac{1}{x^2}$, so ~u(1)=1~ and ~u'(1)=-1~. Hence, for ~h~ close to ~0~, **$\dfrac{1}{1+h}\approx1-h$**. With ~h=0.02~: $\dfrac{1}{1.02}\approx0.98$.
   c. We expand:

      $$\begin{align*} (1+h)^3 &= (1+h)(1+2h+h^2) \\ &= 1+3h+3h^2+h^3 \end{align*}$$

      So $(1+h)^3-(1+3h)=3h^2+h^3$. For the other difference:

      $$\begin{align*} \dfrac{1}{1+h}-(1-h) &= \dfrac{1-(1-h)(1+h)}{1+h} \\ &= \dfrac{1-(1-h^2)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

      Both differences contain the factor ~h^2~. Now, when ~h~ is close to ~0~, ~h^2~ is much smaller than ~h~: for ~h=0.01~, ~h^2=0.0001~.

5.
   a. Increasing by ~1~% means multiplying by ~1.01~. Three increases amount to multiplying by $1.01^3\approx1+3\times0.01$: the total increase is **about ~3~%**. The exact value is ~1.01^3=1.030301~, that is an increase of ~3.0301~%.
   b. We write the rate ~t~ as a decimal. Then $(1+t)^2=1.04$ with ~1+t>0~, so $1+t=\sqrt{1.04}$. Without a calculator, $\sqrt{1.04}\approx1.02$: the rate is **about ~2~%**. The exact value is $t=\sqrt{1.04}-1\approx0.0198$, that is **~1.98~%** to the nearest ~0.01~%.
