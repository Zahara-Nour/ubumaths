Integration by parts takes us from the exponent $n$ to the exponent $n+1$ by multiplying by $n+1$: this is exactly the rule that defines factorials.

1.
   a. An antiderivative of $t\mapsto\mathrm{e}^{-t}$ is $t\mapsto-\mathrm{e}^{-t}$, so:

      $$I_0(a)=\left[-\mathrm{e}^{-t}\right]_0^a=1-\mathrm{e}^{-a}$$

      As $a$ tends to $+\infty$, $\mathrm{e}^{-a}$ tends to $0$: **$I_0(a)=1-\mathrm{e}^{-a}$ tends to $1$**.

   b. Let $u(t)=t^{n+1}$ and $v'(t)=\mathrm{e}^{-t}$. Then $u'(t)=(n+1)t^n$ and $v(t)=-\mathrm{e}^{-t}$. The functions $u$ and $v$ are differentiable on $[0\,;a]$, with continuous derivatives. So:

      $$\begin{align*} & I_{n+1}(a) \\ &= \left[-t^{n+1}\mathrm{e}^{-t}\right]_0^a+\int_0^a (n+1)t^n\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a) \end{align*}$$

      Indeed, $0^{n+1}=0$, because $n+1\geqslant1$.

2. We prove by induction that, for every integer $n\geqslant0$, $I_n(a)$ tends to $n!$ as $a$ tends to $+\infty$.

   **Base case.** By question 1) a), $I_0(a)$ tends to $1=0!$.

   **Inductive step.** Let $n\geqslant0$ be an integer. Suppose that $I_n(a)$ tends to $n!$. The exponential dominates powers, so $a^{n+1}\mathrm{e}^{-a}$ tends to $0$ as $a$ tends to $+\infty$. The relation in question 1) b) shows that $I_{n+1}(a)$ has a finite limit:

   $$0+(n+1)\times n!=(n+1)!$$

   **Conclusion.** For every integer $n\geqslant0$, **the integral exists and $F(n)=n!$**.

3.
   a. An exponential is positive and $0^x=0$, so $t^x\geqslant0$.

      If $t=0$, then $t^x=0\leqslant1+t^n$. If $0<t\leqslant1$, then $\ln(t)\leqslant0$, so $x\ln(t)\leqslant0$ and $t^x\leqslant\mathrm{e}^0=1\leqslant1+t^n$.

      If $t>1$, then $\ln(t)>0$. Since $x\leqslant n$, we have $x\ln(t)\leqslant n\ln(t)$. The exponential function is increasing, so $t^x\leqslant t^n\leqslant1+t^n$.

      **In every case, $0\leqslant t^x\leqslant1+t^n$.**

   b. We have $I_0(a)=1-\mathrm{e}^{-a}\leqslant1$. The function $I_n$ is the antiderivative of $t\mapsto t^n\mathrm{e}^{-t}$ that is zero at $0$. This function is positive or zero on $[0\,;+\infty[$, so $I_n$ is increasing. It tends to $n!$, so **$I_n(a)\leqslant n!$** for every $a\geqslant0$.

      We multiply the inequality in question a) by $\mathrm{e}^{-t}$, which is positive: for every $t$ in $[0\,;a]$, $t^x\mathrm{e}^{-t}\leqslant\mathrm{e}^{-t}+t^n\mathrm{e}^{-t}$. These functions are continuous and $0\leqslant a$: we integrate.

      $$\begin{align*} \int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t &\leqslant I_0(a)+I_n(a) \\ &\leqslant 1+n! \end{align*}$$

   c. The function $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ is the antiderivative of the function $t\mapsto t^x\mathrm{e}^{-t}$ that is zero at $0$. Its derivative is positive or zero: **it is increasing** on $[0\,;+\infty[$. By question b), it is bounded above by $1+n!$, which does not depend on $a$. So it has a finite limit at $+\infty$: **the integral $F(x)$ exists for every real number $x>0$**.

4.
   a. Let $m$ be an integer such that $m\geqslant x+1$. By question 3) a), $0\leqslant a^{x+1}\leqslant1+a^m$. We multiply by $\mathrm{e}^{-a}$, which is positive:

      $$0\leqslant a^{x+1}\mathrm{e}^{-a}\leqslant\mathrm{e}^{-a}+a^m\mathrm{e}^{-a}$$

      As $a$ tends to $+\infty$, $\mathrm{e}^{-a}$ tends to $0$, and so does $a^m\mathrm{e}^{-a}$, because the exponential dominates powers. By the squeeze theorem, **$a^{x+1}\mathrm{e}^{-a}$ tends to $0$**.

   b. Let $u(t)=t^{x+1}$ and $v'(t)=\mathrm{e}^{-t}$. Then $u'(t)=(x+1)t^x$ and $v(t)=-\mathrm{e}^{-t}$. The functions $u$ and $v$ are differentiable on $[0\,;a]$, with continuous derivatives (accepted without proof for $u$). Since $0^{x+1}=0$:

      $$\begin{align*} & \int_0^a t^{x+1}\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{x+1}\mathrm{e}^{-a}+(x+1)\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t \end{align*}$$

      We let $a$ tend to $+\infty$. The integral on the left tends to $F(x+1)$, the one on the right to $F(x)$, and $a^{x+1}\mathrm{e}^{-a}$ to $0$: **$F(x+1)=(x+1)F(x)$**.

   c. With $x=\dfrac{1}{2}$, then $x=\dfrac{3}{2}$:

      $$\begin{align*} F\left(\dfrac{3}{2}\right) &= \dfrac{3}{2}\times\dfrac{\sqrt{\pi}}{2}=\dfrac{3\sqrt{\pi}}{4} \\ F\left(\dfrac{5}{2}\right) &= \dfrac{5}{2}\times\dfrac{3\sqrt{\pi}}{4}=\dfrac{15\sqrt{\pi}}{8} \end{align*}$$

      **$F\left(\dfrac{3}{2}\right)\approx1.329$ and $F\left(\dfrac{5}{2}\right)\approx3.323$.** Since $2!=2$ and $3!=6$, we do have $2!<F\left(\dfrac{5}{2}\right)<3!$.

