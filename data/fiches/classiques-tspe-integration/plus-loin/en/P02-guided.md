We know how to multiply the integers from $1$ to $3$, or from $1$ to $4$. But what could we put in between? In the 18th century, Leonhard Euler answered with an integral: it gives the factorials of the integers, and still makes sense for other numbers. It even lets us calculate the volume of a ball in a space of dimension $20$.

**Factorials.** For every integer $n\geqslant1$, let $n!$ ("$n$ factorial") be the product $1\times2\times\ldots\times n$. Let $0!=1$. For example, $3!=6$ and $4!=24$. For every integer $n\geqslant0$:

$$(n+1)!=(n+1)\times n!$$

**The integral up to $+\infty$.** Let $f$ be a continuous function on $[0\,;+\infty[$. If $\displaystyle\int_0^a f(t)\,\mathrm{d}t$ has a finite limit as $a$ tends to $+\infty$, we say that the integral of $f$ up to $+\infty$ **exists**, and we write this limit:

$$\int_0^{+\infty} f(t)\,\mathrm{d}t=\lim\limits_{a \to +\infty} \int_0^a f(t)\,\mathrm{d}t$$

1. **A relation.** For every integer $n\geqslant0$ and every real number $a\geqslant0$, let:

   $$I_n(a)=\int_0^a t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

   For $n=0$, we agree that $t^0=1$.
   a. Calculate $I_0(a)$, then its limit as $a$ tends to $+\infty$.
   b. Using integration by parts, prove that:

      $$I_{n+1}(a)=-a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a)$$

2. **The factorial.** Let $F(n)$ be the integral up to $+\infty$ of the function $t\mapsto t^n\mathrm{e}^{-t}$. Prove by induction that, for every integer $n\geqslant0$, this integral exists and that:

   $$F(n)=\int_0^{+\infty} t^n\mathrm{e}^{-t}\,\mathrm{d}t=n!$$

3. **Between the integers.** We replace the integer $n$ with a real number $x>0$.

   **Powers with a real exponent.** Let $x$ be a real number, $x>0$. Let $t^x=\mathrm{e}^{x\ln(t)}$ for $t>0$, and $0^x=0$. If $x$ is an integer, this is the usual power. We accept without proof that $t\mapsto t^x$ is continuous on $[0\,;+\infty[$, and that $t\mapsto t^{x+1}$ is differentiable there, with derivative $t\mapsto(x+1)t^x$.

   **Increasing function that is bounded above.** We accept without proof that a function that is increasing and bounded above on $[0\,;+\infty[$ has a finite limit at $+\infty$.

   Let $F(x)=\displaystyle\int_0^{+\infty} t^x\mathrm{e}^{-t}\,\mathrm{d}t$. We must show that this integral exists. Let $n$ be an integer such that $n\geqslant x$.
   a. By considering $t\leqslant1$ and $t>1$ separately, prove that $0\leqslant t^x\leqslant1+t^n$ for every $t\geqslant0$.
   b. Explain why $I_0(a)\leqslant1$ and $I_n(a)\leqslant n!$ for every $a\geqslant0$. Deduce that:

      $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant1+n!$$

   c. Prove that the function $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ is increasing on $[0\,;+\infty[$. Conclude.
4. **The same relation.** Let $x$ be a real number, $x>0$.
   a. Using question 3) a), written with $x+1$ in place of $x$, prove that $a^{x+1}\mathrm{e}^{-a}$ tends to $0$ as $a$ tends to $+\infty$.
   b. Prove that $F(x+1)=(x+1)F(x)$.
   c. We accept without proof that $F\left(\dfrac{1}{2}\right)=\dfrac{\sqrt{\pi}}{2}$. Calculate $F\left(\dfrac{3}{2}\right)$ and $F\left(\dfrac{5}{2}\right)$. Check that $F\left(\dfrac{5}{2}\right)$ lies between $2!$ and $3!$.

   The number $F(x)$ is also written $\Gamma(x+1)$: $\Gamma$ ("gamma") is **Euler's Gamma function**.
5. **Balls in any dimension.** In a space of dimension $n$, a point is located by $n$ coordinates. The **ball of radius $1$** is the set of points for which the sum of the squares of the coordinates is less than or equal to $1$: a disc if $n=2$, an ordinary ball if $n=3$. Let $V(n)$ be its volume (its area if $n=2$). We accept without proof that, for every integer $n\geqslant1$:

   $$V(n)=\dfrac{\pi^{\frac{n}{2}}}{F\left(\dfrac{n}{2}\right)}$$

   a. Check that the formula gives the area of the disc and the volume of the ordinary ball. Calculate $V(4)$, $V(5)$ and $V(6)$.
   b. Prove that, for every integer $n\geqslant1$:

      $$\dfrac{V(n+2)}{V(n)}=\dfrac{2\pi}{n+2}$$

      From which integer $n$ onwards is this quotient less than $1$?
   c. Calculate $V(20)$. By comparing the numbers $V(5)$, $V(7)$, $V(9)$, … with a geometric sequence, then the numbers $V(6)$, $V(8)$, $V(10)$, …, prove that $V(n)$ tends to $0$. Is this surprising?
