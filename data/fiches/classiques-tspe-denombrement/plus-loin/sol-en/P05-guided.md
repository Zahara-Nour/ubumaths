We start from a single person and look at all the lines that start from there: since there are only two colours, one of them comes up often. This is enough to conclude.

1.
   a. **~5~ lines** start from A, one to each of the other people. These ~5~ lines are sorted into ~2~ colours. By the pigeonhole principle, **at least ~3~ lines have the same colour**.

   b. If one of the lines of the triangle XYZ is blue, for example the one joining X and Y, then the three lines between A, X and Y are blue: **the triangle AXY is uniform**, and these three people are all friends with one another.

      If none of these lines is blue, all three are orange: **the triangle XYZ is uniform**, and these three people are all strangers to one another.

   c. If the three lines of the same colour are orange, the reasoning is the same with the two colours swapped. In every case, there is a uniform triangle. **Among six people, there are always three who are all friends with one another, or three who are all strangers to one another.**

2. Here is the required colouring.

   ```figure
   fenetre: -2.4 ; 2.4 ; -2.1 ; 2.4
   description: A regular pentagon. The 5 sides are solid blue lines; the 5 diagonals are dotted orange lines.
   ---
   A = point(0, 2, etiquette="aucune", couleur="noir")
   B = point(1.902, 0.618, etiquette="aucune", couleur="noir")
   C = point(1.176, -1.618, etiquette="aucune", couleur="noir")
   D = point(-1.176, -1.618, etiquette="aucune", couleur="noir")
   E = point(-1.902, 0.618, etiquette="aucune", couleur="noir")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, D, couleur="bleu", epaisseur=2)
   segment(D, E, couleur="bleu", epaisseur=2)
   segment(E, A, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="orange", trait="pointilles", epaisseur=2)
   segment(C, E, couleur="orange", trait="pointilles", epaisseur=2)
   segment(E, B, couleur="orange", trait="pointilles", epaisseur=2)
   segment(B, D, couleur="orange", trait="pointilles", epaisseur=2)
   segment(D, A, couleur="orange", trait="pointilles", epaisseur=2)
   ```

   **No blue triangle.** The two blue neighbours of a point are the two points placed just before and just after it on the pentagon. These two points are not neighbours: they are joined in orange. So two blue lines starting from the same point never complete to a blue triangle.

   **No orange triangle.** A point is joined in orange to the two points of the opposite side. These two points are neighbours: they are joined in blue. So two orange lines starting from the same point never complete to an orange triangle.

   **No triangle is uniform: the result is no longer true with five people.** So six is the smallest suitable number of people.

3.
   a. A triangle is a combination of ~3~ points chosen from ~6~: there are **$\dbinom{6}{3}=20$ triangles**.

      A uniform triangle contains **no** two-coloured angle. In a triangle that is not uniform, two sides have the same colour and the third has the other colour. The angle formed by the two sides of the same colour is not two-coloured; the two others are. So it contains **exactly ~2~** two-coloured angles.

   b. To form a two-coloured angle at this point, we choose a blue line (~b~ choices), then an orange line (~5-b~ choices). By the multiplication principle, there are **~b(5-b)~** of them. We calculate this number for all the values of ~b~: it is ~0~ for ~b=0~ and ~b=5~, ~4~ for ~b=1~ and ~b=4~, ~6~ for ~b=2~ and ~b=3~. **So it is always less than or equal to ~6~.**

   c. There are ~6~ points, so **at most $6\times6=36$ two-coloured angles**. Each two-coloured angle belongs to only one triangle, formed by the ends of its two lines. Each triangle that is not uniform contains ~2~ of them. So the number of these triangles is **at most $\dfrac{36}{2}=18$**.

      But there are ~20~ triangles, and ~20-18=2~. **There are always at least two uniform triangles.**

   d. There are $\dbinom{6}{2}=15$ lines, and ~2~ possible colours for each: **$2^{15}=32\,768$ colourings**.

      ```python
      from itertools import combinations
      from itertools import product

      traits = list(combinations(range(6), 2))
      triangles = list(combinations(range(6), 3))
      minimum = 20
      for couleurs in product([0, 1], repeat=15):
          lien = dict(zip(traits, couleurs))
          unis = 0
          for i, j, k in triangles:
              x = lien[i, j]
              y = lien[i, k]
              z = lien[j, k]
              if x == y and y == z:
                  unis = unis + 1
          if unis < minimum:
              minimum = unis
      print(minimum)
      ```

      The program displays **~2~**. It confirms question 3) c), and it also shows that we cannot do better: some colourings have exactly two uniform triangles.

4.
   a. A is joined to ~9~ people. If A had at most ~3~ friends and at most ~5~ strangers, there would be at most ~8~ people. This is impossible: **A has at least ~4~ friends or at least ~6~ strangers**.

   b. If two of these four people are friends, they form with A **three people who are all friends with one another**. Otherwise, these four people are all strangers to one another: they are **four people who are all strangers to one another**.

   c. By question 1), among these six people, there are three who are all friends with one another or three who are all strangers to one another. In the first case, we have finished. In the second, we add A, who is a stranger to these three people: we obtain **four people who are all strangers to one another**.

      **In every case, the result is proved for ten people.**

5.
   a. A is joined to ~16~ people. If each of the three colours appeared at most ~5~ times, there would be at most $3\times5=15$ lines. **So one colour appears at least ~6~ times.**

   b. Suppose that this colour is blue; the reasoning is the same for the two others. We look at the lines that join to one another six people joined to A in blue.

      If one of these lines is blue, it forms a blue triangle with A. Otherwise, these lines have only two colours, orange and grey. We then have six points and two colours: by question 1), there is a uniform triangle.

      **Among seventeen people and with three kinds of links, there is always a uniform triangle.**

6.
   a. A line corresponds to a pair of people: there are **$\dbinom{10}{2}=45$** of them. The tosses are independent, so the probability that the ~45~ lines are all blue is $\dfrac{1}{2^{45}}$. It is the same for orange. These two events are mutually exclusive, so the probability that the group is uniform is:

      $$\dfrac{1}{2^{45}}+\dfrac{1}{2^{45}}=\dfrac{2}{2^{45}}=\dfrac{1}{2^{44}}$$

   b. There are $\dbinom{100}{10}$ groups of ~10~ people. The probability that at least one of them is uniform is less than or equal to the sum of their probabilities, which are all equal to $\dfrac{1}{2^{44}}$:

      $$\dfrac{17\,310\,309\,456\,440}{2^{44}}\approx0.984$$

      **So this probability is less than ~0.99~.**

   c. The complementary event, "no group of ~10~ people is uniform", therefore has a probability greater than ~0.01~. This probability is not zero: at least one result of the tosses makes this event occur. **So there is a gathering of ~100~ people without ~10~ people who are all friends with one another and without ~10~ people who are all strangers to one another.**

      **And yet we have not found any example**: the proof guarantees that there is one, without showing it. This is what makes this method so original: chance is used to prove a result that is certain.
