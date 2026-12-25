We argue by contradiction: if $\pi$ is a fraction, the numbers $K_n$ are strictly positive integers that tend to $0$, which is impossible.

1.
   a. An antiderivative of the sine function is $x\mapsto-\cos(x)$:

      $$I_0=\left[-\cos(x)\right]_0^{\pi}=1+1=2$$

      **$I_0=2$.**

   b. **First integration by parts.** Let $u(x)=x(\pi-x)$ and $v'(x)=\sin(x)$. Then $u'(x)=\pi-2x$ and $v(x)=-\cos(x)$. The functions $u$ and $v$ are differentiable, with continuous derivatives. Since $u(0)=u(\pi)=0$, the bracket is zero:

      $$I_1=\int_0^{\pi} (\pi-2x)\cos(x)\,\mathrm{d}x$$

      **Second integration by parts.** Now let $u(x)=\pi-2x$ and $v'(x)=\cos(x)$. Then $u'(x)=-2$ and $v(x)=\sin(x)$. These functions are differentiable, with continuous derivatives. Since $\sin(0)=\sin(\pi)=0$, the bracket is zero again:

      $$I_1=2\int_0^{\pi} \sin(x)\,\mathrm{d}x=2I_0=4$$

      **$I_1=4$.**

2.
   a. The function $f_n$ is of the form $\dfrac{1}{n!}u^n$, with $u(x)=x(\pi-x)=\pi x-x^2$ and $u'(x)=\pi-2x$. Since $n!=n\times(n-1)!$:

      $$\begin{align*} f_n'(x) &= \dfrac{n(\pi-2x)(x(\pi-x))^{n-1}}{n!} \\ &= (\pi-2x)\times\dfrac{(x(\pi-x))^{n-1}}{(n-1)!} \end{align*}$$

      **So $f_n'(x)=(\pi-2x)f_{n-1}(x)$.**

   b. We expand: $(\pi-2x)^2=\pi^2-4\pi x+4x^2$ and $\pi^2-4x(\pi-x)=\pi^2-4\pi x+4x^2$. **The first equality is checked.**

      For the second one, we use $(n-1)!=(n-1)\times(n-2)!$, that is $\dfrac{1}{(n-2)!}=\dfrac{n-1}{(n-1)!}$:

      $$\begin{align*} x(\pi-x)f_{n-2}(x) &= \dfrac{(x(\pi-x))^{n-1}}{(n-2)!} \\ &= (n-1)\times\dfrac{(x(\pi-x))^{n-1}}{(n-1)!} \\ &= (n-1)f_{n-1}(x) \end{align*}$$

   c. We differentiate the product $(\pi-2x)f_{n-1}(x)$. By question a), $f_{n-1}'(x)=(\pi-2x)f_{n-2}(x)$. So:

      $$\begin{align*} & f_n''(x) \\ &= -2f_{n-1}(x)+(\pi-2x)^2f_{n-2}(x) \\ &= -2f_{n-1}(x)+\pi^2f_{n-2}(x) \\ & -4x(\pi-x)f_{n-2}(x) \\ &= -2f_{n-1}(x)+\pi^2f_{n-2}(x) \\ & -4(n-1)f_{n-1}(x) \end{align*}$$

      Since $2+4(n-1)=4n-2$, we obtain **$f_n''(x)=\pi^2f_{n-2}(x)-(4n-2)f_{n-1}(x)$**.

3.
   a. The functions $f_n$ and $f_n'$ are polynomials: they are differentiable, with continuous derivatives.

      **First integration by parts**, with $u=f_n$ and $v'(x)=\sin(x)$, so $v(x)=-\cos(x)$. Since $n\geqslant2$, $f_n(0)=f_n(\pi)=0$ and the bracket is zero:

      $$I_n=\int_0^{\pi} f_n'(x)\cos(x)\,\mathrm{d}x$$

      **Second integration by parts**, with $u=f_n'$ and $v'(x)=\cos(x)$, so $v(x)=\sin(x)$. Since $\sin(0)=\sin(\pi)=0$, the bracket is zero:

      $$I_n=-\int_0^{\pi} f_n''(x)\sin(x)\,\mathrm{d}x$$

   b. By question 2) c), $-f_n''(x)=(4n-2)f_{n-1}(x)-\pi^2f_{n-2}(x)$. We multiply by $\sin(x)$ and integrate from $0$ to $\pi$. By linearity, **$I_n=(4n-2)I_{n-1}-\pi^2I_{n-2}$**.

      For $n=2$, $I_2=6I_1-\pi^2I_0$, so **$I_2=24-2\pi^2$**, about $4.26$.

