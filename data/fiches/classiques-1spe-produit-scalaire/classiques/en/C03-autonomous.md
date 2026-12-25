A triangle cut out of cardboard balances on the tip of a pencil if the tip is placed at its **centroid**. In a triangle ~ABC~, we look for a point ~G~ such that:

$$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$$

```figure
fenetre: -1.2 ; 8.8 ; -1 ; 6.4
taille: moyenne
description: A triangle ABC of any shape.
---
A = point(2, 5.4, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(7.6, 1, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
```

1. Prove that there is one and only one such point ~G~, then that the three medians of the triangle meet at ~G~. What fraction of the way along each median, starting from the vertex, is this point?
2. Prove that, for any point ~M~ of the plane, $MA^2+MB^2+MC^2=3MG^2+GA^2+GB^2+GC^2$. For which point ~M~ is this sum as small as possible?
3. Prove that:

   $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

   You may expand $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2$.
4. Three villages are at $A(0\,;0)$, $B(6\,;0)$ and $C(0\,;9)$ in a coordinate system with perpendicular axes, where both units are ~1~ km. Where should a relay station ~M~ be placed so that ~MA^2+MB^2+MC^2~ is as small as possible? For which points ~M~ is this sum equal to ~90~? to ~78~? to ~60~?
