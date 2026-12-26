Galileo's idea: we study the horizontal motion and the fall separately, then we put them together. We then get the height of the cannonball in terms of the distance, and its curve is a parabola.

1.
   a. We replace ~t~ with each value in ~20t~ and in ~45-5t^2~. For example, for ~t=2~: ~20*2=40~ and ~45-5*4=25~.

      | $t$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $x$ | $0$ | $20$ | $40$ | $60$ |
      | $y$ | $45$ | $40$ | $25$ | $0$ |

      The four points are plotted on the graph. The path has been drawn too; question 1) b) gives its formula.

      ```courbe
      x: 0 ; 80
      y: 0 ; 50
      grille: 10 ; 10
      axes: x = x (m) ; y = height (m)
      p(x) = 45-0.0125*x^2 sur [0 ; 60]   bleu
      points: A(0 ; 45), B(20 ; 40), C(40 ; 25), D(60 ; 0)
      taille: moyenne
      description: The four points A(0 ; 45), B(20 ; 40), C(40 ; 25) and D(60 ; 0), joined by the path of the cannonball, which goes down more and more steeply.
      ```

   b. Since ~x=20t~, we have $t=\dfrac{x}{20}$. We replace ~t~ in the expression for ~y~:

      $$\begin{align*} y &= 45-5\times\left(\dfrac{x}{20}\right)^2 \\ &= 45-\dfrac{5x^2}{400} \\ &= 45-0.0125x^2 \end{align*}$$

      **This is an expression of the form $ax^2+c$, with ~a=-0.0125~ and ~c=45~: the cannonball follows a parabola.** More precisely, it follows a piece of one, from the top of the cliff to the water.

   c. The dropped stone has fallen ~5t^2~ metres after ~t~ seconds. It hits the water when it has fallen ~45~ metres:

      $$\begin{align*} 5t^2 &= 45 \\ t^2 &= 9 \end{align*}$$

      Since ~t~ is positive, ~t=3~. According to the table, the cannonball also hits the water at ~t=3~. **They both hit the water at the same time, after ~3~ seconds.** It is surprising, but the horizontal speed of the cannonball makes no difference to its fall.

2.
   a. We take out ~x~ as a factor: ~f(x)=x(1-0.005x)~. A product is zero when one of its factors is zero. So ~x=0~, or ~0.005x=1~, that is ~x=200~.

      The root ~0~ corresponds to the start of the shot, and the root ~200~ to the landing. **The range is ~200~ m.**

   b. The axis of symmetry passes midway between the roots ~0~ and ~200~: **it is the line with equation ~x=100~**. The y-coordinate of the vertex is the image of ~100~:

      $$f(100)=100-0.005\times10\,000=50$$

      The coefficient of ~x^2~ is ~-0.005~, which is negative: the parabola opens downwards, and its vertex is the highest point. **The maximum height of the cannonball is ~50~ m.**

      ```variation
      variable: x
      domain: 0, 100, 200

      variation: f(x)
        0: 0, bottom
        100: 50, top
        200: 0, bottom
      ```

   c. We work out the height of the cannonball ~160~ m from the cannon:

      $$\begin{align*} f(160) &= 160-0.005\times25\,600 \\ &= 160-128 \\ &= 32 \end{align*}$$

      Now ~32-30=2~. **Yes, the cannonball passes ~2~ m above the rampart.**

3.
   a. We start from the right-hand side and expand:

      $$\begin{align*} &-0.005(x-40)(x-160) \\ &= -0.005(x^2-200x+6\,400) \\ &= -0.005x^2+x-32 \end{align*}$$

      **This is indeed ~f(x)-32~.**

   b. The factor ~-0.005~ is always negative. The factor ~x-40~ is zero for ~x=40~, negative before and positive after. The factor ~x-160~ is zero for ~x=160~, negative before and positive after.

      ```variation
      variable: x
      domain: 0, 40, 160, 200

      sign: -0.005
        0,40: -
        40,160: -
        160,200: -

      sign: x-40
        0,40: -
        40: z
        40,160: +
        160,200: +

      sign: x-160
        0,40: -
        40,160: -
        160: z
        160,200: +

      sign: f(x)-32
        0,40: -
        40: z
        40,160: +
        160: z
        160,200: -
      ```

   c. The cannonball is more than ~32~ m high when ~f(x)-32~ is strictly positive. **This happens between ~40~ m and ~160~ m from the cannon.**

4.
   a. We take out ~x~ as a factor in each expression: ~g(x)=x(2-0.0125x)~ and ~h(x)=x(0.5-0.003125x)~.

      - For ~g~: ~x=0~, or ~0.0125x=2~, that is ~x=160~.
      - For ~h~: ~x=0~, or ~0.003125x=0.5~, that is ~x=160~.

      **The two shots have the same range: ~160~ m.**

   b. The roots are ~0~ and ~160~ for both functions. So the axis of symmetry is the same: the line with equation ~x=80~. Both parabolas open downwards. The maximum height is the image of ~80~:

      $$\begin{align*} g(80) &= 160-0.0125\times6\,400=80 \\ h(80) &= 40-0.003125\times6\,400=20 \end{align*}$$

      **The cannonball rises to ~80~ m with the steeper cannon, and to ~20~ m with the flatter cannon.**

   c. Here are the three paths, with their vertices.

      ```courbe
      x: 0 ; 220
      y: 0 ; 90
      grille: 20 ; 10
      axes: x = x (m) ; y = height (m)
      g(x) = 2*x-0.0125*x^2 sur [0 ; 160]   orange   nom=g
      f(x) = x-0.005*x^2 sur [0 ; 200]   bleu   nom=f
      h(x) = 0.5*x-0.003125*x^2 sur [0 ; 160]   violet pointillé   nom=h
      points: S(100 ; 50), T(80 ; 80), U(80 ; 20)
      taille: moyenne
      description: Three paths that start at the origin. That of g rises to T(80 ; 80) and lands at 160. That of f rises to S(100 ; 50) and lands at 200. That of h, dotted, rises to U(80 ; 20) and lands at 160.
      ```

      The ranges are ~200~ m for ~f~, and ~160~ m for ~g~ and for ~h~. **Shot ~f~, the one in question 2), goes the furthest: it is the one fired at $45^\circ$.** The highest shot is not the one that goes the furthest.

      All these calculations ignore the effect of the air. In reality, the air slows the cannonball down: the range is shorter and the path is no longer symmetrical.
