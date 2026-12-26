A person gets a positive result on a screening test. They take a second test, which is positive too. Can they be sure that they have the disease? It all depends on an assumption, **independence**, which we must understand first.

**The idea: two independent events.** Let ~A~ and ~B~ be two events with non-zero probabilities. They are **independent** when knowing that ~A~ has happened does not change the probability of ~B~:

$$P_A(B)=P(B)$$

We know that $P(A\cap B)=P(A)\times P_A(B)$. So saying that ~A~ and ~B~ are independent is the same as saying that:

$$P(A\cap B)=P(A)\times P(B)$$

*Example.* We roll a fair dice: we assume that the six faces are equally likely. Let ~A~ be "the score is even" and ~B~ be "the score is at least ~5~".

- ~A~ happens for ~2~, ~4~ and ~6~: $P(A)=\dfrac{3}{6}=\dfrac{1}{2}$.
- ~B~ happens for ~5~ and ~6~: $P(B)=\dfrac{2}{6}=\dfrac{1}{3}$.
- $A\cap B$ happens only for ~6~: $P(A\cap B)=\dfrac{1}{6}$.

Now $\dfrac{1}{2}\times\dfrac{1}{3}=\dfrac{1}{6}$: ~A~ and ~B~ are independent. We can also see it directly. Among the three even scores, only one is at least ~5~, so $P_A(B)=\dfrac{1}{3}$. This is indeed $P(B)$: knowing that the score is even tells us nothing about ~B~.

**The disease and the test.** The data are made up. A disease affects ~1~ % of a population. A test has a sensitivity of ~0.9~: among people with the disease, it is positive ~9~ times out of ~10~. It has a specificity of ~0.9~: among people without the disease, it is negative ~9~ times out of ~10~. We choose a person at random from this population. We write ~M~ for "the person has the disease" and $T_1$ for "their first test is positive".

We think about ~10000~ people, using the numbers expected **on average**: they are not always whole numbers.

**The assumption about the second test.** The second test has the same sensitivity and the same specificity as the first one. We write $T_2$ for "the second test is positive". We assume that its errors are independent of those of the first test, **among people with the disease, and also among people without it**. Here is what this means.

- Among people with the disease, the second test is positive ~9~ times out of ~10~, whether the first one was positive or negative. For example, out of ~50~ people with the disease who have already tested positive once, we expect $50\times0.9=45$ positive second tests.
- Among people without the disease, the second test is positive ~1~ time out of ~10~, whether the first one was positive or negative. For example, out of ~50~ people without the disease who have already tested positive once, we expect $50\times0.1=5$ positive second tests.

1. Practising with the dice. We keep the event ~A~ of the example. Let ~C~ be "the score is at least ~4~".
   a. Work out ~P(C)~ and $P(A\cap C)$.
   b. Are the events ~A~ and ~C~ independent?
   c. Work out $P_A(C)$. Does knowing that the score is even make ~C~ more likely or less likely?
2. A single test.
   a. Copy and complete the table.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $\ldots$ | $\ldots$ | $\ldots$ |
      | $\overline{M}$ | $\ldots$ | $\ldots$ | $\ldots$ |
      | total | $\ldots$ | $\ldots$ | $10000$ |

   b. The first test is positive. Work out the probability that the person has the disease.
   c. The test is wrong only ~1~ time out of ~10~. Why is this probability so small?
3. A second test. It is given only to the people whose first test is positive.
   a. Among them, how many people with the disease have a positive second test? How many people without the disease?
   b. Both tests are positive. Work out the probability that the person has the disease.
   c. A third test is given to the people who have tested positive twice, with the same assumption. It is positive too. Work out the probability that the person has the disease.
4. Independent, but for whom? Now imagine that all ~10000~ people take both tests.
   a. Work out $P(T_1)$. Why do we have $P(T_2)=P(T_1)$?
   b. Work out $P_{T_1}(T_2)$. In the whole population, are $T_1$ and $T_2$ independent?
   c. Explain why a positive first test makes the second one positive more often.
5. What if the assumption is false? In this question only, we assume that a single cause always misleads both tests for the same people. The second test then always gives the same result as the first one.
   a. Among the people whose first test is positive, how many people with the disease and how many people without it have a positive second test?
   b. Work out the probability of having the disease when both tests are positive. What does the second test tell us?
6. Which rule should we choose? We go back to the first assumption: the errors are independent. All ~10000~ people take both tests. A **missed case** is a person with the disease whom the rule does not declare positive. A **false positive** is a person without the disease whom the rule declares positive.
   a. Rule 1: "positive if both tests are positive". Work out the number of missed cases and the number of false positives.
   b. Rule 2: "positive if at least one of the two tests is positive". Work out these two numbers.
   c. Which rule should we choose for a serious disease that is easy to treat if it is found early, when a positive result only leads to a harmless examination? And for a mild disease with an unpleasant treatment?
   d. Are two tests better than one? Answer in two or three sentences.
