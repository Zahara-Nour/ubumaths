It is said that a Grand Duke of Tuscany asked Galileo this question. Three fair dice are rolled and ~S~ is the sum of the three numbers obtained. The numbers ~9~ and ~10~ can be written in equally many ways as a sum of three numbers from ~1~ to ~6~. Yet experienced gamblers notice that the sum ~10~ comes up slightly more often than the sum ~9~. Why?

Source: Galileo, Sopra le scoperte dei dadi, in Le Opere di Galileo Galilei, vol. VIII, 1898.

1. The decompositions, ignoring the order.
   a. Write all the ways of obtaining ~9~ as a sum of three numbers from ~1~ to ~6~. For example, ~1+2+6~ and ~6+2+1~ count as only one way.
   b. Do the same for ~10~.
2. The outcomes, taking the order into account. We imagine that the dice have three different colours. An outcome is a triple $(a\,;b\,;c)$, in the order: red die, green die, blue die.
   a. How many outcomes are there? Why are they equally likely?
   b. How many outcomes correspond to the decomposition ~1+2+6~? To ~1+4+4~? To ~3+3+3~?
   c. Deduce $P(S=9)$ and $P(S=10)$. Explain the paradox.
3. The function `total(s)` must return the number of outcomes whose sum is ~s~. Fill in the dotted line. What should `total(9)` and `total(10)` return?

   ```python
   def total(s):
       t = 0
       for a in range(1, 7):
           for b in range(1, 7):
               for c in range(1, 7):
                   if .........:
                       t = t + 1
       return t
   ```

4. The hidden faces. On a die, the sum of two opposite faces is always ~7~. We now look at the three faces resting on the table.
   a. Express the sum of these three faces in terms of ~S~.
   b. Deduce $P(S=11)$ and $P(S=12)$, without any new counting.
   c. Calculate the expected value of the number obtained with one die, then $E(S)$.
5. Can the difference be seen by playing? Let ~Y~ be the random variable equal to ~1~ if the sum is ~10~, and to ~0~ otherwise.
   a. Calculate the difference between $P(S=10)$ and $P(S=9)$, then $E(Y)$ and $V(Y)$.
   b. The roll of the three dice is repeated ~n~ times. The mean of the values of ~Y~ is the relative frequency of the sum ~10~. **Reminder**: most of the time, it differs from $E(Y)$ by less than $\dfrac{2\sigma}{\sqrt{n}}$, where $\sigma$ is the standard deviation of ~Y~. Calculate this number for ~n=1000~. Are a thousand rolls enough to see the difference?
   c. From how many rolls onwards is this number less than the difference found in question 5) a)?
