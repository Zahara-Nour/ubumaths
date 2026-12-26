Someone has written ~n~ letters and the ~n~ envelopes that go with them ($n\geqslant 2$). The letters are slipped into the envelopes at random, one per envelope: the $n!$ possible arrangements are equally likely. Let ~X~ be the number of letters placed in the right envelope.

How many letters are correctly placed, on average? Before any calculation, guess the answer for ~3~ letters, then for $1\,000$ letters.

1. Three letters. We take ~n=3~.
   a. Write down the six possible arrangements and, for each one, the value of ~X~.
   b. Give the distribution of ~X~. Why does ~X~ never take the value ~2~? With ~n~ letters, which value does ~X~ never take, for the same reason?
   c. Calculate $E(X)$ and $V(X)$.
2. The expected value for ~n~ letters. We number the letters from ~1~ to ~n~. Let $X_i$ be the random variable equal to ~1~ if letter number ~i~ is correctly placed, and ~0~ otherwise.
   a. How many arrangements place letter number ~i~ correctly? Deduce that $P(X_i=1)=\dfrac{1}{n}$.
   b. Express ~X~ in terms of the variables $X_i$. Deduce $E(X)$ and compare it with the guessed answer.
3. A trap for the variance.
   a. Calculate $V(X_i)$, then the sum $V(X_1)+V(X_2)+\ldots+V(X_n)$.
   b. Compare this sum with $V(X)$ for ~n=3~. What can we deduce about the variables $X_1$, $X_2$ and $X_3$? Does this cast doubt on the calculation of $E(X)$?
4. The variance for ~n~ letters.
   a. Expand $(X_1+X_2+X_3)^2$. With ~n~ letters, how many products $X_i\times X_j$, where $i\neq j$, does the expansion of $(X_1+X_2+\ldots+X_n)^2$ contain?
   b. For $i\neq j$, in which case is the product $X_i\times X_j$ equal to ~1~? Show that $E(X_i\times X_j)=\dfrac{1}{n(n-1)}$.
   c. Explain why $X_i^2=X_i$. Deduce $E(X^2)$, then $V(X)$.
5. Five letters correctly placed. We assume that $n\geqslant 5$.
   a. Explain why the event $\{X\geqslant 5\}$ is also the event $\{|X-1|\geqslant 4\}$.
   b. Using the Bienaymé-Chebyshev inequality, find an upper bound for $P(X\geqslant 5)$. What does this result say for $1\,000$ letters?
   c. For ~n=30~, a program gives $P(X\geqslant 5)\approx 0.0037$. Compare with the previous question.
6. Simulation. The instruction `shuffle(letters)` shuffles the list `letters` at random. Complete the program so that `mean(n, trials)` returns the mean of ~X~ over `trials` arrangements. Use it with $10\,000$ arrangements for ~n=10~, then ~n=100~. Comment.

   ```python
   from random import shuffle

   def well_placed(n):
       letters = list(range(n))
       shuffle(letters)
       x = 0
       for i in range(n):
           if .........:
               x = x + 1
       return x

   def mean(n, trials):
       s = 0
       for j in range(trials):
           s = s + .........
       return .........
   ```
