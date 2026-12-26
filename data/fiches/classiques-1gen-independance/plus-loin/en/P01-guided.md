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

1. **Always the same choice.**
   a. The shooter always shoots right, and the goalkeeper knows it. Which way does the goalkeeper dive? What is the guarantee of this pure strategy?
   b. What is the guarantee of the strategy "always shoot left"?
   c. This time, it is the goalkeeper who always dives right, and the shooter knows it. What does the shooter do? What is the probability of a goal then?
2. **Heads or tails.** Before each penalty, the shooter secretly tosses a fair coin: heads, she shoots left; tails, she shoots right. Her choice is therefore independent of the goalkeeper's choice.
   a. The goalkeeper dives left. Represent the situation with a tree diagram: first the side of the shot, then "goal" or "miss". Work out the probability of a goal.
   b. In the same way, work out the probability of a goal if the goalkeeper dives right.
   c. What is the guarantee of this mixed strategy? Is it better than the two pure strategies?
3. **Getting the mix right.** The shooter now shoots left with probability ~x~, and right with probability ~1-x~, where ~x~ is a number in $[0\,;1]$. Let ~f(x)~ be the probability of a goal if the goalkeeper dives left, and ~g(x)~ the probability of a goal if she dives right.
   a. Show that ~f(x)=0.9-0.3x~ and that ~g(x)=0.7+0.2x~.
   b. Draw the straight lines that represent ~f~ and ~g~, for ~x~ from ~0~ to ~1~. On the vertical axis, go from ~0.5~ to ~1~. For each ~x~, go over the **lower** line in colour: this gives the guarantee.
   c. The cautious strategy corresponds to the highest point of the coloured line. Work out the value of ~x~ at this point, then the guarantee. Interpret.
4. **What about the goalkeeper?** She also chooses at random: she dives left with probability ~y~, and right with probability ~1-y~. She assumes that the shooter knows ~y~ and chooses the more favourable side.
   a. Show that the probability of a goal is ~0.9-0.3y~ if the shooter shoots left, and ~0.7+0.2y~ if she shoots right. What do you notice?
   b. The goalkeeper wants the **larger** of these two probabilities to be as small as possible. Using the graph from question 3) b), find the value of ~y~ she should choose. What is the probability of a goal then?
   c. Two strategies are said to form an **equilibrium** when neither player has anything to gain by changing her strategy if the other keeps hers. Explain why the strategies found in questions 3) c) and 4) b) form an equilibrium.
5. **Random does not mean "alternating".** The shooter takes four penalties. Each time, she uses the cautious strategy from question 3) c). Her four choices are independent.
   a. Work out the probability that her choices are, in this order, left, right, left, right. Deduce the probability that her four shots alternate, starting with left or with right.
   b. Another shooter always alternates: left, right, left, right, and so on. The goalkeeper eventually notices. What is the probability of a goal for each shot then? Compare with the guarantee in question 3) c).
   c. The shooter stops a stopwatch without looking at it, then reads the last digit, the hundredths. We assume that the ten digits from ~0~ to ~9~ are equally likely. How can she use it to follow the cautious strategy?
