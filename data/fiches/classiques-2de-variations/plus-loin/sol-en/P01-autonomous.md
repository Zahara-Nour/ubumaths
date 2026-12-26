The idea is to replace the speed at one instant, which cannot be worked out directly, with average speeds over shorter and shorter durations.

1.
   a. After ~0~, ~1~, ~2~, ~3~, ~4~ and ~5~ s, the ball has travelled ~0~, ~10~, ~40~, ~90~, ~160~ and ~250~ cm. We subtract consecutive distances.

      | second | 1st | 2nd | 3rd | 4th | 5th |
      | --- | --- | --- | --- | --- | --- |
      | distance (cm) | $10$ | $30$ | $50$ | $70$ | $90$ |
      | divided by $10$ | $1$ | $3$ | $5$ | $7$ | $9$ |

      **We recognise the first odd numbers.** This is what Galileo had observed. The ball travels further and further in one second: it speeds up.

   b. Let ~a~ and ~b~ be two instants, with $0\leqslant a<b\leqslant5$. We study the sign of the difference:

      $$\begin{align*} d(b)-d(a) &= 10b^2-10a^2 \\ &= 10(b^2-a^2) \\ &= 10(b-a)(b+a) \end{align*}$$

      Since ~a<b~, we have ~b-a>0~. Since $a\geqslant0$ and ~b>0~, we have ~b+a>0~. So ~d(b)-d(a)>0~, that is ~d(a)<d(b)~. **The function ~d~ is increasing on $[0\,;5]$.**

2.
   a. We have ~d(2)=40~. Here are the rates for six numbers ~h~; other choices work too.

      | $h$ | $d(2+h)$ | $d(2+h)-d(2)$ | rate |
      | --- | --- | --- | --- |
      | $1$ | $90$ | $50$ | $50$ |
      | $0.1$ | $44.1$ | $4.1$ | $41$ |
      | $0.01$ | $40.401$ | $0.401$ | $40.1$ |
      | $-1$ | $10$ | $-30$ | $30$ |
      | $-0.1$ | $36.1$ | $-3.9$ | $39$ |
      | $-0.01$ | $39.601$ | $-0.399$ | $39.9$ |

      The rates seem to get close to ~40~. **We conjecture that the speed at instant ~2~ is ~40~ cm/s.**

   b. Let ~h~ be a non-zero number. We expand ~(2+h)^2~:

      $$\begin{align*} d(2+h)-d(2) &= 10(2+h)^2-40 \\ &= 10(4+4h+h^2)-40 \\ &= 40h+10h^2 \\ &= h(40+10h) \end{align*}$$

      We divide by ~h~, which is not zero: the rate is equal to ~40+10h~. When ~h~ gets close to ~0~, the number ~10h~ gets close to ~0~, so the rate gets close to ~40~. **The instantaneous speed at instant ~2~ is indeed ~40~ cm/s.** This is the derivative of ~d~ at ~2~.

3.
   a. We do the same calculation, with ~a~ in place of ~2~:

      $$\begin{align*} d(a+h)-d(a) &= 10(a+h)^2-10a^2 \\ &= 10(a^2+2ah+h^2)-10a^2 \\ &= 20ah+10h^2 \\ &= h(20a+10h) \end{align*}$$

      So for ~h~ non-zero, the rate is ~20a+10h~. When ~h~ gets close to ~0~, it gets close to ~20a~. **The speed at instant ~a~ is $v(a)=20a$**, in cm/s. The graph of ~v~ is a straight line through the origin: **the speed is proportional to ~a~**.

   b. At the bottom of the plank, the speed is $v(5)=20\times5=100$, that is ~100~ cm/s. In ~5~ s, the ball travels $100\times5=500$ on the ground, that is **~500~ cm**. The plank is ~250~ cm long: **it is twice as far**.

4.
   a. We work out the rate of change of ~e~ between ~a~ and ~a+h~, with ~h~ non-zero:

      First, $e(a+h)$ is equal to:

      $$\begin{align*} &60(a+h)-10(a+h)^2 \\ &=60a+60h-10a^2-20ah-10h^2 \end{align*}$$

      We subtract ~e(a)=60a-10a^2~:

      $$\begin{align*} e(a+h)-e(a) &= 60h-20ah-10h^2 \\ &= h(60-20a-10h) \end{align*}$$

      So the rate is ~60-20a-10h~. When ~h~ gets close to ~0~, it gets close to ~60-20a~. **The speed at instant ~a~ is ~60-20a~ cm/s.**

      It is positive if ~a<3~: the ball goes up. It is zero if ~a=3~. It is negative if ~a>3~: the ball rolls back down. **So the ball stops at instant ~3~.**

   b. The ball goes up until instant ~3~, then rolls back down. We conjecture that the greatest distance is ~e(3)=180-90=90~, in centimetres.

      To prove it, we compare ~e(t)~ with ~90~:

      $$\begin{align*} 90-e(t) &= 90-60t+10t^2 \\ &= 10(t^2-6t+9) \\ &= 10(t-3)^2 \end{align*}$$

      A square is positive or zero, so $90-e(t)\geqslant0$, that is $e(t)\leqslant90$ for every ~t~ in $[0\,;6]$. Moreover, ~e(3)=90~. **The maximum of ~e~ is ~90~, reached at instant ~3~.** The ball travels ~90~ cm up the plank, less than ~250~ cm: it does not leave the plank.

      ```variation
      variable: t
      domain: 0, 3, 6

      variation: e(t)
        0: 0, bottom
        3: 90, top
        6: 0, bottom
      ```

      **At the maximum, the speed is zero.** On the graph, the line that touches the curve at its highest point ~S~ is horizontal: its slope is ~0~. Before this point, the speed is positive and ~e~ is increasing; after it, the speed is negative and ~e~ is decreasing. Next year, you will prove that the sign of the derivative tells us where a function increases or decreases.

      ```courbe
      x: 0 ; 6.5
      y: 0 ; 105
      grille: 1 ; 10
      axes: x = t (s) ; y = e(t) (cm)
      f(x) = 60*x-10*x^2 sur [0 ; 6]   bleu
      g(x) = 90   rouge pointillé
      points: S(3 ; 90)
      taille: moyenne
      description: The curve of e goes up from 0 to 90 between instants 0 and 3, then comes back down to 0 at instant 6. A horizontal line touches it at its highest point.
      ```
