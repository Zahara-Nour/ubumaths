How far away is the horizon when you look out to sea? We treat the Earth as a ball with centre ~O~ and radius $R=6\,371$ km. The eye is at the point ~M~, at height ~h~ above the sea. The line of sight touches the sea at ~H~: the distance to the horizon is the length $MH$. We accept that the line $(MH)$ is perpendicular to the radius $[OH]$, and we ignore the effect of the atmosphere. The figure is not to scale: the height is greatly exaggerated.

```figure
fenetre: -5.4 ; 6 ; -0.8 ; 7.2
taille: moyenne
description: The top of a circle with centre O and radius R, which represents the Earth. The point M is above the circle, at height h. The line (MH) touches the circle at H. The angle at H, between (MH) and the radius [OH], is a right angle.
---
O = point(0, 0, etiquette="bas")
M = point(0, 6.5, etiquette="haut")
H = point(3.195, 3.846, etiquette="droite")
arc(O, rayon=5, debut=0, fin=180, couleur="bleu", epaisseur=2)
segment(O, M, couleur="gris", epaisseur=2)
segment(O, H, couleur="gris", epaisseur=2)
segment(H, M, couleur="orange", epaisseur=2)
angle(O, H, M, marque="carre")
texte(-0.45, 2.5, "R")
texte(2.1, 1.7, "R")
texte(-0.45, 5.75, "h")
```

1. An exact calculation. Here, ~h~ is in kilometres.
   a. Express $OM$ in terms of ~h~. Show that $MH^2=12\,742h+h^2$.
   b. On the beach, a person's eye is ~2~ m above the sea. Convert this height to kilometres. Work out $MH$ to two decimal places.
   c. In this calculation, compare $12\,742h$ and ~h^2~. Which term can be ignored?
2. A simple formula. We keep $MH^2\approx12\,742h$. Let ~x~ be the height of the eye in **metres**.
   a. Express ~h~ in terms of ~x~. Show that $MH\approx\sqrt{12.742}\times\sqrt{x}$.
   b. From now on, let $D(x)=3.57\sqrt{x}$ for ~x>=0~: this is the distance to the horizon, in km. Where does the number ~3.57~ come from? Copy and complete the table.

      | $x$ | $1$ | $4$ | $9$ | $25$ | $100$ |
      | --- | --- | --- | --- | --- | --- |
      | $D(x)$ | | | | | |

   c. Draw the graph of ~D~ on $[0\,;100]$.
   d. Express ~D(4x)~ in terms of ~D(x)~. What must you do to see twice as far?
3. Choosing the height.
   a. How high must you climb for the horizon to be ~50~ km away? Round to the nearest metre.
   b. Solve the inequality ~D(x)>=20~. Interpret.
4. The lighthouse. The lamp of a lighthouse is ~64~ m above the sea. A sailor's eye is ~4~ m above the sea. At the limit of visibility, the segment joining the lamp to the eye touches the sea at a single point.
   a. Draw a diagram. Work out the distance between the lamp and the eye at this limit.
   b. Someone suggests working out ~D(64+4)~. Do they get the same result? What false equality have they used?
5. Is the model good? A plane flies at an altitude of ~10~ km. A space station is at an altitude of ~400~ km.
   a. For each one, work out the distance to the horizon with the function ~D~, then with the exact formula of question 1) a). Round to the nearest kilometre.
   b. For the station, what percentage of the exact value is the error?
   c. When is the model good?
