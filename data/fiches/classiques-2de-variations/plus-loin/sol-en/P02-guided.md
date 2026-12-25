The idea is to compare a few simple shapes first, then to show that any piece of land other than the half-disc can be improved.

1.
   a. The side parallel to the shore is ~100-2x~ metres long. For ~x=10~, it is ~80~ m long, and the area is $10\times80=800$, that is **~800~ m²**. In general, $f(x)=x(100-2x)$, so **~f(x)=100x-2x^2~**.

   b. We expand:

      $$\begin{align*} 1250-2(x-25)^2 &= 1250-2(x^2-50x+625) \\ &= 1250-2x^2+100x-1250 \\ &= 100x-2x^2 \end{align*}$$

      This is indeed $f(x)$.

   c. A square is positive or zero, so $2(x-25)^2\geqslant0$ and $f(x)\leqslant1250$. Moreover, ~f(25)=1250~. **The maximum area is ~1250~ m².** The rectangle measures **~25~ m by ~50~ m**: its longer side is parallel to the shore.

2.
   a. Here is a sketch. In this case, the height from ~B~ falls outside the triangle.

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

      If ~BK=MB~, then ~MK^2=0~: **the point ~K~ is at ~M~**. So the line $(BM)$ is the height, and it is perpendicular to $(AM)$: **the angle ~AMB~ is a right angle**.

   b. The area is $\dfrac{MA\times BK}{2}$, with ~MA~ fixed and $BK\leqslant MB$. So it is at most $\dfrac{MA\times MB}{2}$. This value is reached when ~BK=MB~. **The area is the largest when the angle ~AMB~ is a right angle, and it is then equal to $\dfrac{MA\times MB}{2}$.**

   c. The maximum area is $\dfrac{50\times50}{2}=1250$, that is **~1250~ m²**. The triangle is then right-angled at ~M~. By Pythagoras' theorem:

      $$\begin{align*} AB^2 &= 50^2+50^2=5000 \\ AB &= \sqrt{5000}\approx71 \end{align*}$$

      **~AB~ is about ~71~ m.**

3.
   a. Each equilateral triangle has sides of length $\dfrac{100}{3}$ m. Its height ~k~ meets one side at its midpoint. By Pythagoras' theorem:

      $$\begin{align*} k^2 &= \left(\dfrac{100}{3}\right)^2-\left(\dfrac{50}{3}\right)^2 \\ &= \dfrac{7500}{9}=\dfrac{2500}{3} \end{align*}$$

      So $k=\sqrt{\dfrac{2500}{3}}\approx28.87$. **The height is about ~28.87~ m.** The area of the three triangles is:

      $$3\times\dfrac{1}{2}\times\dfrac{100}{3}\times k=50k\approx1443$$

      **The area of the land is about ~1443~ m².**

   b. Let ~r~ be the radius. The length of the semicircle is $\pi r=100$, so **$r=\dfrac{100}{\pi}\approx31.8$ m**. The area of the half-disc is:

      $$\dfrac{\pi r^2}{2}=\dfrac{\pi r\times r}{2}=\dfrac{100\times r}{2}$$

      So it is equal to $50r=\dfrac{5000}{\pi}\approx1592$.

      **The area of the land is about ~1592~ m².**

   c. The rectangle and the triangle have the same area, ~1250~ m². Then come half the hexagon, ~1443~ m², and the half-disc, ~1592~ m². **We conjecture that the half-disc is the best piece of land.** Four examples are not enough to prove it.

      ```figure
      fenetre: -42 ; 126 ; -4 ; 91
      taille: grande
      description: The four pieces of land drawn to the same scale: the rectangle and the triangle, 1250 square metres each, half the hexagon, 1443, and the half-disc, 1592.
      ---
      segment(point(-39, 52, visible=faux), point(39, 52, visible=faux), couleur="gris", epaisseur=3)
      segment(point(45, 52, visible=faux), point(123, 52, visible=faux), couleur="gris", epaisseur=3)
      segment(point(-39, 0, visible=faux), point(39, 0, visible=faux), couleur="gris", epaisseur=3)
      segment(point(45, 0, visible=faux), point(123, 0, visible=faux), couleur="gris", epaisseur=3)
      polygone(point(-25, 52, visible=faux), point(-25, 77, visible=faux), point(25, 77, visible=faux), point(25, 52, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
      polygone(point(48.6447, 52, visible=faux), point(84, 87.3553, visible=faux), point(119.355, 52, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
      polygone(point(-33.3333, 0, visible=faux), point(-16.6667, 28.8675, visible=faux), point(16.6667, 28.8675, visible=faux), point(33.3333, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=1)
      polygone(point(115.831, 0, visible=faux), point(115.657, 3.3272, visible=faux), point(115.135, 6.618, visible=faux), point(114.273, 9.8363, visible=faux), point(113.079, 12.9468, visible=faux), point(111.566, 15.9155, visible=faux), point(109.752, 18.7098, visible=faux), point(107.655, 21.2991, visible=faux), point(105.299, 23.655, visible=faux), point(102.71, 25.7518, visible=faux), point(99.9155, 27.5664, visible=faux), point(96.9468, 29.0791, visible=faux), point(93.8363, 30.2731, visible=faux), point(90.618, 31.1354, visible=faux), point(87.3272, 31.6566, visible=faux), point(84, 31.831, visible=faux), point(80.6728, 31.6566, visible=faux), point(77.382, 31.1354, visible=faux), point(74.1637, 30.2731, visible=faux), point(71.0532, 29.0791, visible=faux), point(68.0845, 27.5664, visible=faux), point(65.2902, 25.7518, visible=faux), point(62.7009, 23.655, visible=faux), point(60.345, 21.2991, visible=faux), point(58.2482, 18.7098, visible=faux), point(56.4336, 15.9155, visible=faux), point(54.9209, 12.9468, visible=faux), point(53.7269, 9.8363, visible=faux), point(52.8646, 6.618, visible=faux), point(52.3434, 3.3272, visible=faux), point(52.169, 0, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.3, epaisseur=1)
      texte(0, 64, "1250 m²", couleur="noir")
      texte(84, 64, "1250 m²", couleur="noir")
      texte(0, 13, "1443 m²", couleur="noir")
      texte(84, 13, "1592 m²", couleur="noir")
      ```

