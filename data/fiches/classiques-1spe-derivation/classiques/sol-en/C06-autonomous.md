We replace each curve with its tangent at the point with ~x~-coordinate ~1~, then control the error with an exact calculation.

1. For ~x>0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$, so ~f(1)=1~ and $f'(1)=\dfrac{1}{2}$. For ~h~ close to ~0~, ~f(1+h)~ is close to ~f(1)+f'(1)h~, that is $\sqrt{1+h}\approx1+\dfrac{h}{2}$.

   With ~h=0.02~, **$\sqrt{1.02}\approx1.01$**; with ~h=-0.02~, **$\sqrt{0.98}\approx0.99$**.

   $\sqrt{50}=\sqrt{49}\times\sqrt{1+\dfrac{1}{49}}=7\sqrt{1+\dfrac{1}{49}}$, so:

   $$\sqrt{50}\approx7\left(1+\dfrac{1}{98}\right)=7+\dfrac{1}{14}$$

   So **$\sqrt{50}\approx7.0714$**. Similarly, $\sqrt{26}=5\sqrt{1.04}\approx5\times1.02$, so **$\sqrt{26}\approx5.1$**.

2. Suppose that ~h>=0~. Let $A=1+\dfrac{h}{2}$ and $B=\sqrt{1+h}$. Since ~A+B>0~, we can write:

   $$\begin{align*} A-B &= \dfrac{A^2-B^2}{A+B} \\ &= \dfrac{1+h+\frac{h^2}{4}-(1+h)}{A+B} \\ &= \dfrac{h^2}{4(A+B)} \end{align*}$$

   Since ~h>=0~, we have $A\geqslant1$ and $B\geqslant1$, so $4(A+B)\geqslant8$. The numerator ~h^2~ is positive or zero, hence:

   $$0\leqslant1+\dfrac{h}{2}-\sqrt{1+h}\leqslant\dfrac{h^2}{8}$$

   - For $\sqrt{1.02}$, the error is at most $\dfrac{0.02^2}{8}$, that is **~0.00005~**.
   - For $\sqrt{50}$, we multiplied by ~7~: the error is at most $\dfrac{7}{8\times49^2}=\dfrac{1}{2744}$, so it is **less than ~0.0004~**.
   - For $\sqrt{26}$, we multiplied by ~5~: the error is at most $5\times\dfrac{0.04^2}{8}$, that is **~0.001~**.

   For ~h=3~, the formula gives ~2.5~ instead of $\sqrt{4}=2$: it **cannot be used**, because ~3~ is not close to ~0~.

3. With ~g(x)=x^3~, we have ~g'(x)=3x^2~, so ~g(1)=1~ and ~g'(1)=3~: for ~h~ close to ~0~, **$(1+h)^3\approx1+3h$**. Expanding, ~(1+h)^3=1+3h+3h^2+h^3~: the exact difference is ~3h^2+h^3~.

   With $u(x)=\dfrac{1}{x}$, we have $u'(x)=-\dfrac{1}{x^2}$, so ~u(1)=1~ and ~u'(1)=-1~: for ~h~ close to ~0~, **$\dfrac{1}{1+h}\approx1-h$**. The exact difference is:

   $$\begin{align*} \dfrac{1}{1+h}-(1-h) &= \dfrac{1-(1-h^2)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

   We obtain $\dfrac{1}{1.02}\approx0.98$. Three increases of ~1~% amount to multiplying by $1.01^3\approx1.03$: the total increase is **about ~3~%** (exactly ~3.0301~%, since ~1.01^3=1.030301~).

4. Let ~t~ be the rate, written as a decimal. Then $(1+t)^2=1.04$ with ~1+t>0~, so $1+t=\sqrt{1.04}\approx1.02$: the rate is **about ~2~%**. The exact value is $t=\sqrt{1.04}-1\approx0.0198$, that is **~1.98~%** to the nearest ~0.01~%.
