This game is inspired by La Fontaine's fable “The Hare and the Tortoise”. A track is made of ~n~ squares. We roll a fair six-sided dice. If a ~6~ comes up, the hare leaps to the finish and wins. Otherwise, the tortoise moves forward one square. We keep rolling until there is a winner: the tortoise wins if it covers the ~n~ squares before a ~6~ comes up. The rolls are independent.

Let ~L~ be the event “the hare wins” and ~T~ the event “the tortoise wins”.

1. Getting to know the game. The track has ~4~ squares.
   a. Who wins if the rolls are ~3~, ~5~, ~1~, ~6~? What if they are ~2~, ~2~, ~4~, ~5~?
   b. What is the greatest number of rolls a game can take?
   c. Before doing any calculation, who seems to have the advantage?
2. A track with ~2~ squares.
   a. Let ~S~ be the event “a ~6~ comes up”. Copy and complete the tree diagram. It stops as soon as the game is over.

      ```probtree
      S:...
      \overline{S}:...
        S:...
        \overline{S}:...
      ```

   b. Work out $P(T)$, then $P(L)$.
3. The track with ~4~ squares.
   a. Which path of the tree makes the tortoise win? Deduce $P(T)$.
   b. Work out $P(L)$. Who has the advantage?
   c. Answer the same question for a track with ~3~ squares.
4. Does the dice have a memory? The track has ~4~ squares. The tortoise has already moved forward ~3~ squares: let ~A~ be this event, “no ~6~ on the first three rolls”.
   a. A player says: “There has been no ~6~ for three rolls, so a ~6~ is due.” What do you think of this?
   b. Explain why $P(A\cap T)=P(T)$. Then work out $P_A(T)$, the probability of ~T~ given ~A~.
   c. Compare $P_A(T)$ and $P(T)$. Are the events ~A~ and ~T~ independent?
5. Can we make the game fair, that is, give both animals the same probability of winning? Let $p(n)$ be the probability that the tortoise wins on a track with ~n~ squares.
   a. Express $p(n)$ in terms of ~n~. What type of sequence is ~p~? Is it increasing or decreasing?
   b. Copy and complete the table, rounding to the nearest ~0.001~. Is there a fair track?

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $p(n)$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

   c. We take a track with ~4~ squares and a fair ten-sided dice, numbered from ~1~ to ~10~. The hare wins if a ~10~ comes up. Who has the advantage?
