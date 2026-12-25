A river has two parallel banks, ~40~ m apart. Everywhere, the stream flows at ~0.6~ m/s. We start from a point $O$ and want to swim across. In still water, we swim at ~1~ m/s.

This model is very simplified: a real river is dangerous, do not try this.

We choose an orthonormal coordinate system with origin $O$ and unit ~1~ m. The x-axis follows the starting bank, in the direction of the stream. The points of the other bank have y-coordinate ~40~.

```figure
fenetre: -10 ; 50 ; -7 ; 47
taille: moyenne
description: A river seen from above, between two parallel horizontal banks, 40 m apart. The starting point O is on the lower bank. Blue arrows show the stream, flowing to the right.
---
polygone(point(-10, 0, visible=faux), point(50, 0, visible=faux), point(50, 40, visible=faux), point(-10, 40, visible=faux), couleur="cyan", epaisseur=0, remplissage="cyan", opacite_fond=0.15)
segment(point(-10, 0, visible=faux), point(50, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(-10, 40, visible=faux), point(50, 40, visible=faux), couleur="noir", epaisseur=2)
vecteur(point(-5, 28, visible=faux), point(4, 28, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(20, 28, visible=faux), point(29, 28, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(8, 12, visible=faux), point(17, 12, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(42, 20, visible=faux), point(42, 39.4, visible=faux), couleur="gris")
vecteur(point(42, 20, visible=faux), point(42, 0.6, visible=faux), couleur="gris")
texte(40.5, 20, "40 m", ancre="droite")
texte(20, 20, "stream", couleur="bleu")
texte(20, -4, "starting bank")
texte(20, 43.5, "other bank")
O = point(0, 0, couleur="noir", etiquette="bas")
```

**The principle.** In one second, two displacements follow one another: swimming gives a displacement $\vec{v}(a\,;b)$, and the stream gives a displacement $\vec{c}(0.6\,;0)$. Seen from the bank, the displacement in one second is therefore the sum $\vec{w}=\vec{v}+\vec{c}$. The speeds, in m/s, are the magnitudes of these vectors. The **heading**, that is the direction in which we swim, is given by $\vec{v}$. Since we swim at ~1~ m/s towards the other bank, two relations hold: ~a^2+b^2=1~ and ~b>0~.

1. We swim straight towards the other bank: $\vec{v}(0\,;1)$.
   a. Construct $\vec{w}$ on a figure, with ~5~ cm for ~1~ m/s. Work out its coordinates, then its magnitude, rounded to the nearest hundredth.
   b. By how much does the y-coordinate increase each second? Deduce how long the crossing takes, then the coordinates of the arrival point. How many metres have we drifted?
   c. Work out the distance travelled relative to the bank, rounded to the nearest tenth.
2. We want to arrive directly opposite $O$.
   a. What must the x-coordinate of $\vec{w}$ be? Deduce ~a~, then ~b~. Construct $\vec{w}$.
   b. Work out how long the crossing takes.
   c. What is the angle between the heading and the perpendicular to the bank? Round to the nearest degree.
3. We swim with any heading $\vec{v}(a\,;b)$.
   a. Show that the crossing takes $\dfrac{40}{b}$ seconds.
   b. Show that ~b<=1~. Which heading gives the fastest crossing? Is the shortest path the fastest one?
4. After a storm, the stream is stronger: $\vec{c}(1.25\,;0)$. We still swim at ~1~ m/s.
   a. Show that it is impossible to arrive directly opposite $O$.
   b. Let ~d~ be the drift, that is the x-coordinate of the arrival point, in metres. Show that $d=\dfrac{40(a+1.25)}{b}$.
   c. Work out ~d~ for the headings $(0\,;1)$, $(-0.6\,;0.8)$, $(-0.8\,;0.6)$ and $(-0.96\,;0.28)$. Which one gives the smallest drift?
5. We keep the stream of ~1.25~ m/s. We want to show that no heading does better than ~30~ m.
   a. Expand ~(0.75b-a)^2+(0.75a+b)^2~. Using ~a^2+b^2=1~, show that this sum is always equal to ~1.5625~, that is ~1.25^2~.
   b. Deduce that ~(0.75b-a)^2<=1.25^2~, then that ~0.75b-a<=1.25~.
   c. Deduce that ~a+1.25>=0.75b~, then that ~d>=30~. Conclude.
