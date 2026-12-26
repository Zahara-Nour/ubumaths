The idea: everything depends on the average number of people that one infected person infects. If it is greater than ~1~, the epidemic grows. If it is less than ~1~, it declines.

1.
   a. We go from one term to the next by always multiplying by ~3~. **The sequence ~c~ is geometric, with common ratio ~3~.** Its first term is ~c(0)=10~. **So $c(n)=10\times3^n$.**

      ```courbe
      x: 0 ; 5
      y: 0 ; 900
      grille: 1 ; 100
      axes: x = generation ; y = new cases
      c(n) = 10*3^n pour n de 0 à 4   bleu
      taille: moyenne
      description: Five separate points that go up faster and faster: (0 ; 10), (1 ; 30), (2 ; 90), (3 ; 270) and (4 ; 810).
      ```

   b. $30\div5=6$: this is generation ~6~. Now $c(6)=10\times3^6=7\,290$. **After ~30~ days, there are $7\,290$ new cases.**
   c. The sequence ~c~ is increasing, because its terms are strictly positive and its common ratio ~3~ is greater than ~1~. With a calculator, $c(10)=590\,490$ and $c(11)=1\,771\,470$. So $c(10)<1\,000\,000$ and $c(11)>1\,000\,000$. **It is generation ~11~. Since $11\times5=55$, this is after ~55~ days.**

2. $c(15)=10\times3^{15}=143\,489\,070$. **This would be more than ~143~ million new cases, about twice the population of France.** This is impossible in that country.

   At the beginning, everyone an infected person meets can catch the disease. Later, an infected person meets more and more people who have already had it and are therefore protected. They infect fewer than ~3~ people. People also change their habits. **The number of cases is no longer multiplied by ~3~ in each generation: the model is only good at the beginning.**

3. We go from one term to the next by always multiplying by ~0.8~: the sequence ~d~ is geometric, with common ratio ~0.8~. Its first term is $d(0)=1\,000$. So $d(n)=1\,000\times0.8^n$. Its terms are strictly positive and its common ratio is less than ~1~: it is decreasing, the epidemic declines.

   With a calculator, $d(20)\approx11.5$ and $d(21)\approx9.2$. So $d(20)>10$ and $d(21)<10$. It is generation ~21~, and $21\times5=105$. **There are fewer than ~10~ new cases for the first time after ~105~ days.**

4.
   a. We solve:

      $$\begin{align*} 3(1-x) &< 1 \\ 3-3x &< 1 \\ 2 &< 3x \\ \dfrac{2}{3} &< x \end{align*}$$

      Now $\dfrac{2}{3}\approx0.667$. **The epidemic declines as soon as more than two thirds of the population are protected.** Two thirds is a little less than ~67~ %.

   b. We replace ~3~ with ~15~:

      $$\begin{align*} 15(1-x) &< 1 \\ 15-15x &< 1 \\ 14 &< 15x \\ \dfrac{14}{15} &< x \end{align*}$$

      Now $\dfrac{14}{15}\approx0.933$. **For measles, more than ~93.3~ % of people must be protected.**

      The more contagious the disease, the more people must be protected. Those who are protected also protect those who cannot be: this is herd immunity.
