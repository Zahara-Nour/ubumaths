How many people must be gathered to have more than a one in two chance that at least two of them share a birthday? Before any calculation, write down a guess: it will be compared with the result.

We use a simple model. The year has ~365~ days (29 February is left out). Each person's birthday is a day chosen at random, all days being equally likely, and the birthdays of different people are independent. For every integer $n\geqslant1$, let $p(n)$ be the probability that at least two people, in a group of ~n~, have the same birthday. So $p(1)=0$.

1. Calculate $p(n)$. The people are numbered from ~1~ to ~n~, with $2\leqslant n\leqslant365$.
   a. An outcome is the list of the ~n~ birthdays, in the order of the numbers. What type of object is it? How many outcomes are there?
   b. How many outcomes correspond to birthdays that are all different?
   c. Deduce that:

      $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

2. Find the thresholds.
   a. What is $p(n)$ equal to if $n\geqslant366$? Justify.
   b. Show that $1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$ for every integer ~n~ from ~1~ to ~365~. Deduce that, from $p(1)$ to $p(366)$, the probabilities strictly increase.
   c. The Python function `seuil(s)` must return the smallest integer ~n~ such that $p(n)>s$. The variable `q` contains $1-p(n)$. Fill in the dotted parts, then run `seuil(0.5)`, `seuil(0.9)` and `seuil(0.99)`.

      ```python
      def seuil(s):
          n = 1
          q = 1
          while 1 - q <= s:
              q = q * .........
              n = .........
          return n
      ```

   d. Answer the opening question and compare with your guess.
3. Where does the surprise come from? You are in a room with other people.
   a. There are ~22~ other people. Calculate the probability that at least one of them has the same birthday as **you**.
   b. What is the minimum number of other people needed for this probability to exceed $\dfrac{1}{2}$?
   c. How many pairs can be formed with ~23~ people? Explain the surprise.
4. Doing without the machine.
   a. Show that $\mathrm{e}^{-x}\geqslant1-x$ for every real number ~x~.
   b. Deduce that, for every integer ~n~ such that $2\leqslant n\leqslant365$:

      $$1-p(n)\leqslant\mathrm{e}^{-\frac{n(n-1)}{2\times365}}$$

   c. We are given that $\ln(2)<0.69315$. Prove that $p(23)>\dfrac{1}{2}$ with a single division.
5. Codes chosen at random. A company gives each customer a code chosen at random among ~N~ equally likely codes, without checking whether it has already been used. The choices are independent. There are ~n~ customers, with $2\leqslant n\leqslant N$.
   a. Adapt question 4) to show that, if $n(n-1)>2N\ln(2)$, then the probability that at least two customers have the same code is greater than $\dfrac{1}{2}$.
   b. The codes have ~4~ digits, so $N=10^4$. What is the smallest integer ~n~ that satisfies this condition?
   c. Same question with ~6~-digit codes. Is a ~6~-digit code enough to tell customers apart?
