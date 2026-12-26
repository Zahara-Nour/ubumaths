The idea: the two players choose without consulting each other. So we can multiply the probability of Léa's sign by the probability of Max's sign.

1.
   a. We compare the signs two by two:

      | Léa / Max | rock | paper | scissors |
      | --- | --- | --- | --- |
      | rock | draw | Max | Léa |
      | paper | Léa | draw | Max |
      | scissors | Max | Léa | draw |

      The choices are independent: each outcome has probability $\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$. **The ~9~ outcomes are equally likely.**

   b. Léa wins in ~3~ cells of the table, and there is a draw in ~3~ cells. **So $P(G)=\dfrac{3}{9}=\dfrac{1}{3}$ and $P(N)=\dfrac{3}{9}=\dfrac{1}{3}$.** Max also wins in ~3~ cells, with probability $\dfrac{1}{3}$. **The game is fair**: both players have the same chances.
   c. Léa plays paper with probability $P(F)=\dfrac{1}{3}$. The event $F\cap G$ is a single cell, paper against rock: $P(F\cap G)=\dfrac{1}{9}$. We compare with the product:

      $$P(F)\times P(G)=\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$$

      The value is the same. **The events ~F~ and ~G~ are independent.** Against a player who plays at random, playing paper does not change Léa's chances.

2.
   a. The choices are still independent: whatever Léa plays, the probabilities of Max's signs are the same. The signs are shortened: Ro, Pa, Sc.

      ```probtree
      Ro:1/3
        Ro:1/2
        Pa:1/4
        Sc:1/4
      Pa:1/3
        Ro:1/2
        Pa:1/4
        Sc:1/4
      Sc:1/3
        Ro:1/2
        Pa:1/4
        Sc:1/4
      ```

   b. Léa wins along three paths: rock against scissors, paper against rock, scissors against paper. We multiply along each path, then we add:

      $$\begin{align*} P(G) &= \dfrac{1}{3}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{2}+\dfrac{1}{3}\times\dfrac{1}{4} \\ &= \dfrac{1}{12}+\dfrac{2}{12}+\dfrac{1}{12} \\ &= \dfrac{1}{3} \end{align*}$$

      **We still have $P(G)=\dfrac{1}{3}$.** As long as Léa plays at random, Max's habit gains her nothing.

   c. If Léa plays paper, she wins when Max plays rock. **So $P_F(G)=\dfrac{1}{2}$.** But $P(G)=\dfrac{1}{3}$: these probabilities are different. **The events ~F~ and ~G~ are no longer independent.**

      If Léa plays rock, she wins with probability $\dfrac{1}{4}$; the same goes for scissors. **So Léa should always play paper**: she then wins, on average, one round in two. At least as long as Max does not change his habit!

      The **choices** of the two players are still independent. It is the events “playing paper” and “winning” which no longer are.

3.
   a. In each round, Léa wins with probability $\dfrac{1}{3}$ and does not win with probability $\dfrac{2}{3}$. The rounds are independent: these probabilities are the same at each level.

      ```probtree
      G:1/3
        G:1/3
          G:1/3
          \overline{G}:2/3
        \overline{G}:2/3
          G:1/3
          \overline{G}:2/3
      \overline{G}:2/3
        G:1/3
          G:1/3
          \overline{G}:2/3
        \overline{G}:2/3
          G:1/3
          \overline{G}:2/3
      ```

   b. Only one path gives three wins. **Léa wins all three rounds with probability $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$.**

      The complement of “winning at least one round” is “winning none”. This event has probability $\left(\dfrac{2}{3}\right)^3=\dfrac{8}{27}$. We work out:

      $$1-\dfrac{8}{27}=\dfrac{19}{27}\approx0.704$$

      **Léa wins at least one round with probability $\dfrac{19}{27}$**, which is about ~70~ times out of ~100~.

   c. Three paths give exactly two wins: the round she does not win is the first, the second or the third. Each path has the same probability:

      $$\begin{align*} \dfrac{1}{3}\times\dfrac{1}{3}\times\dfrac{2}{3} &= \dfrac{2}{27} \\ 3\times\dfrac{2}{27} &= \dfrac{6}{27}=\dfrac{2}{9} \end{align*}$$

      **Léa wins exactly two rounds with probability $\dfrac{2}{9}$**, which is about ~22~ times out of ~100~.

4.
   a. A round is not a draw with probability $P(\overline{N})=1-\dfrac{1}{3}=\dfrac{2}{3}$. When Léa wins, it is not a draw, so $P(\overline{N}\cap G)=P(G)=\dfrac{1}{3}$. We get:

      $$\begin{align*} P_{\overline{N}}(G) &= \dfrac{P(\overline{N}\cap G)}{P(\overline{N})} \\ &= \dfrac{1}{3}\div\dfrac{2}{3} \\ &= \dfrac{1}{2} \end{align*}$$

      **We have $P_{\overline{N}}(G)=\dfrac{1}{2}$**: when a round has a winner, it is Léa one time in two. By replaying the draws, we get a game as fair as tossing a coin.

   b. The rounds are independent. We multiply along the path:

      $$\left(\dfrac{1}{3}\right)^4=\dfrac{1}{81}\approx0.012$$

      **The probability of four draws in a row is $\dfrac{1}{81}$.** This is rare: it happens a little more than once in ~100~.
