Iodine 131 is a radioactive element used in medicine to treat the thyroid. We study a model: the lifetime ~T~ of a nucleus, that is the time before it decays, in days, follows an exponential distribution with parameter $\lambda$.

The **half-life** is the time ~h~ such that $P(T\leqslant h)=\dfrac{1}{2}$. For iodine 131, we take ~h=8~ days. Round probabilities to $10^{-4}$.

1. Determine $\lambda$, then show that $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$ for all $t\geqslant 0$. Compare the mean lifetime of a nucleus with the half-life. What is the probability that a nucleus lives longer than the mean?
2. What do you think of these three sentences? Justify each answer with a calculation.
   a. "A nucleus still intact after ~24~ days is worn out: it has less than one chance in two of lasting ~8~ more days."
   b. "After two half-lives, everything has gone."
   c. "Decay happens at random: we cannot predict how many nuclei will be left in a sample of ~1000000~ nuclei after ~8~ days." Assume that the nuclei decay independently of one another.
3. Let $N(t)$ be the mean number of intact nuclei, at time ~t~, in a sample of ~1000000~ nuclei. Show that ~N~ is a solution of the differential equation $y'=-\lambda y$. A hospital keeps its waste containing iodine 131 until only one thousandth of the nuclei remain, on average: how many days are needed? Justify the rule "wait for ten half-lives", which holds for every radioactive element.
4. We simulate a sample day by day: a nucleus that is intact in the morning decays during the day with a probability ~p~, the same every day.
   a. Calculate ~p~. What is the distribution of the number ~K~ of the day on which a nucleus decays? Calculate $P(K>8)$.
   b. Write a Python program which starts with ~10000~ nuclei and counts the days until at most half of them remain. Comment on the results.
