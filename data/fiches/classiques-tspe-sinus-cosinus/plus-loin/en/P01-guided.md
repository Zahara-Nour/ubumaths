Sine and cosine can be read on the unit circle. So can their quotient, the **tangent**. It is used to measure slopes, and to follow the light of a lighthouse. Angles are in radians, unless stated otherwise.

**Definition.** For every real number ~x~ such that $\cos(x)\neq0$, let:

$$\tan(x)=\dfrac{\sin(x)}{\cos(x)}$$

In a right-angled triangle, the tangent of an acute angle is the opposite side divided by the adjacent side. It is the same number: in a right-angled triangle with hypotenuse ~1~, the side opposite the angle ~x~ measures $\sin(x)$ and the adjacent side measures $\cos(x)$.

**On the circle.** Let ~x~ be a real number in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ and $M$ its image on the unit circle with centre $O$. The line drawn is the tangent to the circle at the point $I(1\,;0)$. The ray $[OM)$ meets it at $T$.

```figure
fenetre: -1.25 ; 1.55 ; -1.2 ; 1.55
taille: moyenne
description: The unit circle with centre O. The point M is on the circle, in the first quadrant. The vertical line through I is the tangent to the circle at I. The ray [OM) meets it at T.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(0.6428, 0.7660, etiquette="haut")
T = point(1, 1.1918, etiquette="droite")
segment(point(-1.2, 0, visible=faux), point(1.5, 0, visible=faux), couleur="gris")
segment(point(0, -1.15, visible=faux), point(0, 1.5, visible=faux), couleur="gris")
cercle(O, 1, couleur="noir")
segment(point(1, -1.15, visible=faux), point(1, 1.5, visible=faux), couleur="orange", epaisseur=2)
segment(O, point(1.2000, 1.4301, visible=faux), couleur="bleu")
arc(O, rayon=0.25, debut=0, fin=50, couleur="bleu")
texte(0.35, 0.16, "x", couleur="bleu")
```

1. **First properties.**
   a. For which real numbers ~x~ is $\tan(x)$ not defined? Calculate the exact values of $\tan(0)$, $\tan\left(\dfrac{\pi}{6}\right)$, $\tan\left(\dfrac{\pi}{4}\right)$ and $\tan\left(\dfrac{\pi}{3}\right)$.
   b. Show that the tangent function is odd.
   c. Express $\cos(x+\pi)$ and $\sin(x+\pi)$ in terms of $\cos(x)$ and $\sin(x)$. Deduce that the tangent function is periodic, with period $\pi$.
   d. In the figure, there is a real number ~k>0~ such that $\overrightarrow{OT}=k\overrightarrow{OM}$. Using coordinates, show that the y-coordinate of $T$ is $\tan(x)$.
2. **Variations.** We study the tangent function on the interval $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.
   a. Show that its derivative can be written in two ways:

      $$\tan'(x)=\dfrac{1}{\cos^2(x)}=1+\tan^2(x)$$

   b. Deduce whether it is increasing or decreasing on this interval.
   c. Find its limits at $\dfrac{\pi}{2}$ and at $-\dfrac{\pi}{2}$. Interpret them graphically.
   d. Calculate $\tan\left(\dfrac{3\pi}{4}\right)$ and compare it with $\tan\left(\dfrac{\pi}{4}\right)$. A student claims: “The derivative is positive everywhere, so the tangent function is increasing on its domain.” Where is the mistake?
3. **Convexity.** We still work on $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.
   a. By differentiating $1+\tan^2(x)$, show that:

      $$\tan''(x)=2\tan(x)\left(1+\tan^2(x)\right)$$

   b. Study the convexity of the tangent function. Show that its curve has a point of inflexion and give the equation of the tangent to the curve at this point.
   c. Deduce that $\tan(x)\geqslant x$ for every ~x~ in $\left[0\,;\dfrac{\pi}{2}\right[$.
4. **Finding an angle.** Let ~m~ be a real number.
   a. Show that the equation $\tan(x)=m$ has a unique solution in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$. The $\tan^{-1}$ key of the calculator gives this solution.
   b. Let $\alpha$ be this solution. Find all the solutions of the equation in $\mathbb{R}$.
   c. With perpendicular axes and equal scales, moving ~1~ to the right along a line of gradient ~m~ means going up by ~m~. The angle between the line and the x-axis is therefore the number $\alpha$ of question b). Find this angle for the gradient $\dfrac{1}{\sqrt{3}}$.
   d. A road has a slope of ~10~%: it rises by ~10~ m for every ~100~ m travelled horizontally. What angle does it make with the horizontal, in radians and then in degrees?
5. **The lighthouse.** A lighthouse is ~100~ m from a long straight wall. Its beam rotates at a constant rate and makes one turn in ~12~ s. At time ~t=0~, it lights the point of the wall closest to the lighthouse, called $P$. Let ~d(t)~ be the distance, in metres, between $P$ and the spot of light at time ~t~, in seconds, for $0\leqslant t<3$.
   a. Through what angle has the beam turned at time ~t~? Deduce that $d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$.
   b. The speed of the spot, in m/s, is $d'(t)$. Calculate $d'(t)$, then the speed at time ~0~ and at time ~2~. By what factor has it been multiplied?
   c. Find the limit of ~d(t)~ as ~t~ tends to ~3~. Interpret it.
6. **The equation** $\tan(x)=x$. Let $v(x)=\tan(x)-x$ on $\left]\dfrac{\pi}{2}\,;\dfrac{3\pi}{2}\right[$.
   a. Show that $v'(x)=\tan^2(x)$. Deduce that ~v~ is strictly increasing.
   b. Find the limits of ~v~ at $\dfrac{\pi}{2}$ and at $\dfrac{3\pi}{2}$. The period of the tangent function may be used.
   c. Show that the equation $\tan(x)=x$ has a unique solution in this interval. Give an approximate value of it, to within ~0.001~.
