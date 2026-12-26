The idea: the tortoise has only one path to victory, never seeing a ~6~. As the rolls are independent, we multiply the probabilities along this path.

1.
   a. With ~3~, ~5~, ~1~, ~6~, the tortoise moves forward three squares, then a ~6~ comes up. **The hare wins on the fourth roll.** With ~2~, ~2~, ~4~, ~5~, the tortoise moves forward four squares. **The tortoise wins.**
   b. On each roll, either the hare wins or the tortoise moves forward one square. After ~4~ rolls without a ~6~, it has finished. **A game takes at most ~4~ rolls.**
   c. Any answer is fine. You may think that the tortoise has the advantage, because a ~6~ is rare. You may also choose the hare, because it has several chances to win. Only a calculation can settle it.

2.
   a. The dice is fair: a ~6~ comes up with probability $\dfrac{1}{6}$, and does not come up with probability $\dfrac{5}{6}$. The rolls are independent: these probabilities are the same on the second roll.

      ```probtree
      S:1/6
      \overline{S}:5/6
        S:1/6
        \overline{S}:5/6
      ```

   b. The tortoise wins if there is no ~6~ on either roll. We multiply along the path:

      $$P(T)=\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

      The hare wins along two paths. We add their probabilities:

      $$\begin{align*} P(L) &= \dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{6} \\ &= \dfrac{6}{36}+\dfrac{5}{36} \\ &= \dfrac{11}{36} \end{align*}$$

      **We have $P(T)=\dfrac{25}{36}$ and $P(L)=\dfrac{11}{36}$.** Check: the sum is ~1~, because one of the two animals always wins. On this short track, the tortoise clearly has the advantage.

3.
   a. **The tortoise wins along a single path: no ~6~ on any of the four rolls.** The rolls are independent, so:

      $$P(T)=\left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}\approx0.482$$

   b. The event ~L~ is the complement of ~T~:

      $$P(L)=1-\dfrac{625}{1296}=\dfrac{671}{1296}\approx0.518$$

      **The hare has a slight advantage**: it wins about ~52~ games out of ~100~.

   c. On a track with ~3~ squares, the tortoise must avoid a ~6~ three times:

      $$P(T)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}\approx0.579$$

      This probability is greater than ~0.5~. **This time, the tortoise has the advantage.** A single extra square changes the favourite.

4.
   a. **The player is wrong.** The rolls are independent: the dice has no memory. The probability of a ~6~ on the fourth roll is still $\dfrac{1}{6}$, whatever the first three results were.
   b. If the tortoise wins, then there was no ~6~ on the first three rolls: whenever ~T~ happens, ~A~ happens too. So the event “~A~ and ~T~” is the same as ~T~. **Hence $P(A\cap T)=P(T)=\dfrac{625}{1296}$.** Also, $P(A)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}$. We get:

      $$\begin{align*} P_A(T) &= \dfrac{P(A\cap T)}{P(A)} \\ &= \dfrac{625}{1296}\div\dfrac{125}{216} \\ &= \dfrac{625}{1296}\times\dfrac{216}{125} \\ &= \dfrac{5}{6} \end{align*}$$

      **We have $P_A(T)=\dfrac{5}{6}$.** This makes sense: there is only one square left, so only one ~6~ to avoid.

   c. $P_A(T)\approx0.833$ and $P(T)\approx0.482$: these probabilities are different. **The events ~A~ and ~T~ are not independent.** Knowing that the tortoise is nearly there increases its chances of winning.

      Do not mix things up: the **rolls** are independent of each other, but the events ~A~ and ~T~ are not, because both depend on the first three rolls.

5.
   a. The tortoise must avoid a ~6~ on ~n~ independent rolls. **So $p(n)=\left(\dfrac{5}{6}\right)^n$.** We go from one term to the next by always multiplying by $\dfrac{5}{6}$. **The sequence ~p~ is geometric, with common ratio $\dfrac{5}{6}$.** Its terms are strictly positive and its common ratio is less than ~1~: **it is decreasing**. The longer the track, the smaller the tortoise's chances.
   b. With a calculator:

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $p(n)$ | $0.833$ | $0.694$ | $0.579$ | $0.482$ |

      The game would be fair if $p(n)=0.5$. But $p(3)>0.5$ and $p(4)<0.5$. The sequence is decreasing: before ~n=3~, the terms are even greater; after ~n=4~, they are even smaller. **No term is equal to ~0.5~: there is no fair track.** With ~4~ squares, we are very close.

   c. On each roll, the tortoise moves forward with probability $\dfrac{9}{10}=0.9$. The ~4~ rolls are independent, so the tortoise wins with probability ~0.9^4=0.6561~. **The tortoise has the advantage**: it wins about ~66~ games out of ~100~.
