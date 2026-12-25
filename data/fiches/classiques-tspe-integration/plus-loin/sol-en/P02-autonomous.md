Integration by parts takes us from the exponent $n$ to the exponent $n+1$ by multiplying by $n+1$: this is exactly the rule that defines factorials.

1. For every integer $n\geqslant0$ and every real number $a\geqslant0$, let:

   $$I_n(a)=\int_0^a t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

   **A relation.** Let $u(t)=t^{n+1}$ and $v'(t)=\mathrm{e}^{-t}$. Then $u'(t)=(n+1)t^n$ and $v(t)=-\mathrm{e}^{-t}$. The functions $u$ and $v$ are differentiable on $[0\,;a]$, with continuous derivatives. So:

   $$\begin{align*} & I_{n+1}(a) \\ &= \left[-t^{n+1}\mathrm{e}^{-t}\right]_0^a+\int_0^a (n+1)t^n\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a) \end{align*}$$

   **Induction.** We prove that, for every integer $n\geqslant0$, $I_n(a)$ tends to $n!$ as $a$ tends to $+\infty$.

   For $n=0$, $I_0(a)=\left[-\mathrm{e}^{-t}\right]_0^a=1-\mathrm{e}^{-a}$, which tends to $1=0!$.

   Let $n\geqslant0$ be an integer. Suppose that $I_n(a)$ tends to $n!$. The exponential dominates powers, so $a^{n+1}\mathrm{e}^{-a}$ tends to $0$. The relation shows that $I_{n+1}(a)$ tends to $(n+1)\times n!=(n+1)!$.

   **For every integer $n\geqslant0$, the integral exists and $F(n)=n!$.**

2. **An inequality.** Let $n$ be an integer, $n\geqslant x$. We show that $0\leqslant t^x\leqslant1+t^n$ for every $t\geqslant0$. An exponential is positive and $0^x=0$, so $t^x\geqslant0$. If $t=0$, then $t^x=0$. If $0<t\leqslant1$, then $x\ln(t)\leqslant0$, so $t^x\leqslant1$. If $t>1$, then $\ln(t)>0$, so $x\ln(t)\leqslant n\ln(t)$ and $t^x\leqslant t^n$. In every case, $t^x\leqslant1+t^n$.

   **Existence.** We multiply by $\mathrm{e}^{-t}$, which is positive, then integrate these continuous functions from $0$ to $a$, with $0\leqslant a$:

   $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant I_0(a)+I_n(a)$$

   The functions $I_0$ and $I_n$ are antiderivatives of functions that are positive or zero on $[0\,;+\infty[$, so they are increasing. They are less than or equal to their limits, $1$ and $n!$. Thus:

   $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant1+n!$$

   The function $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ is also an antiderivative of a function that is positive or zero, so it is increasing. It is bounded above by $1+n!$, which does not depend on $a$, so it has a finite limit at $+\infty$: **the integral $F(x)$ exists**.

   **The relation.** Let $u(t)=t^{x+1}$ and $v'(t)=\mathrm{e}^{-t}$. Then $u'(t)=(x+1)t^x$ and $v(t)=-\mathrm{e}^{-t}$. The functions $u$ and $v$ are differentiable on $[0\,;a]$, with continuous derivatives (accepted without proof for $u$). Since $0^{x+1}=0$:

   $$\begin{align*} & \int_0^a t^{x+1}\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{x+1}\mathrm{e}^{-a}+(x+1)\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t \end{align*}$$

   Let $m$ be an integer, $m\geqslant x+1$. The inequality above gives $0\leqslant a^{x+1}\mathrm{e}^{-a}\leqslant\mathrm{e}^{-a}+a^m\mathrm{e}^{-a}$. The right-hand side tends to $0$, because the exponential dominates powers. By the squeeze theorem, $a^{x+1}\mathrm{e}^{-a}$ tends to $0$. Letting $a$ tend to $+\infty$, we obtain **$F(x+1)=(x+1)F(x)$**.

   **Two values.** With $x=\dfrac{1}{2}$, then $x=\dfrac{3}{2}$:

   $$\begin{align*} F\left(\dfrac{3}{2}\right) &= \dfrac{3}{2}\times\dfrac{\sqrt{\pi}}{2}=\dfrac{3\sqrt{\pi}}{4} \\ F\left(\dfrac{5}{2}\right) &= \dfrac{5}{2}\times\dfrac{3\sqrt{\pi}}{4}=\dfrac{15\sqrt{\pi}}{8} \end{align*}$$

   **$F\left(\dfrac{3}{2}\right)\approx1.329$ and $F\left(\dfrac{5}{2}\right)\approx3.323$.**

3. **First volumes.** We use $F(1)=1$, $F(2)=2$, $F(3)=6$ and the two previous values:

   $$\begin{align*} V(2) &= \dfrac{\pi}{1}=\pi \\ V(3) &= \pi\sqrt{\pi}\times\dfrac{4}{3\sqrt{\pi}}=\dfrac{4\pi}{3} \\ V(4) &= \dfrac{\pi^2}{2}\approx4.93 \\ V(5) &= \dfrac{8\pi^2\sqrt{\pi}}{15\sqrt{\pi}}=\dfrac{8\pi^2}{15}\approx5.26 \\ V(6) &= \dfrac{\pi^3}{6}\approx5.17 \end{align*}$$

   We find **the area of the disc and the volume of the ball of radius $1$**.

   **The quotient.** We have $\dfrac{n+2}{2}=\dfrac{n}{2}+1$, so, by question 2):

   $$F\left(\dfrac{n+2}{2}\right)=\left(\dfrac{n}{2}+1\right)F\left(\dfrac{n}{2}\right)=\dfrac{n+2}{2}F\left(\dfrac{n}{2}\right)$$

   Moreover, $\pi^{\frac{n+2}{2}}=\pi\times\pi^{\frac{n}{2}}$. So:

   $$\dfrac{V(n+2)}{V(n)}=\pi\times\dfrac{2}{n+2}=\dfrac{2\pi}{n+2}$$

   **The limit.** For $n\geqslant5$, we have $n+2\geqslant7$, so $\dfrac{V(n+2)}{V(n)}\leqslant\dfrac{2\pi}{7}<0.9$. So, for every integer $k\geqslant0$:

   $$\begin{align*} 0 &< V(5+2k)\leqslant V(5)\times0.9^k \\ 0 &< V(6+2k)\leqslant V(6)\times0.9^k \end{align*}$$

   Since $0.9^k$ tends to $0$, these two sequences tend to $0$, by the squeeze theorem. They contain all the numbers $V(n)$ with $n\geqslant5$: **$V(n)$ tends to $0$**. For example, $V(20)=\dfrac{\pi^{10}}{10!}\approx0.026$: in high dimensions, the ball of radius $1$ takes up almost no space.
