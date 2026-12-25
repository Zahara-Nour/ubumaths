A ball with radius ~1~ dm floats on water. What height of the ball is under water?

One cubic decimetre of the material of the ball has a mass of ~d~ kg, with ~d>0~; one cubic decimetre of water has a mass of ~1~ kg. According to **Archimedes' principle**, a floating object displaces a mass of water equal to its own mass. The displaced water takes up the volume of the part of the object which is under water. An object which is too heavy to displace enough water sinks.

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

Let ~h~ be the height, in decimetres, of the part under water, with $h\in[0\,;2]$. The figure shows the ball from the side; the position drawn is not the real one. We accept that, for a ball with radius ~R~ dm, the volume of the part under water is $\dfrac{\pi h^2(3R-h)}{3}$ dm³. Recall that the volume of the whole ball is $\dfrac{4}{3}\pi R^3$ dm³.

1. The ball has a radius of ~1~ dm. Show that, if it floats, then ~h^2(3-h)=4d~. Find, according to ~d~, the number of solutions of this equation in $[0\,;2]$, and interpret the result.
2. The ball is made of pine: ~d=0.6~. Find the height under water, to the nearest millimetre.
3. Let ~f(h)=h^2(3-h)~. Compare ~f(2-h)~ and ~f(h)~. What can be deduced for two balls with radius ~1~ dm, one with mass ~d~ kg per cubic decimetre and the other with mass ~1-d~ kg per cubic decimetre, with ~0<d<1~? Give the height under water of a ball for which ~d=0.4~.
4. The ball now has a radius of ~R~ dm. Show that the proportion of the height which is under water does not depend on ~R~. You may let ~h=xR~. What height of a pine ball with a radius of ~50~ cm is under water, to the nearest centimetre?
