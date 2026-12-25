A tap with a constant flow rate fills an empty vase. Let ~h(t)~ be the height of the water in the vase, in centimetres, after ~t~ seconds. The graph of the function ~h~ changes with the shape of the vase.

1. A cylindrical vase. Its height is ~20~ cm and the area of its base is ~50~ cm². The flow rate is ~20~ cm³ per second.
   a. Work out the volume of the vase. After how long is it full?
   b. Express ~h(t)~ in terms of ~t~. Give the domain of ~h~ and the type of graph obtained.
   c. The flow rate stays the same, but the base is now twice as large. How does the speed at which the water rises change? Justify.
2. Two cylinders, one on top of the other. The area of the base is ~100~ cm² for the bottom cylinder and ~25~ cm² for the top one. The flow rate is ~50~ cm³ per second. Here is the cross-section of the vase:

   ```figure
   fenetre: -10 ; 15 ; -1 ; 21
   taille: petite
   description: Cross-section of a vase open at the top, made of two cylinders, one on top of the other, each 10 cm high. The bottom one is wider than the top one.
   ---
   segment(point(-5.64, 0, visible=faux), point(5.64, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.64, 0, visible=faux), point(-5.64, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.64, 0, visible=faux), point(5.64, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.64, 10, visible=faux), point(-2.82, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.64, 10, visible=faux), point(2.82, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.82, 10, visible=faux), point(-2.82, 20, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.82, 10, visible=faux), point(2.82, 20, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(7.2, 0, visible=faux), point(7.2, 10, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 0, visible=faux), point(7.6, 0, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 10, visible=faux), point(7.6, 10, visible=faux), couleur="gris", epaisseur=1)
   segment(point(7.2, 10, visible=faux), point(7.2, 20, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 20, visible=faux), point(7.6, 20, visible=faux), couleur="gris", epaisseur=1)
   texte(10.8, 5, "10 cm")
   texte(10.8, 15, "10 cm")
   ```

   a. After how long is the bottom cylinder full? After how long is the vase full?
   b. Express ~h(t)~ in terms of ~t~ on $[0\,;20]$. Then show that ~h(t)=2t-30~ on $[20\,;25]$. Check that both expressions give the same height for ~t=20~.
   c. Draw the graph of ~h~.
   d. Find the value whose image under ~h~ is ~14~. What does it mean for the vase?
   e. At what time is the water halfway up the vase? What percentage of the total filling time does this represent?
