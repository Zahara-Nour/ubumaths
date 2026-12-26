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

1. Practising with the dice. Are the events "the score is even" and "the score is at least ~4~" independent? Explain what the first piece of information changes for the second event.
2. Several positive tests in a row. Each new test is given only to the people whose previous tests are all positive.
   a. Work out the probability that the person has the disease when their first test is positive.
   b. Work out this probability after two positive tests, then after three. We keep the same assumption for the third test.
3. A closer look at the assumption.
   a. Imagine that all ~10000~ people take both tests. In the whole population, are $T_1$ and $T_2$ independent? Explain the result without a calculation.
   b. In this question only, we assume that a single cause always misleads both tests for the same people: the second test always gives the same result as the first one. What does the probability of having the disease become after two positive tests? Comment.
4. Which rule should we choose? We go back to the first assumption, and all ~10000~ people take both tests. We hesitate between two rules: declaring a person positive if **both** tests are positive, or if **at least one** test is positive.
   a. For each rule, work out the number of people with the disease who are not declared positive and the number of people without the disease who are declared positive.
   b. Describe a situation where the first rule is better, and another one where the second rule is better.
   c. Are two tests better than one?
