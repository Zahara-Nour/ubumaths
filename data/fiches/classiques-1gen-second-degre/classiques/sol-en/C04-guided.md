The idea: the tax revenue is a percentage of the declared income. When the rate goes up, the percentage is greater but, in these models, the declared income is smaller. So the tax revenue goes up, then down.

1.
   a. We replace ~x~ with each rate: ~800-8*0=800~, ~800-8*50=400~ and ~800-8*100=0~. **The declared income is ~800~, then ~400~, then ~0~ billion euros.**

      The model assumes that the higher the rate, the less reason the inhabitants have to work or to declare their income, because they keep a smaller share of it.

   b. The government receives ~x~ % of the declared income:

      $$\begin{align*} f(x) &= \dfrac{x}{100}(800-8x) \\ &= \dfrac{800x}{100}-\dfrac{8x^2}{100} \\ &= 8x-0.08x^2 \end{align*}$$

   c. We expand: ~-0.08x(x-100)=-0.08x^2+8x~. This is indeed ~f(x)~.

      **The roots are ~0~ and ~100~.** At a rate of ~0~ %, the government takes nothing. At a rate of ~100~ %, there is no declared income left. **In both cases, the tax revenue is zero**: this is the starting idea.

2.
   a. The axis passes midway between the roots ~0~ and ~100~: **it is the line with equation ~x=50~**. The y-coordinate of the vertex is the image of ~50~:

      $$\begin{align*} f(50) &= 8\times50-0.08\times2\,500 \\ &= 400-200 \\ &= 200 \end{align*}$$

      **The vertex is the point $(50\,;200)$.**

   b. The coefficient of ~x^2~ is ~-0.08~, which is negative: the parabola opens downwards.

      ```variation
      variable: x
      domain: 0, 50, 100

      variation: f(x)
        0: 0, bottom
        50: 200, top
        100: 0, bottom
      ```

      **In this model, the rate of ~50~ % gives the greatest tax revenue: ~200~ billion euros.**

   c. We work out the four tax revenues:

      $$\begin{align*} f(70) &= 560-0.08\times4\,900=168 \\ f(60) &= 480-0.08\times3\,600=192 \\ f(30) &= 240-0.08\times900=168 \\ f(20) &= 160-0.08\times400=128 \end{align*}$$

      From ~70~ % to ~60~ %, **the tax revenue increases**: it goes from ~168~ to ~192~ billion. From ~30~ % to ~20~ %, **the tax revenue decreases**: it goes from ~168~ to ~128~ billion.

      **No, it is not always true.** Lowering the rate increases the tax revenue only if we stay to the right of the vertex. To the left of the vertex, it is the other way round: the tax revenue increases when the rate goes up.

3.
   a. We start from the right-hand side and expand:

      $$\begin{align*} &-0.08(x-30)(x-70) \\ &= -0.08(x^2-100x+2\,100) \\ &= -0.08x^2+8x-168 \end{align*}$$

      **This is indeed ~f(x)-168~.**

   b. The factor ~-0.08~ is always negative. The factor ~x-30~ is zero for ~x=30~, negative before and positive after. The factor ~x-70~ is zero for ~x=70~, negative before and positive after.

      ```variation
      variable: x
      domain: 0, 30, 70, 100

      sign: -0.08
        0,30: -
        30,70: -
        70,100: -

      sign: x-30
        0,30: -
        30: z
        30,70: +
        70,100: +

      sign: x-70
        0,30: -
        30,70: -
        70: z
        70,100: +

      sign: f(x)-168
        0,30: -
        30: z
        30,70: +
        70: z
        70,100: -
      ```

      The tax revenue is at least ~168~ billion when ~f(x)-168~ is positive or zero. **All rates from ~30~ % to ~70~ % are suitable.**

   c. The two rates are ~30~ % and ~70~ %. **The inhabitants probably prefer ~30~ %**: the government receives the same amount, and everyone keeps a greater share of their income.

4.
   a. We factorise: ~g(x)=x(8-0.1x)~. So ~x=0~, or ~0.1x=8~, that is ~x=80~. The parabola opens downwards and its axis passes midway between the roots: it is the line with equation ~x=40~.

      $$\begin{align*} g(40) &= 8\times40-0.1\times1\,600 \\ &= 320-160 \\ &= 160 \end{align*}$$

      **With this model, the rate of ~40~ % gives the greatest tax revenue: ~160~ billion euros.**

   b. We factorise: ~h(x)=x(8-0.05x)~. So ~x=0~, or ~0.05x=8~, that is ~x=160~. A rate of ~160~ % makes no sense here, but this root is useful for finding the axis. The midpoint of ~0~ and ~160~ is ~80~: **the axis is the line with equation ~x=80~**.

      $$\begin{align*} h(80) &= 8\times80-0.05\times6\,400 \\ &= 640-320 \\ &= 320 \end{align*}$$

      **The vertex is the point $(80\,;320)$.** The parabola opens downwards: the greatest tax revenue is ~320~ billion euros, at a rate of ~80~ %.

      $$\begin{align*} h(100) &= 8\times100-0.05\times10\,000 \\ &= 800-500 \\ &= 300 \end{align*}$$

      At a rate of ~100~ %, the tax revenue would still be ~300~ billion: the inhabitants would declare an income of ~300~ billion and would keep none of it. **This model does not respect the starting idea. It is not very realistic for very high rates.**

   c. We compare the tax revenues at ~45~ % and at ~40~ %, in billions of euros. For example, $f(45)=360-0.08\times2\,025=198$.

      | Model | $f$ | $g$ | $h$ |
      | --- | --- | --- | --- |
      | Tax revenue at $45$ % | $198$ | $157.5$ | $258.75$ |
      | Tax revenue at $40$ % | $192$ | $160$ | $240$ |

      **The minister is right with model ~g~, but wrong with models ~f~ and ~h~.** The rate of ~45~ % is to the right of the vertex for ~g~, and to the left of the vertex for ~f~ and ~h~.

      The graph shows the three tax revenues, with their vertices.

      ```courbe
      x: 0 ; 140
      y: 0 ; 350
      grille: 10 ; 50
      axes: x = rate (%) ; y = revenue (billions of euros)
      f(x) = 8*x-0.08*x^2 sur [0 ; 100]   bleu   nom=f
      g(x) = 8*x-0.1*x^2 sur [0 ; 80]   orange   nom=g
      h(x) = 8*x-0.05*x^2 sur [0 ; 100]   violet pointillé   nom=h
      points: S(50 ; 200), T(40 ; 160), U(80 ; 320)
      taille: moyenne
      description: Three curves that start at the origin. That of g has its vertex at T(40 ; 160) and returns to 0 at a rate of 80. That of f has its vertex at S(50 ; 200) and returns to 0 at a rate of 100. That of h, dotted, has its vertex at U(80 ; 320) and ends at 300 at a rate of 100.
      ```

5.
   a. With the three models, the greatest tax revenue is at a rate of ~50~ %, ~40~ % or ~80~ %. **No: knowing that the curve goes up and then down is not enough.** We also need to know whether the rate of the country is to the left or to the right of the vertex, and the Laffer curve does not tell us. Economists debate this, and the answer depends on the tax and on the country.
   b. This is an open question. **The model only tells us which rate brings in the most for the government. It does not tell us which rate is the best.** To judge this, we can ask what the tax money is used for and how the effort is shared among the inhabitants. It is a choice for society, and opinions may differ.
