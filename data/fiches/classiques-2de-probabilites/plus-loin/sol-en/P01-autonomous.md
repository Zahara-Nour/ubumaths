The idea is to count, at each stage, how many of the people who test positive have the disease and how many do not. The independence assumption tells us how many people stay positive at the next test.

1. The six faces are equally likely. "Even" has probability $\dfrac{3}{6}=\dfrac{1}{2}$, and so does "at least ~4~". Both happen for ~4~ and ~6~, with probability $\dfrac{2}{6}=\dfrac{1}{3}$. Now $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, and $\dfrac{1}{3}\neq\dfrac{1}{4}$. **These two events are not independent.** Among the three even scores, two are at least ~4~: when we know that the score is even, the probability of "at least ~4~" goes from $\dfrac{1}{2}$ to $\dfrac{2}{3}$.

2.
   a. Out of ~10000~ people, we expect ~100~ with the disease, of whom $100\times0.9=90$ test positive, and ~9900~ without it, of whom $9900\times0.1=990$ test positive.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $90$ | $10$ | $100$ |
      | $\overline{M}$ | $990$ | $8910$ | $9900$ |
      | total | $1080$ | $8920$ | $10000$ |

      So $P_{T_1}(M)=\dfrac{90}{1080}=\dfrac{1}{12}$. **After one positive test, the probability of having the disease is $\dfrac{1}{12}\approx0.083$.** There are so many people without the disease that their errors dominate.

   b. With the assumption, at each test we multiply the number of positive people with the disease by ~0.9~ and the number without it by ~0.1~.

      | positive tests | with the disease | without the disease |
      | --- | --- | --- |
      | $1$ | $90$ | $990$ |
      | $2$ | $81$ | $99$ |
      | $3$ | $72.9$ | $9.9$ |

      After two tests, the probability is $\dfrac{81}{81+99}=\dfrac{81}{180}=\dfrac{9}{20}$. After three tests:

      $$\begin{align*} \dfrac{72.9}{72.9+9.9} &= \dfrac{729}{828} \\ &= \dfrac{81}{92} \\ &\approx 0.880 \end{align*}$$

      **The probability of having the disease is $\dfrac{9}{20}=0.45$ after two positive tests, and $\dfrac{81}{92}\approx0.880$ after three.**

3.
   a. We have $P(T_1)=\dfrac{1080}{10000}=0.108$. The second test is just as good and the same people take it, so $P(T_2)=0.108$ too. Among the ~1080~ people who are positive on the first test, $81+99=180$ are positive on the second one: $P_{T_1}(T_2)=\dfrac{180}{1080}=\dfrac{1}{6}\approx0.167$. This is not $P(T_2)$. **In the whole population, $T_1$ and $T_2$ are not independent.**

      Here is the tree diagram of the two tests. At the third level, the probability of $T_2$ depends on ~M~, but not on the first test: this is the assumption.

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

      Without a calculation: a positive first test makes the disease more likely, and the second test is positive more often among people with the disease. **So the second test is positive more often after a positive first test.** Independence holds among people with the disease and among people without it, not when we mix them.

   b. The second test repeats the first one: all ~90~ people with the disease and all ~990~ people without it test positive a second time. **The probability of having the disease is still $\dfrac{90}{1080}=\dfrac{1}{12}$: the second test tells us nothing.** Taking another test is useful only if it does not repeat the errors of the first one.

4.
   a. *Both tests positive.* This happens for ~81~ people with the disease, so $100-81=19$ people with the disease are not declared positive. It also happens for ~99~ people without the disease.

      *At least one positive test.* A person is not declared positive if both tests are negative. Among people with the disease: $100\times0.1\times0.1=1$. Among people without it: $9900\times0.9\times0.9=8019$, so $9900-8019=1881$ are declared positive.

      | | with the disease, not declared positive | without the disease, declared positive |
      | --- | --- | --- |
      | both | $19$ | $99$ |
      | at least one | $1$ | $1881$ |

   b. If the disease is mild and the treatment unpleasant, we want to avoid treating people who do not have it: **the first rule is better**. If the disease is serious, easy to treat when it is found early, and if a positive result only leads to a harmless examination, we want to miss as few cases as possible: **the second rule is better**. Other examples are possible.

   c. **Yes, two tests tell us more than one, if their errors are independent** among people with the disease and among people without it. If they are always wrong together, the second one is useless. And the choice of the rule depends on the risk we accept: missing people who have the disease, or worrying people who do not.
