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

1. Prove that there are always two opposite points on the equator with the same temperature. You may compare the temperatures at the points located by ~x~ and by $x+\pi$.
2. An example. In this question, we assume that, for every ~x~ in $[0\,;2\pi]$:

   $$T(x)=26+3\cos(x)+2\sin(2x)$$

   We accept that the cosine and sine functions are continuous on $\mathbb{R}$, so that ~T~ is continuous. Find all the pairs of opposite points with the same temperature. For another function ~T~, can there be several pairs?

3. Show with an example that the result of question 1) can be false if ~T~ is not continuous.
4. Once again, ~T~ is any continuous function with $T(0)=T(2\pi)$. We extend ~T~ to all real numbers by setting $T(x+2\pi)=T(x)$ for every real number ~x~, and we accept that the function obtained is continuous on $\mathbb{R}$. Prove that there are two points on the equator, a quarter turn apart, with the same temperature. You may calculate the sum of the four temperature differences met when going round the equator by quarter turns.
