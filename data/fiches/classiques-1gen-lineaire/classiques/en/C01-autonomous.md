The story goes that the German mathematician Carl Friedrich Gauss (1777-1855), while still a schoolboy, amazed his teacher by finding the sum of all the whole numbers from ~1~ to ~100~ almost at once. The story has probably been embellished, but the idea is beautiful: put the numbers into pairs, the first with the last, the second with the last but one, and so on.

1. Use this idea to work out $1+2+3+\ldots+100$.
2. For every whole number ~n>=1~, let ~S(n)~ be the sum of the whole numbers from ~1~ to ~n~. In the figure, two identical staircases each represent ~S(4)~. The orange staircase is turned around.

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

   a. By imagining the same figure with two staircases of ~n~ rows, show that $S(n)=\dfrac{n(n+1)}{2}$.
   b. Work out $S(1\,000)$.
3. A savings challenge. You put ~1~ € into a money box in the first week, ~2~ € in the second, ~3~ € in the third, and so on.
   a. How much money is in the money box after the ~52~ weeks of a year?
   b. After how many weeks does it contain at least $1\,000$ € for the first time? You may try several values of ~n~.
   c. Is the sequence ~S~ arithmetic?
4. A lecture theatre has ~30~ rows. The first row has ~20~ seats, and each row has ~2~ more seats than the one before. Let ~u(n)~ be the number of seats in row ~n~.
   a. Express ~u(n)~ in terms of ~n~. How many seats does the last row have?
   b. Which is the first row with at least ~50~ seats?
   c. Work out the total number of seats in the lecture theatre by putting the rows into pairs. Explain why the method works.
