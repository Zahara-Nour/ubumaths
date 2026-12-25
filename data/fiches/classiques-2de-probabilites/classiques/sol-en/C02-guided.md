The idea is to see which families are still possible after each piece of information, then to count among them.

1.
   a. The four types of family are assumed to be equally likely, and only one is suitable: GG. **$P(D)=\dfrac{1}{4}$.**
   b. The families left are **GG and GB**, still equally likely. One in two has two girls: **$P_A(D)=\dfrac{1}{2}$**.
   c. Three types out of four have at least one girl, GG, GB and BG: **$P(M)=\dfrac{3}{4}$**. Among these three equally likely types, only one has two girls: **$P_M(D)=\dfrac{1}{3}$**.

      We can also use the definition. A family with two girls has at least one girl, so $P(M\cap D)=P(D)$:

      $$P_M(D)=\dfrac{P(M\cap D)}{P(M)}=\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

2.
   a. We count the families of each type.

      | | GG | GB | BG | BB | Total |
      | --- | --- | --- | --- | --- | --- |
      | The elder child is a girl | $100$ | $100$ | $0$ | $0$ | $200$ |
      | At least one girl | $100$ | $100$ | $100$ | $0$ | $300$ |

   b. In each row, ~100~ families have two girls:

      $$P_A(D)=\dfrac{100}{200}=\dfrac{1}{2}$$

      $$P_M(D)=\dfrac{100}{300}=\dfrac{1}{3}$$

   c. **The two pieces of information do not keep the same families.** Knowing that the elder child is a girl eliminates the BG families. Knowing that there is at least one girl keeps them. The number of families with two girls is the same, but it is compared with a larger total.

3.
   a. In a GG family, a girl always opens the door. In a GB or BG family, a girl opens the door one time in two on average. In a BB family, never.

      | | GG | GB | BG | BB | Total |
      | --- | --- | --- | --- | --- | --- |
      | A girl opens | $100$ | $50$ | $50$ | $0$ | $200$ |

      **A girl opens the door in ~200~ families, on average.**

   b. Among these ~200~ families, ~100~ have two girls: **$P_O(D)=\dfrac{100}{200}=\dfrac{1}{2}$**, and not $\dfrac{1}{3}$.
   c. A GB or BG family does have at least one girl, but it sends a girl to open the door only one time in two. So half of these families disappear from the total, whereas all the GG families stay. **The probability depends on how we learnt the information, and not only on the information itself.**

4.
   a. There is at least one girl if the sum is at least ~1~, and there are two girls if it is ~2~. We divide by the number of families with at least one girl, and not by ~n~.

      ```python
      from random import randint

      def frequency(n):
          one = 0
          two = 0
          for k in range(n):
              elder = randint(0, 1)
              younger = randint(0, 1)
              if elder + younger >= 1:
                  one = one + 1
                  if elder + younger == 2:
                      two = two + 1
          return two / one
      ```

   b. The result should be **close to $P_M(D)=\dfrac{1}{3}$**. For example, a call to `frequency(10000)` returned about ~0.338~.

5.
   a. There are ~14*14=196~ pairs.
   b. In the table, the columns are for the elder child and the rows for the younger one, with the ~7~ "girl" possibilities first. The pairs in which the elder child is a girl born on a Tuesday form a column of ~14~ cells. Those in which the younger child is a girl born on a Tuesday form a row of ~14~ cells. The cell shared by the column and the row is counted twice: **there are ~14+14-1=27~ pairs**.

      ```figure
      fenetre: -0.4 ; 14.4 ; -0.4 ; 15.4
      taille: petite
      grille: 1
      description: A table with 14 columns and 14 rows. One column and one row are coloured. A square of 7 cells by 7, with a thick outline, corresponds to the pairs of two girls. It contains 7 cells of the column and 7 cells of the row, one of which is shared.
      ---
      polygone(point(1, 0, visible=faux), point(2, 0, visible=faux), point(2, 14, visible=faux), point(1, 14, visible=faux), couleur="bleu", epaisseur=1, remplissage="bleu", opacite_fond=0.4)
      polygone(point(0, 12, visible=faux), point(14, 12, visible=faux), point(14, 13, visible=faux), point(0, 13, visible=faux), couleur="orange", epaisseur=1, remplissage="orange", opacite_fond=0.4)
      polygone(point(0, 0, visible=faux), point(14, 0, visible=faux), point(14, 14, visible=faux), point(0, 14, visible=faux), couleur="noir", epaisseur=1)
      polygone(point(0, 7, visible=faux), point(7, 7, visible=faux), point(7, 14, visible=faux), point(0, 14, visible=faux), couleur="noir", epaisseur=3)
      texte(3.5, 14.7, "elder girl")
      texte(10.5, 14.7, "elder boy")
      ```

   c. The pairs of two girls are in the square with the thick outline. It contains ~7~ cells of the column and ~7~ cells of the row, one of which is shared: **~7+7-1=13~ pairs**.
   d. The ~27~ pairs are equally likely. The probability that the family has two girls is:

      $$\dfrac{13}{27}\approx0.481$$

      **It is much closer to $P_A(D)=\dfrac{1}{2}$ than to $P_M(D)=\dfrac{1}{3}$.** A girl born on a Tuesday is rare: the information almost always points to just one of the two children, like "the elder child is a girl". The other child is then a girl about one time in two.
