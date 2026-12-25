A taut belt goes around two pulleys with centres ~O~ and $O'$ and radii ~25~ cm and ~5~ cm, where $OO'=40$ cm. The upper strand touches the pulleys at ~T~ and $T'$. The line $(TT')$ is a tangent to both circles, so it is perpendicular to the radii $[OT]$ and $[O'T']$. The figure is symmetrical about the line $(OO')$.

```figure
fenetre: -2.8 ; 5.2 ; -2.7 ; 2.8
taille: moyenne
description: Two pulleys, a large one with centre O and a small one with centre O′, joined by a taut belt. The upper strand touches the large pulley at T and the small one at T′.
---
O = point(0, 0, etiquette="gauche")
O2 = point(4, 0, etiquette="aucune")
T = point(1.25, 2.165, etiquette="haut")
T2 = point(4.25, 0.433, etiquette="aucune")
U = point(1.25, -2.165, visible=faux)
U2 = point(4.25, -0.433, visible=faux)
cercle(O, 2.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
cercle(O2, 0.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
segment(T, T2, couleur="orange", epaisseur=3)
segment(U, U2, couleur="orange", epaisseur=3)
arc(O, rayon=2.5, debut=60, fin=300, couleur="orange", epaisseur=3)
arc(O2, rayon=0.5, debut=-60, fin=60, couleur="orange", epaisseur=3)
segment(O, O2, couleur="noir")
segment(O, T, couleur="noir")
segment(O2, T2, couleur="noir")
angle(O, T, T2, marque="carre", couleur="noir", arcRadiusPx=12)
texte(4.84, 0, "O′")
texte(4.5, 0.7, "T′")
```

1. Find the length of the belt: exact value, then rounded to the nearest millimetre. You may use the foot ~H~ of the perpendicular from $O'$ to ~(OT)~.
2. The belt does not slip and the large pulley makes one turn per second. What is the speed of rotation of the small pulley, in turns per second, then in radians per second?
3. The pulleys are moved apart: $OO'=60$ cm. The belt is also crossed: the pulleys then turn in opposite directions. Find the new length of the belt. You may use the parallel to $(TT')$ through $O'$.

   ```figure
   fenetre: -2.8 ; 7.2 ; -2.7 ; 3.2
   taille: grande
   description: The same pulleys, further apart, with a crossed belt: the strand from T, at the top of the large pulley, arrives at T′, at the bottom of the small one, after crossing (OO′).
   ---
   O = point(0, 0, etiquette="gauche")
   O2 = point(6, 0, etiquette="aucune")
   T = point(1.25, 2.165, etiquette="aucune")
   texte(0.75, 1.92, "T")
   T2 = point(5.75, -0.433, etiquette="aucune")
   U = point(1.25, -2.165, visible=faux)
   U2 = point(5.75, 0.433, visible=faux)
   cercle(O, 2.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
   cercle(O2, 0.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
   segment(T, T2, couleur="orange", epaisseur=3)
   segment(U, U2, couleur="orange", epaisseur=3)
   arc(O, rayon=2.5, debut=60, fin=300, couleur="orange", epaisseur=3)
   arc(O2, rayon=0.5, debut=-120, fin=120, couleur="orange", epaisseur=3)
   segment(O, O2, couleur="noir")
   segment(O, T, couleur="noir")
   segment(O2, T2, couleur="noir")
   texte(6.84, 0, "O′")
   texte(5.55, -0.74, "T′")
   ```

4. The pulleys are replaced with two pulleys of radii ~20~ cm and ~10~ cm, still with $OO'=60$ cm. Does the crossed belt need to be changed?
