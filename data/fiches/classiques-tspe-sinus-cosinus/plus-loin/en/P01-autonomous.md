Sine and cosine can be read on the unit circle. So can their quotient, the **tangent**. It is used to measure slopes, and to follow the light of a lighthouse. Angles are in radians, unless stated otherwise.

**Definition.** For every real number ~x~ such that $\cos(x)\neq0$, let:

$$\tan(x)=\dfrac{\sin(x)}{\cos(x)}$$

In a right-angled triangle, the tangent of an acute angle is the opposite side divided by the adjacent side. It is the same number: in a right-angled triangle with hypotenuse ~1~, the side opposite the angle ~x~ measures $\sin(x)$ and the adjacent side measures $\cos(x)$.

**On the circle.** Let ~x~ be a real number in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ and $M$ its image on the unit circle with centre $O$. The line drawn is the tangent to the circle at the point $I(1\,;0)$. The ray $[OM)$ meets it at $T$. We admit that the y-coordinate of $T$ is $\tan(x)$.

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

1. **Studying the function.**
   a. Find the domain of the tangent function. Show that it is odd and periodic, with period $\pi$.
   b. Study its variations and its limits on $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$. Check that its derivative can be written $1+\tan^2(x)$. Is it increasing on its domain?
   c. Study its convexity on the same interval. Deduce that $\tan(x)\geqslant x$ for every ~x~ in $\left[0\,;\dfrac{\pi}{2}\right[$.
2. **Finding an angle.** Let ~m~ be a real number.
   a. Show that the equation $\tan(x)=m$ has a unique solution $\alpha$ in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, then give all its solutions in $\mathbb{R}$. The $\tan^{-1}$ key of the calculator gives $\alpha$.
   b. A road has a slope of ~10~%: it rises by ~10~ m for every ~100~ m travelled horizontally. What angle does it make with the horizontal, in radians and then in degrees?
3. **The lighthouse.** A lighthouse is ~100~ m from a long straight wall. Its beam rotates at a constant rate and makes one turn in ~12~ s. At time ~t=0~, it lights the point of the wall closest to the lighthouse. We study the spot of light on the wall for $0\leqslant t<3$, where ~t~ is in seconds.

   Show that the speed of the spot is exactly four times greater at time ~2~ than at time ~0~. What happens as ~t~ tends to ~3~?
