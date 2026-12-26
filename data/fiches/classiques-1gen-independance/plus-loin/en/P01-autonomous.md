**Game theory** studies the choices of players whose result also depends on the choices of others. In 1928, John von Neumann proved a surprising result: in every finite two-player game where one player wins what the other loses, there is a best way to play, provided you are allowed to choose at random.

**The situation.** In football, a shooter and a goalkeeper face each other for a penalty. At the same time, the shooter chooses to shoot left or right, and the goalkeeper chooses to dive left or right. The sides are as seen by the shooter. The table gives the probability of a goal in each case (made-up data).

| Probability of a goal | Goalkeeper left | Goalkeeper right |
| --- | --- | --- |
| Shot to the left | $0.6$ | $0.9$ |
| Shot to the right | $0.9$ | $0.7$ |

The shooter wants a large probability of a goal, the goalkeeper wants a small one.

**The vocabulary.** These words are not on the syllabus: here is what they mean.

- A **pure strategy** means always making the same choice. Example: always shooting left.
- A **mixed strategy** means choosing at random, with probabilities fixed in advance. Example: shooting left if a coin lands on heads, right otherwise.
- The **guarantee** of a strategy of the shooter is the probability of a goal when the goalkeeper adapts to it as well as possible. The goalkeeper knows the strategy, but not the outcome of the random draw. To find the guarantee, work out the probability of a goal if the goalkeeper dives left, then if she dives right, and keep the **smaller** of the two.
- The **cautious strategy** is the one with the largest guarantee.

1. **Without and with chance.** Find the guarantee of each of the shooter's two pure strategies. She then decides to toss a fair coin in secret before each penalty: heads, she shoots left; tails, she shoots right. What is the guarantee of this mixed strategy? Compare.
2. **Getting the mix right.** The shooter shoots left with probability ~x~, where ~x~ is a number in $[0\,;1]$, and right with probability ~1-x~. Her choice is independent of the goalkeeper's choice.
   a. Write in terms of ~x~ the probability ~f(x)~ of a goal if the goalkeeper dives left, then the probability ~g(x)~ of a goal if she dives right.
   b. Using a graph and a calculation, find the cautious strategy and its guarantee.
   c. The shooter uses this strategy for four penalties, with independent choices. What is the probability that her shots alternate, that is, that two shots in a row are never to the same side? Another shooter always alternates. Why is this a bad idea?
3. **What about the goalkeeper?** She dives left with probability ~y~, and right with probability ~1-y~. She assumes that the shooter knows ~y~ and chooses the more favourable side: the probability of a goal is then the **larger** of the two probabilities obtained, one for a shot to the left, the other for a shot to the right.
   a. Which value of ~y~ makes this probability of a goal as small as possible? What is it then?
   b. Two strategies are said to form an **equilibrium** when neither player has anything to gain by changing her strategy if the other keeps hers. Do the strategies found in questions 2) b) and 3) a) form an equilibrium?
4. **After training.** The shooter has worked on her shot to the right. When she shoots right and the goalkeeper dives right, the probability of a goal goes from ~0.7~ to ~0.8~. The other probabilities do not change. Find the shooter's new cautious strategy and its guarantee. Should the shooter now always shoot right?
