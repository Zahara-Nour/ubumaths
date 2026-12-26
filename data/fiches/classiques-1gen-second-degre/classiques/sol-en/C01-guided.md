The idea: we choose well-placed axes so that the parabola has a simple formula. This formula then gives every height of the cable.

1.
   a. The cable is symmetrical about the vertical line through the middle of the bridge: the axis of symmetry is the vertical axis. The vertex is the lowest point, with coordinates $(0\,;5)$.

      - $ax^2$ is not suitable: the vertex would be the origin $O$.
      - $a(x-x_1)(x-x_2)$ is not suitable: there would be roots, so points where the cable touches the deck.
      - $ax^2+c$ is suitable: the axis of symmetry is the vertical axis and the vertex is $(0\,;c)$.

      **The right form is $f(x)=ax^2+c$, with ~c=5~.**

   b. At ~x=200~, the cable is at the top of the right-hand tower: ~f(200)=45~. Now $200^2=40\,000$. So:

      $$\begin{align*} 40\,000a+5 &= 45 \\ 40\,000a &= 40 \\ a &= 0.001 \end{align*}$$

      **We get ~f(x)=0.001x^2+5~.**

   c. The coefficient ~a=0.001~ is positive: the parabola opens upwards. Its vertex is $(0\,;5)$. Also, ~f(-200)=f(200)=45~.

      ```variation
      variable: x
      domain: -200, 0, 200

      variation: f(x)
        -200: 45, top
        0: 5, bottom
        200: 45, top
      ```

2.
   a. We replace ~x~ with each value:

      $$\begin{align*} f(0) &= 5 \\ f(50) &= 0.001\times2\,500+5=7.5 \\ f(100) &= 0.001\times10\,000+5=15 \\ f(150) &= 0.001\times22\,500+5=27.5 \end{align*}$$

   b. The vertical axis is the axis of symmetry: two points with opposite x-coordinates have the same height. So ~f(-50)=7.5~, ~f(-100)=15~ and ~f(-150)=27.5~. The middle hanger counts only once, the others come in pairs:

      $$5+2\times(7.5+15+27.5)=5+2\times50=105$$

      **In total, ~105~ m of hangers are needed.**

   c. Halfway along, ~x=100~ and the height is ~15~ m. Now ~15-5=10~. **No: the cable has only risen by ~10~ m, a quarter of ~40~ m.**

      Indeed, the cable rises by ~0.001x^2~ metres when we move ~x~ metres away from the middle. If the distance is halved, its square is divided by four.

3.
   a. We isolate ~x^2~:

      $$\begin{align*} 0.001x^2+5 &= 30 \\ 0.001x^2 &= 25 \\ x^2 &= 25\,000 \end{align*}$$

      There are two opposite solutions, $\sqrt{25\,000}$ and $-\sqrt{25\,000}$. **With the calculator, we find ~158~ and ~-158~, to the nearest whole number.** Both numbers are in $[-200\,;200]$.

   b. The towers are at the x-coordinates ~-200~ and ~200~. Now ~200-158=42~. **Each floodlight is about ~42~ m from the nearest tower.**

4.
   a. We subtract ~45~ from both sides, then we take out ~x~ as a factor:

      $$\begin{align*} 0.001x^2-0.4x+45 &= 45 \\ 0.001x^2-0.4x &= 0 \\ x(0.001x-0.4) &= 0 \end{align*}$$

      A product is zero when one of its factors is zero. So ~x=0~, or ~0.001x=0.4~, that is ~x=400~.

      **The solutions are ~0~ and ~400~. They are the tops of the two towers**, where the cable is at ~45~ m.

   b. These two points have the same height: they are symmetrical about the axis of the parabola. So the axis passes midway between ~0~ and ~400~: **it is the line with equation ~x=200~**. The y-coordinate of the vertex is the image of ~200~:

      $$\begin{align*} g(200) &= 0.001\times40\,000-0.4\times200+45 \\ &= 40-80+45 \\ &= 5 \end{align*}$$

      **The vertex is the point $(200\,;5)$.** The coefficient of ~x^2~ is ~0.001~, which is positive: the parabola opens upwards.

      ```variation
      variable: x
      domain: 0, 200, 400

      variation: g(x)
        0: 45, top
        200: 5, bottom
        400: 45, top
      ```

   c. We expand:

      $$\begin{align*} f(x-200) &= 0.001(x-200)^2+5 \\ &= 0.001(x^2-400x+40\,000)+5 \\ &= 0.001x^2-0.4x+40+5 \\ &= 0.001x^2-0.4x+45 \end{align*}$$

      We get ~g(x)~ again. **Yes, the two functions describe the same cable.** Only the origin of the axes has changed. The formula is simpler when the origin is below the vertex.
