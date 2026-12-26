The idea is to follow the centre first, since its motion is very simple, and then to locate the point ~M~ relative to the centre.

1.
   a. The wheel has moved forward by $\dfrac{\pi a}{180}$: this is the ~x~-coordinate of the point of contact. The centre is directly above it, at a height equal to the radius, which is ~1~. So **$C\left(\dfrac{\pi a}{180}\,;1\right)$**.

   b. At the start, ~M~ is directly below the centre. The wheel turns clockwise: after a quarter turn, ~M~ is **to the left of the centre**, at the same height.

      For ~a=90~, we have $C\left(\dfrac{\pi}{2}\,;1\right)$. Since ~CM=1~, we get **$M\left(\dfrac{\pi}{2}-1\,;1\right)$**, which is about $(0.57\,;1)$.

   c. We use the same method.

      - For ~a=0~, the point ~M~ is at the origin: **$M(0\,;0)$**.
      - For ~a=180~, the point ~M~ is directly above $C(\pi\,;1)$: **$M(\pi\,;2)$**.
      - For ~a=270~, the point ~M~ is to the right of $C\left(\dfrac{3\pi}{2}\,;1\right)$: **$M\left(\dfrac{3\pi}{2}+1\,;1\right)$**, which is about $(5.71\,;1)$.
      - For ~a=360~, the point ~M~ touches the ground again: **$M(2\pi\,;0)$**.

