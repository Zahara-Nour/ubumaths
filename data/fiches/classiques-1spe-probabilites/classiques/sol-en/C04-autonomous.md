Two different dice have no number in common: there is never a tie, and each duel has a winner. We calculate each probability with a two-stage tree diagram.

1. **A against B.** On the tree diagram, we write the number on die A, then the number on die B.

   ```probtree
   3:5/6
     2:1/2
     5:1/2
   6:1/6
     2:1/2
     5:1/2
   ```

   A wins if it gives ~6~, or if it gives ~3~ and B gives ~2~. The probability is:

   $$\dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{2}=\dfrac{7}{12}$$

   So B wins with probability $\dfrac{5}{12}$.

   **B against C.** B wins if it gives ~5~, or if it gives ~2~ and C gives ~1~. The probability is:

   $$\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{6}=\dfrac{7}{12}$$

   So C wins with probability $\dfrac{5}{12}$.

   **C against A.** C wins only if it gives ~4~ and A gives ~3~. The probability is:

   $$\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

   So A wins with probability $\dfrac{11}{36}$.

   More often than not, A beats B, B beats C and C beats A: **no die is better than the other two**.

2. The expected values are:

   - die A: $3\times\dfrac{5}{6}+6\times\dfrac{1}{6}=3.5$;
   - die B: $2\times\dfrac{1}{2}+5\times\dfrac{1}{2}=3.5$;
   - die C: $1\times\dfrac{1}{6}+4\times\dfrac{5}{6}=3.5$.

   They are equal, and yet each duel has a favourite: **the expected value does not tell us which die wins more often**.

3. We should choose **C against A, A against B, B against C**. Let ~p~ be the probability of winning the duel and ~G~ the net gain, in euros: ~G~ is ~1~ with probability ~p~ and ~-1~ with probability ~1-p~. So $E(G)=p-(1-p)=2p-1$.

   - Against A: $E(G)=2\times\dfrac{25}{36}-1=\dfrac{7}{18}$.
   - Against B or against C: $E(G)=2\times\dfrac{7}{12}-1=\dfrac{1}{6}$.

   Since $\dfrac{7}{18}>\dfrac{1}{6}$, **the expected value is at least $\dfrac{1}{6}$ of a euro in every case**.

4. The two rolls of the same die are independent. Let $S_A$ and $S_B$ be the sums obtained.

   | $s$ | $6$ | $9$ | $12$ |
   | --- | --- | --- | --- |
   | $P(S_A=s)$ | $\dfrac{25}{36}$ | $\dfrac{10}{36}$ | $\dfrac{1}{36}$ |

   | $s$ | $4$ | $7$ | $10$ |
   | --- | --- | --- | --- |
   | $P(S_B=s)$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

   The sum ~6~ beats only ~4~, the sum ~9~ beats ~4~ and ~7~, the sum ~12~ beats all the others.

   $$\begin{align*} P(S_A>S_B) &= \dfrac{25}{36}\times\dfrac{1}{4}+\dfrac{10}{36}\times\dfrac{3}{4}+\dfrac{1}{36} \\ &= \dfrac{25+30+4}{144} \\ &= \dfrac{59}{144} \end{align*}$$

   There is still no possible tie, so B wins with probability $1-\dfrac{59}{144}=\dfrac{85}{144}$. **It is better to have die B**: when the dice are rolled twice instead of once, the favourite changes!
