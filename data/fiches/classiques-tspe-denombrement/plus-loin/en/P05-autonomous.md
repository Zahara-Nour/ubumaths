Six people are brought together. Any two people are either friends or strangers to each other. Can we be sure that among them there are three people who are all friends with one another, or three people who are all strangers to one another?

**The drawing.** We represent each person by a point, and join all the points in pairs: with a solid blue line if the two people are friends, with a dotted orange line if they are strangers. A group of people is **uniform** if all the lines joining them have the same colour. So we are looking for a uniform group of three people.

**The pigeonhole principle.** We put objects into drawers. If ~5~ objects are put into ~2~ drawers, one of the drawers contains at least ~3~ of them: otherwise, each would contain at most ~2~, which would make at most ~4~ objects. Here, the objects will be the lines starting from one person, and the drawers will be the two colours.

1. **Six people.** Prove that, among six people, there is always a uniform group of three people. You may choose one person and study the lines that start from there.
2. **Five people.** Find a colouring for five people in which no group of three people is uniform. You may place the points at the vertices of a pentagon.
3. **Ten people.** Prove that, among ten people, there are always three people who are all friends with one another, or **four** people who are all strangers to one another. You may show that each person has at least ~4~ friends or at least ~6~ strangers among the others.
4. **Proving with the help of chance.** We are now looking for a gathering of ~100~ people in which no group of ~10~ people is uniform. For each pair of people, we choose the colour of the line by tossing a coin; the coin is fair and the tosses are independent.

   *A tool.* For two events ~E~ and ~F~, $P(E\cup F)=P(E)+P(F)-P(E\cap F)$, so $P(E\cup F)\leqslant P(E)+P(F)$. By adding the events one by one, we find that the probability that at least one of several events occurs is less than or equal to the sum of their probabilities. For example, if three events each have probability ~0.2~, at least one of them occurs with a probability of at most ~0.6~.

   Calculate the probability that a given group of ~10~ people is uniform. We are given $\dbinom{100}{10}=17\,310\,309\,456\,440$. Deduce that such a gathering exists. Have we found an example?
