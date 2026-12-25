We write ~X~ as a sum of very simple variables, one per letter: the expected value of a sum can always be calculated term by term.

1.
   a. Each row of the table gives the number of the letter slipped into each envelope:

      | envelope 1 | envelope 2 | envelope 3 | $X$ |
      | --- | --- | --- | --- |
      | $1$ | $2$ | $3$ | $3$ |
      | $1$ | $3$ | $2$ | $1$ |
      | $3$ | $2$ | $1$ | $1$ |
      | $2$ | $1$ | $3$ | $1$ |
      | $2$ | $3$ | $1$ | $0$ |
      | $3$ | $1$ | $2$ | $0$ |

   b. The six arrangements are equally likely, so:

      | $k$ | $0$ | $1$ | $3$ |
      | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ |

      If two letters out of three are correctly placed, only the right envelope is left for the third: it is correctly placed too. **So ~X~ is never equal to ~2~.** In the same way, with ~n~ letters, if ~n-1~ letters are correctly placed, so is the last one: **~X~ is never equal to ~n-1~.**
   c. We multiply each value, then each square, by its probability:

      $$\begin{align*} E(X) &= 0\times\dfrac{1}{3}+1\times\dfrac{1}{2}+3\times\dfrac{1}{6}=1 \\ E(X^2) &= 0\times\dfrac{1}{3}+1\times\dfrac{1}{2}+9\times\dfrac{1}{6}=2 \end{align*}$$

      By the König-Huygens formula, $V(X)=E(X^2)-E(X)^2=2-1^2=1$. **So $E(X)=1$ and $V(X)=1$.**

2.
   a. Letter number ~i~ is in its envelope. We still have to arrange the other ~n-1~ letters in the other ~n-1~ envelopes: **there are $(n-1)!$ arrangements**. The $n!$ arrangements are equally likely, so:

      $$P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   b. Each correctly placed letter counts for ~1~, each misplaced letter for ~0~, so $X=X_1+X_2+\ldots+X_n$. Moreover:

      $$E(X_i)=1\times\dfrac{1}{n}+0\times\left(1-\dfrac{1}{n}\right)=\dfrac{1}{n}$$

      By linearity of expectation:

      $$\begin{align*} E(X) &= E(X_1)+E(X_2)+\ldots+E(X_n) \\ &= n\times\dfrac{1}{n} \\ &= 1 \end{align*}$$

      **On average, only one letter is correctly placed, whether there are ~3~ of them or $1\,000$.** With more letters, each one is less likely to be correctly placed, and the two effects balance out exactly.

3.
   a. $X_i$ only takes the values ~0~ and ~1~, so $X_i^2=X_i$ and $E(X_i^2)=\dfrac{1}{n}$. Hence:

      $$V(X_i)=\dfrac{1}{n}-\dfrac{1}{n^2}=\dfrac{1}{n}\left(1-\dfrac{1}{n}\right)$$

      **The sum of these ~n~ equal variances is $1-\dfrac{1}{n}$.**
   b. For ~n=3~, the sum of the variances is $\dfrac{2}{3}$, whereas $V(X)=1$. If the variables were independent, these two numbers would be equal. **So $X_1$, $X_2$ and $X_3$ are not independent**, and we are not allowed to add their variances.

      The calculation of $E(X)$ is still right: **linearity of expectation does not need independence.**

4.
   a. We expand:

      $$\begin{align*} &(X_1+X_2+X_3)^2 \\ &= X_1^2+X_2^2+X_3^2 \\ &+2X_1\times X_2+2X_1\times X_3+2X_2\times X_3 \end{align*}$$

      We find the ~3~ squares and ~6~ products of two different variables, because $X_1\times X_2$ and $X_2\times X_1$ both count. With ~n~ letters, there are ~n~ choices for ~i~, then ~n-1~ choices for ~j~: **there are ~n(n-1)~ products $X_i\times X_j$ where $i\neq j$**, in addition to the ~n~ squares.
   b. **The product is equal to ~1~ when letters ~i~ and ~j~ are both correctly placed**, and to ~0~ otherwise. There are then ~n-2~ letters left to arrange, which gives $(n-2)!$ arrangements:

      $$E(X_i\times X_j)=\dfrac{(n-2)!}{n!}=\dfrac{1}{n(n-1)}$$

   c. $X_i$ is equal to ~0~ or ~1~. Now $0^2=0$ and $1^2=1$, so $X_i^2=X_i$. The expected value of $X^2$ is the sum of the expected values of the ~n~ squares and the ~n(n-1)~ products, by linearity:

      $$\begin{align*} E(X^2) &= n\times\dfrac{1}{n}+n(n-1)\times\dfrac{1}{n(n-1)} \\ &= 1+1 \\ &= 2 \end{align*}$$

      Then $V(X)=E(X^2)-E(X)^2=2-1=1$. **The variance is also equal to ~1~, whatever the number of letters.**

5.
   a. Saying that $|X-1|\geqslant 4$ means that $X-1\geqslant 4$ or that $X-1\leqslant -4$. The second case is impossible: ~X~ is positive or zero, so $X-1\geqslant -1$. This leaves $X-1\geqslant 4$, that is, $X\geqslant 5$. **So the two events are the same.**
   b. We apply the Bienaymé-Chebyshev inequality to ~X~, with expected value ~1~ and variance ~1~, and $\delta=4$:

      $$P(X\geqslant 5)=P(|X-1|\geqslant 4)\leqslant\dfrac{V(X)}{4^2}=\dfrac{1}{16}$$

      **$P(X\geqslant 5)\leqslant\dfrac{1}{16}=0.0625$, whatever ~n~ is.** Even with $1\,000$ letters, it is rare to place at least five of them correctly.
   c. ~0.0037~ is indeed less than ~0.0625~, and even about ~17~ times smaller. **The inequality is true, but far from precise**: it only uses the expected value and the variance, not the distribution of ~X~.

6. The letter `letters[i]` is in envelope `i`: it is correctly placed if the two numbers are equal. We add up the values of ~X~, then divide by the number of arrangements:

   ```python
   from random import shuffle

   def well_placed(n):
       letters = list(range(n))
       shuffle(letters)
       x = 0
       for i in range(n):
           if letters[i] == i:
               x = x + 1
       return x

   def mean(n, trials):
       s = 0
       for j in range(trials):
           s = s + well_placed(n)
       return s / trials
   ```

   We call the function for the two values of ~n~:

   ```python
   print(mean(10, 10000))
   print(mean(100, 10000))
   ```

   One run displayed `0.994`, then `1.0037`; the values change every time. **Both means are close to ~1~, the expected value of ~X~**: this is what the law of large numbers predicts, with ~10~ letters as well as with ~100~.
