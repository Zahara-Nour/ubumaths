We express the position of the image in terms of that of the object, then look at what happens when the object moves very far away and when it approaches the focus.

1. Let $x>f_0$. The relation gives:

   $$\begin{align*} \dfrac{1}{y} &= \dfrac{1}{f_0}-\dfrac{1}{x} \\ &= \dfrac{x-f_0}{f_0\,x} \end{align*}$$

   This number is not zero. We take reciprocals:

   $$I(x)=\dfrac{f_0\,x}{x-f_0}$$

   **As ~x~ tends to $f_0$.** The numerator tends to $f_0^2$, which is strictly positive. The denominator $x-f_0$ tends to ~0~ while remaining strictly positive, because $x>f_0$. By the quotient rule for limits, **~I(x)~ tends to $+\infty$**. The line with equation $x=f_0$ is a vertical asymptote to the curve of ~I~. As the object approaches the focus, the image goes off to infinity: a light bulb placed at the focus gives a beam of parallel rays, as in a lighthouse.

   **As ~x~ tends to $+\infty$.** The quotient is an indeterminate form of the type “$\dfrac{\infty}{\infty}$”. We make $x-f_0$ appear in the numerator:

   $$\begin{align*} I(x) &= \dfrac{f_0(x-f_0)+f_0^2}{x-f_0} \\ &= f_0+\dfrac{f_0^2}{x-f_0} \end{align*}$$

   But $x-f_0$ tends to $+\infty$, so $\dfrac{f_0^2}{x-f_0}$ tends to ~0~. By the sum rule, **~I(x)~ tends to $f_0$**. The line with equation $y=f_0$ is a horizontal asymptote to the curve of ~I~ at $+\infty$. The image of a very distant object forms almost at the focal length, in the plane through the focus F'.

2. For $x>f_0$, let ~D(x)=x+I(x)~ be the distance between the object and its image. We use a common denominator:

   $$\begin{align*} D(x) &= \dfrac{x(x-f_0)+f_0\,x}{x-f_0} \\ &= \dfrac{x^2}{x-f_0} \end{align*}$$

   To compare ~D(x)~ and $4f_0$, we calculate their difference:

   $$\begin{align*} D(x)-4f_0 &= \dfrac{x^2-4f_0(x-f_0)}{x-f_0} \\ &= \dfrac{x^2-4f_0\,x+4f_0^2}{x-f_0} \\ &= \dfrac{(x-2f_0)^2}{x-f_0} \end{align*}$$

   The numerator is positive or zero and the denominator is strictly positive. So **$D(x)\geqslant4f_0$**, with equality only if **$x=2f_0$**. In that case, $I(2f_0)=2f_0$: the object and the image are at the same distance from the lens. If the screen is less than $4f_0$ from the object, we cannot obtain a sharp image.

3.
   a. As ~x~ tends to ~0~, the numerator $f_0\,x$ tends to ~0~ and the denominator tends to $f_0$, which is not zero. By the quotient rule for limits, **~L(x)~ tends to ~0~**.

      As ~x~ tends to $f_0$ with $x<f_0$, the numerator tends to $f_0^2$, which is strictly positive. The denominator $f_0-x$ tends to ~0~ while remaining strictly positive. By the quotient rule, **~L(x)~ tends to $+\infty$**.
   b. For $0<x<f_0$, we simplify by ~x~: the magnification is $\dfrac{L(x)}{x}=\dfrac{f_0}{f_0-x}$. We solve:

      $$\begin{align*} \dfrac{f_0}{f_0-x} &= 5 \\ f_0 &= 5f_0-5x \\ x &= \dfrac{4f_0}{5} \end{align*}$$

      **The object must be at four fifths of the focal length**, so between the lens and the focus. For example, it must be placed at ~40~ mm if $f_0=50$.

      As ~x~ tends to $f_0$ with $x<f_0$, the denominator $f_0-x$ tends to ~0~ while remaining strictly positive, so the magnification tends to $+\infty$. **In theory, we can therefore make it as large as we like**, by moving the object closer to the focus.

      Here is, for $f_0=50$, the curve of $\dfrac{50x}{x-50}$ on both sides of ~50~. To the right of the vertical asymptote, it is ~I(x)~. To the left, it is ~-L(x)~: the formula gives a negative number, because the image is on the other side of the lens.

      ```courbe
      x: 0 ; 200
      y: -200 ; 300
      grille: 50 ; 50
      f(x) = 50*x/(x-50) sur [-10 ; 50[   rouge
      g(x) = 50*x/(x-50) sur ]50 ; 300]   bleu
      asymptotes: x=50 ; y=50
      description: To the left of the vertical asymptote x = 50, the red curve starts at the origin and goes down to minus infinity. To the right, the blue curve comes down from plus infinity and approaches the horizontal asymptote y = 50.
      ```

      In red, the magnifying glass (~0<x<50~); in blue, the sharp image on a screen (~x>50~).
