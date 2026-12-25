"At least one" is almost always calculated from the complement: "none". This is the step that shows that the two bets are not equally good.

1.
   a. $\dfrac{24}{36}=\dfrac{4}{6}=\dfrac{2}{3}$: according to him, **the two bets are equally good**.
   b. For ~6~ rolls, he would find $\dfrac{6}{6}=1$: we would be certain to obtain a ~6~. This is false, because we can easily roll a die ~6~ times without obtaining a ~6~. **We cannot add the probabilities from one roll to the next**: the reasoning counts several times the cases in which the ~6~ comes up several times.

2.
   a. The complement is "obtaining no ~6~ in ~4~ rolls". On each roll, the probability of not obtaining a ~6~ is $\dfrac{5}{6}$. The rolls are independent, so we multiply:

      $$\left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}$$

   b. We deduce:

      $$p_1=1-\dfrac{625}{1296}=\dfrac{671}{1296}$$

      So **$p_1\approx0.518$**, and not $\dfrac{2}{3}$.

   c. The probability of this path is:

      $$\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^3=\dfrac{125}{1296}$$

      The ~6~ can come up on the first, second, third or fourth roll: there are ~4~ paths, and each has this same probability. So the probability of obtaining exactly one ~6~ is:

      $$4\times\dfrac{125}{1296}=\dfrac{125}{324}\approx0.386$$

3.
   a. The ~36~ outcomes of a roll of two dice are equally likely, and only one is the double ~6~. The probability of not obtaining it is $1-\dfrac{1}{36}=\dfrac{35}{36}$.
   b. The complement of winning bet 2 is "no double ~6~ in ~24~ independent rolls". So:

      $$p_2=1-\left(\dfrac{35}{36}\right)^{24}\approx0.491$$

   c. $p_1>0.5$ and $p_2<0.5$. **We have more than one chance in two of winning bet 1, but not bet 2.**

4.
   a. If the gambler wins the bet, his net gain is ~1~; otherwise, it is ~-1~.

      | $g$ | $-1$ | $1$ |
      | --- | --- | --- |
      | $P(G=g)$ | $1-p$ | $p$ |

      $$\begin{align*} E(G) &= -1\times(1-p)+1\times p \\ &= -1+p+p \\ &= 2p-1 \end{align*}$$

   b. For bet 1:

      $$2\times\dfrac{671}{1296}-1=\dfrac{23}{648}\approx0.035$$

      For bet 2, $2p_2-1\approx-0.017$. The expected value is positive for bet 1: it is **favourable to the gambler**. It is negative for bet 2: it is **unfavourable** to him.

   c. The total gain is the sum of the ~100~ gains. By linearity of the expected value, its expected value is:

      $$100\times\dfrac{23}{648}\approx3.5$$

      Over ~100~ bets, the gambler gains on average **about ~3.5~ écus**: the advantage is real, but small.

5. The probability of obtaining at least one double ~6~ in ~n~ rolls is $1-\left(\dfrac{35}{36}\right)^n$. We continue as long as it does not exceed ~0.5~.

   ```python
   def minimum():
       n = 1
       while 1 - (35/36)**n <= 0.5:
           n = n + 1
       return n
   ```

   The function returns ~25~, and $1-\left(\dfrac{35}{36}\right)^{25}\approx0.506$. **At least ~25~ rolls are needed**: with ~24~, just one was missing.
