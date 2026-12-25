We accept without proof that the function $x\mapsto\mathrm{e}^{-x^2}$ has no antiderivative that can be written with the usual functions. And yet we can calculate the exact value of the total area under its curve. The trick: instead of the area, calculate a **volume**, in two ways.

```courbe
x: -3 ; 3
y: -0.2 ; 1.2
grille: 1 ; 0.5
f(x) = e^(-x^2)   bleu
aire: f ; -3 ; 3
taille: moyenne
description: Curve of the function that maps x to e to the power of minus x squared, bell-shaped, symmetrical about the y-axis, with its highest point at (0 ; 1). The area between the curve and the x-axis is shaded.
```

**Integrals up to $+\infty$.** Let $f$ be a continuous and **even** function on $\mathbb{R}$. If $\displaystyle\int_0^a f(x)\,\mathrm{d}x$ has a finite limit as $a$ tends to $+\infty$, we write this limit $\displaystyle\int_0^{+\infty} f(x)\,\mathrm{d}x$. The curve is symmetrical about the y-axis, so we let:

$$\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x=2\int_0^{+\infty} f(x)\,\mathrm{d}x$$

We accept without proof that a function that is increasing and bounded above on $[0\,;+\infty[$ has a finite limit at $+\infty$.

1. **The area is finite.**
   a. Prove that $x^2\geqslant2x-1$ for every real number $x$. Deduce that, for every real number $a\geqslant0$:

      $$\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x\leqslant\dfrac{\mathrm{e}}{2}$$

   b. Deduce that $\displaystyle\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$ has a finite limit as $a$ tends to $+\infty$.

   So we can let:

   $$G=\int_{-\infty}^{+\infty} \mathrm{e}^{-x^2}\,\mathrm{d}x$$

2. **An approximate value.** We cut $[-4\,;4]$ into `n` intervals of equal width. Outside $[-4\,;4]$, the area is negligible.
   a. Complete the function `aire(n)`, which returns an approximate value of $G$ using the rectangle method. (In French, `aire` means area and `largeur` means width.)

      ```python
      from math import exp

      def aire(n):
          largeur = 8 / n
          s = 0
          for k in range(n):
              x = -4 + k * largeur
              s = s + ............
          return s
      ```

   b. Calculate `aire(1000)`, then its square. What conjecture can be made?
3. **A hill.** In space, with an orthonormal coordinate system, above each point $(x\,;y)$ of the ground we place a point at height $z=\mathrm{e}^{-(x^2+y^2)}$. We obtain a hill, whose top is $(0\,;0\,;1)$. We want to find the volume between the ground and this surface.

   **Volume by slices.** We cut a solid into thin slices, perpendicular to an axis. At height $z$, a slice of very small thickness $\Delta z$ has a volume roughly equal to $S(z)\times\Delta z$, where $S(z)$ is the area of the cross-section of the solid at this height. We add up the slices, like the rectangles under a curve: we accept without proof that the volume between the heights $z_1$ and $z_2$ is the integral of $S$ from $z_1$ to $z_2$. We also accept that this method is valid for the hill, which extends to infinity, by taking the limit of the integrals, and that we can slice along any axis we like.
   a. **Horizontal slices.** Let $z$ be a real number, $0<z\leqslant1$. Prove that the cross-section of the hill at height $z$ is a disc of radius $\sqrt{-\ln(z)}$. Deduce that $S(z)=-\pi\ln(z)$.
   b. Check that $z\mapsto z\ln(z)-z$ is an antiderivative of the function $\ln$ on $]0\,;1]$. Deduce that, for every $m$ in $]0\,;1]$:

      $$\int_m^1 S(z)\,\mathrm{d}z=\pi(1-m+m\ln(m))$$

   c. Find the limit of this integral as $m$ tends to $0$. What is the volume of the hill?
4. **The same volume, sliced differently.** We fix a real number $y$ and cut the hill with the vertical plane made up of the points whose second coordinate is $y$.
   a. The cross-section is the region under the curve of the function $x\mapsto\mathrm{e}^{-(x^2+y^2)}$. Prove that its area is $\mathrm{e}^{-y^2}\times G$.
   b. By adding up these vertical slices, for $y$ going from $-\infty$ to $+\infty$, prove that the volume of the hill is $G^2$.
   c. Deduce the exact value of $G$. Compare with question 2).
5. **The bell curve.** Let $g(x)=\mathrm{e}^{-\frac{x^2}{2}}$.
   a. Check that $g(\sqrt{2}x)=\mathrm{e}^{-x^2}$. So the curve of $g$ is obtained by stretching the curve of $x\mapsto\mathrm{e}^{-x^2}$ horizontally, by a factor of $\sqrt{2}$. We accept without proof that this stretch multiplies areas by $\sqrt{2}$. Deduce the total area under the curve of $g$. By what number must we multiply $g$ for this area to be equal to $1$? We obtain the **bell curve** used in probability.
   b. Using integration by parts, with $u(x)=x$ and $v'(x)=x\mathrm{e}^{-x^2}$, prove that, for every real number $a\geqslant0$:

      $$\begin{align*} & \int_0^a x^2\mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= -\dfrac{a}{2}\mathrm{e}^{-a^2}+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \end{align*}$$

      Deduce the value of $\displaystyle\int_{-\infty}^{+\infty} x^2\mathrm{e}^{-x^2}\,\mathrm{d}x$.