4.
   a. The rectangle measures ~25~ m by ~50~ m. We have ~MA=25~ and $MB=\sqrt{25^2+50^2}=\sqrt{3125}\approx55.9$. The triangle ~AMB~ and the cardboard piece each have an area of $\dfrac{25\times50}{2}=625$ m².

      When the angle ~AMB~ becomes a right angle, the area of the triangle becomes $\dfrac{25\times\sqrt{3125}}{2}\approx699$. The piece does not change. **The new area is about $625+699=1324$ m²**, with the same rope. Even the best rectangle can be improved.

   b. We slide ~A~ and ~B~ along the shore to bring the angle ~AMB~ closer to a right angle. The length of the rope does not change, nor do the areas of the two pieces. The lengths ~MA~ and ~MB~ do not change either.

      But the area of the triangle increases: it is the largest when the angle is a right angle. **With the same rope, we get a larger piece of land. So the one we started from was not the best.**

      *Remark.* For some pieces of land, a piece touches the sea before the angle becomes a right angle. A small movement is then enough. Indeed, ~BK^2=MB^2-MK^2~: the closer the angle is to a right angle, the closer ~K~ is to ~M~, and the greater the height ~BK~. So the area increases from the very start of the movement.

   c. In the best piece of land, **the angle ~AMB~ is a right angle for each point ~M~ of the rope**, other than ~A~ and ~B~. Otherwise, we could improve it.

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

5.
   a. Each part is enclosed by ~100~ m of rope and by a piece of the line $(PQ)$. This line plays the role of the shore. So the area of each part is not greater than that of the half-disc in question 3) b): **it is at most $\dfrac{5000}{\pi}$ m²**.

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

   b. We add the two parts: **the area of the land can never exceed $\dfrac{10000}{\pi}$ m²**, which is about ~3183~ m².

      Let ~r~ be the radius of a disc with perimeter ~200~ m. We have $2\pi r=200$, so $r=\dfrac{100}{\pi}$. Its area is:

      $$\pi r^2=\pi\times\dfrac{100^2}{\pi^2}=\dfrac{10000}{\pi}$$

      **The disc with perimeter ~200~ m has exactly this area.** No piece of land enclosed by this rope does better.

   c. The square has sides of ~50~ m and its area is $50^2=2500$, that is **~2500~ m²**. This is less than the area of the disc, which is about ~3183~ m².

6.
   a. We study the difference: ~n^2-n=n(n-1)~. If ~n>1~, both factors are positive. So ~n^2-n>0~, that is **~n^2>n~**.

   b. The argument only shows that no whole number other than ~1~ is the greatest. To conclude that ~1~ is the greatest, we would need to know that a greatest whole number exists. But **there is no greatest whole number**: after ~n~, there is always ~n+1~. **The mistake is to have assumed, without saying so, that a greatest whole number exists.**

   c. We proved that any piece of land other than the half-disc can be improved. In other words: **if a best piece of land exists, it is the half-disc**. But we did not prove that it exists: we could imagine better and better pieces of land, without ever reaching the best one, as with whole numbers.

      **So we would need to know that a best piece of land exists.** This is true: mathematicians proved it at the end of the 19th century, with much harder tools. **Here, we accept it without proof.** Then the half-disc is the best piece of land by the sea, and the disc is the best one in the middle of the plain.
