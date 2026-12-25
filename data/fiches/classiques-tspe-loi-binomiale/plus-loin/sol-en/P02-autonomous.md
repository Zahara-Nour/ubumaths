All the sets of balls have the same probability: so it is enough to count sets.

1. **The formula.** There are $\binom{N}{n}$ sets of ~n~ balls, all with the same probability. To form one with exactly ~k~ red balls, we choose ~k~ balls from the ~R~ red ones, then ~n-k~ balls from the ~N-R~ others. So there are $\binom{R}{k}\times\binom{N-R}{n-k}$ sets of this kind. If one of the two choices is impossible, the convention gives ~0~, which is correct. **We divide by the total number of sets and obtain the formula.**

   **The small urn.** There are $\binom{10}{3}=120$ sets of ~3~ balls. For example, $\binom{4}{2}\times\binom{6}{1}=36$ of them have exactly ~2~ red balls. Similarly, ~20~, ~60~ and ~4~ sets have ~0~, ~1~ and ~3~ red balls.

   With replacement, each draw has two outcomes: red (success), with probability $\dfrac{4}{10}=0.4$, or not red. This trial is repeated ~3~ times, identically and independently, and ~Y~ counts the successes. So ~Y~ follows the distribution $\mathcal{B}(3\,;0.4)$, and $P(Y=k)=\binom{3}{k}\times0.4^k\times0.6^{3-k}$.

   | $k$ | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | $P(X=k)$ | $\dfrac{1}{6}$ | $\dfrac{1}{2}$ | $\dfrac{3}{10}$ | $\dfrac{1}{30}$ |
   | $P(Y=k)$ | $0.216$ | $0.432$ | $0.288$ | $0.064$ |

   **The two distributions are clearly different.** Without replacement, the draws are not independent: the probability that the second ball is red is $\dfrac{3}{9}$ if the first one is red, and $\dfrac{4}{9}$ otherwise. **This is not a sequence of independent Bernoulli trials.** No other binomial distribution is suitable: ~X~ takes the values from ~0~ to ~3~, so we would need $\mathcal{B}(3\,;p)$, with $p^3=\dfrac{1}{30}$ and $(1-p)^3=\dfrac{1}{6}$. We would then have both $p\approx0.32$ and $p\approx0.45$, which is impossible.

   **The large urn.** For ~N=1000~ and ~R=400~, the calculator gives:

   | $k$ | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | $P(X=k)$ | $0.2156$ | $0.4326$ | $0.2881$ | $0.0637$ |

   **This is almost the distribution of ~Y~.** Removing one or two balls hardly changes the proportion of red ones: after one red ball, it is $\dfrac{399}{999}\approx0.3994$ instead of ~0.4~. This is why, in an opinion poll of a large population, we can reason as if the draw were made with replacement.

