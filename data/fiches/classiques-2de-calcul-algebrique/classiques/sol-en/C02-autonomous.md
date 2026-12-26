The idea is to work out the same area in two ways: all at once, then piece by piece. The two results are equal.

1.
   a. We cut the square of side ~a+b~ into four pieces.

      ```figure
      fenetre: -0.7 ; 4.3 ; -0.7 ; 4.3
      taille: petite
      description: A large square cut by one horizontal and one vertical line into four pieces: a blue square, an orange square and two green rectangles. Each side of the large square is split into two lengths, a and b.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.3, "a")
      texte(3.3, -0.3, "b")
      texte(-0.3, 1.3, "a")
      texte(-0.3, 3.3, "b")
      ```

      Its area is ~(a+b)^2~. It is also the sum of the areas of a square of side ~a~, a square of side ~b~ and two rectangles with sides ~a~ and ~b~. So ~(a+b)^2=a^2+2ab+b^2~.

   b. We cut the square of side ~a~ into a square of side ~a-b~, a square of side ~b~ and two rectangles with sides ~a-b~ and ~b~.

      ```figure
      fenetre: -1.2 ; 4.9 ; -0.8 ; 4.9
      taille: petite
      description: A square of side a cut into four pieces: a blue square, an orange square and two green rectangles. Each side is split into two lengths, a − b and b.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.35, "a − b")
      texte(3.3, -0.35, "b")
      texte(-0.2, 1.3, "a − b", ancre="droite")
      texte(-0.2, 3.3, "b", ancre="droite")
      segment(point(0, 4.3, visible=faux), point(4, 4.3, visible=faux), couleur="gris", epaisseur=1)
      segment(point(0, 4.22, visible=faux), point(0, 4.38, visible=faux), couleur="gris", epaisseur=1)
      segment(point(4, 4.22, visible=faux), point(4, 4.38, visible=faux), couleur="gris", epaisseur=1)
      texte(2, 4.6, "a")
      ```

      So ~a^2=(a-b)^2+2b(a-b)+b^2~. We make ~(a-b)^2~ the subject:

      $$\begin{align*} (a-b)^2 &= a^2-2b(a-b)-b^2 \\ &= a^2-2ab+2b^2-b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

   c. When we remove the small square, an L-shape of area ~a^2-b^2~ is left. We cut it into two rectangles.

      ```figure
      fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
      taille: petite
      description: A square of side a from which a square of side b, drawn with dashed lines, has been removed in the top right-hand corner. A horizontal line cuts the remaining L-shape into two rectangles: a blue one at the bottom, over the full width, and an orange one above it, to the left of the removed square.
      ---
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      segment(point(2.6, 4, visible=faux), point(4, 4, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(4, 4, visible=faux), point(4, 2.6, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      texte(2, -0.3, "a")
      texte(-0.3, 2, "a")
      texte(3.3, 4.3, "b")
      texte(4.3, 3.3, "b")
      ```

      The blue one has sides ~a~ and ~a-b~, the orange one ~a-b~ and ~b~. They have a common side length, ~a-b~: we give the orange one a quarter turn and join it to the blue one.

      ```figure
      fenetre: -1.2 ; 5.7 ; -0.7 ; 3
      taille: moyenne
      description: A rectangle made of the blue rectangle, of width a, and the orange rectangle, of width b, placed side by side. Their common height is a − b.
      ---
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(4, 0, visible=faux), point(5.4, 0, visible=faux), point(5.4, 2.6, visible=faux), point(4, 2.6, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(2, -0.3, "a")
      texte(4.7, -0.3, "b")
      texte(-0.2, 1.3, "a − b", ancre="droite")
      ```

      We get a rectangle with sides ~a+b~ and ~a-b~, with the same area as the L-shape. So ~a^2-b^2=(a-b)(a+b)~.

2.
   a. Let ~a~ and ~b~ be any two real numbers. We use the distributive law and the equality ~ba=ab~:

      $$\begin{align*} (a+b)(a+b) &= a^2+ab+ba+b^2 \\ &= a^2+2ab+b^2 \end{align*}$$

      $$\begin{align*} (a-b)(a-b) &= a^2-ab-ba+b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

      $$\begin{align*} (a-b)(a+b) &= a^2+ab-ba-b^2 \\ &= a^2-b^2 \end{align*}$$

      These calculations need no condition on the signs: the three identities are true for all real numbers.

   b. By the first identity, ~(a+b)^2=a^2+b^2~ is equivalent to ~2ab=0~. A product is zero when one of its factors is zero: the equality holds if and only if ~a=0~ or ~b=0~. For example, it is false for ~a=1~ and ~b=1~: ~(1+1)^2=4~, but ~1^2+1^2=2~.

