We express the position of the image in terms of that of the object, then look at what happens when the object moves very far away and when it approaches the focus.

1.
   a. Let ~x>50~. The relation gives:

      $$\begin{align*} \dfrac{1}{y} &= \dfrac{1}{50}-\dfrac{1}{x} \\ &= \dfrac{x-50}{50x} \end{align*}$$

      Since ~x>50~, this number is not zero. We take reciprocals: $I(x)=\dfrac{50x}{x-50}$. Then:

      $$\begin{align*} 50+\dfrac{2500}{x-50} &= \dfrac{50(x-50)+2500}{x-50} \\ &= \dfrac{50x}{x-50} \end{align*}$$

      So **$I(x)=50+\dfrac{2500}{x-50}$**.
   b. Let ~a~ and ~b~ be two real numbers such that ~50<a<b~. Then ~0<a-50<b-50~. The reciprocal function is strictly decreasing on $]0\,;+\infty[$, so $\dfrac{1}{a-50}>\dfrac{1}{b-50}$. We multiply by ~2500~, which is positive, then add ~50~: ~I(a)>I(b)~. **The function ~I~ is strictly decreasing on $]50\,;+\infty[$**: as the object moves away, the image gets closer to the lens.

2.
   a. As ~x~ tends to $+\infty$, ~x-50~ tends to $+\infty$, so $\dfrac{2500}{x-50}$ tends to ~0~. By the sum rule for limits:

      $$\lim\limits_{x \to +\infty} I(x)=50$$

      **The line with equation ~y=50~ is a horizontal asymptote to the curve of ~I~ at $+\infty$.** The image of a very distant object forms almost at the focal length, in the plane through the focus F'.
   b. As ~x~ tends to ~50~ with ~x>50~, the denominator ~x-50~ tends to ~0~ while remaining strictly positive, and the numerator ~2500~ is positive. The quotient tends to $+\infty$, so by the sum rule:

      $$\lim\limits_{x \to 50,\ x>50} I(x)=+\infty$$

      **The line with equation ~x=50~ is a vertical asymptote to the curve of ~I~.** As the object approaches the focus, the image goes off to infinity. So a light bulb placed at the focus gives a beam of parallel rays: this is how a lighthouse works.

3.
   a. $I(450)=50+\dfrac{2500}{400}=56.25$. As ~x~ increases from ~450~, ~I(x)~ decreases and tends to ~50~, while remaining greater than ~50~. So the sensor goes from ~56.25~ mm to a position as close as we like to ~50~ mm: **it moves by less than ~6.25~ mm**. A few millimetres are enough to photograph a nearby object or a landscape.
   b. For ~x>50~, the number ~x-50~ is strictly positive, so:

      $$\begin{align*} \dfrac{2500}{x-50} &\leqslant 0.1 \\ 2500 &\leqslant 0.1(x-50) \\ 25\,000 &\leqslant x-50 \\ x &\geqslant 25\,050 \end{align*}$$

      These inequalities are equivalent. **From $25\,050$ mm onwards, about ~25~ m**, the image forms within a tenth of a millimetre of the focal plane. For this camera lens, “infinity” starts at about ~25~ m.

4.
   a. As ~x~ tends to ~50~ with ~x>50~, ~x~ tends to ~50~ and ~I(x)~ tends to $+\infty$. By the sum rule, **~D(x)~ tends to $+\infty$**.

      As ~x~ tends to $+\infty$, ~I(x)~ tends to ~50~. By the sum rule, **~D(x)~ tends to $+\infty$**.
   b. We use a common denominator:

      $$\begin{align*} D(x) &= x+\dfrac{50x}{x-50} \\ &= \dfrac{x(x-50)+50x}{x-50} \\ &= \dfrac{x^2}{x-50} \end{align*}$$

      We subtract ~200~:

      $$\begin{align*} D(x)-200 &= \dfrac{x^2-200(x-50)}{x-50} \\ &= \dfrac{x^2-200x+10\,000}{x-50} \\ &= \dfrac{(x-100)^2}{x-50} \end{align*}$$

      For ~x>50~, the numerator is positive or zero and the denominator is strictly positive. So $D(x)\geqslant200$, with equality only if ~x=100~. **The minimum of ~D~ is ~200~ mm, reached for ~x=100~.** This is four times the focal length.
   c. For ~x=100~, $I(100)=\dfrac{5000}{50}=100$, so $\dfrac{I(100)}{100}=1$. **The image is the same size as the object.**
   d. **No**: for the image to be sharp on the screen, the distance ~D(x)~ would have to be equal to ~180~. But $D(x)\geqslant200$ for every ~x>50~.

5.
   a. As ~x~ tends to ~0~, the numerator ~50x~ tends to ~0~ and the denominator ~50-x~ tends to ~50~. By the quotient rule for limits, **~L(x)~ tends to ~0~**.

      As ~x~ tends to ~50~ with ~x<50~, the numerator tends to ~2500~ and the denominator ~50-x~ tends to ~0~ while remaining strictly positive. By the quotient rule, **~L(x)~ tends to $+\infty$**. The line with equation ~x=50~ is also a vertical asymptote to the curve of ~L~.
   b. For ~0<x<50~, we simplify by ~x~: $\dfrac{L(x)}{x}=\dfrac{50}{50-x}$. So the magnification is $\dfrac{50}{25}=2$ for ~x=25~ and $\dfrac{50}{10}=5$ for ~x=40~.

      As ~x~ tends to ~50~ with ~x<50~, the denominator ~50-x~ tends to ~0~ while remaining strictly positive. So **the magnification tends to $+\infty$**: the closer the object is to the focus, the larger it looks.

      The formula $\dfrac{50x}{x-50}$ also has a meaning for ~0<x<50~: it then gives ~-L(x)~, a negative number, because the image is on the other side of the lens. Here is the complete curve, with its two asymptotes.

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
