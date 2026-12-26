In each question, the whole art lies in choosing the drawers well: there must be fewer of them than objects.

1.
   a. Suppose that each drawer contains at most ~1~ object. Then the ~n~ drawers contain at most ~n~ objects in total. But we put away more than ~n~ objects: this is a contradiction. **So at least one drawer contains at least ~2~ objects.**
   b. Suppose that each drawer contains at most ~k~ objects. Then the ~n~ drawers contain at most ~kn~ objects in total. But we put away more than ~kn~ of them: this is a contradiction. **So at least one drawer contains at least ~k+1~ objects.**
   c. The objects are the inhabitants. The drawers are the possible numbers of hairs, from ~0~ to $200\,000$: there are $200\,001$ of them. We calculate $9\times200\,001=1\,800\,009$. Paris has more than two million inhabitants, so more than $1\,800\,009$. By the general form with ~k=9~, one drawer contains at least ~10~ inhabitants. **At least ~10~ inhabitants have exactly the same number of hairs.**

2.
   a. A person can shake hands with ~0~ to ~n-1~ other people: **the possible values are the ~n~ integers from ~0~ to ~n-1~**.
   b. **No.** The one who has shaken hands with all the others has, in particular, shaken hands with the one who has shaken no hands: this is a contradiction. So the values ~0~ and ~n-1~ cannot appear together.
   c. The objects are the ~n~ people, the drawers are the numbers of hands shaken. From question 2) b), at least one of the values ~0~ and ~n-1~ does not appear: there remain at most ~n-1~ drawers. There are more people than drawers. **So at least two people have shaken the same number of hands.**

3.
   a. We divide the square into ~4~ squares of side $\dfrac{1}{2}$, edges included. Each point is in at least one of these small squares; if it is on a common edge, we choose one of them. The objects are the ~5~ points, the drawers are the ~4~ small squares: at least two points are in the same small square.

      ```figure
      fenetre: -0.4 ; 4.4 ; -0.4 ; 4.4
      taille: petite
      description: A square divided into 4 equal squares by dashed lines, with 5 points. Two of the points, joined by an orange segment, are in the same small square, at the bottom right.
      ---
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="noir", epaisseur=2)
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="noir", epaisseur=2)
      segment(point(4, 4, visible=faux), point(0, 4, visible=faux), couleur="noir", epaisseur=2)
      segment(point(0, 4, visible=faux), point(0, 0, visible=faux), couleur="noir", epaisseur=2)
      segment(point(2, 0, visible=faux), point(2, 4, visible=faux), couleur="noir", trait="tirets")
      segment(point(0, 2, visible=faux), point(4, 2, visible=faux), couleur="noir", trait="tirets")
      segment(point(2.5, 1.4, visible=faux), point(3.4, 0.6, visible=faux), couleur="orange", epaisseur=2)
      P1 = point(0.7, 3.3, etiquette="aucune", couleur="bleu")
      P2 = point(3.1, 3.4, etiquette="aucune", couleur="bleu")
      P3 = point(0.9, 0.9, etiquette="aucune", couleur="bleu")
      P4 = point(2.5, 1.4, etiquette="aucune", couleur="bleu")
      P5 = point(3.4, 0.6, etiquette="aucune", couleur="bleu")
      ```

      In a small square, the x-coordinates of two points differ by at most $\dfrac{1}{2}$, and so do their y-coordinates. By Pythagoras' theorem, their distance ~d~ satisfies:

      $$d^2\leqslant\left(\dfrac{1}{2}\right)^2+\left(\dfrac{1}{2}\right)^2=\dfrac{1}{2}$$

      So $d\leqslant\sqrt{\dfrac{1}{2}}=\dfrac{\sqrt{2}}{2}$. **Two points are indeed at a distance less than or equal to $\dfrac{\sqrt{2}}{2}$.**
   b. We place the ~4~ points at the vertices of the square. The distances between them are ~1~ (the sides) and $\sqrt{2}$ (the diagonals). They are all greater than $\dfrac{\sqrt{2}}{2}\approx0.707$. **Four points are not enough.**

