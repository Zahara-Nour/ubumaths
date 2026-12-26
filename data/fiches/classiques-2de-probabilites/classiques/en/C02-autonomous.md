This puzzle was made popular by Martin Gardner in 1959. A family with two children is chosen at random. We write G for a girl and B for a boy, starting with the elder child: GB means that the elder child is a girl and the younger one a boy.

**The model.** We assume that GG, GB, BG and BB are equally likely. This is a simple hypothesis: in reality, slightly more boys than girls are born.

We consider the events:

- $D$: "the family has two girls";
- $A$: "the elder child is a girl";
- $M$: "the family has at least one girl".

1. Work out $P(D)$, $P_A(D)$ and $P_M(D)$. Find the last two again by imagining ~400~ families, ~100~ of each type. Why are they different?
2. We ring the doorbell of a family chosen at random. One of the two children, chosen at random, opens the door: it is a girl. What is the probability that the family has two girls? Why is this result not $P_M(D)$?
3. Write a Python function `frequency(n)` which simulates ~n~ families. Among those with at least one girl, it returns the relative frequency of those with two. What number should the result of `frequency(10000)` be close to?