2. **The equality.** For $1\leqslant b\leqslant a$:

   $$\begin{align*} b\times\binom{a}{b} &= \dfrac{b\times a!}{b!(a-b)!} \\ &= a\times\dfrac{(a-1)!}{(b-1)!(a-b)!} \\ &= a\times\binom{a-1}{b-1} \end{align*}$$

   The last line comes from $(a-1)-(b-1)=a-b$. If ~b>a~, then ~b-1>a-1~: both combinations are zero, and the equality is still true.

   **The transformation.** Let ~k~ be an integer from ~1~ to ~n~. The equality gives:

   $$\begin{align*} k\times\binom{R}{k} &= R\times\binom{R-1}{k-1} \\ \binom{N}{n} &= \dfrac{N}{n}\times\binom{N-1}{n-1} \end{align*}$$

   We substitute into the formula of question 1):

   $$k\times P(X=k)=\dfrac{nR}{N}\times\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

   **The second urn.** It contains ~N-1~ balls, of which ~R-1~ are red, and still ~N-R~ balls of another colour. We draw ~n-1~ of them without replacement, and let ~Z~ be the number of red balls. To have ~k-1~ red balls, we need $(n-1)-(k-1)=n-k$ balls of another colour. The reasoning in question 1) shows that the last fraction is equal to $P(Z=k-1)$. So:

   $$k\times P(X=k)=\dfrac{nR}{N}\times P(Z=k-1)$$

   If ~R=1~ or if ~n=1~, we get no red ball from the second urn, and this result is still true.

   **The sum.** In the expected value, the value ~0~ contributes nothing:

   $$\begin{align*} E(X) &= 1\times P(X=1)+\ldots+n\times P(X=n) \\ &= \dfrac{nR}{N}\left(P(Z=0)+\ldots+P(Z=n-1)\right) \end{align*}$$

   The sum in brackets is that of all the probabilities of the distribution of ~Z~: it is equal to ~1~. So:

   $$E(X)=\dfrac{nR}{N}$$

   On average, we get ~n~ times the proportion $\dfrac{R}{N}$ of red balls. For the small urn, this is $\dfrac{3\times4}{10}=1.2$. With replacement, the distribution of ~Y~ gives the same mean:

   $$\begin{align*} E(Y) &= 1\times0.432+2\times0.288+3\times0.064 \\ &= 1.2 \end{align*}$$

3. **The probability $L(N)$.** The "red balls" are the ~50~ marked trout, and we draw ~40~ trout, of which ~40-7=33~ are unmarked. By question 1):

   $$L(N)=\dfrac{\binom{50}{7}\times\binom{N-50}{33}}{\binom{N}{40}}$$

   It is strictly positive for $N\geqslant83$, because $N-50\geqslant33$.

   **The quotient.** For integers ~a~ and ~b~ such that $0\leqslant b\leqslant a-1$:

   $$\begin{align*} \binom{a}{b} &= \dfrac{a!}{b!(a-b)!} \\ &= \dfrac{a}{a-b}\times\dfrac{(a-1)!}{b!(a-1-b)!} \\ &= \dfrac{a}{a-b}\times\binom{a-1}{b} \end{align*}$$

   Let $N\geqslant84$. We use this equality with ~a=N-50~ and ~b=33~, then with ~a=N~ and ~b=40~:

   $$\begin{align*} \binom{N-50}{33} &= \dfrac{N-50}{N-83}\times\binom{N-51}{33} \\ \binom{N}{40} &= \dfrac{N}{N-40}\times\binom{N-1}{40} \end{align*}$$

   We substitute into the expression of $L(N)$, then divide by $L(N-1)$, which is not zero because $N-1\geqslant83$:

   $$\dfrac{L(N)}{L(N-1)}=\dfrac{(N-50)(N-40)}{N(N-83)}$$

   **The maximum.** The denominator $N(N-83)$ is strictly positive. So the quotient is greater than ~1~ if and only if:

   $$\begin{align*} (N-50)(N-40) &> N(N-83) \\ N^2-90N+2000 &> N^2-83N \\ 2000 &> 7N \end{align*}$$

   Now $\dfrac{2000}{7}\approx285.7$. The quotient is greater than ~1~ for $84\leqslant N\leqslant285$ and less than ~1~ for $N\geqslant286$. So $L(N)$ increases up to ~N=285~, then decreases. **The most likely estimate is ~285~ trout.**

   **Consistency.** The proportion of marked trout is $\dfrac{7}{40}$ in the second catch and $\dfrac{50}{N}$ in the lake. If they are equal, $N=\dfrac{40\times50}{7}\approx286$. **We find the estimate again, to within one unit.**

   **Precision.** The calculator gives:

   | $N$ | $200$ | $285$ | $400$ |
   | --- | --- | --- | --- |
   | $L(N)$ | $0.081$ | $0.177$ | $0.111$ |

   With ~200~ or ~400~ trout, the result of the catch is still quite possible. **So the estimate is not precise.** Be careful: ~0.177~ is the probability of catching ~7~ marked trout if the lake contains ~285~ in total; it is not the probability that the lake contains ~285~ trout.
