The fraction $\dfrac{22}{7}$ is a famous approximation of $\pi$. Is it too large or too small? A calculator gives the answer, but explains nothing. We are going to prove it without knowing a single decimal place of $\pi$, using an integral in which $\dfrac{22}{7}-\pi$ appears.

**The function $A$.** The function $x\mapsto\dfrac{1}{1+x^2}$ is continuous on $\mathbb{R}$, so it has antiderivatives on $\mathbb{R}$. Let $A$ be the one that is zero at $0$:

$$A(0)=0 \text{ and } A'(x)=\dfrac{1}{1+x^2}$$

We have no other formula for $A$, and we do not need one. (At university, it is called "arctangent".)

**A strictly positive integral.** We accept without proof that, if a continuous function on $[a\,;b]$, with $a<b$, is positive or zero and is not the zero function, then its integral from $a$ to $b$ is strictly positive.

1. **Enter the number $\pi$.** For every $t$ in $\left[0\,;\dfrac{\pi}{4}\right]$, let $q(t)=\dfrac{\sin(t)}{\cos(t)}$. By differentiating $t\mapsto A(q(t))$, prove that $A(1)=\dfrac{\pi}{4}$. Deduce that:

   $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=\pi$$

2. **Too large or too small?** Let:

   $$J=\int_0^1 \dfrac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x$$

   Prove that, for every real number $x$:

   $$\begin{align*} & x^4(1-x)^4 \\ &= (1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4 \end{align*}$$

   Deduce that $J=\dfrac{22}{7}-\pi$, then compare $\pi$ and $\dfrac{22}{7}$.
3. **By how much?** Calculate $\displaystyle\int_0^1 x^4(1-x)^4\,\mathrm{d}x$. By finding bounds for $\dfrac{1}{1+x^2}$ on $[0\,;1]$, prove that $3.1412<\pi<3.1421$.
