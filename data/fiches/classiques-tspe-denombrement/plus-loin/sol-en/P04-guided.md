We sort the rows into families. If all the families, except those of the one-coloured rows, have exactly ~p~ rows, then the number of rows that are not one-coloured is a multiple of ~p~.

1.
   a. The one-coloured rows BBB and OOO each form a family with only one row. The six others are grouped into two families of three rows: BBO, BOB, OBB on the one hand, and OOB, OBO, BOO on the other hand. **There are ~4~ families, so ~4~ necklaces.**

   b. The family of BBOO is BBOO, BOOB, OOBB, OBBO: it contains ~4~ rows. Shifting BOBO gives OBOB, then BOBO again: its family contains only ~2~ rows.

      **So families of rows that are not one-coloured can have different sizes.** Indeed, there are $2^4-2=14$ rows of ~4~ beads that are not one-coloured, and ~14~ is not a multiple of ~4~. Note that ~4~ is not prime.

2.
   a. Shifting by ~p~ gives the original row again. So there is at least one suitable integer between ~1~ and ~p~, and we take the smallest.

   b. Shifting by ~s~ does not change the row. Repeating it ~q~ times still does not change it: shifting by $s\times q$ gives the original row again. But shifting by ~p~ is shifting by $s\times q$, then by ~r~. Shifting by ~p~ gives the original row again, so **shifting by ~r~ does too**.

      If ~r~ were not zero, it would be a suitable integer between ~1~ and ~s-1~, so smaller than ~s~. This is impossible, because ~s~ is the smallest. **So ~r=0~.**

      Thus $p=s\times q$: ~s~ is a divisor of ~p~. Since ~p~ is prime, **~s=1~ or ~s=p~**.

   c. If ~s=1~, shifting by ~1~ does not change the row. So the first bead has the same colour as the second, the second the same as the third, and so on: all the beads have the same colour. Conversely, shifting a one-coloured row does not change it, so ~s=1~.

      **The family of a one-coloured row contains only one row.**

   d. Suppose that shifting by ~i~ and by ~j~ gives the same row, with $0\leqslant i<j\leqslant p-1$. We shift these two equal rows by a further ~p-i~. The first has been shifted by ~p~ altogether: it is the original row. The second has been shifted by ~p+(j-i)~ altogether, that is by ~j-i~, since shifting by ~p~ changes nothing.

      So shifting by ~j-i~ gives the original row again, with $1\leqslant j-i<p$. This is impossible, because ~p~ is the smallest suitable integer. So the ~p~ rows are all different.

      Shifting by ~p~ or more gives no new row. **The family contains exactly ~p~ rows.**

3.
   a. A row is a ~p~-tuple of elements of a set with ~a~ elements: **there are $a^p$ rows**. Among them, ~a~ are one-coloured, one for each colour: **so $a^p-a$ of them are not one-coloured**.

      These $a^p-a$ rows are divided into families with no common element, because each row belongs to only one family. By question 2), each of these families contains exactly ~p~ rows. The number $a^p-a$ is therefore ~p~ times the number of these families: **~p~ divides $a^p-a$**. This is Fermat's little theorem.

   b. A necklace corresponds to a family. There are ~a~ families of one-coloured rows, and $\dfrac{a^p-a}{p}$ families of ~p~ rows. **So the number of necklaces is $\dfrac{a^p-a}{p}+a$.**

      For ~p=5~ and ~a=3~:

      $$\dfrac{3^5-3}{5}+3=\dfrac{240}{5}+3=48+3=51$$

      **There are ~51~ necklaces of ~5~ beads with ~3~ colours.**

   c. We take out the common factor ~a~:

      $$a^p-a=a\times(a^{p-1}-1)$$

      The prime number ~p~ divides this product. So it divides ~a~ or $a^{p-1}-1$. Since it does not divide ~a~, **it divides $a^{p-1}-1$**.

4.
   a. If ~n~ were prime, it would divide $2^n-2$, by question 3) a) with ~a=2~. So, **if ~n~ does not divide $2^n-2$, then ~n~ is not prime**.

      For ~n=9~, $2^9-2=510$ and $510=9\times56+6$. The remainder is not zero, so ~9~ does not divide ~510~: **~9~ is not prime**. We have shown this without looking for a divisor.

   b. The remainder of $2^{341}$ in the division by ~341~ is ~2~. So there is an integer ~q~ such that $2^{341}=341\times q+2$, and $2^{341}-2=341\times q$. **The number ~341~ divides $2^{341}-2$: it passes the test.**

   c. We calculate $11\times31=341$: the number ~341~ is not prime, and yet it passes the test. **A number that passes the test is not necessarily prime**: the converse of the theorem is false.

      The test is never wrong when it answers "not prime", but it does not allow us to answer "prime".

5.
   a. Each time we meet a row that is in none of the families already seen, we count one more necklace, then we record all the rows of its family.

      ```python
      from itertools import product

      def colliers(p, a):
          vues = set()
          total = 0
          for x in product(range(a), repeat=p):
              if x not in vues:
                  total = total + 1
                  for k in range(p):
                      vues.add(x[k:] + x[:k])
          return total

      print(colliers(5, 3))
      ```

      The program displays **~51~**, as in question 3) b).

   b. The instruction `colliers(4, 2)` returns **~6~**. The formula would give $\dfrac{14}{4}+2=5.5$, which is not even an integer. It does not apply, because **~4~ is not prime**: the family of BOBO has only ~2~ rows, not ~4~.
