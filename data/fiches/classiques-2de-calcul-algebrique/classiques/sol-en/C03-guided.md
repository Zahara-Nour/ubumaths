The idea is to work out the same area in two ways. One of them involves ~c~, the other does not: by comparing them, we find ~c^2~.

1.
   a. The triangle $ABE$ has a right angle at $A$, with ~AB=a~ and ~AE=b~. The triangle $DEC$ has a right angle at $D$, with ~ED=a~ and ~DC=b~. Like $T$, they have a right angle between a side of length ~a~ and a side of length ~b~. Two triangles with an equal angle between two sides of the same lengths are congruent. So $ABE$ and $DEC$ are two copies of $T$.

      Their hypotenuses have the same length as that of $T$: $EB=EC=c$.

   b. The angles of a triangle add up to $180°$. The right angle takes $90°$ of this, so the sum of the two acute angles of $T$ is $90°$.

      The angle $AEB$ is opposite the side of length ~a~, and the angle $DEC$ is opposite the side of length ~b~. So they are the two acute angles of $T$, and their sum is $90°$.

      The points $A$, $E$ and $D$ lie on a straight line, so the three angles at $E$ add up to $180°$. The angle $BEC$ is:

      $$180°-90°=90°$$

      The angle $BEC$ is a right angle. Here is the completed picture, with the diagonal $[BD]$ that is used next.

      ```figure
      fenetre: -0.8 ; 5.6 ; -0.8 ; 3.6
      taille: moyenne
      description: A trapezium ABCD, with right angles at A and D. The point E is on the side AD. The triangles ABE and DEC are blue, the triangle BEC is orange. Marked lengths: AB = a, AE = b, ED = a, DC = b. The angle BEC is a right angle, BE = EC = c, and the diagonal BD is dashed.
      ---
      polygone(point(0, 0, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 1.8, visible=faux), point(0, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
      angle(point(1.8, 0, visible=faux), point(0, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      angle(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), marque="carre", couleur="noir")
      A = point(0, 0, etiquette="bas-gauche")
      E = point(1.8, 0, etiquette="bas")
      D = point(4.8, 0, etiquette="bas-droite")
      B = point(0, 3, etiquette="haut-gauche")
      C = point(4.8, 1.8, etiquette="haut-droite")
      texte(-0.3, 1.5, "a")
      texte(0.9, -0.32, "b")
      texte(3.3, -0.32, "a")
      texte(5.1, 0.9, "b")
      segment(point(0, 3, visible=faux), point(4.8, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      angle(point(4.8, 1.8, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      texte(0.68, 1.34, "c")
      texte(4.21, 1.08, "c")
      ```

2.
   a. The triangle $ABD$ has a right angle at $A$, with ~AB=3~ and ~AD=3+4=7~. The triangle $BCD$ has base ~DC=4~. The corresponding height is the distance between the parallel lines $(AB)$ and $(DC)$, that is ~AD=7~.

      The areas are $\dfrac{3\times7}{2}=10.5$ and $\dfrac{4\times7}{2}=14$. The area of the trapezium is ~10.5+14=24.5~.

   b. The triangles $ABE$ and $DEC$ each have area $\dfrac{3\times4}{2}=6$. The triangle $BEC$ has a right angle at $E$, with ~EB=EC=c~: its area is $\dfrac{c^2}{2}$. So:

      $$\begin{align*} 6+6+\dfrac{c^2}{2} &= 24.5 \\ \dfrac{c^2}{2} &= 12.5 \\ c^2 &= 25 \end{align*}$$

      We find ~c^2=25~, and this is indeed ~3^2+4^2~.

3.
   a. The triangle $ABD$ has base ~AB=a~ and the triangle $BCD$ has base ~DC=b~. They both have height ~AD=a+b~. So the area of the trapezium is:

      $$\begin{align*} \dfrac{a(a+b)}{2}+\dfrac{b(a+b)}{2} &= \dfrac{(a+b)(a+b)}{2} \\ &= \dfrac{(a+b)^2}{2} \end{align*}$$

   b. The triangles $ABE$ and $DEC$ each have area $\dfrac{ab}{2}$. The triangle $BEC$, with a right angle at $E$, has area $\dfrac{c^2}{2}$. So the area of the trapezium is:

      $$\dfrac{ab}{2}+\dfrac{ab}{2}+\dfrac{c^2}{2}=ab+\dfrac{c^2}{2}$$

   c. The two expressions give the same area. We multiply them by ~2~, then we expand:

      $$\begin{align*} (a+b)^2 &= 2ab+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      **This is Pythagoras' theorem**: in a right-angled triangle, the square of the hypotenuse is equal to the sum of the squares of the other two sides.

4.
   a. The four sides of the quadrilateral in the middle are the hypotenuses of the four copies of $T$: their length is ~c~.

      Each vertex of this quadrilateral is on a side of the large square. On either side of it are the two different acute angles of $T$, which add up to $90°$. This leaves $180°-90°=90°$: each angle of the quadrilateral is a right angle.

      So it is a square of side ~c~.

   b. The area of the large square is ~(a+b)^2~. It is also the area of the four triangles and the central square:

      $$\begin{align*} (a+b)^2 &= 4\times\dfrac{ab}{2}+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      Note: a diagonal of the central square cuts this picture into two congruent trapeziums. Each of them is Garfield's picture.

5.
   a. In the picture, the side of length ~a~ of one triangle runs along the side of length ~b~ of the next triangle, then along a side of the small square. So the small square has side ~a-b~.
   b. The area of the large square is ~c^2~. It is also the area of the four triangles and the small square:

      $$\begin{align*} c^2 &= 4\times\dfrac{ab}{2}+(a-b)^2 \\ &= 2ab+a^2-2ab+b^2 \\ &= a^2+b^2 \end{align*}$$

6.
   a. We find ~m^2-n^2=3~, ~2mn=4~ and ~m^2+n^2=5~. The longest side is ~5~, and ~3^2+4^2=9+16=25=5^2~. By the converse of Pythagoras' theorem, **this triangle is right-angled**.
   b. We expand the left-hand side:

      $$\begin{align*} &(m^2-n^2)^2+(2mn)^2 \\ &= m^4-2m^2n^2+n^4+4m^2n^2 \\ &= m^4+2m^2n^2+n^4 \\ &= (m^2+n^2)^2 \end{align*}$$

   c. Since ~m>n>0~, the numbers ~m^2-n^2~, ~2mn~ and ~m^2+n^2~ are positive integers. By the identity and the converse of Pythagoras' theorem, a triangle with these side lengths is right-angled.

      - With ~m=3~ and ~n=2~, the sides are ~5~, ~12~ and ~13~: ~25+144=169~.
      - With ~m=4~ and ~n=1~, the sides are ~15~, ~8~ and ~17~: ~225+64=289~.
