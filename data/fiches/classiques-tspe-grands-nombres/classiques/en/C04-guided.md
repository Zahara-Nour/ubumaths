Before an election, we want to estimate the proportion ~p~ of voters who support a candidate, in a very large population. We ask ~n~ people chosen at random. The population is so large that we treat this poll as ~n~ independent trials.

Let $X_i$ be the random variable equal to ~1~ if person number ~i~ supports the candidate, and ~0~ otherwise. The observed frequency is $F_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$. How many people do we need to ask for $F_n$ to be close to ~p~?

1. The observed frequency.
   a. Show that $E(F_n)=p$ and that $V(F_n)=\dfrac{p(1-p)}{n}$.
   b. We do not know ~p~. Show that $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2$. Deduce that $V(F_n)\leqslant\dfrac{1}{4n}$.
2. A precision of ~3~ points. We want $P(|F_n-p|\geqslant 0.03)\leqslant 0.05$.
   a. Using the Bienaymé-Chebyshev inequality, show that $P(|F_n-p|\geqslant 0.03)\leqslant\dfrac{1}{0.0036n}$.
   b. Deduce a number of people to ask that is sufficient.
3. The price of precision. Let $\delta$ and $\alpha$ be two strictly positive real numbers. We want $P(|F_n-p|\geqslant\delta)\leqslant\alpha$: we say that the precision is $\delta$ and the risk is $\alpha$.
   a. Show that it is enough to have $n\geqslant\dfrac{1}{4\alpha\delta^2}$.
   b. By how much is this number multiplied if we want a precision twice as good? And a risk half as large? Calculate the number of people for $\delta=0.015$ and $\alpha=0.05$.
   c. Do we need to ask more people for a whole country than for a large city?
4. Are polling companies careless? They often ask about $1\,000$ people. We take ~p=0.5~: we accept without proof that this is the worst case. Let ~S~ be the number of supporters among the ~n~ people asked.
   a. Give the distribution of ~S~. For $n=1\,000$, show that $P(|F_n-0.5|\geqslant 0.03)=P(S\leqslant 470)+P(S\geqslant 530)$.
   b. Show that the condition $\left|\dfrac{k}{n}-0.5\right|\geqslant 0.03$ is equivalent to $100\times|2k-n|\geqslant 6n$. Then complete the function `risk(n)`, which returns $P(|F_n-0.5|\geqslant 0.03)$. The instruction `comb(n, k)` gives the binomial coefficient $\binom{n}{k}$, and using only integers avoids rounding errors.

      ```python
      from math import comb

      def risk(n):
          s = 0
          for k in range(n + 1):
              if .........:
                  s = s + .........
          return s / 2**n
      ```

   c. Use this function for $1\,000$, then $1\,100$ people. Compare with the results of question 2) and conclude.
5. Size is not everything. In 1936, in the United States, the magazine *Literary Digest* received more than two million answers to its poll and announced the defeat of Roosevelt, who was elected with about ~61~ % of the votes. The people asked were mostly on lists of car owners and telephone subscribers, who were better off than average, and only volunteers answered. We assume that, among the people likely to answer, the proportion supporting Roosevelt is ~0.43~, and that $n=2\,000\,000$ independent answers are received.
   a. Which number does the observed frequency $F_n$ get closer to as ~n~ increases?
   b. Find an upper bound for $P(|F_n-0.43|\geqslant 0.01)$ and conclude.
