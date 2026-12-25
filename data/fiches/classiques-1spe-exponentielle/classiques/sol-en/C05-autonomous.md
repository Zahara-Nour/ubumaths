We study the function ~f~ to find the heights, compare the cable with a parabola, then use ~f'~ for the length and the angle.

1. $f(-x)=\dfrac{e^{-x}+e^{x}}{2}=f(x)$: the curve is symmetrical about the ~y~-axis.

   The derivative of $x\mapsto e^{-x}$ is $x\mapsto-e^{-x}$, so $f'(x)=\dfrac{e^x-e^{-x}}{2}$. The exponential function is strictly increasing, so $e^x>e^{-x}$ is equivalent to ~x>-x~, that is, to ~x>0~. So ~f'(x)~ is strictly positive for ~x>0~, zero at ~0~ and strictly negative for ~x<0~.

   ```variation
   variable: x
   domain: -1, 0, 1

   sign: f'(x)
     -1,0: -
     0: z
     0,1: +

   variation: f(x)
     -1: f(1), top
     0: 1, bottom
     1: f(1), top
   ```

   The minimum of ~f~ is ~f(0)=1~ and $f(-1)=f(1)=\dfrac{e+e^{-1}}{2}\approx1.5431$. One unit represents ~10~ m: **the lowest point is ~10~ m above the ground, the attachment points are about ~15.43~ m above the ground and the sag is about ~5.43~ m**.

2. A parabola with vertex $(0\,;1)$ has an equation of the form ~y=1+ax^2~. It passes through the attachment points if ~1+a=f(1)~, that is $a=f(1)-1\approx0.5431$. At ~x=0.5~:

   - for the parabola, $1+0.25a\approx1.1358$;
   - for the cable, $f(0.5)=\dfrac{e^{0.5}+e^{-0.5}}{2}\approx1.1276$.

   The difference is about ~0.0081~ units, that is, about ~8~ cm. **So the cable does not have the shape of a parabola**, even though the two curves almost coincide to the eye.

   ```courbe
   x: -1.2 ; 1.2
   y: 0 ; 1.8
   grille: 0.5
   f(x) = (e^x+e^(-x))/2 sur [-1 ; 1]   rouge
   p(x) = 1+0.5431*x^2 sur [-1 ; 1]   bleu pointillé
   taille: grande
   description: The catenary, in red, and the parabola with the same vertex and the same attachment points, in dashed blue, almost coincide.
   ```

3. We expand both squares, with $e^x\times e^{-x}=1$:

   $$\begin{align*} (f(x))^2 &= \dfrac{e^{2x}+2+e^{-2x}}{4} \\ (f'(x))^2 &= \dfrac{e^{2x}-2+e^{-2x}}{4} \end{align*}$$

   By subtraction, $(f(x))^2-(f'(x))^2=\dfrac{2-(-2)}{4}=1$.

   By symmetry, the total length is twice the length between ~x=0~ and ~x=1~:

   $$2f'(1)=2\times\dfrac{e-e^{-1}}{2}=e-\dfrac{1}{e}$$

   Now $e-\dfrac{1}{e}\approx2.3504$: **the cable is about ~23.50~ m long**, for ~20~ m between the poles.

4. The gradient of the tangent at ~x=1~ is $f'(1)=\dfrac{e-e^{-1}}{2}\approx1.1752$. Both axes have the same unit, so the tangent of the required angle is equal to this gradient. A calculator gives about $49.6^\circ$: **the cable makes an angle of about $50^\circ$ with the horizontal**.
