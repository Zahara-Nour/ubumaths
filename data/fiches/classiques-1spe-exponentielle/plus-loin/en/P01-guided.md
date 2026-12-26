The **bell curve** appears in the study of heights, masses or measurement errors. We obtain it with the function $x\mapsto\mathrm{e}^{-x^2/2}$. To study it, we need two tools from the final year, explained here at the point where they are used.

**Tool 1: differentiating an exponential.** Let ~u~ be a differentiable function. When ~h~ is close to ~0~, the linear approximation gives $u(x+h)\approx u(x)+h\,u'(x)$. Similarly, $\mathrm{e}^k\approx1+k$ when ~k~ is close to ~0~. With $k=h\,u'(x)$:

$$\begin{align*} \mathrm{e}^{u(x+h)} &\approx \mathrm{e}^{u(x)}\times\mathrm{e}^{h\,u'(x)} \\ &\approx \mathrm{e}^{u(x)}\times(1+h\,u'(x)) \\ &\approx \mathrm{e}^{u(x)}+h\times u'(x)\,\mathrm{e}^{u(x)} \end{align*}$$

The number multiplying ~h~ is the value of the derivative. So we **assume** the rule: the function $x\mapsto\mathrm{e}^{u(x)}$ is differentiable and its derivative is $x\mapsto u'(x)\,\mathrm{e}^{u(x)}$.

*Example.* For $x\mapsto\mathrm{e}^{x^3}$, let ~u(x)=x^3~. Then ~u'(x)=3x^2~ and the derivative is $x\mapsto3x^2\,\mathrm{e}^{x^3}$.

1. Check the rule, then use it.
   a. Apply the rule to $x\mapsto\mathrm{e}^{3x}$. Do we get the derivative of $x\mapsto\mathrm{e}^{ax}$ seen in class?
   b. Differentiate $x\mapsto\mathrm{e}^{2x+1}$ in two ways: with the rule, then by writing $\mathrm{e}^{2x+1}=\mathrm{e}\times\mathrm{e}^{2x}$.
   c. Differentiate $x\mapsto\mathrm{e}^{x^2}$.
2. Let ~f~ be the function defined on $\mathbb{R}$ by:

   $$f(x)=\mathrm{e}^{-x^2/2}=\exp\left(-\dfrac{x^2}{2}\right)$$

   a. Prove that ~f~ is even. What can we deduce about its curve?
   b. Prove that, for every real number ~x~, $f'(x)=-x\,f(x)$.
   c. Deduce where ~f~ is increasing and decreasing, and its maximum.
   d. Explain why the curve of ~f~ is above the ~x~-axis. Work out ~f(3)~ and ~f(5)~ with a calculator. What seems to happen as ~x~ moves away from ~0~?
3. Where the bell changes the way it bends.

   **Tool 2: the second derivative.** The derivative ~f'~ is a function; if it is differentiable, its derivative is written ~f''~ and called the **second derivative** of ~f~. Its sign tells us where ~f'~, that is the gradient of the tangents, increases or decreases. If ~f''~ is positive, the gradient increases and the curve bends upwards; if ~f''~ is negative, the gradient decreases and the curve bends downwards.

   A **point of inflection** is a point of the curve where ~f''~ is zero **and changes sign**. At this point, the curve crosses its tangent.

   *Example.* For ~h(x)=x^3-x~, we have ~h'(x)=3x^2-1~, then ~h''(x)=6x~. The second derivative is zero at ~0~; it is negative before and positive after. So the curve has a point of inflection: the origin. The tangent there has equation ~y=-x~. Since ~h(x)-(-x)=x^3~, the curve is below this tangent before ~0~ and above it after.

   ```courbe
   x: -1.6 ; 1.6
   y: -1.5 ; 1.5
   grille: 0.5 ; 0.5
   h(x) = x^3-x   bleu   nom=C_h
   tangente: h ; 0
   taille: moyenne
   description: Curve of h(x) = x^3 - x and its tangent at 0, dashed; the curve is below the tangent before 0 and above it after.
   ```

   a. By differentiating the product $-x\times f(x)$, prove that $f''(x)=(x^2-1)\,f(x)$.
   b. Study the sign of ~f''(x)~ and deduce where ~f'~ is increasing and decreasing.
   c. Prove that the curve of ~f~ has exactly two points of inflection and give their coordinates.
   d. Prove that the tangent to the curve at the point where ~x=1~ has equation $y=\mathrm{e}^{-1/2}(2-x)$. Where does it cross the ~x~-axis?
4. Heights. In a population (made-up data), the distribution of heights is described by the function ~g~: the larger ~g(x)~ is, the more common heights close to ~x~ centimetres are.

   $$g(x)=\exp\left(-\dfrac{(x-170)^2}{98}\right)$$

   a. Prove that $g'(x)=-\dfrac{x-170}{49}\,g(x)$. What is the most common height?
   b. Prove that $g''(x)=\dfrac{(x-170)^2-49}{2401}\,g(x)$. Deduce the ~x~-coordinates of the two points of inflection.
   c. For a curve like this, the distance between the ~x~-coordinate of the maximum and that of a point of inflection is the **standard deviation**: it measures how spread out the heights are. What is it here?