3. Four vases, four graphs. Vases A, B, C and D have the same height, ~12~ cm. For each vase, the flow rate is set, and then stays constant, so that the vase is full in ~12~ seconds. Here are the cross-sections of the vases, then the graphs of the four functions, numbered from ~1~ to ~4~ in no particular order.

   ```figure
   fenetre: 0 ; 35 ; -2.8 ; 12.4
   taille: grande
   description: Cross-sections of four vases of the same height, open at the top. A: narrow at the bottom, wide at the top. B: wide at the bottom, narrow at the top. C: wide at the bottom and at the top, narrow in the middle. D: narrow at the bottom and at the top, wide in the middle.
   ---
   segment(point(2.25, 0, visible=faux), point(5.75, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.25, 0, visible=faux), point(0.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.75, 0, visible=faux), point(7.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(4, -1.7, "A")
   segment(point(9.5, 0, visible=faux), point(16.5, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(9.5, 0, visible=faux), point(11.25, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(16.5, 0, visible=faux), point(14.75, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(13, -1.7, "B")
   segment(point(18.5, 0, visible=faux), point(25.5, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(18.5, 0, visible=faux), point(20.25, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(25.5, 0, visible=faux), point(23.75, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(20.25, 6, visible=faux), point(18.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(23.75, 6, visible=faux), point(25.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(22, -1.7, "C")
   segment(point(29.25, 0, visible=faux), point(32.75, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(29.25, 0, visible=faux), point(27.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(32.75, 0, visible=faux), point(34.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(27.5, 6, visible=faux), point(29.25, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(34.5, 6, visible=faux), point(32.75, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(31, -1.7, "D")
   ```

   ```figure
   fenetre: -1.6 ; 13.6 ; -1.6 ; 13.8
   axes: oui
   grille: 2
   graduations: 2
   taille: moyenne
   description: Two graphs going up from the point (0 ; 0) to the point (12 ; 12). Graph 1: gentle slope at first, then steeper and steeper. Graph 2: steep at the beginning and at the end, less steep in the middle.
   ---
   pour i de 0 a 24:
       P[i] = point(96/7*(1 - (1 - i/48)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
   pour i de 0 a 24:
       Q[i] = point(6 + 48/7*(3*((i-12)/24) - 3*((i-12)/24)*abs(((i-12)/24)) + ((i-12)/24)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(Q[i], Q[i+1], couleur="orange", epaisseur=2)
   texte(8.9, 4.2, "graph 1", couleur="bleu")
   texte(2.6, 6.0, "graph 2", couleur="orange")
   texte(12.4, 1, "t (s)")
   texte(1.7, 13.2, "h(t) (cm)")
   ```

   ```figure
   fenetre: -1.6 ; 13.6 ; -1.6 ; 13.8
   axes: oui
   grille: 2
   graduations: 2
   taille: moyenne
   description: Two graphs going up from the point (0 ; 0) to the point (12 ; 12). Graph 3: very steep at first, then less and less steep. Graph 4: gentle slope at the beginning and at the end, very steep in the middle.
   ---
   pour i de 0 a 24:
       P[i] = point(96/7*((1/2 + i/48)^3 - 1/8), i/2, visible=faux)
   pour i de 0 a 23:
       segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
   pour i de 0 a 24:
       Q[i] = point(6 + 48/7*(0.75*((i-12)/24) + 1.5*((i-12)/24)*abs(((i-12)/24)) + ((i-12)/24)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(Q[i], Q[i+1], couleur="orange", epaisseur=2)
   texte(2.6, 7.0, "graph 3", couleur="bleu")
   texte(6.8, 3.0, "graph 4", couleur="orange")
   texte(12.4, 1, "t (s)")
   texte(1.7, 13.2, "h(t) (cm)")
   ```

   a. The same volume of water flows in during each second. Does the water rise faster where the vase is wide, or where it is narrow? How can this be seen on the graph?
   b. Match each graph with a vase. Justify.
   c. Read from the graphs which vases are filled to half their height after ~6~ seconds. Explain this result using the shape of these vases.
4. A cone-shaped glass, with the tip at the bottom. Its height is ~10~ cm and the radius of its rim is ~5~ cm. Let ~V(x)~ be the volume of water in the glass, in cm³, when the height of the water is ~x~ cm.
   a. Draw the cross-section of the glass. Using similar triangles, show that the surface of the water is a disc of radius $\dfrac{x}{2}$.
   b. Deduce that $V(x)=\dfrac{\pi x^3}{12}$ on $[0\,;10]$. Copy and complete the table, rounding to one decimal place.

      | $x$ | $2$ | $4$ | $6$ | $8$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | $V(x)$ | | | | | |

   c. Compare ~V(5)~ and ~V(10)~. Is a glass filled to half its height half full?
   d. We want the water to take up half of the volume of the glass. Show that ~x^3=500~. Using a calculator, find two consecutive numbers with two decimal places between which ~x~ lies. What percentage of the height of the glass is this, roughly?
5. The other way round. Another vase is made of three cylinders, one on top of the other. It is filled at a flow rate of ~30~ cm³ per second. Here is the graph of ~h~:

   ```courbe
   x: 0 ; 11
   y: 0 ; 11
   grille: 1 ; 1
   axes: x = t (s) ; y = h(t) (cm)
   données: (0 ; 0) ; (2 ; 4) ; (8 ; 6) ; (10 ; 10)
   taille: moyenne
   description: Graph made of three line segments joining the points (0 ; 0), (2 ; 4), (8 ; 6) and (10 ; 10).
   ```

   a. Read the height of each cylinder and the time taken to fill it.
   b. Work out the volume of each cylinder, then the area of its base. Sketch a possible cross-section of the vase.
   c. Can the graph for a vase being filled go back down? Can it contain a vertical line segment?
