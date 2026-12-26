The fraction $\dfrac{22}{7}$ is a famous approximation of $\pi$. Is it too large or too small? A calculator gives the answer, but explains nothing. We are going to prove it without knowing a single decimal place of $\pi$, using an integral in which $\dfrac{22}{7}-\pi$ appears.

**The function $A$.** The function $x\mapsto\dfrac{1}{1+x^2}$ is continuous on $\mathbb{R}$, so it has antiderivatives on $\mathbb{R}$. Let $A$ be the one that is zero at $0$:

$$A(0)=0 \text{ and } A'(x)=\dfrac{1}{1+x^2}$$

We have no other formula for $A$, and we do not need one. (At university, it is called "arctangent".)

**A strictly positive integral.** We accept without proof that, if a continuous function on $[a\,;b]$, with $a<b$, is positive or zero and is not the zero function, then its integral from $a$ to $b$ is strictly positive.

1. **Enter the number $\pi$.** For every $t$ in $\left[0\,;\dfrac{\pi}{4}\right]$, let $q(t)=\dfrac{\sin(t)}{\cos(t)}$.
   a. Explain why $q$ is differentiable on $\left[0\,;\dfrac{\pi}{4}\right]$, then prove that $q'(t)=1+q(t)^2$.
   b. Let $g(t)=A(q(t))$. Prove that $g'(t)=1$. Deduce that $A(q(t))=t$ for every $t$ in $\left[0\,;\dfrac{\pi}{4}\right]$.
   c. Calculate $q\left(\dfrac{\pi}{4}\right)$. Deduce that $A(1)=\dfrac{\pi}{4}$, then that:

      $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=\pi$$

2. **An identity.** Prove that, for every real number $x$:

   $$\begin{align*} & x^4(1-x)^4 \\ &= (1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4 \end{align*}$$

3. **The hidden integral.** Let:

   $$J=\int_0^1 \dfrac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x$$

   a. Using questions 1) and 2), prove that $J=\dfrac{22}{7}-\pi$.
   b. Prove that $J>0$. Conclude.
4. **By how much?**
   a. Expand $x^4(1-x)^4$, then prove that $\displaystyle\int_0^1 x^4(1-x)^4\,\mathrm{d}x=\dfrac{1}{630}$.
   b. By finding bounds for $\dfrac{1}{1+x^2}$ on $[0\,;1]$, prove that $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.
   c. Deduce that $3.1412<\pi<3.1421$.
5. **Another route: Leibniz's sum.** For every integer $n\geqslant0$, let:

   $$L_n=1-\dfrac{1}{3}+\dfrac{1}{5}-\ldots+\dfrac{(-1)^n}{2n+1}$$

   a. Using a sum of terms of a geometric sequence with common ratio $-x^2$, prove that, for every real number $x$:

      $$\begin{align*} \dfrac{1}{1+x^2} &= 1-x^2+x^4-\ldots+(-1)^nx^{2n} \\ & +\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2} \end{align*}$$

   b. By integrating from $0$ to $1$, prove that:

      $$\left|\dfrac{\pi}{4}-L_n\right|\leqslant\dfrac{1}{2n+3}$$

      Deduce the limit of $L_n$ as $n$ tends to $+\infty$.
   c. From which integer $n$ onwards does this upper bound guarantee that $4L_n$ is an approximation of $\pi$ to within $0.001$? Compare with question 4).
6. **With the exponent $8$.** We are given, without proof:

   $$\begin{align*} \int_0^1 \dfrac{x^8(1-x)^8}{1+x^2}\,\mathrm{d}x &= 4\pi-\dfrac{188684}{15015} \\ \int_0^1 x^8(1-x)^8\,\mathrm{d}x &= \dfrac{1}{218790} \end{align*}$$

   Using the method of question 4) again, prove that $3.141592<\pi<3.141593$.
