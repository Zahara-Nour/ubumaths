A taut belt goes around two pulleys with centres ~O~ and $O'$ and radii ~25~ cm and ~5~ cm, where $OO'=40$ cm. The upper strand touches the pulleys at ~T~ and $T'$. The line $(TT')$ is a tangent to both circles, so it is perpendicular to the radii $[OT]$ and $[O'T']$. Let ~H~ be the foot of the perpendicular from $O'$ to ~(OT)~. The figure is symmetrical about the line $(OO')$.

```figure
fenetre: -2.8 ; 5.2 ; -2.7 ; 2.8
taille: moyenne
description: Two pulleys, a large one with centre O and a small one with centre O′, joined by a taut belt. The upper strand touches the large pulley at T and the small one at T′. H is on the radius [OT], and (O′H) is perpendicular to (OT).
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
H = point(1, 1.732, etiquette="gauche")
segment(H, O2, couleur="bleu", trait="tirets")
angle(O, H, O2, marque="carre", couleur="bleu", arcRadiusPx=12)
```

1. The upper strand.
   a. Show that $HTT'O'$ is a rectangle. Deduce that ~OH=20~ cm.
   b. Calculate $\cos\widehat{HOO'}$. Deduce the size of the angle $\widehat{HOO'}$ in radians.
   c. Calculate the exact value of $TT'$.
2. The length of the belt.
   a. On the large pulley, the belt follows an arc of a circle. What is its angle at the centre, in radians? Calculate the length of this arc.
   b. Explain why the lines ~(OT)~ and $(O'T')$ are parallel. Deduce the angle at the centre, then the length, of the arc followed by the belt on the small pulley.
   c. Calculate the total length of the belt: exact value, then rounded to the nearest millimetre.
3. The belt does not slip. The large pulley makes one turn per second.
   a. How far does a point of the belt move in one second?
   b. How many turns per second does the small pulley make? Give its speed of rotation in radians per second.
4. The pulleys are moved apart: $OO'=60$ cm. The belt is also crossed: the pulleys then turn in opposite directions. The parallel to $(TT')$ through $O'$ meets the line ~(OT)~ at ~K~.

   ```figure
   fenetre: -2.8 ; 7.2 ; -2.7 ; 3.2
   taille: grande
   description: The same pulleys, further apart, with a crossed belt: the strand from T, at the top of the large pulley, arrives at T′, at the bottom of the small one, after crossing (OO′). The parallel to (TT′) through O′ meets the line (OT) at K, outside the pulley.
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
   K = point(1.5, 2.598, etiquette="haut")
   segment(T, K, couleur="bleu", trait="tirets")
   segment(K, O2, couleur="bleu", trait="tirets")
   ```

   a. Show that ~OK=30~ cm, then that $\widehat{KOO'}=\dfrac{\pi}{3}$.
   b. Calculate the exact value of $TT'$.
   c. Show that, on each pulley, the belt follows an arc with angle $\dfrac{4\pi}{3}$ at the centre. Deduce the total length of the belt.
5. The pulleys are replaced with two pulleys of radii ~20~ cm and ~10~ cm, still with $OO'=60$ cm. Does the crossed belt need to be changed?
