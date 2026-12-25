To calculate the area under a curve, we can add up the areas of thinner and thinner rectangles. Here we use this idea backwards: we recognise an area in a long sum, and deduce the limit of this sum.

**Definition.** Let $f$ be a continuous function on $[0\,;1]$ and $n$ an integer, $n\geqslant1$. Let:

$$R(n)=\dfrac{1}{n}\left(f\left(\dfrac{1}{n}\right)+f\left(\dfrac{2}{n}\right)+\ldots+f\left(\dfrac{n}{n}\right)\right)$$

This number is called a **Riemann sum** of $f$. We cut $[0\,;1]$ into $n$ intervals of length $\dfrac{1}{n}$. If $f$ is positive or zero, we build a rectangle on each interval, whose height is the value of $f$ at the right-hand end: $R(n)$ is the total area of the $n$ rectangles. It is also the mean of the $n$ values $f\left(\dfrac{1}{n}\right)$, …, $f\left(\dfrac{n}{n}\right)$.

```courbe
x: -0.1 ; 1.1
y: -0.1 ; 1.1
grille: 0.2 ; 0.2
a(x) = 0.04 sur [0 ; 0.2]   orange
b(x) = 0.16 sur [0.2 ; 0.4]   orange
c(x) = 0.36 sur [0.4 ; 0.6]   orange
d(x) = 0.64 sur [0.6 ; 0.8]   orange
h(x) = 1 sur [0.8 ; 1]   orange
f(x) = x^2 sur [0 ; 1]   bleu
aire: a ; 0 ; 0.2 hachures
aire: b ; 0.2 ; 0.4 hachures
aire: c ; 0.4 ; 0.6 hachures
aire: d ; 0.6 ; 0.8 hachures
aire: h ; 0.8 ; 1 hachures
taille: moyenne
description: The curve of the squaring function between 0 and 1. Five hatched rectangles of width 0.2 are built from the x-axis. The top right-hand corner of each rectangle is on the curve.
```

The figure shows the case $f(x)=x^2$ and $n=5$.

1. **The theorem.** Let $f$ be a continuous and **increasing** function on $[0\,;1]$. By finding bounds for $f$ on each interval $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$, where $k$ is an integer between $1$ and $n$, prove that:

   $$0\leqslant R(n)-\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$$

   Deduce the limit of $R(n)$ as $n$ tends to $+\infty$.
2. **A sum of square roots.** For every integer $n\geqslant1$, let:

   $$S(n)=\sqrt{1}+\sqrt{2}+\ldots+\sqrt{n}$$

   By differentiating $x\mapsto x\sqrt{x}$ on $]0\,;1]$, find an antiderivative of the square root function; we accept without proof that it is also valid at $0$. By writing $\dfrac{S(n)}{n\sqrt{n}}$ as a Riemann sum, find its limit, then prove that $666.6\leqslant S(100)\leqslant676.7$.
3. **A product.** For every real number $a>0$, let $a^{\frac{1}{n}}$ be the positive number whose $n$th power is equal to $a$. So its logarithm is $\dfrac{\ln(a)}{n}$. For every integer $n\geqslant1$, let:

   $$P(n)=\left(\left(1+\dfrac{1}{n}\right)\left(1+\dfrac{2}{n}\right)\ldots\left(1+\dfrac{n}{n}\right)\right)^{\frac{1}{n}}$$

   Find the limit of $P(n)$ as $n$ tends to $+\infty$. You may study $\ln(P(n))$ and differentiate $x\mapsto(1+x)\ln(1+x)$.
