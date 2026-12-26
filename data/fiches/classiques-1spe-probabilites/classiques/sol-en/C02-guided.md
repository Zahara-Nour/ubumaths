The division does not depend on what has been played, but on what **could still happen**: we calculate the probability that each player has of winning the game.

1.
   a. There are at most two rounds left. If A wins the first one, the game is over. On the tree diagram, we write the winner of each round.

      ```probtree
      A:1/2
      B:1/2
        A:1/2
        B:1/2
      ```

   b. A wins the game if he wins the first round, or if he loses it and wins the next one:

      $$\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{3}{4}$$

   c. A receives ~64~ pistoles if he wins the game, and nothing otherwise.

      | $s$ | $0$ | $64$ |
      | --- | --- | --- |
      | $P(S=s)$ | $\dfrac{1}{4}$ | $\dfrac{3}{4}$ |

      $$E(S)=0\times\dfrac{1}{4}+64\times\dfrac{3}{4}=48$$

      The fair division is **~48~ pistoles for A and ~16~ for B**.

2.
   a. If A wins, he has ~3~ rounds and takes everything. If B wins, the score becomes 2 to 1: this is the situation of question 1).
   b. From 2 to 1, A wins the game with probability $\dfrac{3}{4}$. So, from 2 to 0:

      $$\dfrac{1}{2}\times1+\dfrac{1}{2}\times\dfrac{3}{4}=\dfrac{7}{8}$$

      Since $64\times\dfrac{7}{8}=56$, the fair division is **~56~ pistoles for A and ~8~ for B**.

3.
   a. The score becomes **2 to 0** if A wins, **1 to 1** if B wins.
   b. At 1 to 1, the two players are in exactly the same situation: A wins the game with probability $\dfrac{1}{2}$.
   c. The next round is won by A or by B, with probability $\dfrac{1}{2}$ each. By the law of total probability, A wins the game with probability:

      $$\dfrac{1}{2}\times\dfrac{7}{8}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{11}{16}$$

      Since $64\times\dfrac{11}{16}=44$, the fair division is **~44~ pistoles for A and ~20~ for B**. We notice that ~44~ is the mean of ~56~ (A's share at 2 to 0) and ~32~ (his share at 1 to 1).

4.
   a. Each round has ~2~ possible results, so there are ~2^4=16~ outcomes. The rounds are independent and fair: each outcome has probability $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$. They are **equally likely**.
   b. A has already won one round, B none.

      If A wins at least ~2~ of the ~4~ rounds, he reaches ~3~ wins. B then wins at most ~2~: he never reaches ~3~. A wins the game.

      If A wins at most one of the ~4~ rounds, he has at most ~2~ wins and B has at least ~3~: B wins the game.

      In ~4~ rounds, **only one of the two players can reach ~3~ wins**. Once he has them, the following rounds do not allow the other player to reach them too: they do not change the winner.
   c. There is one outcome in which A wins no round, and ~4~ outcomes in which he wins only one (the first, the second, the third or the fourth). That makes ~5~ outcomes, so ~16-5=11~ outcomes in which A wins at least ~2~ rounds. A wins the game with probability $\dfrac{11}{16}$: we find **~44~ and ~20~ pistoles** again.

5.
   a. At 2 to 1, A would receive $\dfrac{2}{3}\times64\approx42.67$ pistoles, instead of ~48~. At 1 to 0, he would receive **all ~64~ pistoles**, although he has won only one round and B can still win the game. This division is not fair: it looks at the past, and not at each player's chances.
   b. A loses only if he loses both rounds, with probability $\left(\dfrac{1}{3}\right)^2=\dfrac{1}{9}$. So he wins the game with probability $\dfrac{8}{9}$.

      $$64\times\dfrac{8}{9}=\dfrac{512}{9}\approx56.89$$

      The fair division is **about ~56.89~ pistoles for A and ~7.11~ for B**.
