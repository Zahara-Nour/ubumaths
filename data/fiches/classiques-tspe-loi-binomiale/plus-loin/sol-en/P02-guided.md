Without replacement, the draws depend on one another: the binomial distribution is no longer suitable. But all the sets of balls have the same probability, so it is enough to count sets.

1.
   a. If the first ball is red, ~9~ balls remain, of which ~3~ are red: the probability is $\dfrac{3}{9}=\dfrac{1}{3}$. If the first one is not red, ~9~ balls remain, of which ~4~ are red: the probability is $\dfrac{4}{9}$.

      These two probabilities are different: the trials are not independent. **This is not a sequence of independent Bernoulli trials**, so we cannot use the binomial distribution.

   b. There are $\binom{10}{3}=120$ sets of ~3~ balls. To form one with exactly ~2~ red balls, we choose ~2~ red balls from ~4~, then ~1~ ball from the ~6~ others: $\binom{4}{2}\times\binom{6}{1}=6\times6=36$ sets. All the sets have the same probability, so:

      $$P(X=2)=\dfrac{36}{120}=\dfrac{3}{10}$$

   c. In the same way, we count the sets with ~0~, ~1~ and ~3~ red balls: $\binom{6}{3}=20$, $\binom{4}{1}\times\binom{6}{2}=60$ and $\binom{4}{3}=4$. We divide by ~120~:

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{6}$ | $\dfrac{1}{2}$ | $\dfrac{3}{10}$ | $\dfrac{1}{30}$ |

      Check: $20+60+36+4=120$, so the sum of the probabilities is indeed ~1~.

2.
   a. There are $\binom{N}{n}$ sets of ~n~ balls, all with the same probability. To form one with exactly ~k~ red balls, we choose ~k~ balls from the ~R~ red ones, then ~n-k~ balls from the ~N-R~ others. So there are $\binom{R}{k}\times\binom{N-R}{n-k}$ sets of this kind. If one of the two choices is impossible, the convention gives ~0~, which is correct. We divide the number of favourable sets by the total number: **this is the required formula**.

   b. With replacement, each draw has two outcomes: red (success), with probability $\dfrac{4}{10}=0.4$, or not red. This trial is repeated ~3~ times, identically and independently, and ~Y~ counts the successes. So **~Y~ follows the distribution $\mathcal{B}(3\,;0.4)$**, and $P(Y=k)=\binom{3}{k}\times0.4^k\times0.6^{3-k}$:

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(Y=k)$ | $0.216$ | $0.432$ | $0.288$ | $0.064$ |
      | $P(X=k)$ | $0.167$ | $0.5$ | $0.3$ | $0.033$ |

      The values of $P(X=k)$ are rounded to within $10^{-3}$. **The two distributions are clearly different.** Without replacement, the extreme results, ~0~ or ~3~ red balls, are rarer: each red ball drawn makes the next one less likely.

   c. We apply the formula with ~N=1000~, ~R=400~ and ~n=3~. The calculator gives:

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $0.2156$ | $0.4326$ | $0.2881$ | $0.0637$ |

      **This is almost the distribution of ~Y~.** In a large urn, removing one or two balls hardly changes the proportion of red ones: after one red ball, it is $\dfrac{399}{999}\approx0.3994$ instead of ~0.4~. This is why, in an opinion poll of a large population, we can reason as if the draw were made with replacement.

3.
   a. The "red balls" are the ~5~ numbers ticked by the player, out of the ~49~. We draw ~5~ without replacement. So **~N=49~, ~R=5~ and ~n=5~**.

   b. There are $\binom{49}{5}=1906884$ possible draws. Only one is made up of the ~5~ ticked numbers, so:

      $$P(X=5)=\dfrac{1}{1906884}\approx5.2\times10^{-7}$$

      **This is about one chance in ~2~ million.**

   c. For ~3~ correct numbers, we choose ~3~ from the ~5~ ticked numbers and ~2~ from the ~44~ others:

      $$\begin{align*} P(X=3) &= \dfrac{\binom{5}{3}\times\binom{44}{2}}{\binom{49}{5}} \\ &= \dfrac{10\times946}{1906884} \\ &= \dfrac{9460}{1906884}\approx0.0050 \end{align*}$$

      For no correct number, the ~5~ numbers drawn are among the ~44~ others:

      $$P(X=0)=\dfrac{\binom{44}{5}}{\binom{49}{5}}=\dfrac{1086008}{1906884}\approx0.5695$$

      **The player has about ~5~ chances in ~1000~ of having ~3~ correct numbers, and a ~57~% chance of having none.**

