The idea is not to confuse $P_I(T)$ and $P_T(I)$: the first looks among innocent people, the second among the people whose trace matches.

1.
   a. The text gives the probability that a person matches, given that they are innocent: **$P_I(T)=\dfrac{1}{10000}$**.
   b. The prosecutor is talking about the probability that the person is innocent, given that the trace matches: this is **$P_T(I)$**. **The mistake is to replace $P_T(I)$ with $P_I(T)$**, whereas there is no reason for these two probabilities to be equal.

2.
   a. On average, one innocent person in ~10000~ matches: this makes $\dfrac{200000}{10000}=20$ innocent people. The guilty person is certain to match.

      | | $T$ | $\overline{T}$ | Total |
      | --- | --- | --- | --- |
      | Innocent | $20$ | $199980$ | $200000$ |
      | Guilty | $1$ | $0$ | $1$ |
      | Total | $21$ | $199980$ | $200001$ |

   b. An inhabitant is chosen at random: we assume that all the inhabitants are equally likely. Among the ~21~ people who match, ~20~ are innocent:

      $$P_T(I)=\dfrac{20}{21}\approx0.952$$

      **With this trace alone, the defendant is very probably innocent.** The prosecutor claimed $\dfrac{1}{10000}=0.0001$: it is quite the opposite.

3.
   a. Before the trace is examined, the probability of being the guilty person is **$\dfrac{1}{200001}$**. If the trace matches, it becomes **$\dfrac{1}{21}$**, because there is only one guilty person among the ~21~ people.
   b. We divide the second probability by the first:

      $$\begin{align*} \dfrac{1}{21}\div\dfrac{1}{200001} &= \dfrac{200001}{21} \\ &= \dfrac{66667}{7} \\ &\approx 9524 \end{align*}$$

      **The probability has been multiplied by about ~9524~: the trace is a very useful piece of evidence.** The defence is wrong too. But the starting probability was so small that this piece of evidence alone is not enough.

4.
   a. On average, one innocent person in ~10000~ matches, that is, $\dfrac{N}{10000}$ innocent people. With the guilty person, this makes $\dfrac{N}{10000}+1$ people. So:

      $$P_T(I)=\dfrac{\dfrac{N}{10000}}{\dfrac{N}{10000}+1}$$

      We multiply the numerator and the denominator by ~10000~: **$P_T(I)=\dfrac{N}{N+10000}$**. For ~N=200000~, we do find $\dfrac{20}{21}$ again.

   b. For ~N=10000~, **$P_T(I)=\dfrac{10000}{20000}=\dfrac{1}{2}$**.
   c. Since ~N+10000>0~, we can multiply both sides by ~N+10000~:

      $$\begin{align*} \dfrac{N}{N+10000} &\leqslant 0.01 \\ N &\leqslant 0.01N+100 \\ 0.99N &\leqslant 100 \\ N &\leqslant \dfrac{100}{0.99} \end{align*}$$

      Now $\dfrac{100}{0.99}\approx101.01$ and ~N~ is an integer: **we need ~N<=101~**.

      **The trace alone proves nothing. But if the investigation has already narrowed the suspects down to about a hundred people, it becomes very strong evidence.**

5.
   a. The sentence looks among accidents: it is about **$P_A(M)$**. The danger close to home would be $P_M(A)$, the probability of an accident given that the journey stays close to home. **The sentence proves nothing about $P_M(A)$.** There may be many accidents close to home simply because most journeys stay there.
   b. All cats have four legs: **$P_C(Q)=1$**. But "an animal with four legs is certainly a cat" would mean $P_Q(C)=1$. **This is false**: a dog also has four legs.
