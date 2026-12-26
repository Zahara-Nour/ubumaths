In the game of rock-paper-scissors, two players show a hand sign at the same time. Rock beats scissors, scissors beat paper and paper beats rock. If both signs are the same, it is a draw.

Léa and Max play without consulting each other: their choices are independent. For one round, let ~G~ be the event “Léa wins”, ~N~ the event “it is a draw” and ~F~ the event “Léa plays paper”.

1. Two random players. Each one chooses each sign with probability $\dfrac{1}{3}$.
   a. Copy and complete the table with the result of the round: “Léa”, “Max” or “draw”. Léa's signs are in the rows, Max's in the columns. What is the probability of each of the ~9~ outcomes?

      | Léa / Max | rock | paper | scissors |
      | --- | --- | --- | --- |
      | rock | $\ldots$ | $\ldots$ | $\ldots$ |
      | paper | $\ldots$ | $\ldots$ | $\ldots$ |
      | scissors | $\ldots$ | $\ldots$ | $\ldots$ |

   b. Work out $P(G)$ and $P(N)$. Is the game fair?
   c. Work out $P(F)$ and $P(F\cap G)$. Are the events ~F~ and ~G~ independent? Interpret the result.
2. Max has a habit. He plays rock with probability $\dfrac{1}{2}$, paper with probability $\dfrac{1}{4}$ and scissors with probability $\dfrac{1}{4}$. Léa does not know this: she still plays at random.
   a. Copy and complete the tree diagram: first Léa's sign, then Max's. The signs are shortened: Ro, Pa, Sc.

      ```probtree
      Ro:...
        Ro:...
        Pa:...
        Sc:...
      Pa:...
        Ro:...
        Pa:...
        Sc:...
      Sc:...
        Ro:...
        Pa:...
        Sc:...
      ```

   b. Find the paths where Léa wins, then work out $P(G)$.
   c. Give $P_F(G)$, the probability of ~G~ given ~F~. Are the events ~F~ and ~G~ still independent? Léa finds out about Max's habit: what should she play?
3. Three rounds. Both players play at random again, as in question 1). The three rounds are independent.
   a. Draw a tree diagram with three levels, using the events ~G~ and $\overline{G}$ for each round.
   b. Work out the probability that Léa wins all three rounds, then the probability that she wins at least one.
   c. Work out the probability that she wins exactly two rounds.
4. Replaying the draws. Both players still play at random. When there is a draw, the round is played again, until there is a winner.
   a. Work out $P_{\overline{N}}(G)$, the probability that Léa wins a round given that it is not a draw. Interpret the result.
   b. Work out the probability of four draws in a row. Does this happen often?
