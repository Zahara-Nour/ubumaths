The idea is to work out the same area in two ways: all at once, then piece by piece. The two results are equal.

1.
   a. The blue square has side ~a~: its area is ~a^2~. The orange square has side ~b~: its area is ~b^2~. Each of the two green rectangles has sides ~a~ and ~b~: its area is ~ab~.
   b. The large square has side ~a+b~: its area is ~(a+b)^2~. It is also the sum of the areas of the four pieces, ~a^2+ab+ab+b^2~. So:

      $$(a+b)^2=a^2+2ab+b^2$$

   c. For ~a=1~ and ~b=1~, we find ~(1+1)^2=4~ and ~1^2+1^2=2~. This counterexample shows that **the student's equality is false in general**. The student forgot the two rectangles, so the term ~2ab~.

      The equality is true only when ~2ab=0~. A product is zero when one of its factors is zero: the equality holds if and only if ~a=0~ or ~b=0~. In that case, there is no real cutting any more.

2.
   a. The blue square has side ~a-b~: its area is ~(a-b)^2~. Each green rectangle has sides ~a-b~ and ~b~: its area is ~b(a-b)~. The orange square has area ~b^2~. The area of the large square is ~a^2~, so:

      $$a^2=(a-b)^2+2b(a-b)+b^2$$

   b. We make ~(a-b)^2~ the subject, then we expand:

      $$\begin{align*} (a-b)^2 &= a^2-2b(a-b)-b^2 \\ &= a^2-2ab+2b^2-b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

3.
   a. The blue rectangle has sides ~a~ and ~a-b~. The orange rectangle has sides ~a-b~ and ~b~.
   b. The two rectangles have a side of the same length, ~a-b~. We give the orange rectangle a quarter turn, then we join it to the blue one along this side.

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

      We get a rectangle with sides ~a+b~ and ~a-b~.

   c. The area of the L-shape is ~a^2-b^2~, since a square of side ~b~ has been removed from a square of side ~a~. Cutting does not change the area. So:

      $$a^2-b^2=(a-b)(a+b)$$

4. We only use the distributive law, which is true for all real numbers, and the equality ~ba=ab~:

   $$\begin{align*} (a+b)(a+b) &= a^2+ab+ba+b^2 \\ &= a^2+2ab+b^2 \end{align*}$$

   $$\begin{align*} (a-b)(a-b) &= a^2-ab-ba+b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

   $$\begin{align*} (a-b)(a+b) &= a^2+ab-ba-b^2 \\ &= a^2-b^2 \end{align*}$$

   So the three identities are true for all real numbers ~a~ and ~b~, even negative or zero. The picture lets us see the identity, the calculation proves it in all cases.

5.
   a. We bring in simple numbers, here ~100~ and ~50~:

      $$\begin{align*} 103^2 &= (100+3)^2 \\ &= 10\,000+600+9 \\ &= 10\,609 \end{align*}$$

      $$\begin{align*} 98^2 &= (100-2)^2 \\ &= 10\,000-400+4 \\ &= 9\,604 \end{align*}$$

      $$\begin{align*} 47\times53 &= (50-3)(50+3) \\ &= 50^2-3^2 \\ &= 2\,500-9 \\ &= 2\,491 \end{align*}$$

   b. This is a difference of two squares, with ~a=2026~ and ~b=2025~:

      $$\begin{align*} &2026^2-2025^2 \\ &= (2026-2025)(2026+2025) \\ &= 1\times4\,051 \\ &= 4\,051 \end{align*}$$

   c. At the bottom of the picture, the side ~a~ of a rectangle covers the width ~b~ of the left-hand rectangle and the side of the central square. So the side of the central square is ~a-b~.

      The large square has area ~(a+b)^2~. If we remove the central square, of area ~(a-b)^2~, the four rectangles are left, each of area ~ab~. So ~(a+b)^2-(a-b)^2=4ab~.

      The calculation confirms this for all real numbers:

      $$\begin{align*} &(a+b)^2-(a-b)^2 \\ &= a^2+2ab+b^2-(a^2-2ab+b^2) \\ &= 4ab \end{align*}$$

   d. With ~a=47~ and ~b=33~, we have ~a+b=80~ and ~a-b=14~. So:

      $$\begin{align*} 4\times47\times33 &= 80^2-14^2 \\ &= 6\,400-196 \\ &= 6\,204 \end{align*}$$

      We divide by ~4~: $47\times33=1\,551$. So, with a table of squares, a multiplication becomes one addition, two subtractions and a division by ~4~. The same can be done with the Babylonian tables of squares.

6.
   a. We expand ~(n+1)^2~:

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

   b. To go from the square of ~n~ by ~n~ dots to the next one, we add an L-shape. It has ~(n+1)^2-n^2~ dots, so ~2n+1~ dots. We can also see it in the picture: ~n~ dots on the right, ~n~ dots above and ~1~ dot in the corner.

      In the picture, we start from one dot. The next L-shapes have ~3~, ~5~, ~7~ and ~9~ dots.

   c. The square of ~5~ by ~5~ dots is made of the first dot and the four L-shapes. So ~1+3+5+7+9=5^2=25~.

      For the second sum, each odd number is the difference of two consecutive squares:

      - ~1=1^2-0^2~;
      - ~3=2^2-1^2~;
      - ~5=3^2-2^2~;
      - and so on, up to ~99=50^2-49^2~, since ~99=2*49+1~.

      When we add everything up, ~1^2~ is added then taken away, so is ~2^2~, and so on up to ~49^2~. Only ~50^2-0^2~ is left:

      $$1+3+5+\ldots+99=50^2=2\,500$$

      So the square of ~50~ by ~50~ dots is filled by the first ~50~ odd numbers.
