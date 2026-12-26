In the 3rd century BC, Eratosthenes calculates the circumference of the Earth. At noon on the day of the summer solstice, the Sun is directly overhead at Syene. At the same moment, in Alexandria, its rays make with the vertical an angle $\alpha$ equal to $\dfrac{1}{50}$ of a full turn. Assume that the rays of sunlight are parallel, that the Earth is a sphere with centre ~O~ and radius ~R~, and that Syene ~S~ and Alexandria ~A~ are on the same meridian, ~5000~ stadia apart. In the figure, the angle $\alpha$ is exaggerated.

Source: Cleomedes, On the Circular Motions of the Celestial Bodies, Book I, which reports Eratosthenes' method.

```figure
fenetre: -5.8 ; 4 ; -0.7 ; 6.8
taille: moyenne
description: Cross-section of part of the Earth, with centre O. The rays of sunlight are parallel; one of them arrives at S along the line (OS). At A, the ray and the extended line (OA) form the angle α.
---
arc(point(0, 0, visible=faux), rayon=4, debut=25, fin=155, couleur="bleu", epaisseur=2)
O = point(0, 0, etiquette="bas")
S = point(0, 4, etiquette="bas-droite")
A = point(-2.294, 3.277, etiquette="aucune")
texte(-2.42, 2.62, "A")
V = point(-3.327, 4.751, visible=faux)
segment(O, V, couleur="noir", trait="tirets")
segment(O, S, couleur="noir", trait="tirets")
R0 = point(-2.294, 6.6, visible=faux)
segment(R0, point(-2.294, 3.277, visible=faux), couleur="orange", epaisseur=2)
F0 = point(-2.294, 5.7, visible=faux)
segment(F0, point(-2.424, 6, visible=faux), couleur="orange")
segment(F0, point(-2.164, 6, visible=faux), couleur="orange")
R1 = point(-1.147, 6.6, visible=faux)
segment(R1, point(-1.147, 3.832, visible=faux), couleur="orange", epaisseur=2)
F1 = point(-1.147, 5.7, visible=faux)
segment(F1, point(-1.277, 6, visible=faux), couleur="orange")
segment(F1, point(-1.017, 6, visible=faux), couleur="orange")
R2 = point(0, 6.6, visible=faux)
segment(R2, point(0, 4, visible=faux), couleur="orange", epaisseur=2)
F2 = point(0, 5.7, visible=faux)
segment(F2, point(-0.13, 6, visible=faux), couleur="orange")
segment(F2, point(0.13, 6, visible=faux), couleur="orange")
R3 = point(1.147, 6.6, visible=faux)
segment(R3, point(1.147, 3.832, visible=faux), couleur="orange", epaisseur=2)
F3 = point(1.147, 5.7, visible=faux)
segment(F3, point(1.017, 6, visible=faux), couleur="orange")
segment(F3, point(1.277, 6, visible=faux), couleur="orange")
angle(R0, A, V, couleur="rouge")
texte(-2.714, 4.627, "α", couleur="rouge")
texte(2.75, 6.2, "sunlight", couleur="orange")
texte(-4.5, 5.2, "vertical at A")
```

1. The angle at the centre.
   a. Give the size of $\alpha$ in degrees, then in radians.
   b. Explain why $\widehat{SOA}=\alpha$.
2. The circumference of the Earth.
   a. Express the length of the arc of the meridian from ~S~ to ~A~ in terms of ~R~. Deduce the exact value of ~R~ in stadia, then round it to the nearest whole number.
   b. Show that the circumference of the Earth is ~250000~ stadia. How can this result be found without calculating ~R~?
   c. Historians still discuss the length of the stadion. Calculate, in kilometres, the circumference and the radius of the Earth with a stadion of ~157.5~ m, then the circumference with a stadion of ~185~ m.
   d. The circumference of the Earth through the poles is about ~40008~ km. In each case, what is the percentage error?

      Source: calculated from the World Geodetic System WGS 84.

3. The angle can be measured with a simple stick. In Alexandria, a vertical stick ~1~ m long casts a ~12.6~ cm shadow on horizontal ground. Find $\alpha$ again in degrees, to the nearest ~0.1~.
4. Around the year 1000, another method, attributed to Al-Biruni, avoids the journey. From the summit ~M~ of a mountain of height ~H~, we look at the horizon: the line of sight touches the Earth at ~T~ and makes an angle $\beta$ with the horizontal. The line ~(MT)~ is a tangent to the circle, so it is perpendicular to the radius $[OT]$.

   Source: Al-Biruni, The Determination of the Coordinates of Cities.

   ```figure
   fenetre: -2.9 ; 4.3 ; -0.7 ; 6
   taille: moyenne
   description: Cross-section of the Earth, not to scale: from the summit M of a mountain of height H, the line of sight touches the Earth at T. The triangle OTM is right-angled at T. The angle β is between the horizontal at M and the line of sight.
   ---
   M1 = point(-0.9, 3.897, visible=faux)
   M2 = point(0.9, 3.897, visible=faux)
   M = point(0, 5.2, etiquette="haut")
   polygone(M1, M, M2, couleur="gris", remplissage="gris", opacite_fond=0.3)
   arc(point(0, 0, visible=faux), rayon=4, debut=25, fin=130, couleur="bleu", epaisseur=2)
   O = point(0, 0, etiquette="bas")
   T = point(2.556, 3.077, etiquette="haut-droite")
   Q = point(3.45, 2.334, visible=faux)
   N = point(3.6, 5.2, visible=faux)
   N1 = point(-1.5, 5.2, visible=faux)
   segment(N1, N, couleur="noir", trait="tirets")
   segment(M, Q, couleur="orange", epaisseur=2)
   segment(O, M, couleur="noir")
   segment(O, T, couleur="noir")
   angle(O, T, M, marque="carre", couleur="noir")
   angle(T, M, N, couleur="rouge")
   texte(1.25, 4.72, "β", couleur="rouge")
   texte(-0.25, 4.45, "H")
   texte(-0.3, 2.2, "R")
   texte(1.578, 1.388, "R")
   texte(2.7, 5.5, "horizontal")
   ```

   a. Explain why $\widehat{MOT}=\beta$.
   b. Express $\cos\beta$ in terms of ~R~ and ~H~, then show that:

      $$R=\dfrac{H\cos\beta}{1-\cos\beta}$$

   c. Imagine a mountain of height ~H=1~ km. Calculate ~R~, to the nearest ~10~ km, for $\beta=1.02^\circ$, then for $\beta=1.01^\circ$ (calculator in degree mode). What is the difficulty with this method?
