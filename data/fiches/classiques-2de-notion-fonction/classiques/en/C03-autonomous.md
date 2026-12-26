The profile of a skate ramp is the graph of the function ~f~ defined on $[0\,;1]$ by ~f(x)=x^2~. The axes have the same scale and the unit is the metre. The ramp goes from the point $A(0\,;0)$ to the point $B(1\,;1)$. To measure its length, we join points of the curve with line segments: we get a **broken line**. Here is the one that passes through the point ~C~ of the curve, with ~x~-coordinate ~0.5~.

```figure
fenetre: -0.2 ; 1.25 ; -0.18 ; 1.15
axes: oui
graduations: 0.5
taille: moyenne
description: The graph of f, from A to B, and the broken line made of the segments AC and CB. The point C is on the curve, a little above the x-axis.
---
pour i de 0 a 30:
    P[i] = point(i/30, (i/30)^2, visible=faux)
pour i de 0 a 29:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A = point(0, 0, etiquette="haut-gauche")
C = point(0.5, 0.25, etiquette="bas-droite")
B = point(1, 1, etiquette="droite")
segment(A, C, couleur="orange", epaisseur=2)
segment(C, B, couleur="orange", epaisseur=2)
```

We assume that every broken line is shorter than the curve, and that we can get as close as we like to the length of the curve by taking enough segments, all of them short.

1. Work out, to three decimal places, the length ~AB~, the length of the broken line ~ACB~, then that of the broken line with four segments joining the points with ~x~-coordinates ~0~, ~0.25~, ~0.5~, ~0.75~ and ~1~. Explain why the length cannot decrease when we add a point of the curve between two neighbouring points.
2. Find the length of the segment joining the points of the curve with ~x~-coordinates ~x~ and ~x+p~, where ~p>0~. Write a Python function `longueur(a, b, n)` that returns the length of the broken line made of `n` segments, between the points with ~x~-coordinates `a` and `b`, when the ~x~-coordinates of the points are evenly spaced. What does the length of the ramp seem to be, to the nearest millimetre?
3. To check the program, we apply it to the function ~g~ defined on $[0\,;0.5]$ by $g(x)=\sqrt{1-x^2}$. Show that the graph of ~g~ is one twelfth of a circle with radius ~1~. What should we find when we multiply the result of the program by ~6~? Check it.
4. We join ~A~ to ~B~ with a staircase whose steps all have the same width and the same height. Here is the staircase with ~4~ steps (in blue) and the staircase with ~8~ steps (in orange).

   ```figure
   fenetre: -0.15 ; 1.2 ; -0.12 ; 1.12
   taille: moyenne
   description: The segment AB and two staircases going from A to B, one with 4 steps, the other with 8 steps. The steps are horizontal then vertical, below the segment.
   ---
   pour i de 0 a 3:
       segment(point(i/4, i/4, visible=faux), point((i+1)/4, i/4, visible=faux), couleur="bleu", epaisseur=3)
       segment(point((i+1)/4, i/4, visible=faux), point((i+1)/4, (i+1)/4, visible=faux), couleur="bleu", epaisseur=3)
   pour i de 0 a 7:
       segment(point(i/8, i/8, visible=faux), point((i+1)/8, i/8, visible=faux), couleur="orange", epaisseur=2)
       segment(point((i+1)/8, i/8, visible=faux), point((i+1)/8, (i+1)/8, visible=faux), couleur="orange", epaisseur=2)
   A = point(0, 0, etiquette="gauche")
   B = point(1, 1, etiquette="droite")
   segment(A, B, couleur="noir", epaisseur=2)
   ```

   With a million steps, the eye can no longer tell the staircase from the segment $[AB]$. Compare their lengths. Why does the method that works with broken lines fail with the staircase?
