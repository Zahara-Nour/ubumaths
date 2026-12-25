This puzzle was made popular by Martin Gardner in 1959. A family with two children is chosen at random. We write G for a girl and B for a boy, starting with the elder child: GB means that the elder child is a girl and the younger one a boy.

**The model.** We assume that GG, GB, BG and BB are equally likely. This is a simple hypothesis: in reality, slightly more boys than girls are born.

We consider the events:

- $D$: "the family has two girls";
- $A$: "the elder child is a girl";
- $M$: "the family has at least one girl".

1. Three probabilities.
   a. Work out $P(D)$.
   b. We learn that the elder child is a girl. Which families are left? Deduce $P_A(D)$.
   c. We only learn that there is at least one girl. Work out $P(M)$, then $P_M(D)$.
2. With numbers of families. Imagine ~400~ families, ~100~ of each type.
   a. Copy the table and complete it with numbers of families.

      | | GG | GB | BG | BB | Total |
      | --- | --- | --- | --- | --- | --- |
      | The elder child is a girl | | | | | |
      | At least one girl | | | | | |

   b. Find $P_A(D)$ and $P_M(D)$ again.
   c. Explain why these two probabilities are different.
3. Another way of learning the information. We ring the doorbell of a family chosen at random. One of the two children, chosen at random, opens the door. Let $O$ be the event "a girl opens the door".
   a. Among the ~400~ families of question 2), in how many does a girl open the door, on average? First find this number for each of the four types.
   b. Deduce $P_O(D)$.
   c. When a girl opens the door, we know that there is at least one girl. Why do we not find $P_M(D)$?
4. A simulation. The instruction `randint(0, 1)` returns ~0~ or ~1~ at random; here, ~1~ stands for a girl. The function `frequency(n)` simulates ~n~ families. Among those with at least one girl, it returns the relative frequency of those with two.
   a. Fill in the dotted lines.

      ```python
      from random import randint

      def frequency(n):
          one = 0
          two = 0
          for k in range(n):
              elder = randint(0, 1)
              younger = randint(0, 1)
              if .........:
                  one = one + 1
                  if .........:
                      two = two + 1
          return .........
      ```

   b. What number should the result of `frequency(10000)` be close to?
5. The day of birth. We ask the family: "Do you have at least one girl born on a Tuesday?" They answer yes. For each child, we assume that the ~14~ possibilities (girl or boy, and day of the week) are equally likely. We also assume that all the pairs of possibilities (elder, younger) are equally likely.
   a. How many pairs are there altogether?
   b. Show that ~27~ pairs contain at least one girl born on a Tuesday. You may imagine a table with ~14~ rows and ~14~ columns.
   c. Among these ~27~ pairs, how many are made up of two girls?
   d. Deduce the probability that the family has two girls. Compare it with $P_A(D)$ and $P_M(D)$, then comment.