4.
   a. For $1\leqslant b\leqslant a$, we simplify $\dfrac{b}{b!}=\dfrac{1}{(b-1)!}$ and write $a!=a\times(a-1)!$:

      $$\begin{align*} b\times\binom{a}{b} &= \dfrac{b\times a!}{b!(a-b)!} \\ &= a\times\dfrac{(a-1)!}{(b-1)!(a-b)!} \\ &= a\times\binom{a-1}{b-1} \end{align*}$$

      The last line comes from $(a-1)-(b-1)=a-b$. If ~b>a~, then ~b-1>a-1~: both combinations are zero by convention, and **the equality is still true**.

   b. We apply question 4) a) twice:

      $$\begin{align*} k\times\binom{R}{k} &= R\times\binom{R-1}{k-1} \\ n\times\binom{N}{n} &= N\times\binom{N-1}{n-1} \end{align*}$$

      The second equality gives $\binom{N}{n}=\dfrac{N}{n}\times\binom{N-1}{n-1}$. So:

      $$\begin{align*} k\times P(X=k) &= \dfrac{k\times\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}} \\ &= \dfrac{R\times\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\dfrac{N}{n}\times\binom{N-1}{n-1}} \end{align*}$$

      Dividing by $\dfrac{N}{n}$ means multiplying by $\dfrac{n}{N}$: **we obtain the required formula**.

   c. The new urn contains ~N-1~ balls, of which ~R-1~ are red, and still ~N-R~ balls of another colour. We draw ~n-1~ of them. To have ~k-1~ red balls, we need $(n-1)-(k-1)=n-k$ balls of another colour. The reasoning in question 2) a) gives:

      $$P(Z=k-1)=\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

      **This is indeed the last fraction in question 4) b).** If ~R=1~ or if ~n=1~, we get no red ball, and the formula is still true.

   d. The expected value is the sum of the values multiplied by their probabilities. The value ~0~ contributes nothing, so:

      $$\begin{align*} E(X) &= 1\times P(X=1)+\ldots+n\times P(X=n) \\ &= \dfrac{nR}{N}\left(P(Z=0)+\ldots+P(Z=n-1)\right) \end{align*}$$

      As ~k~ goes from ~1~ to ~n~, ~k-1~ takes all the values from ~0~ to ~n-1~, that is all the possible values of ~Z~. The sum in brackets is therefore the sum of all the probabilities of a distribution: it is equal to ~1~. So:

      $$E(X)=\dfrac{nR}{N}$$

   e. With the distribution in question 1) c):

      $$\begin{align*} E(X) &= 1\times\dfrac{1}{2}+2\times\dfrac{3}{10}+3\times\dfrac{1}{30} \\ &= 0.5+0.6+0.1=1.2 \end{align*}$$

      The formula gives $\dfrac{3\times4}{10}=1.2$: **the two results are equal**. With the distribution in question 2) b):

      $$\begin{align*} E(Y) &= 1\times0.432+2\times0.288+3\times0.064 \\ &= 0.432+0.576+0.192=1.2 \end{align*}$$

      **With or without replacement, we get the same number of red balls on average**, even though the two distributions are different: ~n~ times the proportion $\dfrac{R}{N}$ of red balls. Later in the year, we will prove that this is always the case for a binomial distribution.

5.
   a. We have seen ~50~ marked trout, and ~40-7=33~ unmarked trout in the second catch. They are all different, so $N\geqslant50+33=83$. The "red balls" are the ~50~ marked trout, and we draw ~40~:

      $$L(N)=\dfrac{\binom{50}{7}\times\binom{N-50}{33}}{\binom{N}{40}}$$

   b. For $0\leqslant b\leqslant a-1$, we write $a!=a\times(a-1)!$ and $(a-b)!=(a-b)\times(a-1-b)!$:

      $$\begin{align*} \binom{a}{b} &= \dfrac{a!}{b!(a-b)!} \\ &= \dfrac{a}{a-b}\times\dfrac{(a-1)!}{b!(a-1-b)!} \\ &= \dfrac{a}{a-b}\times\binom{a-1}{b} \end{align*}$$

      Let $N\geqslant84$. We apply this equality with ~a=N-50~ and ~b=33~, then with ~a=N~ and ~b=40~:

      $$\begin{align*} \binom{N-50}{33} &= \dfrac{N-50}{N-83}\times\binom{N-51}{33} \\ \binom{N}{40} &= \dfrac{N}{N-40}\times\binom{N-1}{40} \end{align*}$$

      We substitute into the expression of $L(N)$. Dividing by $\dfrac{N}{N-40}$ means multiplying by $\dfrac{N-40}{N}$, so:

      $$L(N) = \dfrac{N-50}{N-83}\times\dfrac{N-40}{N}\times L(N-1)$$

      We divide by $L(N-1)$, which is not zero because $N-1\geqslant83$: **we obtain the required formula.**

   c. For $N\geqslant84$, the denominator $N(N-83)$ is strictly positive. So the quotient is greater than ~1~ if and only if:

      $$\begin{align*} (N-50)(N-40) &> N(N-83) \\ N^2-90N+2000 &> N^2-83N \\ 2000 &> 7N \end{align*}$$

      Now $\dfrac{2000}{7}\approx285.7$. **The quotient is greater than ~1~ for $84\leqslant N\leqslant285$**, and less than ~1~ for $N\geqslant286$. It is never equal to ~1~, because ~2000~ is not a multiple of ~7~.

      Since $L(N)$ is strictly positive, $L(N)$ increases up to ~N=285~, then decreases. **The probability $L(N)$ is greatest for ~N=285~, and only for this value.**

   d. In the catch, the proportion of marked trout is $\dfrac{7}{40}$. In the lake, it is $\dfrac{50}{N}$. If they are equal:

      $$N=\dfrac{40\times50}{7}\approx286$$

      **We find the estimate ~285~ again, to within one unit.**

   e. The calculator gives:

      | $N$ | $200$ | $285$ | $400$ |
      | --- | --- | --- | --- |
      | $L(N)$ | $0.081$ | $0.177$ | $0.111$ |

      With ~200~ or ~400~ trout, the result of the catch is still quite possible. **So the estimate is not precise**: ~285~ is the most likely value, not a certain one. Be careful: ~0.177~ is the probability of catching ~7~ marked trout if the lake contains ~285~ in total; it is not the probability that the lake contains ~285~ trout.
