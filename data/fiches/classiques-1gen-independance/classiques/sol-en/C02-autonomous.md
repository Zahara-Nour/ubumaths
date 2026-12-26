The idea: the two players choose without consulting each other. So we can multiply the probability of Léa's sign by the probability of Max's sign.

1.
   a. We write the result of the round in a table, with Léa's signs in the rows and Max's in the columns:

      | Léa / Max | rock | paper | scissors |
      | --- | --- | --- | --- |
      | rock | draw | Max | Léa |
      | paper | Léa | draw | Max |
      | scissors | Max | Léa | draw |

      The choices are independent: each of the ~9~ outcomes has probability $\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$. Léa wins in ~3~ cells, and there is a draw in ~3~ cells. **Léa wins with probability $\dfrac{3}{9}=\dfrac{1}{3}$, and there is a draw with probability $\dfrac{1}{3}$.**

   b. We have $P(F)=\dfrac{1}{3}$ and $P(G)=\dfrac{1}{3}$. The event $F\cap G$ is a single cell, paper against rock: $P(F\cap G)=\dfrac{1}{9}$. And:

      $$P(F)\times P(G)=\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$$

      The value is the same. **The events ~F~ and ~G~ are independent.** Against a player who plays at random, playing paper does not change Léa's chances.

2.
   a. The tree diagram shows Léa's sign first, then Max's (Ro: rock, Pa: paper, Sc: scissors):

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

      Léa wins along three paths: rock against scissors, paper against rock, scissors against paper. We add their probabilities:

      $$\begin{align*} P(G) &= \dfrac{1}{3}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{2}+\dfrac{1}{3}\times\dfrac{1}{4} \\ &= \dfrac{1}{12}+\dfrac{2}{12}+\dfrac{1}{12} \\ &= \dfrac{1}{3} \end{align*}$$

      **We still have $P(G)=\dfrac{1}{3}$.** As long as Léa plays at random, Max's habit gains her nothing.

   b. If Léa plays paper, she wins when Max plays rock: $P_F(G)=\dfrac{1}{2}$. This probability is different from $P(G)=\dfrac{1}{3}$. **The events ~F~ and ~G~ are no longer independent**, even though the two players' choices still are.
   c. If Léa plays paper, she wins with probability $\dfrac{1}{2}$. If she plays rock or scissors, she wins with probability $\dfrac{1}{4}$. **She should be advised to always play paper**: she then wins, on average, one round in two, as long as Max keeps his habit.

3. In each round, Léa wins with probability $\dfrac{1}{3}$ and does not win with probability $\dfrac{2}{3}$. The rounds are independent: we multiply along the paths.
   a. The complement of “winning at least one round” is “winning none”. We work out:

      $$1-\left(\dfrac{2}{3}\right)^3=1-\dfrac{8}{27}=\dfrac{19}{27}$$

      **Léa wins at least one round with probability $\dfrac{19}{27}\approx0.704$**, which is about ~70~ times out of ~100~.

   b. The round she does not win is the first, the second or the third: this makes three paths with the same probability.

      $$\begin{align*} \dfrac{1}{3}\times\dfrac{1}{3}\times\dfrac{2}{3} &= \dfrac{2}{27} \\ 3\times\dfrac{2}{27} &= \dfrac{6}{27}=\dfrac{2}{9} \end{align*}$$

      **Léa wins exactly two rounds with probability $\dfrac{2}{9}$**, which is about ~22~ times out of ~100~.

4.
   a. There are ~5*5=25~ outcomes. The choices are independent: each outcome has probability $\dfrac{1}{5}\times\dfrac{1}{5}=\dfrac{1}{25}$.

      Both signs are the same in ~5~ outcomes. **There is a draw with probability $\dfrac{5}{25}=\dfrac{1}{5}$.**

      Each of Léa's ~5~ signs beats ~2~ of Max's signs: this makes ~5*2=10~ outcomes. **Léa wins with probability $\dfrac{10}{25}=\dfrac{2}{5}$.**

   b. The rounds are independent. We multiply along the path:

      $$\begin{align*} \left(\dfrac{1}{3}\right)^4 &= \dfrac{1}{81} \\ \left(\dfrac{1}{5}\right)^4 &= \dfrac{1}{625} \end{align*}$$

      **The probability of four draws in a row is $\dfrac{1}{81}$ with three signs, and $\dfrac{1}{625}$ with five signs.**

   c. **Adding two signs makes draws rarer**: one round in five on average, instead of one in three. So fewer rounds have to be replayed. Max wins with probability $1-\dfrac{1}{5}-\dfrac{2}{5}=\dfrac{2}{5}$, the same as Léa. **The game is still fair.**
