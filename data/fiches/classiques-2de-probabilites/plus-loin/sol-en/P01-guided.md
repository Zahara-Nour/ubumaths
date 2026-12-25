The idea is to count, at each stage, how many of the people who test positive have the disease and how many do not. The independence assumption tells us how many people stay positive at the next test.

1.
   a. The six faces are equally likely. ~C~ happens for ~4~, ~5~ and ~6~, and $A\cap C$ for ~4~ and ~6~. So $P(C)=\dfrac{3}{6}=\dfrac{1}{2}$ and $P(A\cap C)=\dfrac{2}{6}=\dfrac{1}{3}$.

   b. $P(A)\times P(C)=\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, and $\dfrac{1}{3}\neq\dfrac{1}{4}$. **~A~ and ~C~ are not independent.**

   c. Among the three even scores, two are at least ~4~: $P_A(C)=\dfrac{2}{3}$. This is more than $P(C)=\dfrac{1}{2}$. **Knowing that the score is even makes ~C~ more likely.**

2.
   a. Out of ~10000~ people, ~1~ % have the disease: ~100~ people with the disease and ~9900~ without it. The test is positive for $100\times0.9=90$ people with the disease and for $9900\times0.1=990$ people without it.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $90$ | $10$ | $100$ |
      | $\overline{M}$ | $990$ | $8910$ | $9900$ |
      | total | $1080$ | $8920$ | $10000$ |

   b. Among the ~1080~ people who test positive, ~90~ have the disease.

      $$\begin{align*} P_{T_1}(M) &= \dfrac{90}{1080} \\ &= \dfrac{1}{12} \\ &\approx 0.083 \end{align*}$$

      **After one positive test, the probability of having the disease is $\dfrac{1}{12}$.**

   c. There are ~99~ times as many people without the disease as people with it. **Here a small proportion of a very large group gives more people (~990~) than a large proportion of a small group (~90~).**

3.
   a. Among people with the disease, the second test is positive ~9~ times out of ~10~, even for those who have already tested positive: $90\times0.9=81$. In the same way, among people without the disease: $990\times0.1=99$. **We expect ~81~ people with the disease and ~99~ without it.**

   b. There are $81+99=180$ people who test positive twice, and ~81~ of them have the disease: $\dfrac{81}{180}=\dfrac{9}{20}=0.45$. **After two positive tests, the probability of having the disease is $\dfrac{9}{20}$.** This is still less than one chance in two.

   c. We expect $81\times0.9=72.9$ people with the disease and $99\times0.1=9.9$ people without it to test positive three times, on average.

      $$\begin{align*} \dfrac{72.9}{72.9+9.9} &= \dfrac{729}{828} \\ &= \dfrac{81}{92} \\ &\approx 0.880 \end{align*}$$

      **After three positive tests, the probability of having the disease is $\dfrac{81}{92}$, about ~0.88~.**

4.
   a. $P(T_1)=\dfrac{1080}{10000}=0.108$. **The second test has the same sensitivity and the same specificity, and the same people take it.** So we also expect ~1080~ positive second tests: $P(T_2)=0.108$.

   b. Among the ~1080~ people who are positive on the first test, $81+99=180$ are positive on the second one too. So $P_{T_1}(T_2)=\dfrac{180}{1080}=\dfrac{1}{6}\approx0.167$. This is not $P(T_2)=0.108$. **In the whole population, $T_1$ and $T_2$ are not independent.**

      We can find this result again with a tree diagram. At the third level, the probability of $T_2$ depends on ~M~, but not on the first test: this is the assumption.

      ```probtree
      M:0.01
        T_1:0.9
          T_2:0.9
          \overline{T_2}:0.1
        \overline{T_1}:0.1
          T_2:0.9
          \overline{T_2}:0.1
      \overline{M}:0.99
        T_1:0.1
          T_2:0.1
          \overline{T_2}:0.9
        \overline{T_1}:0.9
          T_2:0.1
          \overline{T_2}:0.9
      ```

      The paths where $T_1$ and $T_2$ both happen are the first one in each half of the tree. We add their probabilities:

      $$\begin{align*} P(T_1\cap T_2) &= 0.01\times0.9\times0.9 \\ &+ 0.99\times0.1\times0.1 \\ &= 0.0081+0.0099 \\ &= 0.018 \end{align*}$$

      We do get $\dfrac{0.018}{0.108}=\dfrac{1}{6}$.

   c. **A positive first test makes the disease more likely**: the probability of having it goes from $\dfrac{1}{100}$ to $\dfrac{1}{12}$. Now the second test is positive more often among people with the disease. So it is positive more often after a positive first test. Independence holds among people with the disease and among people without it, not when we mix them.

5.
   a. The second test repeats the first one. **All ~90~ people with the disease and all ~990~ people without it test positive a second time.**

   b. The probability is $\dfrac{90}{1080}=\dfrac{1}{12}$, the same as after a single test. **The second test tells us nothing.** Taking another test is useful only if it does not repeat the errors of the first one.

6.
   a. Rule 1. By question 3) a), ~81~ people with the disease are positive on both tests: $100-81=19$ are missed. And ~99~ people without the disease are positive on both tests. **Rule 1 gives ~19~ missed cases and ~99~ false positives.**

   b. Rule 2. A person with the disease is missed if both tests are negative. Among the ~10~ people with the disease who are negative on the first test, ~1~ in ~10~ is negative on the second one too: $10\times0.1=1$.

      A person without the disease is not declared positive if both tests are negative: $8910\times0.9=8019$. The others are false positives: $9900-8019=1881$.

      **Rule 2 gives ~1~ missed case and ~1881~ false positives.**

      | | missed cases | false positives |
      | --- | --- | --- |
      | a single test | $10$ | $990$ |
      | rule 1 | $19$ | $99$ |
      | rule 2 | $1$ | $1881$ |

   c. For the serious disease, missing a case is the greatest risk, and a false positive only leads to a harmless examination: **we choose rule 2**. For the mild disease with an unpleasant treatment, we want to avoid treating people who do not have the disease: **we choose rule 1**.

   d. **Yes, two tests tell us more than one, if their errors are independent** among people with the disease and among people without it. If they are always wrong together, the second one is useless. And no rule is the best everywhere: rule 1 gives fewer false positives, rule 2 misses fewer cases. The choice depends on the risk we accept.
