Sine curves are smooth and wavy. By adding them, can we make a signal that suddenly jumps from one value to another? Almost. Near the jump, a small bump remains and never disappears. Angles are in radians.

**The square wave.** Let $c$ be the function of period $2\pi$ such that $c(x)=1$ on $]0\,;\pi[$, $c(x)=-1$ on $\left]-\pi\,;0\right[$, and $c(x)=0$ at the multiples of $\pi$ (these points are not drawn).

```courbe
x: -2*pi ; 2*pi
y: -2 ; 2
grille: pi ; 1
c(x) = 1 sur ]-2*pi ; -pi[   bleu
d(x) = -1 sur ]-pi ; 0[   bleu
p(x) = 1 sur ]0 ; pi[   bleu
q(x) = -1 sur ]pi ; 2*pi[   bleu
taille: moyenne
description: The square wave between -2π and 2π. It is made of horizontal segments, alternately at heights 1 and -1, each of length π. The points on the x-axis, at the multiples of π, are not drawn.
```

**The sums of sines.** For every integer $n\geqslant1$, we add $n$ terms, one for each odd number from $1$ to $2n-1$:

$$S_n(x)=\dfrac{4}{\pi}\left(\sin(x)+\dfrac{\sin(3x)}{3}+\ldots+\dfrac{\sin((2n-1)x)}{2n-1}\right)$$

For example, $S_1(x)=\dfrac{4}{\pi}\sin(x)$ and $S_2(x)=\dfrac{4}{\pi}\left(\sin(x)+\dfrac{\sin(3x)}{3}\right)$.

1. **The symmetries.** Let $n\geqslant1$.
   a. Show that $S_n$ is odd and that $S_n(x+2\pi)=S_n(x)$ for every real number $x$.
   b. Let $m$ be an odd integer. Show that $\sin(m(\pi-x))=\sin(mx)$. Deduce that $S_n(\pi-x)=S_n(x)$. What does this mean for the curve of $S_n$?
   c. Explain why it is enough to study $S_n$ on $\left[0\,;\dfrac{\pi}{2}\right]$.
2. **In the middle of the plateau.**
   a. Calculate $S_1$, $S_2$, $S_3$ and $S_4$ at $\dfrac{\pi}{2}$, to three decimal places. Compare with $c\left(\dfrac{\pi}{2}\right)$.
   b. **We admit** that, for each fixed real number $x$, $S_n(x)$ tends to $c(x)$ as $n$ tends to $+\infty$. Deduce the limit of the sum of $n$ terms $1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots$ as $n$ tends to $+\infty$.
3. **A derivative that simplifies.** **We admit** that, for all real numbers $a$ and $b$:

   $$\sin(a+b)=\sin(a)\cos(b)+\cos(a)\sin(b)$$

   a. By replacing $b$ with $-b$, express $\sin(a-b)$. By taking $a=mx$ and $b=x$, deduce that, for every integer $m$ and every real number $x$:

      $$2\sin(x)\cos(mx)=\sin((m+1)x)-\sin((m-1)x)$$

   b. Calculate $S_3'(x)$. By multiplying by $2\sin(x)$ and applying the previous equality to each term, show that $2\sin(x)S_3'(x)=\dfrac{4}{\pi}\sin(6x)$.
   c. Explain why the terms simplify in the same way for every $n\geqslant1$. Deduce that, for every $x$ in $]0\,;\pi[$:

      $$S_n'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(2nx)}{\sin(x)}$$

4. **The case** $n=2$.
   a. Study the sign of $\sin(4x)$ for $x$ in $\left]0\,;\dfrac{\pi}{2}\right]$.
   b. Draw up the variation table of $S_2$ on $\left[0\,;\dfrac{\pi}{2}\right]$, with the exact values.
5. **The bumps.** Let $n\geqslant1$.
   a. Solve the equation $S_n'(x)=0$ in $]0\,;\pi[$. How many solutions does it have?
   b. Show that $S_n$ is increasing on $\left[0\,;\dfrac{\pi}{2n}\right]$. If $n\geqslant2$, show that it is decreasing just after. The curve therefore has a first bump at $x=\dfrac{\pi}{2n}$.
6. **The bump that remains.** Let $h_n=S_n\left(\dfrac{\pi}{2n}\right)$ be the height of this bump.
   a. The Python function `S(n, x)` must return $S_n(x)$. Fill in the dots, then run the program.

      ```python
      from math import sin, pi

      def S(n, x):
          s = 0
          for k in range(1, n + 1):
              m = 2 * k - 1
              s = s + ............
          return 4 / pi * s

      for n in [1, 2, 3, 5, 10, 50]:
          print(n, S(n, pi / (2 * n)))
      ```

   b. **We admit** that the sequence $(h_n)$ is decreasing and that its limit is about $1.17898$. As $n$ increases, what happens to the position of the bump and to its height? This is the **Gibbs phenomenon**.
   c. Take $x=0.1$. From which integer $n$ onwards is the bump to the left of $x$? For a fixed $x$ in $\left]0\,;\dfrac{\pi}{2}\right]$, explain why this phenomenon does not contradict the limit admitted in question 2) b).
   d. In music, the term in $\sin(x)$ is a sound of frequency $440$ Hz: the pattern repeats $440$ times per second. What are the frequencies of the terms in $\sin(3x)$ and in $\sin(5x)$?