4.
   a. We divide the integer by ~2~ as long as it is even. It gets smaller each time, so we stop after ~a~ divisions, at an odd number ~m~: the integer is equal to $2^a\times m$. For example, $88=2^3\times11$. The number ~m~ is an odd integer between ~1~ and ~99~: **there are ~50~ possible values**.
   b. The objects are the ~51~ numbers chosen, the drawers are the ~50~ values of ~m~. So at least two numbers have the same value of ~m~. We write them $2^a\times m$ and $2^c\times m$, with ~a<c~, because they are different. Then:

      $$2^c\times m=2^{c-a}\times\left(2^a\times m\right)$$

      The number $2^{c-a}$ is an integer. **So the smaller of the two numbers divides the other.**
   c. **The integers from ~51~ to ~100~ work.** There are ~50~ of them. A multiple of one of them, other than itself, is at least its double, so at least ~102~: it is not in the list.

5.
   a. A set with ~10~ elements has $2^{10}=1\,024$ subsets. We remove the empty subset: **there are $1\,023$ non-empty subsets**. A non-empty subset contains at least one integer greater than or equal to ~1~, so its sum is at least ~1~. The greatest possible sum is that of the ~10~ greatest integers:

      $$91+92+\ldots+100=10\times\dfrac{91+100}{2}=955$$

      **So the sums are between ~1~ and ~955~.**
   b. The objects are the $1\,023$ non-empty subsets, the drawers are the ~955~ possible sums. There are more objects than drawers: **two different subsets ~A~ and ~B~ have the same sum**.

      We remove from ~A~ and ~B~ their common elements. We remove the same amount from both sums: they remain equal. The two subsets obtained no longer have any element in common. If one were empty, its sum would be zero, so the other would also have a sum of zero, and would be empty. We would then have ~A=B~, which is false. **So we get two non-empty subsets, with no element in common, with the same sum.**
   c. The number `x` joins the subset when the corresponding digit is ~1~. We then calculate the sum, and we store the subset if this sum is new:

      ```python
      def meme_somme(nombres):
          vus = [[]] * 956
          for code in range(1, 1024):
              partie = []
              reste = code
              for x in nombres:
                  if reste % 2 == 1:
                      partie.append(x)
                  reste = reste // 2
              s = sum(partie)
              if vus[s] != []:
                  return vus[s], partie
              vus[s] = partie

      liste = [19, 36, 49, 60, 74,
               86, 88, 89, 92, 93]
      print(meme_somme(liste))
      ```

      The program prints `([86, 88], [36, 49, 89])`. **Indeed, $86+88=174$ and $36+49+89=174$.** These two subsets have no element in common.

6.
   a. **The possible remainders are the ~n~ integers from ~0~ to ~n-1~.**
   b. We consider two cases.

      **First case: one of the sums $S_j$ has remainder ~0~.** Then $u_1+u_2+\ldots+u_j$ is a multiple of ~n~: the first ~j~ numbers work.

      **Second case: no remainder is zero.** The objects are the ~n~ sums $S_1$, …, $S_n$, the drawers are the ~n-1~ possible remainders, from ~1~ to ~n-1~. So two sums $S_i$ and $S_j$, with ~i<j~, have the same remainder. Their difference is a multiple of ~n~:

      $$S_j-S_i=u_{i+1}+u_{i+2}+\ldots+u_j$$

      This is the sum of consecutive numbers of the line. **In all cases, we have found consecutive numbers whose sum is a multiple of ~n~.**

      *Example.* For ~n=5~ and the line 3, 1, 4, 1, 7, the sums are 3, 4, 8, 9, 16. The remainders of $S_1=3$ and $S_3=8$ are equal to ~3~, and $S_3-S_1=1+4=5$ is indeed a multiple of ~5~.