5.
   a. Since $F(1)=1!=1$ and $F\left(\dfrac{3}{2}\right)=\dfrac{3\sqrt{\pi}}{4}$:

      $$\begin{align*} V(2) &= \dfrac{\pi}{1}=\pi \\ V(3) &= \pi\sqrt{\pi}\times\dfrac{4}{3\sqrt{\pi}}=\dfrac{4\pi}{3} \end{align*}$$

      **These are the area of the disc and the volume of the ball of radius $1$.** Similarly, with $F(2)=2$, $F\left(\dfrac{5}{2}\right)=\dfrac{15\sqrt{\pi}}{8}$ and $F(3)=6$:

      $$\begin{align*} V(4) &= \dfrac{\pi^2}{2}\approx4.93 \\ V(5) &= \dfrac{8\pi^2\sqrt{\pi}}{15\sqrt{\pi}}=\dfrac{8\pi^2}{15}\approx5.26 \\ V(6) &= \dfrac{\pi^3}{6}\approx5.17 \end{align*}$$

   b. We have $\dfrac{n+2}{2}=\dfrac{n}{2}+1$. By question 4) b), with $x=\dfrac{n}{2}$:

      $$F\left(\dfrac{n+2}{2}\right)=\left(\dfrac{n}{2}+1\right)F\left(\dfrac{n}{2}\right)=\dfrac{n+2}{2}F\left(\dfrac{n}{2}\right)$$

      Moreover, $\pi^{\frac{n+2}{2}}=\pi\times\pi^{\frac{n}{2}}$. So:

      $$\dfrac{V(n+2)}{V(n)}=\pi\times\dfrac{2}{n+2}=\dfrac{2\pi}{n+2}$$

      This quotient is less than $1$ when $n+2>2\pi$. Since $2\pi\approx6.28$, **this is true from $n=5$ onwards**.

   c. $V(20)=\dfrac{\pi^{10}}{F(10)}=\dfrac{\pi^{10}}{10!}$, so **$V(20)\approx0.026$**.

      For $n\geqslant5$, we have $n+2\geqslant7$, so $\dfrac{V(n+2)}{V(n)}\leqslant\dfrac{2\pi}{7}<0.9$. In the list $V(5)$, $V(7)$, $V(9)$, …, we therefore go from one number to the next by multiplying by less than $0.9$. For every integer $k\geqslant0$:

      $$0<V(5+2k)\leqslant V(5)\times0.9^k$$

      Similarly, $0<V(6+2k)\leqslant V(6)\times0.9^k$. Since $0.9^k$ tends to $0$, these two sequences tend to $0$, by the squeeze theorem. They contain all the numbers $V(n)$ with $n\geqslant5$: **$V(n)$ tends to $0$**.

      This is surprising: the volume increases up to dimension $5$, then decreases. In dimension $20$, the ball of radius $1$ takes up almost no space, whereas a cube of side $1$ always has volume $1$.
