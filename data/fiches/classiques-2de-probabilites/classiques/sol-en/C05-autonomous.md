The idea is not to confuse $P_I(T)$ and $P_T(I)$: the first looks among innocent people, the second among the people whose trace matches.

1. The text gives the probability of matching, given that one is innocent: $P_I(T)=\dfrac{1}{10000}$. The prosecutor is talking about the probability of being innocent, given that the trace matches: this is $P_T(I)$. **The prosecutor confuses these two probabilities.**

   On average, $\dfrac{200000}{10000}=20$ innocent people match. The guilty person is certain to match.

   | | $T$ | $\overline{T}$ | Total |
   | --- | --- | --- | --- |
   | Innocent | $20$ | $199980$ | $200000$ |
   | Guilty | $1$ | $0$ | $1$ |
   | Total | $21$ | $199980$ | $200001$ |

   An inhabitant is chosen at random: we assume that all the inhabitants are equally likely. Among the ~21~ people who match, ~20~ are innocent:

   $$P_T(I)=\dfrac{20}{21}\approx0.952$$

   **With this trace alone, the defendant is very probably innocent.**

2. Before the trace is examined, the probability of being the guilty person is $\dfrac{1}{200001}$. Afterwards, it is $\dfrac{1}{21}$. We divide the second by the first:

   $$\begin{align*} \dfrac{1}{21}\div\dfrac{1}{200001} &= \dfrac{200001}{21} \\ &= \dfrac{66667}{7} \\ &\approx 9524 \end{align*}$$

   **The probability has been multiplied by about ~9524~: the trace is a very useful piece of evidence, and the defence is wrong too.** But the starting probability was so small that this piece of evidence alone is not enough.

3.
   a. On average, $\dfrac{N}{10000}$ innocent people match. With the guilty person, this makes $\dfrac{N}{10000}+1$ people. So:

      $$P_T(I)=\dfrac{\dfrac{N}{10000}}{\dfrac{N}{10000}+1}$$

      We multiply the numerator and the denominator by ~10000~: **$P_T(I)=\dfrac{N}{N+10000}$**.

   b. Since ~N+10000>0~, we can multiply both sides by ~N+10000~:

      $$\begin{align*} \dfrac{N}{N+10000} &\leqslant 0.01 \\ N &\leqslant 0.01N+100 \\ 0.99N &\leqslant 100 \\ N &\leqslant \dfrac{100}{0.99} \end{align*}$$

      Now $\dfrac{100}{0.99}\approx101.01$ and ~N~ is an integer: **we need ~N<=101~**.

      **The trace alone proves nothing. But if the investigation has already narrowed the suspects down to about a hundred people, it becomes very strong evidence.**

4.
   a. Let $A$ be the event "a journey ends in an accident" and $M$ the event "the journey stays within ~50~ km of home". The first sentence looks among accidents: it is about $P_A(M)$. The conclusion is about the danger close to home, that is, $P_M(A)$. **We cannot go from one to the other.** There may be many accidents close to home simply because most journeys stay there.
   b. An animal is chosen at random. Let $C$ be the event "it is a cat" and $Q$ the event "it has four legs". The first sentence says that $P_C(Q)=1$. The conclusion would need $P_Q(C)=1$. **This is false**: a dog also has four legs.
