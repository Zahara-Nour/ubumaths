Two players, A and B, each stake ~32~ pistoles (old gold coins). They play fair and independent rounds: in each round, each player has one chance in two of winning. The first to win ~3~ rounds takes the ~64~ pistoles. But the game has to stop before the end: how should the money be shared?

In 1654, Blaise Pascal and Pierre de Fermat write to each other about this. Their idea: give each player the **expected value** of the amount he would receive if the game continued. Let ~S~ be the amount, in pistoles, that A would receive. A score of 2 to 1 means that A has won ~2~ rounds and B only one.

Source: correspondence between Blaise Pascal and Pierre de Fermat, 1654.

1. The game stops at 2 to 1.
   a. Represent the rest of the game with a tree diagram.
   b. Calculate the probability that A takes the ~64~ pistoles.
   c. Give the probability distribution of ~S~, then calculate $E(S)$. What is the fair division?
2. The game stops at 2 to 0.
   a. What happens if A wins the next round? And if B wins it?
   b. Using question 1), show that A wins the game with probability $\dfrac{7}{8}$. What is the fair division?
3. The game stops at 1 to 0: Pascal's method.
   a. What are the two possible scores after the next round?
   b. At 1 to 1, what is the probability that A wins the game?
   c. Deduce, with the law of total probability, the probability that A wins the game from 1 to 0. What is the fair division?
4. Still at 1 to 0: Fermat's method. We imagine that A and B play ~4~ more rounds, even if one of them has already won before the fourth.
   a. How many outcomes are there? Why are they equally likely?
   b. Show that A takes the ~64~ pistoles exactly when he wins at least ~2~ of these ~4~ rounds. Why do the unnecessary rounds not change the winner?
   c. Count the outcomes in which A wins at most one round, then find the division of question 3) c) again.
5. Two variations.
   a. The money could be shared in proportion to the rounds already won. What would A receive at 2 to 1? And at 1 to 0? Does this division seem fair?
   b. A is stronger: he wins each round with probability $\dfrac{2}{3}$. What is the fair division at 2 to 1?
