Iodine 131 is a radioactive element used in medicine to treat the thyroid. We study a model: the lifetime ~T~ of a nucleus, that is the time before it decays, in days, follows an exponential distribution with parameter $\lambda$.

The **half-life** is the time ~h~ such that $P(T\leqslant h)=\dfrac{1}{2}$. For iodine 131, we take ~h=8~ days. Round probabilities to $10^{-4}$.

1. The parameter.
   a. Show that $h=\dfrac{\ln(2)}{\lambda}$. Deduce the exact value of $\lambda$ for iodine 131, then round it to $10^{-4}$.
   b. Show that, for all $t\geqslant 0$, $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$.
2. The mean lifetime.
   a. Calculate $E(T)$ and round it to one decimal place. Compare it with the half-life.
   b. Calculate the probability that a nucleus lives longer than the mean. How can you explain that it is not one chance in two?
3. Does a nucleus grow old?
   a. Calculate $P(T>24)$.
   b. A nucleus is still intact after ~24~ days. What is the probability that it is still intact ~8~ days later?
   c. "After two half-lives, everything has gone." What do you think of this sentence?
4. A sample contains ~1000000~ nuclei, which decay independently of one another.
   a. Let ~R~ be the number of nuclei still intact after ~8~ days. Give the distribution of ~R~, its expected value and its standard deviation. What percentage of the expected value is the standard deviation?
   b. What can be predicted for a single nucleus? And for the sample?
   c. Let $N(t)$ be the mean number of intact nuclei at time ~t~. Express $N(t)$ in terms of $\lambda$ and ~t~, then show that ~N~ is a solution of the differential equation $y'=-\lambda y$.
5. A hospital keeps its waste containing iodine 131 until only one thousandth of the nuclei remain, on average.
   a. For how many days must it be kept? Round to one decimal place.
   b. A rule says: "Wait for ten half-lives." Explain why it suits every radioactive element.
6. We simulate the sample day by day. A nucleus that is intact in the morning decays during the day with a probability ~p~, the same every day.
   a. Explain why $p=P(T\leqslant 1)$, then calculate ~p~.
   b. Let ~K~ be the number of the day on which a nucleus decays. Give the distribution of ~K~ and calculate $P(K>8)$.
   c. Write a Python function `half_life(n)` which starts with ~n~ intact nuclei and returns the number of days elapsed when at most half of them remain. What results do you get for ~n=10000~?
