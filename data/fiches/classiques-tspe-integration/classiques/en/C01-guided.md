In the 3rd century BC, Archimedes finds the area between a parabola and one of its chords without any integral: he compares it with the area of a triangle. Let us recover his result with an integral, then with his method. In questions 1) to 4), the parabola has equation $y=x^2$. Areas are in square units.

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

1. An example. In the figure, ~A~ and ~B~ are the points of the parabola with ~x~-coordinates ~-1~ and ~2~.
   a. Show that the line $(AB)$ has equation $y=x+2$, and that it is above the parabola on $[-1\,;2]$.
   b. Calculate the area of the shaded region, between the chord $[AB]$ and the parabola.
   c. Let ~C~ be the point of the parabola with ~x~-coordinate $\dfrac{1}{2}$. The vertical line through ~C~ meets $[AB]$ at ~D~. Calculate ~CD~, then the area of triangle ~ABC~, cut in two by $[CD]$. Calculate the quotient of the two areas.
2. The general case. The points ~A~ and ~B~ of the parabola now have ~x~-coordinates ~a~ and ~b~, with ~a<b~.
   a. Show that the line $(AB)$ has equation $y=(a+b)x-ab$, then that, for every real number ~x~:

      $$(a+b)x-ab-x^2=(x-a)(b-x)$$

   b. Deduce that the area between the chord $[AB]$ and the parabola is $\dfrac{(b-a)^3}{6}$. You may write $b-x=(b-a)-(x-a)$.
3. Archimedes' theorem. Let ~C~ be the point of the parabola with ~x~-coordinate $c=\dfrac{a+b}{2}$.
   a. Show that the tangent to the parabola at ~C~ is parallel to $(AB)$.
   b. Show that the area of triangle ~ABC~ is $\dfrac{(b-a)^3}{8}$. Conclude: by what number must the area of the triangle be multiplied to obtain the one in question 2) b)?
4. Archimedes' method. Let ~T~ be the area of triangle ~ABC~. The chords $[AC]$ and $[CB]$ enclose two new regions with the parabola. In each of them, we place a triangle in the same way: its third vertex is the point of the parabola whose ~x~-coordinate is at the midpoint. This is step 1. We then start again with the four new chords, and so on.
   a. Show that the two triangles of step 1 have a total area of $\dfrac{T}{4}$.
   b. Deduce the total area $S_n$ of the triangles, including the first one, after ~n~ steps, then the limit of $S_n$.
   c. Show that the area still to be covered after ~n~ steps is $\dfrac{(b-a)^3}{6}\times\dfrac{1}{4^{n+1}}$. What is its limit?
5. The arch of a bridge has the shape of a parabola. In a coordinate system with unit ~1~ m, the horizontal axis represents the ground.
   a. The arch has equation $y=8-0.08x^2$. Check that it is ~8~ m high and ~20~ m wide at ground level. Calculate the area of the opening under the arch: exact value, then to the nearest hundredth.
   b. Another arch has height ~h~ and goes from $x=-r$ to $x=r$, with ~h>0~ and ~r>0~. Its equation is $y=h-\dfrac{h}{r^2}x^2$. Show that the area under the arch is always two thirds of that of the rectangle with the same width and the same height.
