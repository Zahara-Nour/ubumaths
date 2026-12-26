Before an election, a polling company questions $1\,000$ people chosen at random: ~52~ % support candidate A. There are only two candidates, and every person questioned gives an answer. Is A really ahead? The data in this exercise are fictitious.

**The model.** Let $p$ be the proportion of people who support A in the whole population. This number is fixed, but **unknown**. We question $n$ people chosen at random. The population is very large: we treat these choices as $n$ identical and independent trials, in which success, “the person supports A”, has probability $p$. The number $X$ of supporters among the $n$ people questioned therefore follows the distribution $\mathcal{B}(n\,;p)$. Let $F=\dfrac{X}{n}$ be the relative frequency of supporters. It depends on the people chosen: it is a random variable.

**The reverse problem.** Until now, we knew $p$ and we predicted $F$. An opinion poll does the reverse: we observe a value of $F$, and we look for $p$.

**Result accepted without proof.** For $n\geqslant1\,000$, and whatever the value of $p$:

$$P\left(p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}\right)\geqslant0.95$$

In other words, the frequency $F$ differs from $p$ by at most $\dfrac{1}{\sqrt{n}}$, with a probability of at least ~0.95~.

**Definition.** Once the poll has been carried out, let $f$ be the observed frequency. The **confidence interval at the ~95~ % level** is:

$$\left[f-\dfrac{1}{\sqrt{n}}\,;f+\dfrac{1}{\sqrt{n}}\right]$$

The number $\dfrac{1}{\sqrt{n}}$ is called the **margin of error**. We estimate that $p$ is in this interval, knowing that the method is sometimes wrong. The ~95~ % level measures how reliable the method is: question 2) makes this precise.

**Example.** We question $1\,600$ people and observe $f=0.3$. The margin of error is $\dfrac{1}{\sqrt{1\,600}}=\dfrac{1}{40}=0.025$. The confidence interval is $[0.3-0.025\,;0.3+0.025]$, that is, $[0.275\,;0.325]$.

1. **A case where we know $p$.** Take $n=1\,000$ and $p=0.5$.
   a. Calculate the margin of error, to the nearest ~0.0001~. Show that $F$ differs from $p$ by at most this margin if and only if $469\leqslant X\leqslant531$.
   b. Use a calculator to find $P(469\leqslant X\leqslant531)$. Does the accepted result hold in this case?
   c. Where does $\dfrac{1}{\sqrt{n}}$ come from? We return to any $n$ and any $p$. Show that $p(1-p)\leqslant\dfrac{1}{4}$, then that $2\sigma(X)\leqslant\sqrt{n}$.
   d. The gap between $F$ and $p$ is the gap between $X$ and its expected value $np$, divided by $n$. Deduce that the margin $\dfrac{1}{\sqrt{n}}$ lets $X$ differ from its expected value by at least two standard deviations.
2. **Turning the inequality round.**
   a. Show that $p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}$ is equivalent to $F-\dfrac{1}{\sqrt{n}}\leqslant p\leqslant F+\dfrac{1}{\sqrt{n}}$.
   b. Deduce that, for $n\geqslant1\,000$, the interval $\left[F-\dfrac{1}{\sqrt{n}}\,;F+\dfrac{1}{\sqrt{n}}\right]$ contains $p$ with a probability of at least ~0.95~.
   c. In this sentence, what is random: $p$ or the interval?
3. **The poll.** We questioned $1\,000$ people and observed $f=0.52$. Candidate A is ahead if $p>0.5$.
   a. Calculate the confidence interval at the ~95~ % level, with bounds to the nearest ~0.001~. Can we state that A is ahead?
   b. A journalist writes: “$p$ has a ~95~ % chance of being in the interval we have just calculated.” Explain why this sentence is wrong, then correct it.
   c. Suppose that the observed frequency is still ~0.52~. What is the minimum number of people to question for the interval to be entirely above ~0.5~?
   d. By how much must $n$ be multiplied to divide the margin of error by ~2~? How many people must be questioned for a margin of ~0.01~, that is, one percentage point?
4. **Seeing the ~95~ %.** We simulate polls. We choose $p=0.52$: this time, we know the true proportion. The instruction `random()` gives a random number between ~0~ and ~1~; it is less than $p$ with probability $p$.
   a. The function `poll(n, p)` returns the frequency observed in a simulated poll. Complete the program so that it displays the proportion of the $1\,000$ confidence intervals that contain $p$.

      ```python
      from math import sqrt
      from random import random

      def poll(n, p):
          x = 0
          for i in range(n):
              if random() < p:
                  x = x + 1
          return x / n

      n = 1000
      p = 0.52
      margin = 1 / sqrt(n)
      count = 0
      for j in range(1000):
          f = poll(n, p)
          if .........:
              count = count + 1
      print(count / 1000)
      ```

   b. With $n=1\,000$ and $p=0.52$, the interval contains $p$ if and only if $489\leqslant X\leqslant551$. Use a calculator to find the probability of this event. What output can we expect from the program?
   c. Polling companies publish ~20~ independent polls. Suppose that each interval misses the true proportion with probability ~0.05~. Let $R$ be the number of intervals that miss it. Calculate $E(R)$, then $P(R\geqslant1)$. Interpret.
5. **A more accurate margin.** We accept without proof that, when $n$ is large enough, the margin $\dfrac{1}{\sqrt{n}}$ can be replaced by $1.96\sqrt{\dfrac{f(1-f)}{n}}$: the confidence level is then about ~95~ %. We keep $n=1\,000$.
   a. Calculate this new margin for $f=0.52$. Compare it with $\dfrac{1}{\sqrt{n}}$.
   b. In another election, a candidate C obtains $f=0.03$. Calculate the intervals given by the two margins, with bounds to the nearest ~0.001~. Which one is absurd?
   c. Explain why the two margins are close for $f=0.52$, but not for $f=0.03$.
6. **What the margin does not tell us.** A website asks its visitors the same question: $1\,000\,000$ volunteers answer. Calculate $\dfrac{1}{\sqrt{n}}$. Is this result more reliable than the polling company's?
