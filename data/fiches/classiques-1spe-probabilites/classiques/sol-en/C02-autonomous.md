A receives ~64~ pistoles if he wins the game, and nothing otherwise. If ~p~ is the probability that he wins the game, the expected value of the amount he receives is $64\times p+0\times(1-p)=64p$. So we only need to calculate ~p~ for each score.

1. There are at most two rounds left. If A wins the first one, the game is over. On the tree diagram, we write the winner of each round.

   ```probtree
   A:1/2
   B:1/2
     A:1/2
     B:1/2
   ```

   $$p=\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{3}{4}$$

   Since $64\times\dfrac{3}{4}=48$, the fair division is **~48~ pistoles for A and ~16~ for B**.

2. **At 2 to 0.** If A wins the next round, he wins the game. If B wins it, the score is 2 to 1, and A then wins the game with probability $\dfrac{3}{4}$. By the law of total probability:

   $$p=\dfrac{1}{2}\times1+\dfrac{1}{2}\times\dfrac{3}{4}=\dfrac{7}{8}$$

   Since $64\times\dfrac{7}{8}=56$, the fair division is **~56~ pistoles for A and ~8~ for B**.

   **At 1 to 0.** After the next round, the score is 2 to 0 or 1 to 1. At 1 to 1, the two players are in the same situation: A wins the game with probability $\dfrac{1}{2}$. So:

   $$p=\dfrac{1}{2}\times\dfrac{7}{8}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{11}{16}$$

   Since $64\times\dfrac{11}{16}=44$, the fair division is **~44~ pistoles for A and ~20~ for B**.

3. At 1 to 0, A needs ~2~ wins and B needs ~3~. In ~4~ rounds, if A wins at least ~2~, B wins at most ~2~: A wins the game. If A wins at most one, B wins at least ~3~: B wins the game. **So only one player can reach his goal in ~4~ rounds**: playing unnecessary rounds does not change the winner.

   There are ~2^4=16~ outcomes. They are equally likely, because the rounds are fair and independent. A wins at most one round in ~1+4=5~ outcomes: no round won, or only one, in one of the ~4~ positions. He wins at least ~2~ in the other ~11~. We find $p=\dfrac{11}{16}$ and the division **~44~ and ~20~** again.

4. At 2 to 1, A loses only if he loses two rounds in a row, with probability $\left(\dfrac{1}{3}\right)^2=\dfrac{1}{9}$. So $p=\dfrac{8}{9}$ and:

   $$64\times\dfrac{8}{9}=\dfrac{512}{9}\approx56.89$$

   The fair division is **about ~56.89~ pistoles for A and ~7.11~ for B**.

   The proportional division would give A two thirds of the money, about ~42.67~ pistoles, whatever the strength of the players. This is less than his fair share, even between players of equal strength (~48~): this division looks at the past rounds, and not at the chances of winning the game.
