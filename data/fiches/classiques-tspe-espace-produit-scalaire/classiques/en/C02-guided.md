The Earth is treated as a sphere with centre ~O~ and radius $R=6\,371$ km. In an orthonormal coordinate system $(O\,;\vec{i},\vec{j},\vec{k})$, the vector $\vec{k}$ points towards the North Pole and $\vec{i}$ towards the point of the equator with longitude $0°$. The point with latitude ~L~ (positive to the north) and longitude $\ell$ (positive to the east) is:

$$M(R\cos L\cos\ell\,;R\cos L\sin\ell\,;R\sin L)$$

We accept that the shortest path between two points ~A~ and ~B~ of the sphere is the arc of the **great circle**, the circle with centre ~O~ that passes through ~A~ and ~B~. Its length is $R\theta$, where $\theta$ is the angle $\widehat{AOB}$ in radians.

In the figure, ~A~ and ~B~ have the same latitude. The great circle arc is orange, their parallel (circle of latitude) is blue.

```figure
fenetre: -3.3 ; 3.3 ; -3.2 ; 3.8
taille: moyenne
description: The Earth seen as a sphere with centre O, with the equator and a parallel. Two points A and B of this parallel are also joined by a great circle arc. The angle AOB is marked theta.
---
O = point(0, 0, etiquette="bas")
A = point(-1.5, 1.48, etiquette="bas-gauche")
B = point(1.5, 1.48, etiquette="bas-droite")
cercle(O, rayon=3, couleur="noir", epaisseur=1)
segment(point(0, -1.026, visible=faux), point(0.521, -1.01, visible=faux), couleur="gris", epaisseur=2)
segment(point(0.521, -1.01, visible=faux), point(1.026, -0.964, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.026, -0.964, visible=faux), point(1.5, -0.889, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.5, -0.889, visible=faux), point(1.928, -0.786, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.928, -0.786, visible=faux), point(2.298, -0.66, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.298, -0.66, visible=faux), point(2.598, -0.513, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.598, -0.513, visible=faux), point(2.819, -0.351, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.819, -0.351, visible=faux), point(2.954, -0.178, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.954, -0.178, visible=faux), point(3, 0, visible=faux), couleur="gris", epaisseur=2)
segment(point(3, 0, visible=faux), point(2.986, 0.098, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.954, 0.178, visible=faux), point(2.891, 0.274, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.819, 0.351, visible=faux), point(2.708, 0.442, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.598, 0.513, visible=faux), point(2.442, 0.596, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.298, 0.66, visible=faux), point(2.103, 0.732, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.928, 0.786, visible=faux), point(1.699, 0.846, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.5, 0.889, visible=faux), point(1.244, 0.934, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.026, 0.964, visible=faux), point(0.751, 0.993, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.521, 1.01, visible=faux), point(0.235, 1.023, visible=faux), couleur="gris", epaisseur=1)
segment(point(0, 1.026, visible=faux), point(-0.288, 1.021, visible=faux), couleur="gris", epaisseur=1)
segment(point(-0.521, 1.01, visible=faux), point(-0.802, 0.989, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.026, 0.964, visible=faux), point(-1.292, 0.926, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.5, 0.889, visible=faux), point(-1.742, 0.835, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.928, 0.786, visible=faux), point(-2.14, 0.719, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.298, 0.66, visible=faux), point(-2.472, 0.581, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.598, 0.513, visible=faux), point(-2.73, 0.426, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.819, 0.351, visible=faux), point(-2.904, 0.257, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.954, 0.178, visible=faux), point(-2.991, 0.081, visible=faux), couleur="gris", epaisseur=1)
segment(point(-3, 0, visible=faux), point(-2.954, -0.178, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.954, -0.178, visible=faux), point(-2.819, -0.351, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.819, -0.351, visible=faux), point(-2.598, -0.513, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.598, -0.513, visible=faux), point(-2.298, -0.66, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.298, -0.66, visible=faux), point(-1.928, -0.786, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.928, -0.786, visible=faux), point(-1.5, -0.889, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.5, -0.889, visible=faux), point(-1.026, -0.964, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.026, -0.964, visible=faux), point(-0.521, -1.01, visible=faux), couleur="gris", epaisseur=2)
segment(point(-0.521, -1.01, visible=faux), point(0, -1.026, visible=faux), couleur="gris", epaisseur=2)
segment(point(0, 1.268, visible=faux), point(0.441, 1.284, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.441, 1.284, visible=faux), point(0.863, 1.331, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.863, 1.331, visible=faux), point(1.247, 1.406, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.247, 1.406, visible=faux), point(1.576, 1.508, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.576, 1.508, visible=faux), point(1.837, 1.631, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.837, 1.631, visible=faux), point(2.017, 1.769, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.017, 1.769, visible=faux), point(2.11, 1.918, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.11, 1.918, visible=faux), point(2.11, 2.069, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.11, 2.069, visible=faux), point(2.017, 2.218, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.017, 2.218, visible=faux), point(1.929, 2.295, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.837, 2.356, visible=faux), point(1.703, 2.426, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.576, 2.479, visible=faux), point(1.403, 2.538, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.247, 2.58, visible=faux), point(1.041, 2.625, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0.863, 2.656, visible=faux), point(0.634, 2.686, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0.441, 2.703, visible=faux), point(0.2, 2.716, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0, 2.719, visible=faux), point(-0.244, 2.714, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-0.441, 2.703, visible=faux), point(-0.677, 2.681, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-0.863, 2.656, visible=faux), point(-1.08, 2.618, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.247, 2.58, visible=faux), point(-1.436, 2.527, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.576, 2.479, visible=faux), point(-1.729, 2.414, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.837, 2.356, visible=faux), point(-1.947, 2.282, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-2.017, 2.218, visible=faux), point(-2.11, 2.069, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.11, 2.069, visible=faux), point(-2.11, 1.918, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.11, 1.918, visible=faux), point(-2.017, 1.769, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.017, 1.769, visible=faux), point(-1.837, 1.631, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.837, 1.631, visible=faux), point(-1.576, 1.508, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.576, 1.508, visible=faux), point(-1.247, 1.406, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.247, 1.406, visible=faux), point(-0.863, 1.331, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-0.863, 1.331, visible=faux), point(-0.441, 1.284, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-0.441, 1.284, visible=faux), point(0, 1.268, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.5, 1.48, visible=faux), point(-1.268, 1.549, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.268, 1.549, visible=faux), point(-1.026, 1.606, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.026, 1.606, visible=faux), point(-0.776, 1.651, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.776, 1.651, visible=faux), point(-0.521, 1.683, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.521, 1.683, visible=faux), point(-0.261, 1.703, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.261, 1.703, visible=faux), point(0, 1.709, visible=faux), couleur="orange", epaisseur=3)
segment(point(0, 1.709, visible=faux), point(0.261, 1.703, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.261, 1.703, visible=faux), point(0.521, 1.683, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.521, 1.683, visible=faux), point(0.776, 1.651, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.776, 1.651, visible=faux), point(1.026, 1.606, visible=faux), couleur="orange", epaisseur=3)
segment(point(1.026, 1.606, visible=faux), point(1.268, 1.549, visible=faux), couleur="orange", epaisseur=3)
segment(point(1.268, 1.549, visible=faux), point(1.5, 1.48, visible=faux), couleur="orange", epaisseur=3)
segment(O, A, couleur="noir", trait="tirets")
segment(O, B, couleur="noir", trait="tirets")
angle(B, O, A, couleur="noir")
texte(0, 0.74, "θ")
point(0, 2.819)
texte(0, 3.2, "North Pole", ancre="bas")
texte(0, -1.2, "equator", ancre="haut")
```

