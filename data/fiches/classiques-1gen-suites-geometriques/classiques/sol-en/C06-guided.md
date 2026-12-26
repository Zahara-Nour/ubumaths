The idea: everything depends on the average number of people that one infected person infects. If it is greater than ~1~, the epidemic grows. If it is less than ~1~, it declines.

1.
   a. Each infected person infects ~3~ others: from one generation to the next, we multiply by ~3~. **We find ~c(1)=30~, ~c(2)=90~ and ~c(3)=270~.**
   b. We go from one term to the next by always multiplying by ~3~. **The sequence ~c~ is geometric, with common ratio ~3~.** Its first term is ~c(0)=10~. **So $c(n)=10\times3^n$.**

      ```courbe
      x: 0 ; 5
      y: 0 ; 900
      grille: 1 ; 100
      axes: x = generation ; y = new cases
      c(n) = 10*3^n pour n de 0 à 4   bleu
      taille: moyenne
      description: Five separate points that go up faster and faster: (0 ; 10), (1 ; 30), (2 ; 90), (3 ; 270) and (4 ; 810).
      ```

      The points go up faster and faster: this is exponential growth.

   c. $30\div5=6$: this is generation ~6~. Now $c(6)=10\times3^6=7\,290$. **After ~30~ days, there are $7\,290$ new cases.**

2.
   a. The sequence ~c~ is increasing, because its terms are strictly positive and its common ratio ~3~ is greater than ~1~. With a calculator, $c(10)=590\,490$ and $c(11)=1\,771\,470$. So $c(10)<1\,000\,000$ and $c(11)>1\,000\,000$. **It is generation ~11~. Since $11\times5=55$, this is after ~55~ days.**
   b. $c(15)=10\times3^{15}=143\,489\,070$. **This would be more than ~143~ million new cases, about twice the population of France.** This is impossible in that country.
   c. At the beginning, everyone an infected person meets can catch the disease. Later, an infected person meets more and more people who have already had it and are therefore protected. They infect fewer than ~3~ people. People also change their habits. **The number of cases is no longer multiplied by ~3~ in each generation: the model is only good at the beginning.**

3.
   a. $10\times0.8=8$. **It means that ~10~ infected people infect ~8~ others on average.** Some of them infect nobody, others infect one or more people.
   b. We go from one term to the next by always multiplying by ~0.8~: the sequence ~d~ is geometric, with common ratio ~0.8~. Its first term is $d(0)=1\,000$. **So $d(n)=1\,000\times0.8^n$.** Its terms are strictly positive and its common ratio is less than ~1~: **the sequence ~d~ is decreasing, the epidemic declines**.

      If each infected person infected exactly ~1~ person, the common ratio would be ~1~. **The sequence would be constant: there would always be $1\,000$ new cases.** The number ~1~ is the borderline between an epidemic that grows and an epidemic that declines.

   c. With a calculator, $d(20)\approx11.5$ and $d(21)\approx9.2$. So $d(20)>10$ and $d(21)<10$. The sequence ~d~ is decreasing. **It is generation ~21~. Since $21\times5=105$, this is after ~105~ days.**

4.
   a. ~50~ % is ~0.5~ and ~70~ % is ~0.7~:

      $$\begin{align*} 3\times(1-0.5) &= 1.5 \\ 3\times(1-0.7) &= 0.9 \end{align*}$$

      **With ~50~ % of people protected, an infected person infects ~1.5~ others on average: the epidemic keeps growing. With ~70~ %, they infect ~0.9~: it declines.**

   b. The epidemic declines when this number is less than ~1~:

      $$\begin{align*} 3(1-x) &< 1 \\ 3-3x &< 1 \\ 2 &< 3x \\ \dfrac{2}{3} &< x \end{align*}$$

      Now $\dfrac{2}{3}\approx0.667$. **The epidemic declines as soon as more than two thirds of the population are protected.** Two thirds is a little less than ~67~ %.

   c. We replace ~3~ with ~15~:

      $$\begin{align*} 15(1-x) &< 1 \\ 15-15x &< 1 \\ 14 &< 15x \\ \dfrac{14}{15} &< x \end{align*}$$

      Now $\dfrac{14}{15}\approx0.933$. **For measles, more than ~93.3~ % of people must be protected.**

      The more contagious the disease, the more people must be protected. Those who are protected also protect those who cannot be: this is herd immunity.
