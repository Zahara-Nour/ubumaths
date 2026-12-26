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

1. Express $MH^2$ in terms of ~h~, in kilometres. Work out $MH$ to two decimal places for an eye at a height of ~2~ m. Which term can be ignored? Let ~x~ be the height of the eye in **metres**. Deduce that the distance to the horizon, in km, is close to $D(x)=3.57\sqrt{x}$.
2. Draw the graph of ~D~ on $[0\,;100]$. How high must you climb for the horizon to be ~50~ km away? At least ~20~ km away? And to see twice as far?
3. The lamp of a lighthouse is ~64~ m above the sea. A sailor's eye is ~4~ m above the sea. At the limit of visibility, the segment joining the lamp to the eye touches the sea at a single point. Work out the distance between the lamp and the eye at this limit. Someone suggests ~D(64+4)~: are they right?
4. A plane flies at an altitude of ~10~ km. A space station is at an altitude of ~400~ km. For each one, compare ~D(x)~ with the exact value of $MH$, to the nearest kilometre. When is the model good?
