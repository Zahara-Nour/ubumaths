"There is a bus every ten minutes on average, so I wait five minutes on average." This seems obvious. Is it true? Throughout the exercise, a passenger arrives at the stop without looking at the time and takes the first bus. Times are in minutes.

1. The buses are regular: there is one every ~10~ minutes. The waiting time ~A~ of the passenger then follows the uniform distribution on $[0\,;10]$.
   a. What is the mean waiting time?
   b. What is the probability of waiting for more than ~7~ minutes?
2. The buses are irregular: the intervals between two buses last ~5~ and ~15~ minutes in turn, still ~10~ minutes on average. So a cycle lasts ~20~ minutes: a short interval, then a long interval. The arrival time ~T~ of the passenger, counted from the start of a cycle, follows the uniform distribution on $[0\,;20]$.
   a. What is the probability of arriving during a long interval?
   b. What is the mean waiting time of a passenger who arrives during a short interval? During a long interval? We assume that the mean waiting time is obtained by weighting these two means by their probabilities: calculate it.
3. We keep the buses of question 2). Let ~W~ be the waiting time of the passenger and $F(t)=P(W\leqslant t)$.
   a. Show that $F(t)=\dfrac{t}{10}$ if $0\leqslant t\leqslant 5$, and that $F(t)=\dfrac{5+t}{20}$ if $5\leqslant t\leqslant 15$.
   b. Deduce a probability density function ~f~ of ~W~ on $[0\,;15]$. Check that the area under its graph is ~1~.
   c. Find the mean waiting time again with an integral. Calculate $P(W>10)$.
4. More generally, the intervals last ~10-d~ and ~10+d~ minutes in turn, where ~d~ is a number in $[0\,;10]$.
   a. Show that the mean waiting time is $5+\dfrac{d^2}{20}$.
   b. For which value of ~d~ is it the smallest? What happens for ~d=10~?
   c. Take ~d=5~. Calculate the mean length of the interval in which the passenger falls. Explain the paradox.
5. The buses now come completely at random: the time between two buses follows an exponential distribution with mean ~10~. Let ~Z~ be the waiting time of the passenger.
   a. Explain why ~Z~ follows the same distribution, whatever the time elapsed since the last bus. What is the mean waiting time?
   b. Calculate $P(Z>10)$ and $P(Z>15)$, rounded to $10^{-4}$.
6. The same trap elsewhere. A school has two classes, one of ~10~ pupils, the other of ~30~ pupils.
   a. What is the mean size of a class?
   b. Each pupil is asked for the size of their class. What is the mean of the answers? What is the link with the buses?
