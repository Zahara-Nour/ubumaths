The idea is to count the coins and not the boxes: it is the coins that all have the same probability of being drawn.

1.
   a. The box is chosen at random: each one has probability $\dfrac{1}{3}$. So is the drawer: each of the two has probability $\dfrac{1}{2}$. Each coin is at the end of a path with probability:

      $$\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      **So the six coins are equally likely.**

   b. There are three gold coins, equally likely: two in box 1 and one in box 3. The other coin is gold if we chose box 1. **The required probability is $\dfrac{2}{3}$**, and not $\dfrac{1}{2}$.

2.
   a. In box 1, the coin is always gold. In box 2, it is always silver. In box 3, it is gold one time in two.

      ```probtree
      C_1:1/3
        R:1
      C_2:1/3
        \overline{R}:1
      C_3:1/3
        R:1/2
        \overline{R}:1/2
      ```

   b. We multiply the probabilities along the paths:

      $$P(C_1\cap R)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

      $$P(C_3\cap R)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      These two paths are the only ones for which $R$ occurs: **$P(R)=\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}$**.

   c. We use the definition of a conditional probability:

      $$P_R(C_1)=\dfrac{P(C_1\cap R)}{P(R)}=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

      $$P_R(C_3)=\dfrac{P(C_3\cap R)}{P(R)}=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

      The other coin is gold when we chose box 1: **we find $\dfrac{2}{3}$ again**.

   d. **Box 1 always shows gold, box 3 only one time in two.** So when we see gold, box 1 becomes twice as likely as box 3.

3.
   a. Each box is chosen ~200~ times.

      | | $C_1$ | $C_2$ | $C_3$ | Total |
      | --- | --- | --- | --- | --- |
      | Gold | $200$ | $0$ | $100$ | $300$ |
      | Silver | $0$ | $200$ | $100$ | $300$ |
      | Total | $200$ | $200$ | $200$ | $600$ |

   b. Among the ~300~ games in which the coin is gold, ~200~ come from box 1. **We find $P_R(C_1)=\dfrac{200}{300}=\dfrac{2}{3}$ again.**

4.
   a. The coin drawn is gold in ~300~ games: the other one would be gold in ~150~ of them. The coin drawn is silver in the other ~300~: the other one would be silver in ~150~ of them. **There would be ~150+150=300~ games with two identical coins.**
   b. The boxes with two identical coins are boxes 1 and 2. They are chosen in ~200+200=400~ games. But $400\neq300$: this is a contradiction. **So the tempting answer is wrong.**

5.
   a. There are ~10~ boxes, so ~20~ coins, equally likely. Among them, ~2+9=11~ are gold, including ~2~ in the box with two gold coins. **The probability is $\dfrac{2}{11}\approx0.18$.** Before opening the drawer, it was $\dfrac{1}{10}$: seeing a gold coin increased it.
   b. The box with two gold coins contains ~2~ of them, and the ~m~ other boxes contain one each. So there are ~m+2~ gold coins, equally likely, of which ~2~ are suitable. **The probability is indeed $\dfrac{2}{m+2}$.**
   c. We solve the inequality. Since ~m+2>0~, we can multiply both sides by ~m+2~:

      $$\begin{align*} \dfrac{2}{m+2} &< 0.01 \\ 2 &< 0.01(m+2) \\ 200 &< m+2 \\ 198 &< m \end{align*}$$

      **The probability is less than ~0.01~ from ~m=199~ onwards.**