1. Establish the distance formula.
   a. Check that ~OM=R~.
   b. The point ~A~ has latitude ~L~ and longitude $\ell$, the point ~B~ has latitude $L'$ and longitude $\ell'$. Using $\overrightarrow{OA}\cdot\overrightarrow{OB}$, show that:

      $$\cos\theta=\sin L\sin L'+\cos L\cos L'\cos(\ell-\ell')$$

2. Paris is at latitude $48.85°$ N and longitude $2.35°$ E; New York is at $40.71°$ N and $74.01°$ W.
   a. Calculate $\cos\theta$ to four decimal places, then $\theta$ in degrees, to two decimal places.
   b. Calculate the distance from Paris to New York, to the nearest kilometre, then the flight time at ~900~ km/h.
3. Imagine a straight tunnel from Paris to New York.
   a. Show that its length is $2R\sin\left(\dfrac{\theta}{2}\right)$. How many kilometres would it save?
   b. How deep would it be at its midpoint?
4. Should we follow the parallel? The points ~A~ and ~B~ are at latitude $45°$ N, at longitudes $0°$ and $90°$ E.
   a. Calculate the length of the path from ~A~ to ~B~ along the parallel.
   b. Calculate the length of the shortest path. Compare.
5. Why do planes head north? We keep the points ~A~ and ~B~ of question 4). Let ~I~ be the midpoint of $[AB]$. The half-line $[OI)$ meets the sphere at ~N~, the midpoint of the great circle arc.
   a. Calculate the norm of $\overrightarrow{OA}+\overrightarrow{OB}$. Deduce the coordinates of ~N~.
   b. Calculate the latitude of ~N~, to the nearest tenth of a degree. Conclude.
