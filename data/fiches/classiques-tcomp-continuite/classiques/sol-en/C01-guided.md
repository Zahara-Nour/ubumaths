The ball floats when the displaced water has the same mass as the ball: this gives an equation whose unknown is the height under water. There is no simple formula to solve it, but we prove that it has only one solution and we find an interval containing it.

1.
   a. **Half a ball.** The formula gives $V(1)=\dfrac{2\pi}{3}$. The volume of the whole ball is $\dfrac{4}{3}\pi\times1^3=\dfrac{4\pi}{3}$ dm³, and half of it is indeed $\dfrac{2\pi}{3}$.

      **Whole ball.** The formula gives $V(2)=\dfrac{\pi\times4\times1}{3}=\dfrac{4\pi}{3}$: this is indeed the volume of the ball.

   b. The ball has a volume of $\dfrac{4\pi}{3}$ dm³ and each cubic decimetre has a mass of ~0.6~ kg. Its mass is $0.6\times\dfrac{4\pi}{3}=0.8\pi$: **the mass of the ball is $0.8\pi$ kg**, which is about ~2.5~ kg.
   c. The displaced water has a volume of ~V(h)~ dm³, so it has a mass of ~V(h)~ kg. By Archimedes' principle, this mass is equal to the mass of the ball:

      $$\dfrac{\pi h^2(3-h)}{3}=0.8\pi$$

      We multiply by ~3~ and divide by $\pi$: **~h^2(3-h)=2.4~**.

2.
   a. We expand: ~f(h)=3h^2-h^3~. The function ~f~ is a polynomial, so it is differentiable on $[0\,;2]$, and:

      $$f'(h)=6h-3h^2=3h(2-h)$$

      For every ~h~ in $]0\,;2[$, ~h>0~ and ~2-h>0~, so $f'(h)>0$. **The function ~f~ is strictly increasing on $[0\,;2]$**, from ~f(0)=0~ to ~f(2)=4~.

   b. The function ~f~ is differentiable, so it is continuous on $[0\,;2]$. It is strictly increasing on this interval. Moreover, ~2.4~ lies between ~f(0)=0~ and ~f(2)=4~. By the intermediate value theorem, in the strictly monotonic case, **the equation ~f(h)=2.4~ has a unique solution $\alpha$ in $[0\,;2]$**.
   c. We calculate ~f(1)=2~. So $f(1)<f(\alpha)$. Since ~f~ is strictly increasing, $1<\alpha$. The total height is ~2~ dm: **more than half of the height of the ball is under water**.

3.
   a. We calculate ~f~ in steps of ~0.1~ from ~1~, then in steps of ~0.01~:

      - ~f(1.1)=2.299~ and ~f(1.2)=2.592~, so **$1.1<\alpha<1.2$**;
      - $f(1.13)\approx2.388$ and $f(1.14)\approx2.417$, so **$1.13<\alpha<1.14$**.

   b. $f(1.135)\approx2.4025$. This number is greater than ~2.4~ and ~f~ is strictly increasing, so $1.13<\alpha<1.135$. In centimetres, the height under water is between ~11.3~ and ~11.35~.

      **To the nearest millimetre, ~11.3~ cm of the ball is under water**, out of a total height of ~20~ cm.

4.
   a. The ball now has a mass of $\dfrac{4\pi}{3}\times d$ kg, and the displaced water has a mass of ~V(h)~ kg. Archimedes' principle gives:

      $$\dfrac{\pi h^2(3-h)}{3}=\dfrac{4\pi d}{3}$$

      We multiply by ~3~ and divide by $\pi$: **~f(h)=4d~**.

   b. The function ~f~ is continuous and strictly increasing on $[0\,;2]$, from ~0~ to ~4~.

      - If ~0<d<1~, then ~4d~ lies strictly between ~0~ and ~4~. By the intermediate value theorem, in the strictly monotonic case, there is **a unique solution**, and it is in $]0\,;2[$.
      - If ~d=1~, we look for ~h~ such that ~f(h)=4~: there is **a unique solution, ~h=2~**. The whole ball is under water, just below the surface.
      - If ~d>1~, then ~4d>4~. But ~4~ is the maximum of ~f~: there is **no solution**.

      For ebony, ~4d=4.4~, and ~4.4>4~: even when it is entirely under water, the ball does not displace enough water. **The ebony ball sinks.**

   c. For every ~h~ in $[0\,;2]$, the number ~2-h~ is also in $[0\,;2]$, and:

      $$\begin{align*} f(2-h) &= (2-h)^2(3-(2-h)) \\ &= (4-4h+h^2)(1+h) \\ &= 4+4h-4h-4h^2+h^2+h^3 \\ &= 4-3h^2+h^3 \end{align*}$$

      But ~f(h)=3h^2-h^3~. So **~f(2-h)=4-f(h)~**.

   d. We look for the solution of $f(h)=4\times0.4=1.6$. Now $f(2-\alpha)=4-f(\alpha)=4-2.4=1.6$: the number $2-\alpha$ is a solution, and it is the only one by question 4) b).

      Since $1.13<\alpha<1.135$, we have $0.865<2-\alpha<0.87$. **About ~8.7~ cm of this ball is under water.** This is exactly the height of the pine ball which is above the water.

