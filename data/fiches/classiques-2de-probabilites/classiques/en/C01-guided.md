In 1754, in the article "Croix ou pile" ("Heads or tails") of the French *Encyclopédie*, the mathematician d'Alembert asks this question: a coin is tossed twice; what is the probability of getting heads at least once?

He defends the answer $\dfrac{2}{3}$. Here is his reasoning. If the first toss gives heads, the game is over. So there are only three cases: H (heads straight away), TH (tails, then heads) and TT (tails twice). Two cases out of three are favourable.

The coin is assumed to be fair: on each toss, heads and tails have the same probability.

1. Both tosses are always made.
   a. Write down the four possible outcomes. Why can we assume that they are equally likely?
   b. Work out the probability of getting heads at least once.
2. D'Alembert's game: we stop as soon as heads comes up, and after two tosses at the latest.
   a. Represent this game with a probability tree diagram.
   b. Work out the probability of each of the three cases H, TH and TT. Are they equally likely?
   c. Each path of the tree is an outcome: we add the probabilities of the favourable paths. Find the result of question 1) b) again. What is d'Alembert's mistake?
3. Deciding by experiment. The instruction `randint(0, 1)` returns ~0~ or ~1~ at random; here, ~1~ stands for heads.
   a. The function `game()` makes two tosses. It returns ~1~ if heads comes up at least once, and ~0~ otherwise. The function `frequency(n)` simulates ~n~ games and returns the relative frequency of the games in which heads came up. Fill in the dotted lines.

      ```python
      from random import randint

      def game():
          a = randint(0, 1)
          b = randint(0, 1)
          if .........:
              return 1
          return 0

      def frequency(n):
          total = 0
          for k in range(n):
              total = total + .........
          return .........
      ```

   b. A call to `frequency(10000)` returned ~0.7545~. Which of the two answers should be ruled out: the one in question 1) b) or $\dfrac{2}{3}$?
   c. Three calls to `frequency(10)` returned ~0.8~, ~0.7~ and ~1~. Can we decide with these results?
   d. Does the simulation prove the result of question 1) b)?
4. The same mistake elsewhere. For each sentence, explain the mistake, then give the correct probability.
   a. "In two tosses, the number of heads is ~0~, ~1~ or ~2~. So each of these values has probability $\dfrac{1}{3}$."
   b. "Two fair dice are rolled. The total goes from ~2~ to ~12~: there are ~11~ values. So the probability of getting ~7~ is $\dfrac{1}{11}$."
5. Three tosses. The coin is tossed at most three times, and we stop as soon as heads comes up.
   a. Write down the four possible cases. What probability of getting heads would d'Alembert's reasoning give?
   b. Work out the true probability. You may use the complementary event.
   c. Under what condition can we work out a probability by counting cases?
