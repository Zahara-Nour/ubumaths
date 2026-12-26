The story goes that the German mathematician Carl Friedrich Gauss (1777-1855), while still a schoolboy, amazed his teacher by finding the sum of all the whole numbers from ~1~ to ~100~ almost at once. The story has probably been embellished, but the idea is beautiful. In this exercise you will rediscover it, then use it to count quickly.

1. Gauss's idea. We want the sum $1+2+3+\ldots+100$ without doing all the additions. We put the numbers into pairs: the first with the last, the second with the last but one, and so on.
   a. Work out ~1+100~, ~2+99~ and ~3+98~. What do you notice?
   b. How many pairs do the ~100~ numbers make?
   c. Deduce the sum.
2. A formula. For every whole number ~n>=1~, let ~S(n)~ be the sum of the whole numbers from ~1~ to ~n~. For example, ~S(3)=1+2+3=6~. In the figure, the same staircase is drawn twice: in blue, then in orange, turned around. Its rows have ~1~, ~2~, ~3~ and ~4~ tiles.

   ```figure
   fenetre: -0.2 ; 5.2 ; -0.2 ; 4.2
   taille: petite
   description: Two identical staircases of square tiles, one blue and one orange. Each has rows of 1, 2, 3 and 4 tiles. The orange staircase is turned around and fits against the blue one.
   ---
   pour i de 0 a 0:
       polygone(point(i, 3, visible=faux), point(i+1, 3, visible=faux), point(i+1, 3+1, visible=faux), point(i, 3+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 1 a 4:
       polygone(point(i, 3, visible=faux), point(i+1, 3, visible=faux), point(i+1, 3+1, visible=faux), point(i, 3+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 1:
       polygone(point(i, 2, visible=faux), point(i+1, 2, visible=faux), point(i+1, 2+1, visible=faux), point(i, 2+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 2 a 4:
       polygone(point(i, 2, visible=faux), point(i+1, 2, visible=faux), point(i+1, 2+1, visible=faux), point(i, 2+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 2:
       polygone(point(i, 1, visible=faux), point(i+1, 1, visible=faux), point(i+1, 1+1, visible=faux), point(i, 1+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 3 a 4:
       polygone(point(i, 1, visible=faux), point(i+1, 1, visible=faux), point(i+1, 1+1, visible=faux), point(i, 1+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 3:
       polygone(point(i, 0, visible=faux), point(i+1, 0, visible=faux), point(i+1, 0+1, visible=faux), point(i, 0+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 4 a 4:
       polygone(point(i, 0, visible=faux), point(i+1, 0, visible=faux), point(i+1, 0+1, visible=faux), point(i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   ```

   a. Use the figure to explain why ~2*S(4)=4*5~.
   b. Imagine the same figure with two staircases of ~n~ rows. Copy and complete the equality $2\times S(n)=n\times\ldots$ Deduce that $S(n)=\dfrac{n(n+1)}{2}$.
   c. Use this formula to find ~S(100)~ again, then work out $S(1\,000)$.
3. A savings challenge. You put ~1~ € into a money box in the first week, ~2~ € in the second, ~3~ € in the third, and so on. So after ~n~ weeks, the money box contains ~S(n)~ euros.
   a. How much money is in the money box after the ~52~ weeks of a year?
   b. Work out ~S(44)~ and ~S(45)~. After how many weeks does the money box contain at least $1\,000$ € for the first time?
   c. Work out ~S(1)~, ~S(2)~ and ~S(3)~. Is the sequence ~S~ arithmetic? What about the sequence of the amounts paid in each week?
4. A lecture theatre. It has ~30~ rows. The first row has ~20~ seats, and each row has ~2~ more seats than the one before. Let ~u(n)~ be the number of seats in row ~n~. We want the total number of seats.
   a. Express ~u(n+1)~ in terms of ~u(n)~. What type of sequence is ~u~? Show that ~u(n)=18+2n~, then work out the number of seats in the last row.
   b. Which is the first row with at least ~50~ seats?
   c. Put the rows into pairs, as Gauss did. How many seats do the first and last rows have together? What about the second row and the last but one? Explain why every pair gives the same total.
   d. How many pairs of rows are there? Deduce the total number of seats.