4.
   a. For $x$ in $[0\,;\pi]$, $x\geqslant0$ and $\pi-x\geqslant0$, so $x(\pi-x)\geqslant0$. Moreover, by question 2) b):

      $$x(\pi-x)=\dfrac{\pi^2-(\pi-2x)^2}{4}\leqslant\dfrac{\pi^2}{4}$$

      **So $0\leqslant x(\pi-x)\leqslant\dfrac{\pi^2}{4}$.**

   b. **On the left.** On $[0\,;\pi]$, $f_n(x)\geqslant0$ and $\sin(x)\geqslant0$. The function $x\mapsto f_n(x)\sin(x)$ is continuous and positive or zero. It is not the zero function: at $\dfrac{\pi}{2}$, its value is $f_n\left(\dfrac{\pi}{2}\right)>0$. So $I_n>0$.

      **On the right.** For every $x$ in $[0\,;\pi]$, since the function $t\mapsto t^n$ is increasing on $[0\,;+\infty[$, question a) gives $f_n(x)\leqslant\dfrac{1}{n!}\left(\dfrac{\pi^2}{4}\right)^n$. Since $0\leqslant\sin(x)\leqslant1$, we also have:

      $$f_n(x)\sin(x)\leqslant\dfrac{1}{n!}\left(\dfrac{\pi^2}{4}\right)^n$$

      The functions are continuous and $0\leqslant\pi$: we integrate from $0$ to $\pi$. The right-hand side is a constant, so its integral is this constant multiplied by $\pi$. **We obtain the required double inequality.**

5.
   a. $K_0=q^0I_0=2$ and $K_1=qI_1=4q$: **$K_0=2$ and $K_1=4q$**.

      Let $n\geqslant2$. We multiply the relation in question 3) b) by $q^n$:

      $$\begin{align*} K_n &= (4n-2)q^nI_{n-1}-q^n\pi^2I_{n-2} \\ &= (4n-2)q\times q^{n-1}I_{n-1} \\ & -q^2\pi^2\times q^{n-2}I_{n-2} \end{align*}$$

      But $q\pi=p$, so $q^2\pi^2=p^2$. **We obtain $K_n=(4n-2)q\times K_{n-1}-p^2\times K_{n-2}$.**

   b. We prove by induction the property "$K_n$ and $K_{n+1}$ are integers", for every integer $n\geqslant0$.

      **Base case.** $K_0=2$ and $K_1=4q$ are integers.

      **Inductive step.** Let $n\geqslant0$. Suppose that $K_n$ and $K_{n+1}$ are integers. The relation, written with $n+2$ in place of $n$, gives:

      $$K_{n+2}=(4n+6)q\times K_{n+1}-p^2\times K_n$$

      The numbers $n$, $p$ and $q$ are integers, so $K_{n+2}$ is an integer. Thus $K_{n+1}$ and $K_{n+2}$ are integers.

      **Conclusion.** For every integer $n\geqslant0$, **$K_n$ is an integer**.

6.
   a. For $n\geqslant N$, we have $n+1\geqslant2c$, so $\dfrac{c}{n+1}\leqslant\dfrac{1}{2}$. Thus:

      $$\dfrac{c^{n+1}}{(n+1)!}=\dfrac{c}{n+1}\times\dfrac{c^n}{n!}\leqslant\dfrac{1}{2}\times\dfrac{c^n}{n!}$$

      From rank $N$ onwards, we therefore go from one term to the next by multiplying by at most $\dfrac{1}{2}$. For every integer $k\geqslant0$:

      $$0<\dfrac{c^{N+k}}{(N+k)!}\leqslant\left(\dfrac{1}{2}\right)^k\times\dfrac{c^N}{N!}$$

      The number $\dfrac{c^N}{N!}$ does not depend on $k$ and $\left(\dfrac{1}{2}\right)^k$ tends to $0$. By the squeeze theorem, **$\dfrac{c^n}{n!}$ tends to $0$**.

   b. We multiply the double inequality in question 4) b) by $q^n$, which is strictly positive:

      $$0<K_n\leqslant\pi\times\dfrac{c^n}{n!} \text{ with } c=\dfrac{q\pi^2}{4}$$

      By question a), the right-hand side tends to $0$, so it is strictly less than $1$ from a certain rank onwards. From this rank onwards, **$0<K_n<1$**.

      But $K_n$ is an integer, and no integer lies strictly between $0$ and $1$. This is a contradiction: the assumption $\pi=\dfrac{p}{q}$ is false. **The number $\pi$ is irrational.**

   c. This time, $q^2\pi^2=q^2\times\dfrac{p}{q}=pq$. The relation becomes, for every integer $n\geqslant2$:

      $$K_n=(4n-2)q\times K_{n-1}-pq\times K_{n-2}$$

      We still have $K_0=2$ and $K_1=4q$. So all the $K_n$ are still integers, by the same induction. Questions 4), 6) a) and 6) b) do not use the value of $\pi$ as a fraction: we still have $0<K_n<1$ from a certain rank onwards. This is impossible. **The number $\pi^2$ is irrational.**

      This result is stronger: if $\pi$ were a fraction, its square would be one too.
