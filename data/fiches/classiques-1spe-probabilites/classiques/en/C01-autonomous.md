In the seventeenth century, the Chevalier de Méré, a man of letters, asks Blaise Pascal about gaming problems. Here we study two bets that have remained famous.

Source: letter from Blaise Pascal to Pierre de Fermat, 29 July 1654.

- **Bet 1**: obtaining at least one ~6~ when a die is rolled ~4~ times.
- **Bet 2**: obtaining at least one double ~6~ when two dice are rolled ~24~ times.

A gambler claims: "The two bets are equally good, because $\dfrac{4}{6}=\dfrac{24}{36}$."

The dice are fair and the rolls are independent. **Reminder**: the probability of a sequence of results is obtained by multiplying the probabilities along the path.

1. Explain where the gambler's two fractions come from. By applying his reasoning to ~6~ rolls of one die, show that it is wrong.
2. Calculate the probability of winning each of the two bets, to the nearest ~0.001~. Which one should be chosen?
3. The gambler stakes one écu (an old French coin). If he wins the bet, he gets his écu back and receives another one; otherwise, he loses his écu. Calculate the expected value of his net gain for each bet, then that of his total gain if he makes bet 1 ~100~ times.
4. Write a Python function that returns the smallest number of rolls of two dice giving more than one chance in two of obtaining at least one double ~6~. Conclude.
