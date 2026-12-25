The idea is to compare a few simple shapes first, then to show that any piece of land other than the half-disc can be improved.

1.
   a. Let ~x~ be the length, in metres, of the sides perpendicular to the shore, with ~x~ in $[0\,;50]$. The third side is ~100-2x~ metres long. So the area, in m², is $f(x)=x(100-2x)=100x-2x^2$.

      | $x$ | $0$ | $10$ | $20$ | $30$ | $40$ | $50$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $800$ | $1200$ | $1200$ | $800$ | $0$ |

      The values are the same on either side of ~25~, and ~f(25)=1250~. We conjecture that the maximum is ~1250~. We compare:

      $$\begin{align*} 1250-f(x) &= 2x^2-100x+1250 \\ &= 2(x^2-50x+625) \\ &= 2(x-25)^2 \end{align*}$$

      A square is positive or zero, so $1250-f(x)\geqslant0$, that is $f(x)\leqslant1250$. **The maximum area is ~1250~ m², for a rectangle ~25~ m by ~50~ m** whose longer side is parallel to the shore.

   b. The area of the triangle is $\dfrac{MA\times BK}{2}$.

      ```figure
      fenetre: -5.2 ; 5.2 ; -0.9 ; 4.7
      taille: moyenne
      description: The triangle AMB, with A and B on the shore. The line AM is extended with a dashed line to the point K, and BK is perpendicular to AM.
      ---
      A = point(-4, 0, couleur="noir", etiquette="bas")
      B = point(4, 0, couleur="noir", etiquette="bas")
      M = point(0, 3, couleur="noir", etiquette="haut-gauche")
      K = point(1.12, 3.84, couleur="noir", etiquette="haut-droite")
      segment(point(-5, 0, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=3)
      segment(A, M, couleur="noir", epaisseur=3)
      segment(M, B, couleur="noir", epaisseur=3)
      segment(M, K, couleur="noir", trait="tirets")
      segment(B, K, couleur="orange", epaisseur=2)
      angle(M, K, B, marque="carre", couleur="noir")
      ```

      If ~K~ is not at ~M~, the triangle ~BKM~ is right-angled at ~K~. By Pythagoras' theorem, ~MB^2=BK^2+MK^2~, so **~BK^2=MB^2-MK^2~**. If ~K~ is at ~M~, this equality is still true, because ~MK=0~ and ~BK=MB~.

      Since $MK^2\geqslant0$, we have $BK^2\leqslant MB^2$. Lengths are positive, so **$BK\leqslant MB$**.

      So the area is at most $\dfrac{MA\times MB}{2}$. This value is reached when ~BK=MB~. Then ~MK^2=0~: the point ~K~ is at ~M~, and $(BM)$ is perpendicular to $(AM)$. **The area is the largest when the angle ~AMB~ is a right angle, and it is then equal to $\dfrac{MA\times MB}{2}$.**

      For ~MA=MB=50~, the maximum area is $\dfrac{50\times50}{2}=1250$, that is **~1250~ m²**.

   c. Let ~r~ be the radius of the half-disc. The length of the semicircle is $\pi r=100$, so $r=\dfrac{100}{\pi}\approx31.8$ m. The area is:

      $$\dfrac{\pi r^2}{2}=\dfrac{\pi r\times r}{2}=\dfrac{100\times r}{2}$$

      So it is equal to $50r=\dfrac{5000}{\pi}\approx1592$.

      **The half-disc has an area of about ~1592~ m².** The rectangle and the triangle have the same area, ~1250~ m²: this is less. **We conjecture that the half-disc is the best piece of land.** Three examples are not enough to prove it.

