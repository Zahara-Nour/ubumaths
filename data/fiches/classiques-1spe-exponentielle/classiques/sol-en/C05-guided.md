We study the function ~f~ to find the heights, compare the cable with a parabola, then use ~f'~ for the length and the angle.

1. $f(-x)=\dfrac{e^{-x}+e^{x}}{2}=f(x)$. **The curve is symmetrical about the ~y~-axis**, which is at the same distance from both poles.

2.
   a. The derivative of $x\mapsto e^x$ is itself and that of $x\mapsto e^{-x}$ is $x\mapsto-e^{-x}$. So $f'(x)=\dfrac{e^x-e^{-x}}{2}$.
   b. The exponential function is strictly increasing, so $e^x>e^{-x}$ is equivalent to ~x>-x~, that is, to ~x>0~. So ~f'(x)~ is strictly positive for ~x>0~, zero at ~0~ and strictly negative for ~x<0~. Moreover, $f(0)=\dfrac{1+1}{2}=1$ and $f(-1)=f(1)=\dfrac{e+e^{-1}}{2}\approx1.5431$.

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

   c. The minimum of ~f~ is ~f(0)=1~. One unit represents ~10~ m: **the lowest point is ~10~ m above the ground and the attachment points are about ~15.43~ m above the ground**. The sag is about ~15.43-10=5.43~ m.

3.
   a. The parabola passes through the attachment points if $p(1)=f(1)$, that is ~1+a=f(1)~. So **$a=f(1)-1\approx0.5431$**. We also have $p(-1)=1+a=f(-1)$. Since ~a>0~, the minimum of ~p~ is $p(0)=1$: the parabola has the same vertex as the cable.
   b. $f(0.5)=\dfrac{e^{0.5}+e^{-0.5}}{2}\approx1.1276$ and $p(0.5)=1+0.25a\approx1.1358$. The difference is about ~0.0081~ units, that is, **about ~8~ cm**.

      ```courbe
      x: -1.2 ; 1.2
      y: 0 ; 1.8
      grille: 0.5
      f(x) = (e^x+e^(-x))/2 sur [-1 ; 1]   rouge
      p(x) = 1+0.5431*x^2 sur [-1 ; 1]   bleu pointillé
      taille: grande
      description: The catenary, in red, and the parabola with the same vertex and the same attachment points, in dashed blue, almost coincide.
      ```

      On the drawing, the catenary in red and the parabola in blue almost coincide. However, the only possible parabola, the one with the same vertex and the same attachment points, does not pass through the same point at ~x=0.5~: **the cable does not have the shape of a parabola**. The eye cannot see the difference; the calculation settles the question.

4. We expand both squares, with $e^x\times e^{-x}=1$:

   $$\begin{align*} (f(x))^2 &= \dfrac{e^{2x}+2+e^{-2x}}{4} \\ (f'(x))^2 &= \dfrac{e^{2x}-2+e^{-2x}}{4} \end{align*}$$

   By subtraction, $(f(x))^2-(f'(x))^2=\dfrac{2-(-2)}{4}=1$.

5. By symmetry, the total length is twice the length between ~x=0~ and ~x=1~:

   $$2f'(1)=2\times\dfrac{e-e^{-1}}{2}=e-\dfrac{1}{e}$$

   Now $e-\dfrac{1}{e}\approx2.3504$: **the cable is about ~23.50~ m long**, for ~20~ m between the poles.

6. The gradient of the tangent at ~x=1~ is $f'(1)=\dfrac{e-e^{-1}}{2}\approx1.1752$. Both axes have the same unit, so the tangent of the required angle is equal to this gradient. A calculator gives about $49.6^\circ$: **the cable makes an angle of about $50^\circ$ with the horizontal** at the attachment point.
