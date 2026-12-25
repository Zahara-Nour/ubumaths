Each duel is calculated with a two-stage tree diagram: the first die, then the second.

1.
   a. The numbers on die A are ~3~ and ~6~, those on die B are ~2~ and ~5~, those on die C are ~1~ and ~4~. Two different dice have **no number in common**.
   b. Die A gives ~3~ with probability $\dfrac{5}{6}$ and ~6~ with probability $\dfrac{1}{6}$. Die B gives ~2~ or ~5~, with probability $\dfrac{1}{2}$ each. On the tree diagram, we write the number on die A, then the number on die B.

      ```probtree
      3:5/6
        2:1/2
        5:1/2
      6:1/6
        2:1/2
        5:1/2
      ```

      A wins if it gives ~6~, or if it gives ~3~ and B gives ~2~:

      $$\begin{align*} P(N_A>N_B) &= \dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{2} \\ &= \dfrac{2}{12}+\dfrac{5}{12} \\ &= \dfrac{7}{12} \end{align*}$$

   c. B wins against C if it gives ~5~, or if it gives ~2~ and C gives ~1~:

      $$\begin{align*} P(N_B>N_C) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{6} \\ &= \dfrac{7}{12} \end{align*}$$

      C wins against A only if it gives ~4~ and A gives ~3~:

      $$P(N_C>N_A)=\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

   d. These three probabilities are greater than $\dfrac{1}{2}$: more often than not, A beats B, B beats C and... C beats A. **No die is better than the other two**: they beat each other in a circle, as in rock-paper-scissors.

2.
   a. We obtain the same expected value for the three dice:

      $$\begin{align*} E(N_A) &= 3\times\dfrac{5}{6}+6\times\dfrac{1}{6}=3.5 \\ E(N_B) &= 2\times\dfrac{1}{2}+5\times\dfrac{1}{2}=3.5 \\ E(N_C) &= 1\times\dfrac{1}{6}+4\times\dfrac{5}{6}=3.5 \end{align*}$$

   b. We use $V(X)=E(X^2)-E(X)^2$, with $3.5^2=12.25$.

      $$\begin{align*} E(N_A^2) &= 9\times\dfrac{5}{6}+36\times\dfrac{1}{6}=13.5 \\ E(N_B^2) &= 4\times\dfrac{1}{2}+25\times\dfrac{1}{2}=14.5 \\ E(N_C^2) &= 1\times\dfrac{1}{6}+16\times\dfrac{5}{6}=13.5 \end{align*}$$

      So $V(N_A)=\dfrac{5}{4}$, $V(N_B)=\dfrac{9}{4}$ and $V(N_C)=\dfrac{5}{4}$.

   c. **No.** The three expected values are equal, and yet each duel has a favourite. A and C even have the same expected value and the same variance, although C beats A with probability $\dfrac{25}{36}$. The expected value gives the mean number, not the number of duels won.

3.
   a. From question 1), we should choose **C against A, A against B, B against C**.
   b. If ~p~ is the probability of winning the duel, ~G~ is ~1~ with probability ~p~ and ~-1~ with probability ~1-p~. So $E(G)=p-(1-p)=2p-1$.

      Against A: $E(G)=2\times\dfrac{25}{36}-1=\dfrac{7}{18}$.

      Against B or against C: $E(G)=2\times\dfrac{7}{12}-1=\dfrac{1}{6}$.

      The expected value is never zero: **the game is not fair**. The player who chooses second gains on average at least $\dfrac{1}{6}$ of a euro per game. Letting the other player choose first seems polite, but it is an advantage!

4.
   a. The two rolls of the same die are independent. $S_A$ is ~6~ if the die gives ~3~ then ~3~, ~12~ if it gives ~6~ then ~6~, and ~9~ in the other two cases.

      | $s$ | $6$ | $9$ | $12$ |
      | --- | --- | --- | --- |
      | $P(S_A=s)$ | $\dfrac{25}{36}$ | $\dfrac{10}{36}$ | $\dfrac{1}{36}$ |

      Similarly, $S_B$ is ~4~, ~7~ or ~10~.

      | $s$ | $4$ | $7$ | $10$ |
      | --- | --- | --- | --- |
      | $P(S_B=s)$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

   b. The sum ~6~ beats only ~4~, the sum ~9~ beats ~4~ and ~7~, the sum ~12~ beats all the others.

      $$\begin{align*} P(S_A>S_B) &= \dfrac{25}{36}\times\dfrac{1}{4}+\dfrac{10}{36}\times\dfrac{3}{4}+\dfrac{1}{36} \\ &= \dfrac{25+30+4}{144} \\ &= \dfrac{59}{144} \end{align*}$$

      Now $\dfrac{59}{144}<\dfrac{1}{2}$, and no tie is possible. **It is now B that beats A more often**, whereas A beat B with a single roll.

   c. $S_C$ is ~2~, ~5~ or ~8~.

      | $s$ | $2$ | $5$ | $8$ |
      | --- | --- | --- | --- |
      | $P(S_C=s)$ | $\dfrac{1}{36}$ | $\dfrac{10}{36}$ | $\dfrac{25}{36}$ |

      For $S_B$ against $S_C$: ~4~ beats only ~2~, ~7~ beats ~2~ and ~5~, ~10~ beats all the others.

      $$\begin{align*} P(S_B>S_C) &= \dfrac{1}{4}\times\dfrac{1}{36}+\dfrac{1}{2}\times\dfrac{11}{36}+\dfrac{1}{4} \\ &= \dfrac{1+22+36}{144} \\ &= \dfrac{59}{144} \end{align*}$$

      For $S_C$ against $S_A$: only the sum ~8~ can win, and only against ~6~.

      $$P(S_C>S_A)=\dfrac{25}{36}\times\dfrac{25}{36}=\dfrac{625}{1296}$$

   d. The three probabilities are now less than $\dfrac{1}{2}$: more often than not, B beats A, C beats B and A beats C. We should choose **B against A, C against B, A against C**. When the dice are rolled twice, **the whole circle turns the other way**!
