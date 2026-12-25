The idea is to replace the speed at one instant, which cannot be worked out directly, with average speeds over shorter and shorter durations.

1.
   a. We substitute ~t~ in ~d(t)=10t^2~.

      | $t$ (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $d(t)$ (cm) | $0$ | $10$ | $40$ | $90$ | $160$ | $250$ |

   b. We subtract consecutive distances. For example, during the second second, the ball travels ~40-10=30~ cm.

      | second | 1st | 2nd | 3rd | 4th | 5th |
      | --- | --- | --- | --- | --- | --- |
      | distance (cm) | $10$ | $30$ | $50$ | $70$ | $90$ |
      | divided by $10$ | $1$ | $3$ | $5$ | $7$ | $9$ |

      **We recognise the first odd numbers.** This is what Galileo had observed. The ball travels further and further in one second: it speeds up.

   c. We take out the factor ~10~, then recognise a difference of two squares:

      $$\begin{align*} d(b)-d(a) &= 10b^2-10a^2 \\ &= 10(b^2-a^2) \\ &= 10(b-a)(b+a) \end{align*}$$

      Since ~a<b~, we have ~b-a>0~. Since $a\geqslant0$ and ~b>0~, we have ~b+a>0~. So ~d(b)-d(a)>0~, that is ~d(a)<d(b)~. **The function ~d~ is increasing on $[0\,;5]$.**

2.
   a. We have ~d(2)=40~. For example, for ~h=0.1~:

      $$\dfrac{d(2.1)-d(2)}{0.1}=\dfrac{44.1-40}{0.1}=41$$

      For ~h=-0.1~:

      $$\dfrac{d(1.9)-d(2)}{-0.1}=\dfrac{36.1-40}{-0.1}=39$$

      | $h$ | $d(2+h)$ | $d(2+h)-d(2)$ | rate |
      | --- | --- | --- | --- |
      | $1$ | $90$ | $50$ | $50$ |
      | $0.1$ | $44.1$ | $4.1$ | $41$ |
      | $0.01$ | $40.401$ | $0.401$ | $40.1$ |
      | $-1$ | $10$ | $-30$ | $30$ |
      | $-0.1$ | $36.1$ | $-3.9$ | $39$ |
      | $-0.01$ | $39.601$ | $-0.399$ | $39.9$ |

   b. We expand ~(2+h)^2~:

      $$\begin{align*} d(2+h)-d(2) &= 10(2+h)^2-40 \\ &= 10(4+4h+h^2)-40 \\ &= 40h+10h^2 \\ &= h(40+10h) \end{align*}$$

      Since ~h~ is not zero, we can divide by ~h~: **the rate is equal to ~40+10h~**.

   c. When ~h~ gets close to ~0~, the number ~10h~ gets close to ~0~, so the rate gets close to ~40~. **The instantaneous speed at instant ~2~ is ~40~ cm/s.** This is the derivative of ~d~ at ~2~.

3.
   a. We do the same calculation, with ~a~ in place of ~2~:

      $$\begin{align*} d(a+h)-d(a) &= 10(a+h)^2-10a^2 \\ &= 10(a^2+2ah+h^2)-10a^2 \\ &= 20ah+10h^2 \\ &= h(20a+10h) \end{align*}$$

      We divide by ~h~, which is not zero: **the rate is equal to ~20a+10h~**.

   b. When ~h~ gets close to ~0~, this rate gets close to ~20a~. So **$v(a)=20a$**. We do find $v(2)=40$ again.

      The graph of ~v~ is a straight line through the origin: the speed is proportional to the rolling time. **When the time doubles, the speed doubles too.**

   c. At the bottom of the plank, the speed is $v(5)=20\times5=100$, that is **~100~ cm/s**. This is ~1~ m/s. In one hour, or ~3600~ s, the ball would travel ~3600~ m at this speed: **~3.6~ km/h**.

      On the ground, in ~5~ s, it travels $100\times5=500$, that is **~500~ cm**. The plank is ~250~ cm long: **it is twice as far**. So the speed at the bottom is twice the average speed on the plank, which is $\dfrac{250}{5}=50$ cm/s.

4.
   a. The rate of change is $\dfrac{d(2+h)-d(2)}{h}$. And ~h~ is the difference ~(2+h)-2~ between the first coordinates. **So the rate is the slope of the line through the points of the curve with first coordinates ~2~ and ~2+h~**, that is $(2\,;40)$ and $(2+h\,;d(2+h))$.

   b. A line with slope ~40~ represents a linear function $t\mapsto40t+k$. It passes through $(2\,;40)$, so $40\times2+k=40$, which gives ~k=-40~. **It is the line of the function $t\mapsto40t-40$.**

   c. We take out the factor ~10~, then recognise the square of a difference:

      $$\begin{align*} d(t)-(40t-40) &= 10t^2-40t+40 \\ &= 10(t^2-4t+4) \\ &= 10(t-2)^2 \end{align*}$$

      A square is always positive or zero, so $d(t)\geqslant40t-40$: **the curve is never below the line**. The difference is zero only if ~t-2=0~, that is ~t=2~. **So the curve touches the line only at the point $(2\,;40)$.**

      On the graph, the curve of ~d~ is blue and the tangent is red. It touches the curve at ~A~, with first coordinate ~2~. The dotted lines $(AB)$ and $(AC)$ correspond to ~h=1~ and ~h=2~: their slopes are ~50~ and ~60~. The closer ~h~ is to ~0~, the closer the line is to the tangent.

      ```courbe
      x: 0 ; 5
      y: -40 ; 260
      grille: 1 ; 50
      axes: x = t (s) ; y = d(t) (cm)
      f(x) = 10*x^2 sur [0 ; 5]   bleu
      g(x) = 40*x-40   rouge
      h(x) = 50*x-60   orange pointillé
      k(x) = 60*x-80   vert pointillé
      points: A(2 ; 40), B(3 ; 90), C(4 ; 160)
      taille: grande
      description: The curve of d and its tangent at the point with first coordinate 2, which touches it at this point only. Two dotted lines, steeper, pass through this point and meet the curve again at first coordinates 3 and 4.
      ```

5.
   a. We expand ~(a+h)^2~, then take out the factor ~h~:

      First, $e(a+h)$ is equal to:

      $$\begin{align*} &60(a+h)-10(a+h)^2 \\ &=60a+60h-10a^2-20ah-10h^2 \end{align*}$$

      We subtract ~e(a)=60a-10a^2~:

      $$\begin{align*} e(a+h)-e(a) &= 60h-20ah-10h^2 \\ &= h(60-20a-10h) \end{align*}$$

      **So the rate is ~60-20a-10h~.** When ~h~ gets close to ~0~, it gets close to ~60-20a~. **The speed at instant ~a~ is ~60-20a~ cm/s.**

   b. We have ~60-20a=0~ for ~a=3~, and ~60-20a>0~ for ~a<3~.

      - Before ~3~ s, **the speed is positive**: the ball goes up, and ~e~ is increasing.
      - At ~3~ s, **the speed is zero**: the ball stops for an instant.
      - After ~3~ s, **the speed is negative**: the ball rolls back down, and ~e~ is decreasing.

      Here is the table of variations of ~e~:

      ```variation
      variable: t
      domain: 0, 3, 6

      variation: e(t)
        0: 0, bottom
        3: 90, top
        6: 0, bottom
      ```

   c. We expand the right-hand side:

      $$\begin{align*} 90-10(t-3)^2 &= 90-10(t^2-6t+9) \\ &= 90-10t^2+60t-90 \\ &= 60t-10t^2 \end{align*}$$

      Since $10(t-3)^2\geqslant0$, we have $e(t)\leqslant90$, and ~e(3)=90~. **The greatest distance is ~90~ cm, reached at instant ~3~.** It is less than ~250~ cm: the ball does not leave the plank.

      **At the maximum, the speed is zero.** On the graph, the tangent at the highest point ~S~ of the curve is horizontal: its slope is ~0~. Before this point, the speed is positive and ~e~ is increasing; after it, the speed is negative and ~e~ is decreasing. Next year, you will prove that the sign of the derivative tells us where a function increases or decreases.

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
