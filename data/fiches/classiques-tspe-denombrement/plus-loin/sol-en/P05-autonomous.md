We start from a single person and look at all the lines that start from there. Since there are only two colours, one of them comes up often, and this is enough to conclude.

1. Choose a person A. ~5~ lines start from A, sorted into ~2~ colours: by the pigeonhole principle, at least ~3~ have the same colour. Suppose that they are blue and that they join A to X, Y and Z.
   - If one of the lines between X, Y and Z is blue, for example the one joining X and Y, then A, X and Y form a uniform group: these three people are all friends with one another.
   - If none of these lines is blue, they are all orange: X, Y and Z form a uniform group of three people who are all strangers to one another.
   - If the three lines starting from A are orange, the reasoning is the same with the two colours swapped. **So, among six people, there is always a uniform group of three people.**

2. We place the points at the vertices of a regular pentagon. We colour the ~5~ sides blue and the ~5~ diagonals orange.

   ```figure
   fenetre: -2.4 ; 2.4 ; -2.1 ; 2.4
   description: A regular pentagon. The 5 sides are solid blue lines; the 5 diagonals are dotted orange lines.
   ---
   A = point(0, 2, etiquette="aucune", couleur="noir")
   B = point(1.902, 0.618, etiquette="aucune", couleur="noir")
   C = point(1.176, -1.618, etiquette="aucune", couleur="noir")
   D = point(-1.176, -1.618, etiquette="aucune", couleur="noir")
   E = point(-1.902, 0.618, etiquette="aucune", couleur="noir")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, D, couleur="bleu", epaisseur=2)
   segment(D, E, couleur="bleu", epaisseur=2)
   segment(E, A, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="orange", trait="pointilles", epaisseur=2)
   segment(C, E, couleur="orange", trait="pointilles", epaisseur=2)
   segment(E, B, couleur="orange", trait="pointilles", epaisseur=2)
   segment(B, D, couleur="orange", trait="pointilles", epaisseur=2)
   segment(D, A, couleur="orange", trait="pointilles", epaisseur=2)
   ```

   The two points joined in blue to the same point are its two neighbours on the pentagon. They are not neighbours of each other, so they are joined in orange: there is no blue triangle.

   The two points joined in orange to the same point are the ends of the opposite side. They are neighbours, so they are joined in blue: there is no orange triangle.

   **No group of three people is uniform: five people are not enough.**

3. Choose a person A, joined to the ~9~ others. If A had at most ~3~ friends and at most ~5~ strangers, there would be at most ~8~ other people: this is impossible. So A has at least ~4~ friends or at least ~6~ strangers.

   **A has at least ~4~ friends.** We take four of them. If two of these people are friends, they form with A three people who are all friends with one another. Otherwise, they are four people who are all strangers to one another.

   **A has at least ~6~ strangers.** We take six of them. By question 1), among them there are three people who are all friends with one another, and we have finished, or three people who are all strangers to one another. In this last case, we add A, who is a stranger to these three people: we obtain four people who are all strangers to one another.

   **The result is proved in every case.**

4. **A given group.** The lines joining ~10~ people correspond to the pairs of people: there are $\dbinom{10}{2}=45$ of them. The tosses are independent, so these ~45~ lines are all blue with probability $\dfrac{1}{2^{45}}$, and all orange with the same probability. These two events are mutually exclusive. The probability that the group is uniform is therefore:

   $$\dfrac{1}{2^{45}}+\dfrac{1}{2^{45}}=\dfrac{2}{2^{45}}=\dfrac{1}{2^{44}}$$

   **All the groups.** There are $\dbinom{100}{10}$ groups of ~10~ people. The probability that at least one of them is uniform is less than or equal to the sum of their probabilities:

   $$\dfrac{17\,310\,309\,456\,440}{2^{44}}\approx0.984$$

   **Conclusion.** This probability is strictly less than ~1~. The complementary event, "no group of ~10~ people is uniform", therefore has a non-zero probability: at least one result of the tosses makes it occur. **The required gathering exists.**

   **And yet we have not found any example**: the proof guarantees that there is one, without showing it.
