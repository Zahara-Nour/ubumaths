This game is inspired by La Fontaine's fable “The Hare and the Tortoise”. A track is made of ~n~ squares. We roll a fair six-sided dice. If a ~6~ comes up, the hare leaps to the finish and wins. Otherwise, the tortoise moves forward one square. We keep rolling until there is a winner: the tortoise wins if it covers the ~n~ squares before a ~6~ comes up. The rolls are independent.

Let ~L~ be the event “the hare wins” and ~T~ the event “the tortoise wins”.

1. Who has the advantage?
   a. The track has ~2~ squares. Draw a tree diagram of the game which stops as soon as the game is over. Work out $P(T)$ and $P(L)$.
   b. The track has ~4~ squares. Work out $P(T)$ and $P(L)$. Who has the advantage?
2. The track has ~4~ squares, and the tortoise has already moved forward ~3~ squares. Let ~A~ be this event, “no ~6~ on the first three rolls”.
   a. A player says: “There has been no ~6~ for three rolls, so a ~6~ is due.” Is the player right?
   b. Work out $P_A(T)$, the probability of ~T~ given ~A~. Are the events ~A~ and ~T~ independent?
3. A game is fair if both animals have the same probability of winning.
   a. Is there a track, with ~4~ squares or any other length, which makes this game fair?
   b. We change the rule: the hare wins if the dice shows ~5~ or ~6~. Is there a fair track now?
   c. We replace the dice with a fair coin. The hare wins if it lands on heads; otherwise, the tortoise moves forward one square. Find a fair track.
4. We go back to the original rule. The function `race(n)` simulates one game on a track with ~n~ squares and returns the name of the winner. The function `frequency(n)` simulates $10\,000$ games and returns the relative frequency of the tortoise's wins.

   ```python
   from random import randint

   def race(n):
       for i in range(n):
           if randint(1, 6) == ...:
               return "hare"
       return ...

   def frequency(n):
       total = 0
       for i in range(10000):
           if race(n) == ...:
               total = total + 1
       return total / ...
   ```

   a. Copy and complete the program.
   b. Run `frequency(4)` several times. Compare the results with the probability found in question 1) b).
