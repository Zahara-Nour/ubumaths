In Book II of his *Elements*, Euclid proved algebraic identities by cutting up squares and rectangles. We are going to do the same, and then use these identities to calculate.

1. The square of a sum. A square of side ~a+b~, with ~a>0~ and ~b>0~, is cut into four pieces.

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

   a. Write the area of each piece in terms of ~a~ and ~b~.
   b. Write the area of the large square in two ways. Which identity do you get?
   c. A student writes: "~(a+b)^2=a^2+b^2~". Work out both sides for ~a=1~ and ~b=1~. For which values of ~a~ and ~b~ is this equality true?
2. The square of a difference. This time, the large square has side ~a~, and ~0<b<a~.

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

   a. Write the area of each piece, then show that ~a^2=(a-b)^2+2b(a-b)+b^2~.
   b. Deduce that ~(a-b)^2=a^2-2ab+b^2~.
3. The difference of two squares. From a square of side ~a~, we remove a square of side ~b~, with ~0<b<a~. We cut the remaining L-shape into two rectangles.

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

   a. Give the dimensions of the two rectangles.
   b. These two rectangles are cut out and put together to form a single rectangle. Draw this rectangle and give its dimensions.
   c. Which identity have we obtained?
4. Proof by calculation. The pictures only show these identities for lengths, so for positive numbers. Let ~a~ and ~b~ be any two real numbers. Expand ~(a+b)(a+b)~, ~(a-b)(a-b)~ and ~(a-b)(a+b)~, using the distributive law. Conclude.
5. Calculating without written methods.
   a. Work out ~103^2~, ~98^2~ and ~47*53~.
   b. Work out ~2026^2-2025^2~.
   c. Four rectangles with sides ~a~ and ~b~, where ~0<b<a~, surround a square, like the sails of a windmill. Give the side of the central square, then show that ~(a+b)^2-(a-b)^2=4ab~.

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

   d. A table of squares gives $80^2=6\,400$ and ~14^2=196~. Deduce ~47*33~.
6. The sum of the odd numbers. Let ~n~ be an integer, $n\geqslant1$.
   a. Show that ~(n+1)^2-n^2=2n+1~.
   b. In the picture, the L-shapes of dots have been coloured one after another. How many dots must be added to a square of ~n~ by ~n~ dots to get the next square? Count the dots in each L-shape of the picture.

      ```figure
      fenetre: -0.4 ; 4.4 ; -0.4 ; 4.4
      taille: petite
      description: Five rows of five dots. The bottom left-hand dot is blue; around it, the successive L-shapes of dots are coloured orange, then blue, and so on.
      ---
      point(0, 0, etiquette="aucune", couleur="bleu")
      point(0, 1, etiquette="aucune", couleur="orange")
      point(0, 2, etiquette="aucune", couleur="bleu")
      point(0, 3, etiquette="aucune", couleur="orange")
      point(0, 4, etiquette="aucune", couleur="bleu")
      point(1, 0, etiquette="aucune", couleur="orange")
      point(1, 1, etiquette="aucune", couleur="orange")
      point(1, 2, etiquette="aucune", couleur="bleu")
      point(1, 3, etiquette="aucune", couleur="orange")
      point(1, 4, etiquette="aucune", couleur="bleu")
      point(2, 0, etiquette="aucune", couleur="bleu")
      point(2, 1, etiquette="aucune", couleur="bleu")
      point(2, 2, etiquette="aucune", couleur="bleu")
      point(2, 3, etiquette="aucune", couleur="orange")
      point(2, 4, etiquette="aucune", couleur="bleu")
      point(3, 0, etiquette="aucune", couleur="orange")
      point(3, 1, etiquette="aucune", couleur="orange")
      point(3, 2, etiquette="aucune", couleur="orange")
      point(3, 3, etiquette="aucune", couleur="orange")
      point(3, 4, etiquette="aucune", couleur="bleu")
      point(4, 0, etiquette="aucune", couleur="bleu")
      point(4, 1, etiquette="aucune", couleur="bleu")
      point(4, 2, etiquette="aucune", couleur="bleu")
      point(4, 3, etiquette="aucune", couleur="bleu")
      point(4, 4, etiquette="aucune", couleur="bleu")
      ```

   c. Deduce the sum ~1+3+5+7+9~, then the sum $1+3+5+\ldots+99$.
