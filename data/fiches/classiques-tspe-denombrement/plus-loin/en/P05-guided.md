Six people are brought together at random. Any two people are either friends or strangers to each other. Can we be sure that among them there are three people who are all friends with one another, or three people who are all strangers to one another?

**The drawing.** We represent each person by a point, and join all the points in pairs: with a solid blue line if the two people are friends, with a dotted orange line if they are strangers. Three points form a triangle. A triangle is **uniform** if its three sides have the same colour. The question becomes: is there always a uniform triangle?

**The pigeonhole principle.** We put objects into drawers. If ~5~ objects are put into ~2~ drawers, one of the drawers contains at least ~3~ of them: otherwise, each would contain at most ~2~, which would make at most ~4~ objects. Here, the objects will be lines and the drawers will be colours.

1. **With six people.** Choose one of the six people and call this person A.
   a. How many lines start from A? Show that at least three of these lines have the same colour.
   b. Suppose that three of these lines are blue and join A to three people X, Y and Z. What happens if one of the three lines of the triangle XYZ is blue? What if none of them is blue?
   c. Conclude for six people, without forgetting the other colour.
2. **With five people.** Place five points at the vertices of a regular pentagon. Colour the ~5~ sides blue and the ~5~ diagonals orange. Show that no triangle is uniform. Is the result of question 1) still true with five people?
3. **Counting better.** Let us return to six people. We will show that there are always at least **two** uniform triangles. Two lines of different colours starting from the same point are called a **two-coloured angle**.
   a. How many triangles are there altogether? How many two-coloured angles are there in a uniform triangle? In a triangle that is not uniform?
   b. From one of the points start ~b~ blue lines and ~5-b~ orange lines. Show that there are ~b(5-b)~ two-coloured angles at this point, and that this number is less than or equal to ~6~.
   c. Deduce that there are at most ~36~ two-coloured angles altogether, then at most ~18~ triangles that are not uniform. Conclude.
   d. How many ways are there to colour the lines joining six points? The following program tries them all and looks for the smallest number of uniform triangles. The colours are coded ~0~ and ~1~, the people are numbered from ~0~ to ~5~, and `lien[i, j]` is the colour of the line between `i` and `j`. Fill in the dots, then run the program.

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
              z = ............
              if x == y and y == z:
                  unis = unis + 1
          if unis < minimum:
              minimum = ......
      print(minimum)
      ```

4. **With ten people.** We want to show that, among ten people, there are always three people who are all friends with one another, or **four** people who are all strangers to one another. Choose a person A.
   a. Show that, among the others, A has at least ~4~ friends or at least ~6~ strangers.
   b. Suppose that A has four friends. Conclude in this case, depending on whether two of these four people are friends or not.
   c. Suppose that A has six strangers. Conclude using question 1).
5. **Three kinds of links.** Seventeen people are brought together. Any two people are friends, colleagues or strangers: we now use three colours, for example blue, orange and grey.
   a. Choose a person A. Show that at least ~6~ of the lines starting from A have the same colour.
   b. By studying the lines that join these six people to one another, show that there is always a uniform triangle.
6. **Proving with the help of chance.** We now try to avoid uniform groups. Is there a gathering of ~100~ people that contains neither ~10~ people who are all friends with one another, nor ~10~ people who are all strangers to one another? For each pair of people, we choose the colour of the line by tossing a coin; the coin is fair and the tosses are independent. A group of ~10~ people is **uniform** if all the lines joining these people have the same colour.

   *A tool.* For two events ~E~ and ~F~, $P(E\cup F)=P(E)+P(F)-P(E\cap F)$, so $P(E\cup F)\leqslant P(E)+P(F)$. By adding the events one by one, we obtain the same thing for several events: the probability that at least one of them occurs is less than or equal to the sum of their probabilities.

   a. Choose a group of ~10~ people. How many lines join these people to one another? Show that the probability that this group is uniform is $\dfrac{1}{2^{44}}$.
   b. We are given $\dbinom{100}{10}=17\,310\,309\,456\,440$. Show that the probability that at least one group is uniform is less than ~0.99~.
   c. Deduce that the required gathering exists. Have we found an example?
