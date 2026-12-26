The idea: something is exponential when its rate of change is constant over equal lengths of time. So we work out the rates to find out whether forgetting really is.

1. $f(1)=100\times a^1=100a$. We want ~100a=33.7~, so ~a=0.337~. Then:

   $$\begin{align*} f(2) &= 100\times0.337^2\approx11.4 \\ f(6) &= 100\times0.337^6\approx0.1 \end{align*}$$

   Ebbinghaus measured ~27.8~ % on day ~2~ and ~25.4~ % on day ~6~. **The model is not suitable**: it predicts that almost everything is forgotten after six days, whereas the measurement is still about ~25~ %.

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

2. Each time, we work out the mean daily multiplier. There is ~1~ day, then ~4~ days, then ~25~ days:

   $$\begin{align*} \dfrac{27.8}{33.7} &\approx 0.825 \\ \left(\dfrac{25.4}{27.8}\right)^{1/4} &\approx 0.978 \\ \left(\dfrac{21.1}{25.4}\right)^{1/25} &\approx 0.993 \end{align*}$$

   We subtract ~1~: ~0.825-1=-0.175~, ~0.978-1=-0.022~ and ~0.993-1=-0.007~. **Each day, we forget about ~17.5~ % of what was left, then ~2.2~ % on average, then ~0.7~ % on average.**

   If forgetting were exponential, the daily rate would always be the same. **But it goes down: forgetting slows down, so it is not exponential in this experiment.**

3.
   a. Since ~0<0.7<1~, the amount left is decreasing. We look for two lengths of time on either side of ~80~ %:

      $$\begin{align*} 100\times0.7^{0.6} &\approx 80.7 \\ 100\times0.7^{0.7} &\approx 77.9 \end{align*}$$

      **Inès has her first revision session after about ~0.6~ of a day.**

   b. The forgetting rate is divided by ~2~ with each revision session: ~15~ %, then ~7.5~ %, then ~3.75~ %. So the daily multipliers are ~0.85~, ~0.925~ and ~0.9625~. They are between ~0~ and ~1~: the amount is decreasing each time.

      $$\begin{align*} 100\times0.85^{1.3} &\approx 81.0 \\ 100\times0.85^{1.4} &\approx 79.7 \end{align*}$$

      $$\begin{align*} 100\times0.925^{2.8} &\approx 80.4 \\ 100\times0.925^{2.9} &\approx 79.8 \end{align*}$$

      $$\begin{align*} 100\times0.9625^{5.8} &\approx 80.1 \\ 100\times0.9625^{5.9} &\approx 79.8 \end{align*}$$

      **She can wait about ~1.3~ days after the first revision session, ~2.8~ days after the second and ~5.8~ days after the third.**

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

      **The lengths of time ~0.6~, ~1.3~, ~2.8~ and ~5.8~ roughly double each time.** This makes sense: Inès forgets about half as fast after each revision session. **The advice: revise several times, leaving longer and longer gaps between sessions.**

4. We replace ~x~ with ~7~:

   $$\begin{align*} 100\times0.9625^7 &\approx 76.5 \\ 100\times0.7^7 &\approx 8.2 \end{align*}$$

   **Seven days after her third revision session, Inès has about ~76.5~ % left. With no revision, she would have only about ~8.2~ % left seven days after the lesson.**

   Here are some possible limits (two are enough):

   - the model is made up: nothing tells us that the forgetting rate is divided by exactly ~2~;
   - between two revision sessions, it assumes a constant rate, whereas real forgetting slows down by itself (question 2);
   - everyone forgets at their own pace, and a lesson is not a list of meaningless syllables.
