The idea: something is exponential when its rate of change is constant over equal lengths of time. So we work out the rates to find out whether forgetting really is.

1.
   a. After one hour, ~44.2~ % is left. Now ~100-44.2=55.8~. **We have lost ~55.8~ percentage points in one hour: this is more than half.**
   b. ~25.4-21.1=4.3~. **Between day ~6~ and day ~31~, we lose only ~4.3~ percentage points.**
   c. **We forget very fast at first, then more and more slowly.**

2.
   a. $f(1)=100\times a^1=100a$. We want ~100a=33.7~. **So ~a=0.337~.**
   b. We replace ~x~ with ~2~, then with ~6~:

      $$\begin{align*} f(2) &= 100\times0.337^2\approx11.4 \\ f(6) &= 100\times0.337^6\approx0.1 \end{align*}$$

      **The model predicts about ~11.4~ % on day ~2~ and ~0.1~ % on day ~6~.**

   c. Ebbinghaus measured ~27.8~ % on day ~2~ and ~25.4~ % on day ~6~. **The model is not suitable**: it predicts that almost everything is forgotten after six days, whereas the measurement is still about ~25~ %.

      The orange curve is the graph of ~f~, and the blue points are the measurements.

      ```courbe
      x: 0 ; 7
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = time elapsed (days) ; y = work saved (%)
      f(x) = 100*0.337^x sur [0 ; 7]   orange
      données: (1 ; 33.7) ; (2 ; 27.8) ; (6 ; 25.4)
      taille: moyenne
      description: The curve of f starts at 100, passes through 33.7 on day 1, then almost touches the axis on day 6. The measurements, joined by line segments, stay between 34 and 25 from day 1 to day 6, far above the curve.
      ```

3.
   a. We work out the multiplier:

      $$\dfrac{27.8}{33.7}\approx0.825$$

      Now ~0.825-1=-0.175~. **Between day ~1~ and day ~2~, we forget about ~17.5~ % of what was left.**

   b. From day ~2~ to day ~6~, there are ~4~ days. So the mean daily multiplier is the positive number whose power ~4~ is $\dfrac{25.4}{27.8}$. From day ~6~ to day ~31~, there are ~25~ days.

      $$\begin{align*} \left(\dfrac{25.4}{27.8}\right)^{1/4} &\approx 0.978 \\ \left(\dfrac{21.1}{25.4}\right)^{1/25} &\approx 0.993 \end{align*}$$

      Now ~0.978-1=-0.022~ and ~0.993-1=-0.007~. **On average, we forget about ~2.2~ % per day between days ~2~ and ~6~, then about ~0.7~ % per day between days ~6~ and ~31~.**

   c. If forgetting were exponential, the daily rate would always be the same. But it goes from ~17.5~ % to ~2.2~ %, then to ~0.7~ %. **Forgetting slows down: in this experiment, it is not exponential.**

4.
   a. We replace ~x~ with ~7~ in the first row: $100\times0.7^7\approx8.2$. **With no revision, Inès has only about ~8.2~ % left after ~7~ days.**
   b. We work out:

      $$\begin{align*} 100\times0.7^{0.6} &\approx 80.7 \\ 100\times0.7^{0.7} &\approx 77.9 \end{align*}$$

      Since ~0<0.7<1~, the amount left is decreasing. After ~0.6~ of a day, Inès is still above ~80~ %; after ~0.7~ of a day, she is below. **So she has her first revision session after about ~0.6~ of a day.**

      We do the same after each revision session. The numbers ~0.85~, ~0.925~ and ~0.9625~ are also between ~0~ and ~1~: the amount is decreasing each time.

      $$\begin{align*} 100\times0.85^{1.3} &\approx 81.0 \\ 100\times0.85^{1.4} &\approx 79.7 \end{align*}$$

      $$\begin{align*} 100\times0.925^{2.8} &\approx 80.4 \\ 100\times0.925^{2.9} &\approx 79.8 \end{align*}$$

      $$\begin{align*} 100\times0.9625^{5.8} &\approx 80.1 \\ 100\times0.9625^{5.9} &\approx 79.8 \end{align*}$$

      **Inès can wait about ~1.3~ days after the first revision session, ~2.8~ days after the second and ~5.8~ days after the third.**

      ```courbe
      x: 0 ; 11
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = time since the lesson (days) ; y = what is left (%)
      g(x) = 100*0.7^x sur [0 ; 0.6]   bleu
      h(x) = 100*0.85^(x-0.6) sur [0.6 ; 1.9]   orange
      k(x) = 100*0.925^(x-1.9) sur [1.9 ; 4.7]   bleu
      p(x) = 100*0.9625^(x-4.7) sur [4.7 ; 10.5]   orange
      asymptotes: y=80
      taille: moyenne
      description: A sawtooth curve made of four pieces. Each piece goes down from 100 to about 80, then we go back up to 100 at each revision session. The pieces get longer and longer: 0.6, 1.3, 2.8 and 5.8 days. A dashed horizontal line marks 80.
      ```

      The figure shows the four waiting times one after the other. At each revision session, we go back up to ~100~ %.

   c. The lengths of time are ~0.6~, ~1.3~, ~2.8~ and ~5.8~ days. **They roughly double each time.** This makes sense: Inès forgets about half as fast after each revision session. **The advice: revise several times, leaving longer and longer gaps between sessions.**

5.
   a. We use the last row of the table: $100\times0.9625^7\approx76.5$. **Seven days after her third revision session, Inès has about ~76.5~ % left.** With no revision, she had only about ~8.2~ % left seven days after the lesson. In this model, revising changes everything.
   b. Here are some possible limits (two are enough):

      - the model is made up: nothing tells us that the forgetting rate is divided by exactly ~2~;
      - between two revision sessions, it assumes a constant rate, whereas real forgetting slows down by itself (question 3);
      - everyone forgets at their own pace, and a lesson is not a list of meaningless syllables.
