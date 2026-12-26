The ball floats when the displaced water has the same mass as the ball: this gives an equation whose unknown is the height under water. We prove that it has at most one solution, then we find an interval containing it.

1. **The equation.** The ball has a mass of $\dfrac{4}{3}\pi d$ kg. The displaced water has a volume of $\dfrac{\pi h^2(3-h)}{3}$ dm³, so its mass, in kilograms, is the same number. By Archimedes' principle, these two masses are equal:

   $$\dfrac{\pi h^2(3-h)}{3}=\dfrac{4\pi d}{3}$$

   We multiply by ~3~ and divide by $\pi$: **~h^2(3-h)=4d~**.

   **The variations.** For every ~h~ in $[0\,;2]$, let ~f(h)=h^2(3-h)=3h^2-h^3~. The function ~f~ is a polynomial, so it is differentiable on $[0\,;2]$, and:

   $$f'(h)=6h-3h^2=3h(2-h)$$

   For every ~h~ in $]0\,;2[$, ~h>0~ and ~2-h>0~, so $f'(h)>0$. The function ~f~ is strictly increasing on $[0\,;2]$, from ~f(0)=0~ to ~f(2)=4~. It is also continuous, because it is differentiable.

   **The number of solutions.**

   - If ~0<d<1~, then ~4d~ lies strictly between ~f(0)=0~ and ~f(2)=4~. By the intermediate value theorem, in the strictly monotonic case, the equation has **a unique solution**, and it is in $]0\,;2[$: the ball floats in only one position.
   - If ~d=1~, the equation is ~f(h)=4~: it has **a unique solution, ~h=2~**. The whole ball is under water, just below the surface.
   - If ~d>1~, then ~4d>4~. But ~4~ is the maximum of ~f~: there is **no solution**. Even when it is entirely under water, the ball does not displace enough water: it sinks.

2. Since ~0<0.6<1~, the equation ~f(h)=2.4~ has a unique solution $\alpha$. We search for it step by step:

   - ~f(1.1)=2.299~ and ~f(1.2)=2.592~, so $1.1<\alpha<1.2$;
   - $f(1.13)\approx2.388$ and $f(1.14)\approx2.417$, so $1.13<\alpha<1.14$;
   - $f(1.135)\approx2.4025$, so $1.13<\alpha<1.135$.

   In centimetres, the height under water is between ~11.3~ and ~11.35~. **To the nearest millimetre, ~11.3~ cm of the pine ball is under water**, out of a total height of ~20~ cm.

3. For every ~h~ in $[0\,;2]$, the number ~2-h~ is also in $[0\,;2]$, and:

   $$\begin{align*} f(2-h) &= (2-h)^2(3-(2-h)) \\ &= (4-4h+h^2)(1+h) \\ &= 4+4h-4h-4h^2+h^2+h^3 \\ &= 4-3h^2+h^3 \end{align*}$$

   But ~f(h)=3h^2-h^3~. So **~f(2-h)=4-f(h)~**.

   **The two balls.** Let ~h~ be the height under water of the first ball: ~f(h)=4d~. Then ~f(2-h)=4-4d=4(1-d)~. So the number ~2-h~ is the solution of the equation for the second ball, and this solution is unique, because ~0<1-d<1~. **The second ball has a height ~2-h~ under water: the part of one ball above the water is as high as the part of the other ball under water.**

   **The case ~d=0.4~.** Since ~0.4=1-0.6~, the height under water is $2-\alpha$. We have $1.13<\alpha<1.135$, so $0.865<2-\alpha<0.87$. **About ~8.7~ cm of this ball is under water.**

4. We replace ~h~ with ~xR~, with $x\in[0\,;2]$, in the volume of the part under water:

   $$\begin{align*} \dfrac{\pi h^2(3R-h)}{3} &= \dfrac{\pi x^2R^2(3R-xR)}{3} \\ &= \dfrac{\pi R^3x^2(3-x)}{3} \end{align*}$$

   The mass of the ball is $\dfrac{4}{3}\pi R^3d$ kg. Archimedes' principle gives:

   $$\dfrac{\pi R^3x^2(3-x)}{3}=\dfrac{4\pi R^3d}{3}$$

   We multiply by ~3~ and divide by $\pi R^3$: ~x^2(3-x)=4d~. This is the equation of question 1), and it no longer contains ~R~. So the number ~x~ is the same for all balls made of the same material. The proportion of the height which is under water is $\dfrac{h}{2R}=\dfrac{x}{2}$: **it does not depend on ~R~**.

   **The pine ball with a radius of ~50~ cm.** For pine, $x=\alpha$, so the height under water is $50\alpha$ cm. Since $1.13<\alpha<1.135$, we have $56.5<50\alpha<56.75$. **About ~57~ cm of this ball is under water**, out of a total height of ~1~ m.
