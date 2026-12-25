The idea is to work out the same area in two ways. One of them involves ~c~, the other does not: by comparing them, we find ~c^2~.

1.
   a. The triangles $ABE$ and $DEC$ have a right angle between a side of length ~a~ and a side of length ~b~, like $T$. So they are two copies of $T$, and their hypotenuses have length ~c~: $EB=EC=c$.

      The angles of a triangle add up to $180°$, so the sum of the two acute angles of $T$ is $180°-90°=90°$. The angle $AEB$ is opposite the side of length ~a~, the angle $DEC$ is opposite the side of length ~b~: they are the two acute angles of $T$, and their sum is $90°$. Since $A$, $E$ and $D$ lie on a straight line, the angle $BEC$ is $180°-90°=90°$. The angle $BEC$ is a right angle.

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

   b. **With the diagonal.** The triangle $ABD$ has base ~AB=a~, the triangle $BCD$ has base ~DC=b~. Their height is ~AD=a+b~, the distance between the parallel lines $(AB)$ and $(DC)$. The area of the trapezium is:

      $$\begin{align*} \dfrac{a(a+b)}{2}+\dfrac{b(a+b)}{2} &= \dfrac{(a+b)(a+b)}{2} \\ &= \dfrac{(a+b)^2}{2} \end{align*}$$

      **With the three triangles.** $ABE$ and $DEC$ each have area $\dfrac{ab}{2}$. $BEC$ has a right angle at $E$, so its area is $\dfrac{c^2}{2}$. The area of the trapezium is:

      $$\dfrac{ab}{2}+\dfrac{ab}{2}+\dfrac{c^2}{2}=ab+\dfrac{c^2}{2}$$

      These two areas are equal. We multiply them by ~2~, then we expand:

      $$\begin{align*} (a+b)^2 &= 2ab+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      **Pythagoras' theorem is proved.**

2. Here are both proofs.

   **First picture.** The four sides of the quadrilateral in the middle are hypotenuses, of length ~c~. On either side of each of its vertices are the two acute angles of $T$, which add up to $90°$. This leaves $180°-90°=90°$. So the quadrilateral in the middle is a square of side ~c~. The large square has side ~a+b~, so:

   $$\begin{align*} (a+b)^2 &= 4\times\dfrac{ab}{2}+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

   **Second picture.** The side of length ~a~ of one triangle runs along the side of length ~b~ of the next triangle, then along a side of the small square. So the small square has side ~a-b~. The large square has side ~c~, so:

   $$\begin{align*} c^2 &= 4\times\dfrac{ab}{2}+(a-b)^2 \\ &= 2ab+a^2-2ab+b^2 \\ &= a^2+b^2 \end{align*}$$

3.
   a. We expand the left-hand side:

      $$\begin{align*} &(m^2-n^2)^2+(2mn)^2 \\ &= m^4-2m^2n^2+n^4+4m^2n^2 \\ &= m^4+2m^2n^2+n^4 \\ &= (m^2+n^2)^2 \end{align*}$$

   b. Since ~m>n>0~, the numbers ~m^2-n^2~, ~2mn~ and ~m^2+n^2~ are positive integers. By the converse of Pythagoras' theorem, a triangle with these side lengths is right-angled. Here are three examples:

      | $m$ | $n$ | $m^2-n^2$ | $2mn$ | $m^2+n^2$ |
      | --- | --- | --- | --- | --- |
      | $2$ | $1$ | $3$ | $4$ | $5$ |
      | $3$ | $2$ | $5$ | $12$ | $13$ |
      | $4$ | $1$ | $15$ | $8$ | $17$ |

      The two shorter sides are ~3~ and ~4~, then ~5~ and ~12~, then ~8~ and ~15~. The ratios $\dfrac{4}{3}$, $\dfrac{12}{5}$ and $\dfrac{15}{8}$ are different: none of these triangles is an enlargement of another.
