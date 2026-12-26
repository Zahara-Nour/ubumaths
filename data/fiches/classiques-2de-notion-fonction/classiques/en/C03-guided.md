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

1. First measurements.
   a. Work out ~AB~. Give the exact value, then round it to three decimal places.
   b. Work out the length of the broken line ~ACB~, to three decimal places.
   c. We now take four segments, joining the points of the curve with ~x~-coordinates ~0~, ~0.25~, ~0.5~, ~0.75~ and ~1~. Work out the ~y~-coordinates of these points, then the length of the broken line, to three decimal places.
2. Why add points?
   a. We add a point of the curve between two neighbouring points of a broken line. Explain why the total length cannot decrease.
   b. We assume that every broken line is shorter than the curve, and that we can get as close as we like to the length of the curve by taking enough segments, all of them short. What can we say about the length of the ramp after question 1)?
3. The general case. We join with a segment two points of the curve, with ~x~-coordinates ~x~ and ~x+p~, where ~p>0~.
   a. Show that the length of this segment is $\sqrt{p^2+(f(x+p)-f(x))^2}$.
   b. Is this formula still true if the curve goes down between these two points?
4. A program. The function `longueur(a, b, n)` must return the length of the broken line made of `n` segments, between the points with ~x~-coordinates `a` and `b`. The ~x~-coordinates of the points are evenly spaced.

   ```python
   from math import sqrt

   def f(x):
       return x**2

   def longueur(a, b, n):
       p = (b - a) / n
       total = 0
       for k in range(n):
           x = a + k * p
           d = ......
           total = total + ......
       return total
   ```

   a. What does the variable `p` represent? What is the value of `x` the first time round the loop? And the last time?
   b. Fill in the dots.
   c. Run `longueur(0, 1, n)` for `n` equal to ~1~, ~10~, ~100~, ~1000~ and ~10000~. What does the length of the ramp seem to be, to the nearest millimetre?
5. A check on a known curve. Let ~g~ be the function defined on $[0\,;0.5]$ by $g(x)=\sqrt{1-x^2}$, and let ~O~ be the origin.
   a. Let ~M~ be the point on the graph of ~g~ with ~x~-coordinate ~x~. Show that ~OM=1~. On which well-known curve does the graph of ~g~ lie?
   b. Let ~J~ and ~K~ be the points of the graph with ~x~-coordinates ~0~ and ~0.5~. Show that the angle $\widehat{JOK}$ is ~30~°. Deduce that the length of the graph of ~g~ is $\dfrac{\pi}{6}$.
   c. In the program, we replace ~f~ with ~g~. Multiply `longueur(0, 0.5, n)` by ~6~, for `n` equal to ~1~, ~10~, ~100~ and ~1000~. Does the program seem to be correct?
6. The staircase trap. We join ~A~ to ~B~ with a staircase whose steps all have the same width and the same height. Here is the staircase with ~4~ steps (in blue) and the staircase with ~8~ steps (in orange).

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

   a. Work out the total length of the staircase with ~4~ steps, then that of a staircase with ~n~ steps.
   b. With a million steps, the eye can no longer tell the staircase from the segment $[AB]$. Do they have almost the same length?
   c. What is the difference between the staircase and the broken lines of questions 1) to 5)?
