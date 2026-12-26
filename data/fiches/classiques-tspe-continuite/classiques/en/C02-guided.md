The equator is a circle. Each of its points is located by an angle ~x~ in radians, with $x\in[0\,;2\pi]$. At a fixed moment, let ~T(x)~ be the temperature, in degrees Celsius, at the point located by ~x~. The angles ~0~ and $2\pi$ locate the same point, so $T(0)=T(2\pi)$. We assume that the function ~T~ is continuous on $[0\,;2\pi]$. Are there two diametrically opposite points where the temperature is exactly the same?

```figure
fenetre: -1.6 ; 1.6 ; -1.25 ; 1.25
taille: moyenne
description: The equator, seen as a circle with centre O. The point located by 0 is on the right. The point located by the angle x and the diametrically opposite point, located by x + π, are at the two ends of a diameter.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
Z = point(1, 0, etiquette="aucune")
X = point(0.7660, 0.6428, etiquette="aucune", couleur="orange")
Y = point(-0.7660, -0.6428, etiquette="aucune", couleur="orange")
segment(O, Z, couleur="noir", trait="tirets")
segment(X, Y, couleur="orange")
arc(O, rayon=0.3, debut=0, fin=40, couleur="noir")
texte(0.42, 0.15, "x")
texte(1.13, 0, "0")
texte(0.90, 0.75, "x")
texte(-1.05, -0.75, "x + π")
```

1. Set up an equation. For every ~x~ in $[0\,;\pi]$, let $g(x)=T(x+\pi)-T(x)$.
   a. What does the equality ~g(x)=0~ mean? Explain why ~g~ is continuous on $[0\,;\pi]$.
   b. Express ~g(0)~ and $g(\pi)$ in terms of ~T(0)~ and $T(\pi)$. Deduce that $g(\pi)=-g(0)$.
   c. Prove that there are always two opposite points on the equator with the same temperature.
2. An example. In this question, we assume that, for every ~x~ in $[0\,;2\pi]$:

   $$T(x)=26+3\cos(x)+2\sin(2x)$$

   We accept that the cosine and sine functions are continuous on $\mathbb{R}$, so that ~T~ is continuous.
   a. Show that, for every ~x~ in $[0\,;\pi]$, $g(x)=-6\cos(x)$.
   b. Find all the pairs of opposite points with the same temperature, and give this temperature.
   c. For another function ~T~, can there be several pairs? Give an example.
3. The role of continuity. In this question, we assume that ~T(x)=20~ if $0\leqslant x<\pi$, that ~T(x)=30~ if $\pi\leqslant x<2\pi$, and that $T(2\pi)=20$.
   a. At which real number in $]0\,;2\pi[$ is the function ~T~ not continuous? Justify your answer.
   b. Calculate ~g(x)~ for $0\leqslant x<\pi$, then $g(\pi)$. Are there two opposite points with the same temperature? Why does this not contradict question 1) c)?
4. A quarter turn. Once again, ~T~ is any continuous function with $T(0)=T(2\pi)$. We extend ~T~ to all real numbers by setting $T(x+2\pi)=T(x)$ for every real number ~x~, and we accept that the function obtained is continuous on $\mathbb{R}$. For every real number ~x~, let $q(x)=T\left(x+\dfrac{\pi}{2}\right)-T(x)$.
   a. Why is it natural to set $T(x+2\pi)=T(x)$?
   b. Show that $q(0)+q\left(\dfrac{\pi}{2}\right)+q(\pi)+q\left(\dfrac{3\pi}{2}\right)=0$.
   c. Can these four numbers all be strictly positive? All strictly negative?
   d. Prove that there are two points on the equator, a quarter turn apart, with the same temperature.