5.
   a. The function ~k~ is a quarter of ~f~: it is continuous and strictly increasing on $[0\,;2]$, with ~k(0)=0~ and ~k(2)=1~. So for every ~d~ in $[0\,;1]$, the equation ~k(h)=d~ has a unique solution in $[0\,;2]$, denoted by ~g(d)~. **The function ~k~ has an inverse function ~g~, defined on $[0\,;1]$.**

      The equality ~k(h)=d~ can also be written ~f(h)=4d~. **So ~g(d)~ is the height under water, in decimetres, of a ball whose material has a mass of ~d~ kg per cubic decimetre.**

   b. ~k(0)=0~, $k(1)=\dfrac{2}{4}=0.5$ and ~k(2)=1~. So **~g(0)=0~, ~g(0.5)=1~ and ~g(1)=2~**. A ball whose material is half as dense as water sinks exactly halfway.
   c. The two axes have the same unit: the curve of ~g~ is the **reflection of the curve of ~k~ in the line with equation ~y=x~**. For each point of the curve of ~k~, we swap the two coordinates.

      | Curve of $k$ | Curve of $g$ |
      | --- | --- |
      | $(0\,;0)$ | $(0\,;0)$ |
      | $(0.5\,;0.16)$ | $(0.16\,;0.5)$ |
      | $(1\,;0.5)$ | $(0.5\,;1)$ |
      | $(1.5\,;0.84)$ | $(0.84\,;1.5)$ |
      | $(2\,;1)$ | $(1\,;2)$ |

      ```courbe
      x: 0 ; 2.2
      y: 0 ; 2.2
      grille: 0.5 ; 0.5
      repere: orthonormé
      k(x) = x^2*(3-x)/4 sur [0 ; 2]   bleu   nom=k
      g(x) = 1+2*sin(arcsin(2*x-1)/3) sur [0 ; 1]   orange   nom=g
      p(x) = x   gris pointillé
      taille: moyenne
      description: In a coordinate system with equal units, the curve of k (blue) rises from (0 ; 0) to (2 ; 1). The curve of g (orange) rises from (0 ; 0) to (1 ; 2). They are reflections of each other in the line y = x (dotted grey).
      ```

   d. We look for ~h~ such that $f(h)=4\times0.01=0.04$. The calculator gives $f(0.11)\approx0.035$ and $f(0.12)\approx0.041$. Since ~f~ is continuous and strictly increasing, **~0.11<g(0.01)<0.12~**.

      The diameter is ~2~ dm. Since $\dfrac{0.11}{2}=5.5\,\%$ and $\dfrac{0.12}{2}=6\,\%$, **between ~5.5~% and ~6~% of the diameter is under water**. It is not ~1~%, although the ball is a hundred times less dense than water: the bottom of a ball is narrow, so it must sink further to displace enough water.

6.
   a. We replace ~h~ with ~xR~ in the volume of the part under water:

      $$\begin{align*} \dfrac{\pi h^2(3R-h)}{3} &= \dfrac{\pi x^2R^2(3R-xR)}{3} \\ &= \dfrac{\pi R^3x^2(3-x)}{3} \end{align*}$$

      The mass of the ball is $\dfrac{4}{3}\pi R^3d$ kg. Archimedes' principle gives:

      $$\dfrac{\pi R^3x^2(3-x)}{3}=\dfrac{4\pi R^3d}{3}$$

      We multiply by ~3~ and divide by $\pi R^3$: **~x^2(3-x)=4d~**.

      This equation no longer contains ~R~. So the number ~x~ is the same for all balls made of the same material. The proportion of the height which is under water is $\dfrac{h}{2R}=\dfrac{x}{2}$: **it does not depend on the radius**.

   b. For pine, ~x^2(3-x)=2.4~, so $x=\alpha$. The radius is ~50~ cm, so the height under water is $50\alpha$ cm. Since $1.13<\alpha<1.135$, we have $56.5<50\alpha<56.75$. **About ~57~ cm of this ball is under water**, out of a total height of ~1~ m.