3.
   a. We expand the two squares:

      $$\begin{align*} &(a+b)^2-(a-b)^2 \\ &= a^2+2ab+b^2-(a^2-2ab+b^2) \\ &= 4ab \end{align*}$$

      For ~0<b<a~, a picture shows the same thing. In a square of side ~a+b~, four rectangles with sides ~a~ and ~b~ surround a square of side ~a-b~.

      ```figure
      fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
      taille: petite
      description: A square of side a + b. Four blue rectangles with sides a and b are arranged like the sails of a windmill around an orange central square.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 1.4, visible=faux), point(0, 1.4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(1.4, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 1.4, visible=faux), point(1.4, 1.4, visible=faux), point(1.4, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 1.4, visible=faux), point(2.6, 1.4, visible=faux), point(2.6, 2.6, visible=faux), point(1.4, 2.6, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.3, "a")
      texte(3.3, -0.3, "b")
      texte(4.3, 1.3, "a")
      texte(4.3, 3.3, "b")
      texte(2.7, 4.3, "a")
      texte(0.7, 4.3, "b")
      texte(-0.3, 0.7, "b")
      texte(-0.3, 2.7, "a")
      ```

   b. With ~a=47~ and ~b=33~, we have ~a+b=80~ and ~a-b=14~. So:

      $$\begin{align*} 4\times47\times33 &= 80^2-14^2 \\ &= 6\,400-196 \\ &= 6\,204 \end{align*}$$

      We divide by ~4~: $47\times33=1\,551$. The same can be done with the Babylonian tables of squares.

4.
   a. We split each side into three lengths, ~a~, ~b~ and ~c~. We get nine pieces.

      ```figure
      fenetre: -0.7 ; 4.4 ; -0.7 ; 4.4
      taille: petite
      description: A square of side a + b + c cut into nine pieces. The three squares on the diagonal have areas a², b² and c². The six other pieces are rectangles: two of area ab, two of area ac and two of area bc.
      ---
      polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(2, 2, visible=faux), point(0, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(1, 1, "a²")
      polygone(point(0, 2, visible=faux), point(2, 2, visible=faux), point(2, 3.3, visible=faux), point(0, 3.3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(1, 2.65, "ab")
      polygone(point(0, 3.3, visible=faux), point(2, 3.3, visible=faux), point(2, 4.1, visible=faux), point(0, 4.1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(1, 3.7, "ac")
      polygone(point(2, 0, visible=faux), point(3.3, 0, visible=faux), point(3.3, 2, visible=faux), point(2, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(2.65, 1, "ab")
      polygone(point(2, 2, visible=faux), point(3.3, 2, visible=faux), point(3.3, 3.3, visible=faux), point(2, 3.3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(2.65, 2.65, "b²")
      polygone(point(2, 3.3, visible=faux), point(3.3, 3.3, visible=faux), point(3.3, 4.1, visible=faux), point(2, 4.1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(2.65, 3.7, "bc")
      polygone(point(3.3, 0, visible=faux), point(4.1, 0, visible=faux), point(4.1, 2, visible=faux), point(3.3, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(3.7, 1, "ac")
      polygone(point(3.3, 2, visible=faux), point(4.1, 2, visible=faux), point(4.1, 3.3, visible=faux), point(3.3, 3.3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(3.7, 2.65, "bc")
      polygone(point(3.3, 3.3, visible=faux), point(4.1, 3.3, visible=faux), point(4.1, 4.1, visible=faux), point(3.3, 4.1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(3.7, 3.7, "c²")
      texte(1, -0.3, "a")
      texte(-0.3, 1, "a")
      texte(2.65, -0.3, "b")
      texte(-0.3, 2.65, "b")
      texte(3.7, -0.3, "c")
      texte(-0.3, 3.7, "c")
      ```

      There are three squares, of areas ~a^2~, ~b^2~ and ~c^2~, and six rectangles, which come in pairs. So:

      $$\begin{align*} (a+b+c)^2 &= a^2+b^2+c^2 \\ &\ \ \ +2ab+2bc+2ac \end{align*}$$

   b. We use the identity ~(x+y)^2=x^2+2xy+y^2~ with ~x=a+b~ and ~y=c~. It is true for all real numbers:

      $$\begin{align*} &(a+b+c)^2 \\ &= (a+b)^2+2(a+b)c+c^2 \\ &= a^2+2ab+b^2+2ac+2bc+c^2 \end{align*}$$

      This is the same expression, in a different order.

   c. We take ~a=100~, ~b=10~ and ~c=1~:

      $$\begin{align*} 111^2 &= 10\,000+100+1 \\ &\ \ \ +2\,000+20+200 \\ &= 12\,321 \end{align*}$$
