We know how to multiply the integers from $1$ to $3$, or from $1$ to $4$. But what could we put in between? In the 18th century, Leonhard Euler answered with an integral: it gives the factorials of the integers, and still makes sense for other numbers. It even lets us calculate the volume of a ball in a space of dimension $20$.

**Factorials.** For every integer $n\geqslant1$, let $n!$ ("$n$ factorial") be the product $1\times2\times\ldots\times n$. Let $0!=1$. For example, $3!=6$ and $4!=24$. For every integer $n\geqslant0$:

$$(n+1)!=(n+1)\times n!$$

**The integral up to $+\infty$.** Let $f$ be a continuous function on $[0\,;+\infty[$. If $\displaystyle\int_0^a f(t)\,\mathrm{d}t$ has a finite limit as $a$ tends to $+\infty$, we say that the integral of $f$ up to $+\infty$ **exists**, and we write this limit:

$$\int_0^{+\infty} f(t)\,\mathrm{d}t=\lim\limits_{a \to +\infty} \int_0^a f(t)\,\mathrm{d}t$$

**Powers with a real exponent.** Let $x$ be a real number, $x>0$. Let $t^x=\mathrm{e}^{x\ln(t)}$ for $t>0$, and $0^x=0$. If $x$ is an integer, this is the usual power. We accept without proof that $t\mapsto t^x$ is continuous on $[0\,;+\infty[$, and that $t\mapsto t^{x+1}$ is differentiable there, with derivative $t\mapsto(x+1)t^x$.

**Increasing function that is bounded above.** We accept without proof that a function that is increasing and bounded above on $[0\,;+\infty[$ has a finite limit at $+\infty$.

1. **The factorial.** Prove that, for every integer $n\geqslant0$, the following integral exists and is equal to $n!$. We agree that $t^0=1$.

   $$F(n)=\int_0^{+\infty} t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

2. **Between the integers.** For every real number $x>0$, let $F(x)=\displaystyle\int_0^{+\infty} t^x\mathrm{e}^{-t}\,\mathrm{d}t$. Using an integer $n\geqslant x$ and the inequality $t^x\leqslant1+t^n$, which you will justify, prove that this integral exists. Prove that $F(x+1)=(x+1)F(x)$. We accept without proof that $F\left(\dfrac{1}{2}\right)=\dfrac{\sqrt{\pi}}{2}$: calculate $F\left(\dfrac{3}{2}\right)$ and $F\left(\dfrac{5}{2}\right)$.

   The number $F(x)$ is also written $\Gamma(x+1)$: $\Gamma$ ("gamma") is **Euler's Gamma function**.
3. **Balls in any dimension.** In a space of dimension $n$, a point is located by $n$ coordinates. The **ball of radius $1$** is the set of points for which the sum of the squares of the coordinates is less than or equal to $1$: a disc if $n=2$, an ordinary ball if $n=3$. Let $V(n)$ be its volume (its area if $n=2$). We accept without proof that, for every integer $n\geqslant1$:

   $$V(n)=\dfrac{\pi^{\frac{n}{2}}}{F\left(\dfrac{n}{2}\right)}$$

   Check that the formula gives $V(2)$ and $V(3)$, then calculate $V(4)$, $V(5)$ and $V(6)$. Express $\dfrac{V(n+2)}{V(n)}$ in terms of $n$, then find the limit of $V(n)$ as $n$ tends to $+\infty$.