2.
   a. We slide ~A~ and ~B~ along the shore to bring the angle ~AMB~ closer to a right angle. The length of the rope does not change, nor do the areas of the two pieces. The lengths ~MA~ and ~MB~ do not change either.

      But the area of the triangle increases: it is the largest when the angle is a right angle. **With the same rope, we get a larger piece of land. So the one we started from was not the best.**

      *Remark.* For some pieces of land, a piece touches the sea before the angle becomes a right angle. A small movement is then enough. Indeed, ~BK^2=MB^2-MK^2~: the closer the angle is to a right angle, the closer ~K~ is to ~M~, and the greater the height ~BK~. So the area increases from the very start of the movement.

   b. In the best piece of land, **the angle ~AMB~ is a right angle for each point ~M~ of the rope**, other than ~A~ and ~B~. Otherwise, we could improve it.

      Now, if a triangle ~AMB~ is right-angled at ~M~, then ~M~ is on the circle with diameter $[AB]$. So all the points of the rope are on this circle, on the same side of the shore. The rope goes from ~A~ to ~B~: it forms the whole semicircle. **So the best piece of land, if it exists, is the half-disc**, with radius $\dfrac{100}{\pi}$ m and area $\dfrac{5000}{\pi}$ m².

      ```figure
      fenetre: -4.2 ; 4.2 ; -0.8 ; 3.8
      taille: petite
      description: A semicircle with diameter AB standing on the shore. The point M is on the semicircle and the angle AMB is a right angle.
      ---
      segment(point(-4, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", epaisseur=3)
      arc(point(3, 0, visible=faux), point(0, 0, visible=faux), point(-3, 0, visible=faux), couleur="noir", epaisseur=3)
      A = point(-3, 0, couleur="noir", etiquette="bas")
      B = point(3, 0, couleur="noir", etiquette="bas")
      M = point(-1.2679, 2.7189, couleur="noir", etiquette="haut")
      segment(A, M, couleur="bleu", epaisseur=2)
      segment(M, B, couleur="bleu", epaisseur=2)
      angle(A, M, B, marque="carre", couleur="bleu")
      ```

3.
   a. Each part is enclosed by ~100~ m of rope and by a piece of the line $(PQ)$. This line plays the role of the shore. So the area of each part is not greater than that of the half-disc, $\dfrac{5000}{\pi}$ m². We add the two parts: **the area of the land can never exceed $\dfrac{10000}{\pi}$ m²**, which is about ~3183~ m².

      ```figure
      fenetre: -4.8 ; 4.8 ; -2.5 ; 2.5
      taille: petite
      description: A piece of land with no dents, enclosed by a rope. The line through P and Q cuts it into two parts, one blue, the other orange.
      ---
      pour i de 0 a 60:
          R[i] = point(3*cos(6*i) + 0.8*sin(6*i), 2*sin(6*i), visible=faux)
      polygone(R[4], R[5], R[6], R[7], R[8], R[9], R[10], R[11], R[12], R[13], R[14], R[15], R[16], R[17], R[18], R[19], R[20], R[21], R[22], R[23], R[24], R[25], R[26], R[27], R[28], R[29], R[30], R[31], R[32], R[33], R[34], couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
      polygone(R[34], R[35], R[36], R[37], R[38], R[39], R[40], R[41], R[42], R[43], R[44], R[45], R[46], R[47], R[48], R[49], R[50], R[51], R[52], R[53], R[54], R[55], R[56], R[57], R[58], R[59], R[60], R[1], R[2], R[3], R[4], couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=1)
      pour i de 0 a 59:
          segment(R[i], R[i+1], couleur="noir", epaisseur=3)
      segment(point(-4.1391, -1.0982, visible=faux), point(4.1391, 1.0982, visible=faux), couleur="gris", epaisseur=2)
      P = point(-3.0660, -0.8135, couleur="noir", etiquette="bas-gauche")
      Q = point(3.0660, 0.8135, couleur="noir", etiquette="haut-droite")
      ```

   b. We think of a disc.

      Let ~r~ be the radius of a disc with perimeter ~200~ m. We have $2\pi r=200$, so $r=\dfrac{100}{\pi}$. Its area is:

      $$\pi r^2=\pi\times\dfrac{100^2}{\pi^2}=\dfrac{10000}{\pi}$$

      **The disc with perimeter ~200~ m has exactly this area.** No piece of land enclosed by this rope does better.

      The square with perimeter ~200~ m has sides of ~50~ m and its area is $50^2=2500$, that is **~2500~ m²**: this is less than the disc.

4.
   a. The argument only shows that no whole number other than ~1~ is the greatest. To conclude that ~1~ is the greatest, we would need to know that a greatest whole number exists. But **there is no greatest whole number**: after ~n~, there is always ~n+1~. **The mistake is to have assumed, without saying so, that a greatest whole number exists.**

   b. We proved that any piece of land other than the half-disc can be improved. In other words: **if a best piece of land exists, it is the half-disc**. But we did not prove that it exists: we could imagine better and better pieces of land, without ever reaching the best one, as with whole numbers.

      **So we would need to know that a best piece of land exists.** This is true: mathematicians proved it at the end of the 19th century, with much harder tools. **Here, we accept it without proof.** Then the half-disc is the best piece of land by the sea, and the disc is the best one in the middle of the plain.
