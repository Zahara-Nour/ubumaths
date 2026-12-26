In the seventeenth century, the Chevalier de Méré, a man of letters, asks Blaise Pascal about gaming problems. Here we study two bets that have remained famous.

Source: letter from Blaise Pascal to Pierre de Fermat, 29 July 1654.

- **Bet 1**: obtaining at least one ~6~ when a die is rolled ~4~ times.
- **Bet 2**: obtaining at least one double ~6~ when two dice are rolled ~24~ times.

A gambler reasons as follows: "For bet 1, I have one chance in ~6~ on each roll, so $\dfrac{4}{6}$ in ~4~ rolls. For bet 2, I have one chance in ~36~ on each roll, so $\dfrac{24}{36}$ in ~24~ rolls."

The dice are fair and the rolls are independent. **Reminder**: the probability of a sequence of results is obtained by multiplying the probabilities along the path.

1. The gambler's reasoning.
   a. According to him, is one of the two bets better than the other?
   b. What would his reasoning give for ~6~ rolls of one die? What can we conclude?
2. Bet 1.
   a. What is the complement of the event "obtaining at least one ~6~"? Calculate its probability.
   b. Deduce the probability $p_1$ of winning bet 1. Give the fraction, then an approximate value to the nearest ~0.001~.
   c. Calculate the probability of obtaining a ~6~ on the first roll, then no ~6~ on the other three. Deduce the probability of obtaining **exactly** one ~6~ in ~4~ rolls.
3. Bet 2.
   a. Two dice are rolled once. What is the probability of not obtaining a double ~6~?
   b. Deduce the probability $p_2$ of winning bet 2, to the nearest ~0.001~.
   c. For each bet, do we have more than one chance in two of winning?
4. The gambler's results. He stakes one écu (an old French coin). If he wins the bet, he gets his écu back and receives another one; otherwise, he loses his écu. Let ~p~ be the probability of winning the bet and ~G~ the net gain, in écus.
   a. Give the probability distribution of ~G~, then show that $E(G)=2p-1$.
   b. Calculate this expected value for each of the two bets. Interpret the signs.
   c. The gambler makes bet 1 ~100~ times. What is the expected value of his total gain?
5. What is the minimum number of rolls of two dice needed to have more than one chance in two of obtaining at least one double ~6~? Complete the function below so that it answers this question, then run it.

   ```python
   def minimum():
       n = 1
       while .........:
           n = n + 1
       return n
   ```
