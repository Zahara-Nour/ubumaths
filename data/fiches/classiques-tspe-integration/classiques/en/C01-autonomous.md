In the 3rd century BC, Archimedes finds the area between a parabola and one of its chords without any integral: he compares it with the area of a triangle. The parabola has equation $y=x^2$. The points ~A~ and ~B~ of the parabola have ~x~-coordinates ~a~ and ~b~, with ~a<b~. The figure shows the case where ~a=-1~ and ~b=2~.

```courbe
x: -3 ; 3
y: -1 ; 6
grille: 1 ; 1
f(x) = x^2   bleu
g(x) = x+2   orange
aire: f ; g ; -1 ; 2
points: A(-1 ; 1), B(2 ; 4), C(0.5 ; 0.25)
taille: moyenne
description: The parabola with equation y = x² and the line (AB), where A(-1 ; 1) and B(2 ; 4) are on the parabola. The region between the chord [AB] and the parabola is shaded. C is the point of the parabola with x-coordinate 1/2.
```

1. Calculate, in terms of ~a~ and ~b~, the area between the chord $[AB]$ and the parabola.
2. Let ~C~ be the point of the parabola with ~x~-coordinate $\dfrac{a+b}{2}$. Prove Archimedes' theorem: the area in question 1) is $\dfrac{4}{3}$ of the area of triangle ~ABC~.
3. Here is Archimedes' method. The chords $[AC]$ and $[CB]$ enclose two new regions with the parabola. In each of them, we place a triangle in the same way: its third vertex is the point of the parabola whose ~x~-coordinate is at the midpoint. This is step 1. We start again with the four new chords, and so on. Let ~T~ be the area of triangle ~ABC~.
   a. Express in terms of ~n~ and ~T~ the total area $S_n$ of the triangles, including the first one, after ~n~ steps.
   b. Do the triangles fill the whole region in the long run?
