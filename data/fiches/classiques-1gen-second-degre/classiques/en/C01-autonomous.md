In a suspension bridge, the road is called the **deck**. Vertical cables, the **hangers**, attach it to a large main cable, stretched between two towers. The deck is much heavier than the cables and its weight is evenly spread: physicists show that the main cable then has the shape of a parabola.

We study an **imaginary** bridge. Its towers are ~400~ m apart. At the top of the towers, the cable is ~45~ m above the deck. In the middle of the bridge, at its lowest point, it is ~5~ m above the deck. In the figure, heights are stretched.

```figure
fenetre: -23 ; 27 ; -6.2 ; 26
taille: grande
description: A suspension bridge seen from the front. The deck is horizontal. The two towers are 400 m apart. The main cable starts at the top of one tower, 45 m above the deck, comes down to 5 m above the deck in the middle of the bridge, then goes back up to the top of the other tower. Seven vertical hangers join the cable to the deck. The origin O of the axes is on the deck, below the lowest point of the cable.
---
segment(point(-15, 0, visible=faux), point(-15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-10, 0, visible=faux), point(-10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-5, 0, visible=faux), point(-5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(0, 2.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(5, 0, visible=faux), point(5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(10, 0, visible=faux), point(10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(15, 0, visible=faux), point(15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
pour i de -20 a 19:
    segment(point(i, 0.05*i*i+2.5, visible=faux), point(i+1, 0.05*(i+1)*(i+1)+2.5, visible=faux), couleur="bleu", epaisseur=2.5)
segment(point(-20, -2, visible=faux), point(-20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(20, -2, visible=faux), point(20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(-22.5, 0, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, 0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, -0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(0, 2.5, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-20, -3.6, visible=faux), point(20, -3.6, visible=faux), couleur="gris", epaisseur=1)
segment(point(-20, -3.95, visible=faux), point(-20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(20, -3.95, visible=faux), point(20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.4, 0, visible=faux), point(21.4, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 0, visible=faux), point(21.75, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 22.5, visible=faux), point(21.75, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.9, 0, visible=faux), point(0.9, 2.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 0, visible=faux), point(1.25, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 2.5, visible=faux), point(1.25, 2.5, visible=faux), couleur="gris", epaisseur=1)
texte(0, -5, "400 m")
texte(24.4, 11, "45 m")
texte(3, 1.1, "5 m")
texte(-1.1, -1.4, "O")
texte(26, -1.6, "x")
texte(-1.4, 24.5, "y")
```

To describe the cable with a function, we choose axes: those shown in the figure. The origin $O$ is on the deck, below the lowest point of the cable. The horizontal axis runs along the deck. We write ~f(x)~ for the height of the cable above the deck, in metres, at the x-coordinate ~x~, with ~x~ in $[-200\,;200]$.

1. Express ~f(x)~ in terms of ~x~. Draw up the variation table of ~f~.
2. There is a hanger every ~50~ m, from ~x=-150~ to ~x=150~. Work out the total length of the ~7~ hangers.
3. Floodlights are fixed on the cable, ~30~ m above the deck. How far, horizontally, is each floodlight from the nearest tower? Round to the nearest ~1~ m.
4. An engineer prefers to measure distances from the left-hand tower. For her, ~x~ is the distance from this tower, in metres, with ~x~ in $[0\,;400]$. The height of the cable is then ~g(x)=0.001x^2-0.4x+45~. Using this function, find the lowest point of the cable again by calculation. You may start by solving the equation ~g(x)=45~.
