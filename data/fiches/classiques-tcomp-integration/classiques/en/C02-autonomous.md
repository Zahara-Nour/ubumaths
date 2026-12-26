How can we calculate $\pi$ using only additions, multiplications and square roots? We find the area of a quarter of a disc, with rectangles, then with something better than rectangles.

Let $f$ be the function defined on $[0\,;1]$ by $f(x)=\sqrt{1-x^2}$. We accept that $f$ is continuous. The axes are orthonormal, with origin $O$.

1. Rectangles. We cut $[0\,;1]$ into $n$ intervals of equal width. Let $s_n$ be the total area of the rectangles under the curve and $S_n$ that of the rectangles that go above it. The figure shows the case $n=5$.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: A quarter circle with centre O, from the point with coordinates 0 and 1 to the point with coordinates 1 and 0. The interval from 0 to 1 is cut into five equal parts. On each part, a blue rectangle goes above the curve and an orange rectangle stays below it. The last orange rectangle has height zero.
   ---
   pour i de 0 a 4:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - a^2)), visible=faux), point(5*a, 5*(sqrt(1 - a^2)), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
   pour i de 0 a 3:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - b^2)), visible=faux), point(5*a, 5*(sqrt(1 - b^2)), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   arc(point(0, 0, visible=faux), rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(5.7, 0, visible=faux), couleur="gris")
   vecteur(point(0, 0, visible=faux), point(0, 5.7, visible=faux), couleur="gris")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   a. Show that $\displaystyle\int_0^1 f(x)\,\mathrm{d}x=\dfrac{\pi}{4}$. Without calculating a derivative, explain why $f$ is decreasing.
   b. Show that $4s_n\leqslant\pi\leqslant4S_n$, then express in terms of $n$ the gap between these two bounds. Which value of $n$ is needed for a gap of $10^{-6}$?
   c. Write a Python function that returns these two bounds. Run it for $n=10$, $n=100$ and $n=1\,000$.
2. Trapezia. On each interval, we replace the arc with its chord, that is, the segment joining its two ends. Let $T_n$ be the total area obtained. Express $T_n$ in terms of $s_n$ and $S_n$. Is the number $4T_n$ smaller or greater than $\pi$? Calculate it for $n=1\,000$. Near which edge are the chords furthest from the arc?
3. Newton's idea: avoiding this edge. Let $J=\displaystyle\int_0^{\frac{1}{2}} f(x)\,\mathrm{d}x$. The point $H$ has coordinates $\left(\dfrac{1}{2}\,;0\right)$ and $P$ is the point of the arc with $x$-coordinate $\dfrac{1}{2}$.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: A quarter circle with centre O. The point H is on the x-axis, with x-coordinate 1/2. The point P is on the arc, directly above H. The triangle OHP is blue. The sector of the disc between the y-axis and the segment OP is orange.
   ---
   C = point(0, 0, visible=faux)
   H = point(2.5, 0, visible=faux)
   P = point(2.5, 4.3301, visible=faux)
   B = point(0, 5, visible=faux)
   c = arc(C, rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   zone(C, P, c, B, remplissage="orange", opacite_fond=0.4)
   polygone(C, H, P, couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   vecteur(C, point(5.7, 0, visible=faux), couleur="gris")
   vecteur(C, point(0, 5.7, visible=faux), couleur="gris")
   texte(2.5, -0.35, "H")
   texte(2.75, 4.65, "P")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   Show that $\pi=12J-\dfrac{3\sqrt{3}}{2}$. If we find bounds for $J$ with $n$ rectangles on $\left[0\,;\dfrac{1}{2}\right]$, what is the gap between the two bounds obtained for $\pi$? What do we gain compared with question 1)?
4. Chords and tangents. We cut $\left[0\,;\dfrac{1}{2}\right]$ into $n$ intervals of equal width. With the chords, we obtain trapezia, with total area $U_n$. With the tangents, we do this: on each interval, we replace the arc with the tangent to the curve at the point whose $x$-coordinate $m$ is the midpoint of the interval. Let $M_n$ be the total area under these tangents. We accept that the arc lies below its tangents.
   a. Show that, on an interval with midpoint $m$, the area under the tangent is $\dfrac{1}{2n}\times f(m)$. Deduce two bounds for $\pi$ using $U_n$ and $M_n$.
   b. Program these two bounds and run the program for $n=100$. What is the value of $\pi$ rounded to four decimal places? How many rectangles would be needed in question 1) to obtain the same gap?
