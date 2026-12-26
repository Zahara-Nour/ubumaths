The idea: the tax revenue is a percentage of the declared income. When the rate goes up, the percentage is greater but, in these models, the declared income is smaller. So the tax revenue goes up, then down.

1.
   a. The government receives ~x~ % of the declared income:

      $$\begin{align*} f(x) &= \dfrac{x}{100}(800-8x) \\ &= 8x-0.08x^2 \\ &= -0.08x(x-100) \end{align*}$$

      The roots are ~0~ and ~100~. The coefficient of ~x^2~ is ~-0.08~, which is negative: the parabola opens downwards. Its axis passes midway between the roots: it is the line with equation ~x=50~.

      $$\begin{align*} f(50) &= 8\times50-0.08\times2\,500 \\ &= 400-200 \\ &= 200 \end{align*}$$

      ```variation
      variable: x
      domain: 0, 50, 100

      variation: f(x)
        0: 0, bottom
        50: 200, top
        100: 0, bottom
      ```

      **In this model, the rate of ~50~ % gives the greatest tax revenue: ~200~ billion euros.**

   b. We work out the four tax revenues:

      $$\begin{align*} f(70) &= 560-0.08\times4\,900=168 \\ f(60) &= 480-0.08\times3\,600=192 \\ f(30) &= 240-0.08\times900=168 \\ f(20) &= 160-0.08\times400=128 \end{align*}$$

      From ~70~ % to ~60~ %, **the tax revenue increases**: it goes from ~168~ to ~192~ billion. From ~30~ % to ~20~ %, **the tax revenue decreases**: it goes from ~168~ to ~128~ billion.

      **The difference comes from the vertex, at a rate of ~50~ %.** To the right of the vertex, the tax revenue increases when the rate goes down. To the left of the vertex, it decreases when the rate goes down.

2. We start from the right-hand side and expand:

   $$\begin{align*} &-0.08(x-30)(x-70) \\ &= -0.08(x^2-100x+2\,100) \\ &= -0.08x^2+8x-168 \end{align*}$$

   This is indeed ~f(x)-168~. The factor ~-0.08~ is always negative. The factors ~x-30~ and ~x-70~ are zero for ~x=30~ and for ~x=70~. Each one is negative before this value and positive after.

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

3.
   a. We factorise: ~g(x)=x(8-0.1x)~ and ~h(x)=x(8-0.05x)~. Both parabolas open downwards.

      - For ~g~: ~x=0~, or ~0.1x=8~, that is ~x=80~. The axis is the line with equation ~x=40~.
      - For ~h~: ~x=0~, or ~0.05x=8~, that is ~x=160~. A rate of ~160~ % makes no sense here, but this root is useful for finding the axis: it is the line with equation ~x=80~.

      We work out the y-coordinates of the vertices:

      $$\begin{align*} g(40) &= 320-0.1\times1\,600=160 \\ h(80) &= 640-0.05\times6\,400=320 \end{align*}$$

      **With model ~g~, the greatest tax revenue is ~160~ billion euros, at a rate of ~40~ %. With model ~h~, it is ~320~ billion euros, at a rate of ~80~ %.**

   b. We compare the tax revenues at ~45~ % and at ~40~ %, in billions of euros. For example, $f(45)=360-0.08\times2\,025=198$.

      | Model | $f$ | $g$ | $h$ |
      | --- | --- | --- | --- |
      | Tax revenue at $45$ % | $198$ | $157.5$ | $258.75$ |
      | Tax revenue at $40$ % | $192$ | $160$ | $240$ |

      **The minister is right with model ~g~, but wrong with models ~f~ and ~h~.** The rate of ~45~ % is to the right of the vertex for ~g~, and to the left of the vertex for ~f~ and ~h~.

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

4. **What we can conclude.** In these three models, the tax revenue goes up and then down. So there is a rate beyond which raising the tax makes the tax revenue fall.

   **What the curve does not tell us.** It does not say where the vertex is: we found ~50~ %, ~40~ % and ~80~ % depending on the model. So we do not know whether the rate of a country is to the left or to the right of the vertex. Economists debate this, and the answer depends on the tax and on the country.

   Nor does it say which rate is the best. To judge this, we can ask what the tax money is used for and how the effort is shared among the inhabitants. It is a choice for society, and opinions may differ.
