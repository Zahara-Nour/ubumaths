In 1754, in the article "Croix ou pile" ("Heads or tails") of the French *Encyclopédie*, the mathematician d'Alembert asks this question: a fair coin is tossed twice; what is the probability of getting heads at least once?

He defends the answer $\dfrac{2}{3}$. Here is his reasoning. If the first toss gives heads, the game is over. So there are only three cases: H (heads straight away), TH (tails, then heads) and TT (tails twice). Two cases out of three are favourable.

1. Work out the true probability in two ways: by always making both tosses, then with the probability tree diagram of the game that stops at the first heads. Each path of the tree is an outcome: we add the probabilities of the favourable paths. What is d'Alembert's mistake?
2. Write a Python function `frequency(n)` which simulates ~n~ games of two tosses and returns the relative frequency of the games in which heads comes up at least once. Can it decide between the two answers with ~n=10~? With ~n=10000~? Is this a proof?
3. Correct these two arguments.
   a. "In two tosses, the number of heads is ~0~, ~1~ or ~2~. So each of these values has probability $\dfrac{1}{3}$."
   b. "Two fair dice are rolled. The total goes from ~2~ to ~12~: there are ~11~ values. So the probability of getting ~7~ is $\dfrac{1}{11}$."
4. The coin is now tossed at most three times, and we stop as soon as heads comes up. What probability of getting heads would d'Alembert's reasoning give? What is the true probability?
