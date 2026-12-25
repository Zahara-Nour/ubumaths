If we put ~4~ socks into ~3~ drawers, one of the drawers contains at least two socks. This obvious fact makes it possible to prove surprising results. Let ~n~ be an integer, $n\geqslant1$. The **pigeonhole principle** states that, if we put more than ~n~ objects into ~n~ drawers, then at least one drawer contains at least ~2~ objects.

To use it, we must say each time what the objects are and what the drawers are.

1. The principle.
   a. Prove the pigeonhole principle, using a proof by contradiction.
   b. Let ~k~ be an integer, $k\geqslant1$. Prove in the same way the general form: if we put more than ~kn~ objects into ~n~ drawers, then at least one drawer contains at least ~k+1~ objects.
   c. We accept that nobody has more than $200\,000$ hairs and that Paris has more than two million inhabitants. Show that at least ~10~ inhabitants of Paris have exactly the same number of hairs.
2. Handshakes. At a meeting of ~n~ people, with $n\geqslant2$, some of them shake hands. Two people shake hands at most once, and nobody shakes their own hand.
   a. What are the possible values of the number of hands shaken by a person?
   b. Can there be at the same time a person who has shaken no hands and a person who has shaken hands with all the others?
   c. Prove that there are two people who have shaken the same number of hands.
3. Five points in a square.
   a. We place ~5~ points in a square of side ~1~, edges included. Prove that two of these points are at a distance less than or equal to $\dfrac{\sqrt{2}}{2}$. *Hint.* Divide the square into ~4~ equal squares.
   b. Show that this result is false with ~4~ points.
4. Fifty-one numbers. We choose ~51~ different integers between ~1~ and ~100~.
   a. Explain why every integer between ~1~ and ~100~ can be written $2^a\times m$, where ~a~ is a natural number and ~m~ an odd integer. How many possible values are there for ~m~?
   b. Prove that, among the ~51~ numbers chosen, there are two such that one divides the other.
   c. Find ~50~ different integers between ~1~ and ~100~ such that none of them divides another.
5. Ten numbers. We choose ~10~ different integers between ~1~ and ~100~.
   a. How many non-empty subsets can be formed with these ~10~ numbers? Show that the sum of the elements of such a subset is between ~1~ and ~955~.
   b. Deduce that two different subsets have the same sum, then that we can find two non-empty subsets **with no element in common** that have the same sum.
   c. The principle says that these subsets exist, but not how to find them: we look for them with Python. Each non-empty subset is encoded by an integer from ~1~ to ~1023~, written in base ~2~: the units digit is ~1~ if the first number is in the subset, the next digit is ~1~ if the second number is in it, and so on. In the list `vus`, the cell numbered `s` contains the first subset found with sum `s`, or the empty list `[]`. Fill in the dotted parts, then run the program.

      ```python
      def meme_somme(nombres):
          vus = [[]] * 956
          for code in range(1, 1024):
              partie = []
              reste = code
              for x in nombres:
                  if reste % 2 == 1:
                      partie.append(.........)
                  reste = reste // 2
              s = .........
              if vus[s] != []:
                  return vus[s], partie
              vus[s] = .........

      liste = [19, 36, 49, 60, 74,
               86, 88, 89, 92, 93]
      print(meme_somme(liste))
      ```

6. Numbers in a line. We write ~n~ natural numbers in a line, with $n\geqslant2$: $u_1$, $u_2$, …, $u_n$. For every integer ~j~ from ~1~ to ~n~, let $S_j=u_1+u_2+\ldots+u_j$.
   a. What are the possible remainders in the Euclidean division of a natural number by ~n~?
   b. Prove that we can find one or more consecutive numbers of the line whose sum is a multiple of ~n~. *Hint.* Look at the remainders of $S_1$, $S_2$, …, $S_n$: either one of them is zero, or two of them are equal.
