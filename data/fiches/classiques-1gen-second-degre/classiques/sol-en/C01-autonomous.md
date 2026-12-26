The idea: with the chosen axes, the axis of symmetry of the parabola is the vertical axis. The formula for ~f~ is then very simple.

1. The axis of symmetry is the vertical axis and the vertex is the lowest point, $(0\,;5)$. So the function has the form $f(x)=ax^2+5$. At the top of the right-hand tower, ~x=200~ and the height is ~45~ m. Since $200^2=40\,000$:

   $$\begin{align*} 40\,000a+5 &= 45 \\ 40\,000a &= 40 \\ a &= 0.001 \end{align*}$$

   **We get ~f(x)=0.001x^2+5~.**

   The coefficient ~0.001~ is positive: the parabola opens upwards.

   ```variation
   variable: x
   domain: -200, 0, 200

   variation: f(x)
     -200: 45, top
     0: 5, bottom
     200: 45, top
   ```

2. The length of a hanger is the height of the cable at that point:

   $$\begin{align*} f(0) &= 5 \\ f(50) &= 0.001\times2\,500+5=7.5 \\ f(100) &= 0.001\times10\,000+5=15 \\ f(150) &= 0.001\times22\,500+5=27.5 \end{align*}$$

   By symmetry, the hangers at the x-coordinates ~-50~, ~-100~ and ~-150~ have the same lengths as those at ~50~, ~100~ and ~150~. The middle hanger counts only once:

   $$5+2\times(7.5+15+27.5)=5+2\times50=105$$

   **In total, ~105~ m of hangers are needed.**

3. We solve the equation ~f(x)=30~:

   $$\begin{align*} 0.001x^2+5 &= 30 \\ 0.001x^2 &= 25 \\ x^2 &= 25\,000 \end{align*}$$

   There are two opposite solutions, $\sqrt{25\,000}$ and $-\sqrt{25\,000}$. With the calculator, we find ~158~ and ~-158~, to the nearest whole number. So there are two floodlights, one on each side of the middle.

   The towers are at the x-coordinates ~-200~ and ~200~, and ~200-158=42~. **Each floodlight is about ~42~ m from the nearest tower.**

4. We look for two points of the cable that have the same height. We solve ~g(x)=45~:

   $$\begin{align*} 0.001x^2-0.4x+45 &= 45 \\ 0.001x^2-0.4x &= 0 \\ x(0.001x-0.4) &= 0 \end{align*}$$

   A product is zero when one of its factors is zero. So ~x=0~, or ~0.001x=0.4~, that is ~x=400~. These are the tops of the two towers.

   These two points are symmetrical about the axis of the parabola. So the axis passes midway between ~0~ and ~400~: it is the line with equation ~x=200~. The y-coordinate of the vertex is the image of ~200~:

   $$\begin{align*} g(200) &= 0.001\times40\,000-0.4\times200+45 \\ &= 40-80+45 \\ &= 5 \end{align*}$$

   The coefficient of ~x^2~ is positive: the parabola opens upwards, and its vertex is indeed the lowest point. **The cable is at its lowest ~200~ m from the left-hand tower, ~5~ m above the deck.** This is the middle of the bridge: it agrees with the information given.