2.
   a. The segment $[CM]$ is a radius: **~CM=1~**. In the triangle ~CHM~, right-angled at ~H~, the angle at ~C~ measures ~a~ degrees, the opposite side is ~MH~ and the adjacent side is ~CH~:

      $$\begin{align*} \sin a &= \dfrac{MH}{CM}=MH \\ \cos a &= \dfrac{CH}{CM}=CH \end{align*}$$

      So **$MH=\sin a$ and $CH=\cos a$**.

   b. The point ~M~ is to the left of the line $(CI)$, at distance ~MH~. All the points on this line have ~x~-coordinate $\dfrac{\pi a}{180}$. The point ~M~ is at the same height as ~H~, which is lower than ~C~ by the distance ~CH~. So:

      $$\begin{align*} x(a) &= \dfrac{\pi a}{180}-\sin a \\ y(a) &= 1-\cos a \end{align*}$$

   c. For ~a=30~, we have $\dfrac{\pi\times30}{180}=\dfrac{\pi}{6}$. So:

      $$M\left(\dfrac{\pi}{6}-\dfrac{1}{2}\,;1-\dfrac{\sqrt{3}}{2}\right)$$

      Its coordinates are about **$(0.02\,;0.13)$**.

      For ~a=60~, we have $\dfrac{\pi\times60}{180}=\dfrac{\pi}{3}$. So:

      $$M\left(\dfrac{\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$$

      Its coordinates are about **$(0.18\,;0.5)$**.

3.
   a. Here is the wheel for ~a=120~.

      ```figure
      fenetre: -0.4 ; 3.4 ; -0.35 ; 2.25
      taille: grande
      axes: oui
      graduations: non
      description: The wheel after turning through 120 degrees: M is to the left of the centre and higher than it. The triangle CHM is right-angled at H, which lies above C.
      ---
      C = point(2*\pi/3, 1, couleur="noir", etiquette="droite")
      I = point(2*\pi/3, 0, couleur="noir", etiquette="bas")
      M = point(2*\pi/3 - sin(120), 1 - cos(120), couleur="rouge", etiquette="gauche")
      H = point(2*\pi/3, 1 - cos(120), couleur="noir", etiquette="droite")
      cercle(C, rayon=1, couleur="bleu", epaisseur=2)
      segment(H, I, couleur="noir")
      segment(C, M, couleur="noir")
      segment(M, H, couleur="noir", trait="pointilles")
      angle(M, H, C, marque="carre", couleur="noir")
      angle(H, C, M, couleur="noir")
      angle(M, C, I, couleur="vert")
      texte(1.75, 0.82, "a", couleur="vert")
      arc(M, C, I, couleur="orange", epaisseur=4)
      segment(point(0, 0, visible=faux), I, couleur="orange", epaisseur=4)
      ```

      The points ~H~, ~C~ and ~I~ are on a straight line, and ~C~ is between ~H~ and ~I~: they form a straight angle, of $180^\circ$. The radius $[CM]$ divides it into two angles. One of them, between $[CI]$ and $[CM]$, measures ~a~ degrees. The other is the angle at ~C~ in the triangle ~CHM~. So **this angle measures ~180-a~ degrees**.

   b. In the triangle ~CHM~, right-angled at ~H~, with ~CM=1~, we have $MH=\sin(180-a)$ and $CH=\cos(180-a)$. The point ~M~ is still to the left of the line $(CI)$, but ~H~ is now higher than ~C~. So:

      $$\begin{align*} x(a) &= \dfrac{\pi a}{180}-\sin(180-a) \\ y(a) &= 1+\cos(180-a) \end{align*}$$

   c. For ~a=120~, we have ~180-a=60~ and $\dfrac{\pi\times120}{180}=\dfrac{2\pi}{3}$. So:

      $$M\left(\dfrac{2\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{3}{2}\right)$$

      Its coordinates are about **$(1.23\,;1.5)$**.

      For ~a=150~, we have ~180-a=30~ and $\dfrac{\pi\times150}{180}=\dfrac{5\pi}{6}$. So:

      $$M\left(\dfrac{5\pi}{6}-\dfrac{1}{2}\,;1+\dfrac{\sqrt{3}}{2}\right)$$

      Its coordinates are about **$(2.12\,;1.87)$**.

   d. The ~x~-coordinate for ~360-a~ is $2\pi-x(a)$. For example, ~a=150~ gives the ~x~-coordinate for ~a=210~:

      $$2\pi-\left(\dfrac{5\pi}{6}-\dfrac{1}{2}\right)=\dfrac{7\pi}{6}+\dfrac{1}{2}\approx4.17$$

      In each row of the table, the two positions have the same ~y~-coordinate.

      | $a$ | $x(a)$ | $y(a)$ | $360-a$ | $2\pi-x(a)$ |
      | --- | --- | --- | --- | --- |
      | $0$ | $0$ | $0$ | $360$ | $6.28$ |
      | $30$ | $0.02$ | $0.13$ | $330$ | $6.26$ |
      | $60$ | $0.18$ | $0.5$ | $300$ | $6.10$ |
      | $90$ | $0.57$ | $1$ | $270$ | $5.71$ |
      | $120$ | $1.23$ | $1.5$ | $240$ | $5.05$ |
      | $150$ | $2.12$ | $1.87$ | $210$ | $4.17$ |
      | $180$ | $3.14$ | $2$ | $180$ | $3.14$ |

      We get approximately **$(4.17\,;1.87)$ for ~a=210~, $(5.05\,;1.5)$ for ~a=240~, $(6.10\,;0.5)$ for ~a=300~ and $(6.26\,;0.13)$ for ~a=330~**. With values that are already rounded, you may find ~4.16~ instead of ~4.17~.

      ```figure
      fenetre: -0.4 ; 6.8 ; -0.4 ; 2.5
      taille: grande
      axes: oui
      graduations: 1
      description: One arch of a cycloid between x = 0 and x = 2 pi, of height 2, symmetrical about a dashed vertical line. Thirteen positions of the point are marked, close together near the ground and far apart at the top.
      ---
      segment(point(\pi, 0, visible=faux), point(\pi, 2.35, visible=faux), couleur="gris", trait="tirets")
      pour i de 0 a 72:
          P[i] = point(\pi*5*i/180 - sin(5*i), 1 - cos(5*i), visible=faux)
      pour i de 0 a 71:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      pour k de 0 a 12:
          point(\pi*30*k/180 - sin(30*k), 1 - cos(30*k), couleur="orange", etiquette="aucune")
      texte(0.58, 0.45, "60°", couleur="noir")
      texte(0.97, 0.88, "90°", couleur="noir")
      texte(1.55, 1.28, "120°", couleur="noir")
      texte(2.27, 1.58, "150°", couleur="noir")
      texte(3.56, 1.72, "180°", couleur="noir")
      texte(4.1, 1.52, "210°", couleur="noir")
      texte(4.62, 1.22, "240°", couleur="noir")
      texte(5.12, 0.88, "270°", couleur="noir")
      texte(5.52, 0.45, "300°", couleur="noir")
      ```

4.
   a. The centre moves forward by $\dfrac{\pi\times30}{180}=\dfrac{\pi}{6}$, which is about **~0.52~**.

   b. The segment between two positions is the hypotenuse of a right-angled triangle. Its other sides are the difference between the ~x~-coordinates and the difference between the ~y~-coordinates.

      From ~a=0~ to ~a=30~, the differences are about ~0.024~ and ~0.134~:

      $$\sqrt{0.024^2+0.134^2}\approx0.14$$

      From ~a=150~ to ~a=180~, the differences are about ~1.024~ and ~0.134~:

      $$\sqrt{1.024^2+0.134^2}\approx1.03$$

      So the distances are about **~0.14~ and ~1.03~**. With coordinates rounded to two decimal places, you find ~0.13~ and ~1.03~: this is accepted.

   c. In the same time, the centre moves forward by about ~0.52~. Near the ground, ~M~ moves by only ~0.14~: **it has almost stopped**. At the top, it moves by ~1.03~: **it goes about twice as fast as the centre**. We can also see this on the arch, where the positions are close together near the ground and far apart at the top.

      While the photo is being taken, the bottom of the wheel hardly moves, so the spokes are sharp there. The top moves a lot, so the spokes are blurred there.

5.
   a. The ~y~-coordinate of ~M~ is $1-\cos a$. The length of a segment comes from Pythagoras' theorem. The area of a trapezium is its width `dx` multiplied by the mean of `y(a)` and `y(b)`.

      ```python
      from math import sin, cos, sqrt, radians

      def x(a):
          return radians(a) - sin(radians(a))

      def y(a):
          return 1 - cos(radians(a))

      def arche(n):
          longueur = 0
          aire = 0
          for k in range(n):
              a = 360 * k / n
              b = 360 * (k + 1) / n
              dx = x(b) - x(a)
              dy = y(b) - y(a)
              segment = sqrt(dx**2 + dy**2)
              trapeze = dx * (y(a) + y(b)) / 2
              longueur = longueur + segment
              aire = aire + trapeze
          print(longueur, aire)
      ```

   b. Values displayed, rounded to ~0.0001~:

      | $n$ | length | area |
      | --- | --- | --- |
      | $12$ | $7.9776$ | $9.2832$ |
      | $100$ | $7.9997$ | $9.4227$ |
      | $1000$ | $8.0000$ | $9.4248$ |

      The length seems to get closer to ~8~, and the diameter of the wheel is ~2~. **We conjecture that an arch has length ~8~, that is, four diameters.**

      The area of the disc is $\pi\times1^2=\pi$, and $3\pi\approx9.4248$. **We conjecture that the area under an arch is $3\pi$, that is, three times the area of the disc.**

      A program does not prove anything, but these two conjectures are true. They were proved in the 17th century: the area by Roberval, the length by Wren.

   c. In one turn, the bicycle moves forward by $2\pi\times35=70\pi$ cm, which is about **~220~ cm**. The point on the tyre travels $8\times35=280$, that is, **~280~ cm**.

      The path of the point is longer than that of the bicycle. We work out the ratio of the two lengths:

      $$\dfrac{280}{70\pi}=\dfrac{4}{\pi}\approx1.27$$

      When the bicycle moves forward by ~10~ km, the point on the tyre travels $10\times\dfrac{4}{\pi}$ km, which is about **~12.7~ km**.

6.
   a. At the start, ~N~ is directly below $C(0\,;1)$, at distance ~1.2~. Since ~1-1.2=-0.2~, we have **$N(0\,;-0.2)$**: this point is lower than the rail.

      If ~0<a<90~, we draw the same right-angled triangle as in question 2), with hypotenuse $CN=1.2$. Its other sides measure $1.2\sin a$ and $1.2\cos a$. The point ~N~ is to the left of the centre and lower than it. So its ~x~-coordinate is $\dfrac{\pi a}{180}-1.2\sin a$ and its ~y~-coordinate is $1-1.2\cos a$.

   b. For ~a=30~, the ~x~-coordinate and then the ~y~-coordinate are:

      $$\dfrac{\pi}{6}-1.2\times\dfrac{1}{2}\approx-0.08$$

      $$1-1.2\times\dfrac{\sqrt{3}}{2}\approx-0.04$$

      For ~a=60~, they are:

      $$\dfrac{\pi}{3}-1.2\times\dfrac{\sqrt{3}}{2}\approx0.01$$

      $$1-1.2\times\dfrac{1}{2}=0.4$$

      The positions are about **$(-0.08\,;-0.04)$ and $(0.01\,;0.4)$**.

   c. The ~x~-coordinate of ~N~ goes from ~0~ to about ~-0.08~: it has decreased. **The point ~N~ has moved to the left, while the train is moving to the right.**

      Here is the path of ~N~. On each turn, it makes a small loop, whose lower part goes below the rail.

      ```figure
      fenetre: -1.4 ; 7.7 ; -0.5 ; 2.4
      taille: grande
      description: The path of the point N over a little more than one turn: a large arch and, at each end, a small loop that goes below the rail.
      ---
      segment(point(-1.4, 0, visible=faux), point(7.7, 0, visible=faux), couleur="noir", epaisseur=2)
      pour i de 0 a 108:
          P[i] = point(\pi*(5*i - 90)/180 - 1.2*sin(5*i - 90), 1 - 1.2*cos(5*i - 90), visible=faux)
      pour i de 0 a 107:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      ```

      Here is this loop, enlarged, with the positions for $0^\circ$, $30^\circ$ and $60^\circ$:

      ```figure
      fenetre: -0.5 ; 0.6 ; -0.33 ; 0.6
      taille: moyenne
      description: Enlargement of the small loop near the start. The positions for 0, 30 and 60 degrees are marked; the first two are below the rail.
      ---
      segment(point(-0.5, 0, visible=faux), point(0.6, 0, visible=faux), couleur="noir", epaisseur=2)
      texte(0.5, 0.045, "rail", couleur="noir")
      pour i de 0 a 36:
          P[i] = point(\pi*(5*i - 90)/180 - 1.2*sin(5*i - 90), 1 - 1.2*cos(5*i - 90), visible=faux)
      pour i de 0 a 35:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      point(0, -0.2, couleur="orange", etiquette="aucune")
      point(\pi/6 - 0.6, 1 - 1.2*cos(30), couleur="orange", etiquette="aucune")
      point(\pi/3 - 1.2*sin(60), 0.4, couleur="orange", etiquette="aucune")
      texte(0, -0.265, "0°", couleur="noir")
      texte(-0.17, -0.055, "30°", couleur="noir")
      texte(0.15, 0.385, "60°", couleur="noir")
      ```

      At every moment, some point of the flange is at the very bottom of the wheel. It is in the same situation as ~N~ at the start: it is going backwards. **So there are always points of the train going backwards**, but they are not always the same ones.

The cycloid has yet another property. If we turn it upside down, it gives the shape of the fastest frictionless slide between two points. This problem was set by Johann Bernoulli in 1696.
