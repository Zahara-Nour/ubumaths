The idea is to count the coins and not the boxes: it is the coins that all have the same probability of being drawn.

1. **By counting the coins.** The box, then the drawer, are chosen at random. So each of the six coins has probability $\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$ of being drawn: they are equally likely. Three coins are gold, two of them in box 1. The other coin is gold if we chose box 1. **The required probability is $\dfrac{2}{3}$.**

   **With a tree diagram.** Let $C_1$, $C_2$ and $C_3$ be the events "box 1 (2, 3) is chosen", and $R$ the event "the coin drawn is gold".

   ```probtree
   C_1:1/3
     R:1
   C_2:1/3
     \overline{R}:1
   C_3:1/3
     R:1/2
     \overline{R}:1/2
   ```

   $R$ occurs for two paths:

   $$P(C_1\cap R)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

   $$P(C_3\cap R)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

   So $P(R)=\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}$, and:

   $$P_R(C_1)=\dfrac{P(C_1\cap R)}{P(R)}=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

   **We find $\dfrac{2}{3}$ again.**

   **The mistake.** There are indeed two possible boxes left, but they are no longer equally likely. Box 1 always shows gold, box 3 only one time in two. When we see gold, box 1 is twice as likely as box 3.

2. The model predicts ~200~ games for each box. The coin drawn is gold in ~200+100=300~ games, and silver in the other ~300~.

   If the other coin were made of the same metal one time in two, there would be ~150+150=300~ games with two identical coins. But the boxes with two identical coins, 1 and 2, are chosen in ~200+200=400~ games. Since $400\neq300$, this is a contradiction: **the supposition is false**.

3.
   a. There are ~10~ boxes, so ~20~ coins, equally likely. Among them, ~2+9=11~ are gold, including ~2~ in the box with two gold coins. **The probability is $\dfrac{2}{11}\approx0.18$.**
   b. There are ~2~ gold coins in the first box and one in each of the ~m~ others: ~m+2~ gold coins altogether, equally likely. So the probability is $\dfrac{2}{m+2}$. Since ~m+2>0~:

      $$\begin{align*} \dfrac{2}{m+2} &< 0.01 \\ 2 &< 0.01(m+2) \\ 200 &< m+2 \\ 198 &< m \end{align*}$$

      **The probability is less than ~0.01~ from ~m=199~ onwards.**
