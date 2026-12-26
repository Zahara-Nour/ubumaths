In 1904, the mathematicians Appell, Darboux and Poincaré denounced, in a report, a misuse of probability in the Dreyfus affair. The case in this exercise is imaginary.

A trace has been found. It is certain to match the guilty person. It also matches an innocent person chosen at random, with probability $\dfrac{1}{10000}$. The town has ~200001~ inhabitants: only one guilty person and ~200000~ innocent people. A database gives one person whose trace matches: this person becomes the defendant.

The prosecutor claims: "An innocent person had only one chance in ~10000~ of matching. So the probability that the defendant is innocent is $\dfrac{1}{10000}$."

**The model.** There is no other evidence. So we treat the defendant as an inhabitant chosen at random, about whom we only know that the trace matches. Let $T$ be the event "the trace matches" and $I$ the event "the person is innocent".

1. Translating the sentences.
   a. Which conditional probability is equal to $\dfrac{1}{10000}$ according to the text: $P_I(T)$ or $P_T(I)$?
   b. Which probability is the prosecutor talking about? What is the mistake?
2. The right calculation.
   a. Copy and complete the two-way table of the numbers expected, on average, in the town.

      | | $T$ | $\overline{T}$ | Total |
      | --- | --- | --- | --- |
      | Innocent | | | $200000$ |
      | Guilty | | | $1$ |
      | Total | | | $200001$ |

   b. Deduce $P_T(I)$. Compare it with the prosecutor's answer.
3. The opposite mistake. The defence replies: "About ~21~ inhabitants match. So the trace is useless."
   a. What is the probability that an inhabitant chosen at random is the guilty person? What does it become when we know that the trace matches?
   b. By how much has it been multiplied? What do you think of the defence's claim?
4. With an investigation. Other evidence narrows the suspects down to the guilty person and ~N~ innocent people, where ~N~ is a positive integer. A person chosen at random among these suspects matches the trace.
   a. How many innocent people match, on average? Show that $P_T(I)=\dfrac{N}{N+10000}$.
   b. Work out $P_T(I)$ for ~N=10000~.
   c. For which values of ~N~ do we have $P_T(I)\leqslant0.01$? Conclude.
5. Which way round? No calculation is required.
   a. Let $A$ be the event "a journey ends in an accident" and $M$ the event "the journey stays within ~50~ km of home". Is the sentence "almost all accidents happen within ~50~ km of home" about $P_A(M)$ or $P_M(A)$? Does it prove that it is more dangerous to drive close to home?
   b. An animal is chosen at random. Let $C$ be the event "it is a cat" and $Q$ the event "it has four legs". What is the value of $P_C(Q)$, if we accept that all cats have four legs? Can we deduce that an animal with four legs is certainly a cat?
