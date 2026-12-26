"It snowed in Marseille in July" tells us much more than "The Sun rose this morning". The more unlikely an event is, the more it tells us when it happens. In 1948, the American mathematician Claude Shannon measured this information with a logarithm. His idea is at the root of digital communications.

**The logarithm to base ~2~.** For every ~x>0~, let $\log_2(x)=\dfrac{\ln(x)}{\ln(2)}$. Since $\ln(2)$ is a strictly positive constant, $\log_2$ has the same algebraic properties and the same direction of variation as $\ln$. Moreover, $\log_2(2^k)=k$ for every integer ~k~. For example, $\log_2(8)=3$ and $\log_2\left(\dfrac{1}{8}\right)=-3$.

**Information.** When an event of probability ~p>0~ happens, it provides the information:

$$I(p)=-\log_2(p)$$

The unit is the **bit**. An event of probability $\dfrac{1}{8}$ provides $-\log_2\left(\dfrac{1}{8}\right)=3$ bits.

**Entropy.** Let ~X~ be a random variable that takes ~n~ values, with strictly positive probabilities $p_1, p_2, \ldots, p_n$ whose sum is ~1~. When we learn the value of ~X~, we receive the information $I(p_1)$ with probability $p_1$, the information $I(p_2)$ with probability $p_2$, and so on. The **entropy** ~H~ of ~X~ is the expected value of this information, that is the information received on average:

$$\begin{align*} H &= p_1I(p_1)+\ldots+p_nI(p_n) \\ &= -(p_1\log_2(p_1)+\ldots+p_n\log_2(p_n)) \end{align*}$$

For example, with the probabilities $\dfrac{1}{2}$, $\dfrac{1}{4}$ and $\dfrac{1}{4}$, the amounts of information are ~1~, ~2~ and ~2~ bits, and the entropy is $\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{4}\times2=1.5$ bits.

1. **Two outcomes.** A random variable takes two values, with probabilities ~p~ and ~1-p~, where ~0<p<1~. Its entropy is:

   $$h(p)=-p\log_2(p)-(1-p)\log_2(1-p)$$

   Study the function ~h~ on $]0\,;1[$: limits at ~0~ and at ~1~, variations, maximum. Compare the entropy of tossing a fair coin with that of tossing a biased coin, which lands on tails with probability ~0.1~. Interpret the result.
2. **Several outcomes.** A random variable takes ~n~ values, with strictly positive probabilities $p_1, p_2, \ldots, p_n$. Prove that $\ln(x)\leqslant x-1$ for every ~x>0~. By choosing for ~x~ the numbers $\dfrac{1}{np_1}$, $\dfrac{1}{np_2}$, and so on, prove that the entropy satisfies:

   $$H\leqslant\log_2(n)$$

   You may first show that:

   $$H-\log_2(n)=p_1\log_2\left(\dfrac{1}{np_1}\right)+\ldots+p_n\log_2\left(\dfrac{1}{np_n}\right)$$

   Show that this bound is reached when the ~n~ values are equally likely.
3. **Coding a message.** A message is written with four symbols A, B, C and D, with probabilities $\dfrac{1}{2}$, $\dfrac{1}{4}$, $\dfrac{1}{8}$ and $\dfrac{1}{8}$ respectively. We replace each symbol by a **word**, a string of ~0~s and ~1~s. No word may be the beginning of another: this way, reading from left to right, we recognise each word as soon as it is finished.

   The words 00, 01, 10 and 11 work: each symbol costs ~2~ digits. Find a code whose average length, that is the expected value of the number of digits of a word, is strictly less than ~2~. We accept Shannon's result without proof: the average length of such a code is greater than or equal to the entropy of the symbol. Can this bound be reached?
