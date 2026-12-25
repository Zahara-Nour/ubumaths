"It snowed in Marseille in July" tells us much more than "The Sun rose this morning". The more unlikely an event is, the more it tells us when it happens. In 1948, the American mathematician Claude Shannon measured this information with a logarithm. His idea is at the root of digital communications.

**The logarithm to base ~2~.** For every ~x>0~, let $\log_2(x)=\dfrac{\ln(x)}{\ln(2)}$. Since $\ln(2)$ is a strictly positive constant, $\log_2$ has the same algebraic properties and the same direction of variation as $\ln$. Moreover, $\log_2(2^k)=k$ for every integer ~k~. For example, $\log_2(8)=3$ and $\log_2\left(\dfrac{1}{8}\right)=-3$.

**Information.** When an event of probability ~p>0~ happens, it provides the information:

$$I(p)=-\log_2(p)$$

The unit is the **bit**. An event of probability $\dfrac{1}{8}$ provides $-\log_2\left(\dfrac{1}{8}\right)=3$ bits.

**Entropy.** Let ~X~ be a random variable that takes ~n~ values, with strictly positive probabilities $p_1, p_2, \ldots, p_n$ whose sum is ~1~. When we learn the value of ~X~, we receive the information $I(p_1)$ with probability $p_1$, the information $I(p_2)$ with probability $p_2$, and so on. The **entropy** ~H~ of ~X~ is the expected value of this information, that is the information received on average:

$$\begin{align*} H &= p_1I(p_1)+\ldots+p_nI(p_n) \\ &= -(p_1\log_2(p_1)+\ldots+p_n\log_2(p_n)) \end{align*}$$

For example, with the probabilities $\dfrac{1}{2}$, $\dfrac{1}{4}$ and $\dfrac{1}{4}$, the amounts of information are ~1~, ~2~ and ~2~ bits, and the entropy is $\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{4}\times2=1.5$ bits.

1. **Measuring information.**
   a. Calculate the information provided by: "the fair coin landed on heads"; "the card drawn at random from a pack of ~32~ cards is the king of hearts"; a certain event.
   b. Let ~A~ and ~B~ be two independent events, with strictly positive probabilities ~p~ and ~q~. Show that the information provided by $A\cap B$ is the sum $I(p)+I(q)$.
   c. A pack of ~32~ cards has ~4~ suits of ~8~ cards, and each suit has one king. Calculate the information provided by "the card is a heart", then by "the card is a king". Use this to find again the information provided by "the card is the king of hearts".
2. **Two outcomes.** A random variable takes two values, with probabilities ~p~ and ~1-p~, where ~0<p<1~. Its entropy is:

   $$h(p)=-p\log_2(p)-(1-p)\log_2(1-p)$$

   a. Find the limit of ~h(p)~ as ~p~ tends to ~0~. By noticing that ~h(1-p)=h(p)~, deduce the limit as ~p~ tends to ~1~.
   b. Show that, for every ~p~ in $]0\,;1[$:

      $$h'(p)=\log_2\left(\dfrac{1-p}{p}\right)$$

   c. Study the variations of ~h~. For which value of ~p~ is the entropy greatest? What is this maximum?
   d. A biased coin lands on tails with probability ~0.1~. Calculate the entropy of one toss. Explain why it is smaller than that of a fair coin.
3. **Several outcomes: a bound.** We return to a random variable ~X~ that takes ~n~ values, with probabilities $p_1, p_2, \ldots, p_n$.
   a. By studying the function $f(x)=\ln(x)-x+1$, show that $\ln(x)\leqslant x-1$ for every ~x>0~.
   b. By choosing $x=\dfrac{1}{np_1}$ and multiplying by $p_1$, show that:

      $$p_1\log_2\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{\ln(2)}\left(\dfrac{1}{n}-p_1\right)$$

   c. The same inequality holds for $p_2, \ldots, p_n$. Add up these ~n~ inequalities and show that:

      $$p_1\log_2\left(\dfrac{1}{np_1}\right)+\ldots+p_n\log_2\left(\dfrac{1}{np_n}\right)\leqslant0$$

   d. Show that the left-hand side is equal to $H-\log_2(n)$. Deduce that $H\leqslant\log_2(n)$.
   e. Calculate ~H~ when the ~n~ values are equally likely. Interpret the result.
4. **Coding a message.** A message is written with four symbols A, B, C and D. Each symbol appears in it with the probability shown. We replace it by a **word**, a string of ~0~s and ~1~s:

   | Symbol | A | B | C | D |
   | --- | --- | --- | --- | --- |
   | Probability | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{8}$ |
   | Word | 0 | 10 | 110 | 111 |

   No word is the beginning of another: we read the message from left to right, and as soon as we recognise a word, we write down its symbol. For example, 100 is read 10 then 0, that is B A.
   a. Decode the message 0100110111.
   b. Calculate the average length of a word, that is the expected value of its number of digits. If all the words had the same length, what would be the smallest possible length?
   c. Calculate the entropy of the symbol and compare it with the average length. We accept Shannon's result without proof: a code that gives a word to each symbol, and that can be decoded without ambiguity, has an average length greater than or equal to the entropy. What can we say about the code in the table?
5. **Twenty questions.** A player thinks of a character. We look for this character by asking questions whose answer is "yes" or "no".
   a. How many possible sequences of answers are there with ~k~ questions? Explain why ~20~ questions can distinguish at most ~1048576~ characters.
   b. The character is chosen from one million. Show that, to be certain of finding it, we need $k\geqslant\log_2(10^6)$. So how many questions are needed, at least?
   c. According to question 2), how much information does one answer provide at most, on average? What proportion of the remaining characters should a good question separate from the others?
6. **One heavier coin.** Among ~9~ coins that look identical, exactly one is heavier than the others. We compare coins using a balance with two pans, without any weights.
   a. What are the possible results of a weighing? According to question 3), how much information does a weighing provide at most, on average?
   b. The heavy coin is one of the ~9~ coins, all equally likely. Calculate the entropy of its number. Show that it is twice the maximum found in question 6) a).
   c. With a single weighing, how many cases can we distinguish? Deduce that at least two weighings are needed, then describe a method that always succeeds in two weighings.
