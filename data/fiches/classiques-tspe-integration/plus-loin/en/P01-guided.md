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

1. **First calculations.** Take $f(x)=x^2$.
   a. Calculate $R(4)$ and $R(10)$.
   b. Calculate $\displaystyle\int_0^1 x^2\,\mathrm{d}x$. Compare.
2. **The theorem.** Let $f$ be a continuous and **increasing** function on $[0\,;1]$.
   a. Let $k$ be an integer between $1$ and $n$. By finding bounds for $f$ on the interval $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$, prove that:

      $$\dfrac{1}{n}f\left(\dfrac{k-1}{n}\right)\leqslant\int_{\frac{k-1}{n}}^{\frac{k}{n}} f(x)\,\mathrm{d}x\leqslant\dfrac{1}{n}f\left(\dfrac{k}{n}\right)$$

   b. By adding up these $n$ double inequalities, prove that:

      $$0\leqslant R(n)-\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$$

      Deduce the limit of $R(n)$ as $n$ tends to $+\infty$.
   c. Now suppose that $f$ is continuous and decreasing on $[0\,;1]$. By applying the previous result to the function $-f$, find the limit of $R(n)$.

   We accept without proof that this result is true for **every** continuous function on $[0\,;1]$.
3. **Reading a sum.** To recognise a Riemann sum, we factor out $\dfrac{1}{n}$, then look for a function $f$ such that the terms are $f\left(\dfrac{1}{n}\right)$, $f\left(\dfrac{2}{n}\right)$, …, $f\left(\dfrac{n}{n}\right)$.
   a. Find the limit of $\dfrac{1^2+2^2+\ldots+n^2}{n^3}$ as $n$ tends to $+\infty$.
   b. Let $p$ be an integer, $p\geqslant1$. Find the limit of $\dfrac{1^p+2^p+\ldots+n^p}{n^{p+1}}$.
4. **A sum of square roots.** For every integer $n\geqslant1$, let:

   $$S(n)=\sqrt{1}+\sqrt{2}+\ldots+\sqrt{n}$$

   a. Let $F(x)=\dfrac{2}{3}x\sqrt{x}$. Check that $F'(x)=\sqrt{x}$ for every $x$ in $]0\,;1]$. We accept without proof that this equality is also true at $0$. Calculate $\displaystyle\int_0^1 \sqrt{x}\,\mathrm{d}x$.
   b. Prove that $\dfrac{S(n)}{n\sqrt{n}}$ is a Riemann sum of the square root function. Deduce its limit.
   c. Using question 2) b), prove that:

      $$\dfrac{2}{3}n\sqrt{n}\leqslant S(n)\leqslant\dfrac{2}{3}n\sqrt{n}+\sqrt{n}$$

      Deduce a lower bound and an upper bound for $S(100)$.
5. **A product.** For every real number $a>0$, let $a^{\frac{1}{n}}$ be the positive number whose $n$th power is equal to $a$. So its logarithm is $\dfrac{\ln(a)}{n}$. For every integer $n\geqslant1$, let:

   $$P(n)=\left(\left(1+\dfrac{1}{n}\right)\left(1+\dfrac{2}{n}\right)\ldots\left(1+\dfrac{n}{n}\right)\right)^{\frac{1}{n}}$$

   a. Prove that $\ln(P(n))$ is a Riemann sum of the function $x\mapsto\ln(1+x)$.
   b. Let $G(x)=(1+x)\ln(1+x)-x$. Calculate $G'(x)$, then $\displaystyle\int_0^1 \ln(1+x)\,\mathrm{d}x$.
   c. Deduce that $P(n)$ tends to $\dfrac{4}{\mathrm{e}}$.
6. **Speed.** Take $f(x)=x^2$ again. In this program, `c` is a number between $0$ and $1$.

   ```python
   def f(x):
       return x ** 2

   def somme(n, c):
       s = 0
       for k in range(1, n + 1):
           s = s + f((k - 1 + c) / n)
       return s / n
   ```

   a. At which point of the interval $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$ is the height of the rectangle calculated when `c` is $1$? And when `c` is $0.5$?
   b. For each of these two values of `c`, calculate the gap between `somme(n, c)` and $\dfrac{1}{3}$ when `n` is $10$, $100$, then $1000$. By roughly what number is the gap divided when `n` is multiplied by $10$? Which method should we choose?
