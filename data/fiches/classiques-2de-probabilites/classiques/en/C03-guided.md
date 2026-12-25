This problem comes from the book *Calcul des probabilités* by Joseph Bertrand (1889). Three boxes each have two drawers, with one coin in each drawer. Box 1 contains two gold coins. Box 2 contains two silver coins. Box 3 contains one gold coin and one silver coin.

We choose a box at random, then one of its drawers at random: the coin is gold. What is the probability that the other coin in the box is gold?

Here is a tempting answer: "It is not box 2. There are two boxes left, so the probability is $\dfrac{1}{2}$." We are going to see that it is wrong.

1. Counting the coins.
   a. Show that each of the six coins has probability $\dfrac{1}{6}$ of being drawn.
   b. Among the gold coins, how many are in box 1? Answer the problem.
2. With a tree diagram. Let $C_1$, $C_2$ and $C_3$ be the events "box 1 (2, 3) is chosen", and $R$ the event "the coin drawn is gold".
   a. Represent the situation with a probability tree diagram.
   b. Work out $P(C_1\cap R)$ and $P(C_3\cap R)$. Each path of the tree is an outcome: by adding the probabilities of the paths for which $R$ occurs, work out $P(R)$.
   c. Work out $P_R(C_1)$ and $P_R(C_3)$. Find the answer to the problem again.
   d. Boxes 1 and 3 were equally likely at the start. Why are they no longer equally likely once we see a gold coin?
3. With numbers of games. Imagine ~600~ games, shared out as the model predicts.
   a. Copy and complete the table.

      | | $C_1$ | $C_2$ | $C_3$ | Total |
      | --- | --- | --- | --- | --- |
      | Gold | | | | |
      | Silver | | | | |
      | Total | | | | $600$ |

   b. Find $P_R(C_1)$ again.
4. A proof by contradiction, like Bertrand's. We suppose that the tempting answer is right: after a gold coin, the other coin is gold one time in two. In the same way, after a silver coin, the other one is silver one time in two.
   a. Out of the ~600~ games, how many would be played with a box containing two identical coins?
   b. How many are there in reality? Conclude.
5. A variation. There is now one box with two gold coins and ~m~ boxes with one gold coin and one silver coin. We choose a box, then a drawer, at random: the coin is gold.
   a. Take ~m=9~. What is the probability that we chose the box with two gold coins? Compare it with its value before opening the drawer.
   b. Show that, for any ~m~, this probability is $\dfrac{2}{m+2}$.
   c. From which value of ~m~ is it less than ~0.01~?
