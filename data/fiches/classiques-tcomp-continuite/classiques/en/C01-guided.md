A pine ball with radius ~1~ dm floats on water. What height of the ball is under water?

One cubic decimetre of this wood has a mass of ~0.6~ kg, and one cubic decimetre of water has a mass of ~1~ kg. According to **Archimedes' principle**, a floating object displaces a mass of water equal to its own mass. The displaced water takes up the volume of the part of the object which is under water.

```figure
fenetre: -2.1 ; 2.1 ; -1.95 ; 0.8
taille: petite
description: Side view of a floating ball. The water level is a horizontal line. The height h goes from the lowest point of the ball to the water level.
---
E = polygone(point(-2, 0, visible=faux), point(2, 0, visible=faux), point(2, -1.85, visible=faux), point(-2, -1.85, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.12)
segment(point(-2, 0, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=2)
cercle(point(0, -0.5, visible=faux), 1, couleur="orange", epaisseur=2)
segment(point(0, -1.5, visible=faux), point(1.35, -1.5, visible=faux), couleur="noir", trait="tirets")
segment(point(1.25, 0, visible=faux), point(1.25, -1.5, visible=faux), couleur="noir", epaisseur=2)
texte(1.45, -0.8, "h", couleur="noir")
```

Let ~h~ be the height, in decimetres, of the part under water, with $h\in[0\,;2]$. The figure shows the ball from the side; the position drawn is not the real one. We accept that the volume of the part under water, in cubic decimetres, is:

$$V(h)=\dfrac{\pi h^2(3-h)}{3}$$

1. Set up an equation.
   a. Check this formula for half a ball (~h=1~) and for the whole ball (~h=2~). Recall that the volume of a ball with radius ~r~ is $\dfrac{4}{3}\pi r^3$.
   b. Calculate the exact mass of the ball.
   c. Show that, if the ball floats, then ~h^2(3-h)=2.4~.
2. Only one position. For every ~h~ in $[0\,;2]$, let ~f(h)=h^2(3-h)~.
   a. Study the variations of ~f~ on $[0\,;2]$.
   b. Prove that the equation ~f(h)=2.4~ has a unique solution $\alpha$ in $[0\,;2]$.
   c. Without calculating $\alpha$, say whether more than half of the height of the ball is under water.
3. Measure.
   a. With a calculator, find two decimals ~0.1~ apart, then two decimals ~0.01~ apart, between which $\alpha$ lies.
   b. Calculate ~f(1.135)~. Deduce the height of the ball under water, to the nearest millimetre.
4. Other materials. The ball still has a radius of ~1~ dm, but one cubic decimetre of its material has a mass of ~d~ kg, with ~d>0~.
   a. Show that, if the ball floats, then ~f(h)=4d~.
   b. Find, according to ~d~, the number of solutions of the equation ~f(h)=4d~ in $[0\,;2]$. What does an ebony ball do, for which ~d=1.1~?
   c. Show that ~f(2-h)=4-f(h)~ for every ~h~ in $[0\,;2]$.
   d. Deduce, without a new search, the height under water of a ball for which ~d=0.4~.
5. From the material to the height. For every ~h~ in $[0\,;2]$, let $k(h)=\dfrac{f(h)}{4}$. Here is the curve of ~k~:

   ```courbe
   x: 0 ; 2.2
   y: 0 ; 2.2
   grille: 0.5 ; 0.5
   repere: orthonormé
   k(x) = x^2*(3-x)/4 sur [0 ; 2]   bleu   nom=k
   taille: moyenne
   description: The curve of k in a coordinate system with equal units, for x between 0 and 2. It rises from the point (0 ; 0) to the point (2 ; 1) and passes through the point (1 ; 0.5).
   ```

   a. Explain why ~k~ has an inverse function ~g~, defined on $[0\,;1]$. What does ~g(d)~ represent for the ball?
   b. Give ~g(0)~, ~g(0.5)~ and ~g(1)~.
   c. Copy the curve of ~k~, then draw the curve of ~g~ in the same coordinate system.
   d. For a polystyrene ball, ~d=0.01~. Find two decimals ~0.01~ apart between which ~g(0.01)~ lies. What percentage of the diameter is under water?
6. A ball of any radius. For a ball with radius ~R~ dm, we accept that the volume of the part under water is $\dfrac{\pi h^2(3R-h)}{3}$ dm³. Let ~h=xR~, with $x\in[0\,;2]$.
   a. Show that, if the ball floats, then ~x^2(3-x)=4d~. What can be said about the proportion of the height which is under water?
   b. A pine ball has a radius of ~50~ cm. What height is under water, to the nearest centimetre?
