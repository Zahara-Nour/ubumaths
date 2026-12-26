It is said that a Grand Duke of Tuscany asked Galileo this question. Three fair dice are rolled and ~S~ is the sum of the three numbers obtained. The numbers ~9~ and ~10~ can each be written in ~6~ ways as a sum of three numbers from ~1~ to ~6~, if the order is ignored. Yet experienced gamblers notice that the sum ~10~ comes up slightly more often than the sum ~9~.

Source: Galileo, Sopra le scoperte dei dadi, in Le Opere di Galileo Galilei, vol. VIII, 1898.

1. Give the ~6~ decompositions of ~9~ and the ~6~ decompositions of ~10~. By imagining dice of three different colours, calculate $P(S=9)$ and $P(S=10)$, then explain the paradox.
2. Write a Python function `total(s)` that returns the number of outcomes whose sum is ~s~, using three loops. What result should `total(9)` give?
3. On a die, the sum of two opposite faces is always ~7~. By looking at the faces resting on the table, determine $P(S=11)$ and $P(S=12)$ without any new counting. Also calculate $E(S)$.
4. A gambler rolls the three dice ~n~ times and records the relative frequency of the sum ~10~. Let ~Y~ be the random variable equal to ~1~ if the sum is ~10~, and to ~0~ otherwise, and $\sigma$ its standard deviation. **Reminder**: most of the time, the observed relative frequency differs from $E(Y)$ by less than $\dfrac{2\sigma}{\sqrt{n}}$. From how many rolls onwards is this number less than the difference between $P(S=10)$ and $P(S=9)$? Are a thousand rolls enough to see the difference?
