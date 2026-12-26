We look for the line that makes a sum of squares as small as possible. We proceed in two steps: first the height of the line, then its gradient. Each time, we only have to find the minimum of a quadratic.

1.
   a. The residuals for $D_1$ are ~0~, ~0~, ~-2~ and ~0~. The sum of their squares is ~4~. The residuals for $D_2$ are ~0.2~, ~0.4~, ~-1.4~ and ~0.8~:

      $$0.2^2+0.4^2+(-1.4)^2+0.8^2=2.8$$

      **The line $D_2$ has the smaller sum of squares.** Yet it does not pass through any of the four points, whereas $D_1$ passes through three of them.
   b. **Sum of the residuals.** It is ~-2~ for $D_1$ and ~0~ for $D_2$. But it is also ~0~ for the line with equation ~y=6~, whose residuals are ~-4~, ~-1~, ~0~ and ~5~. Yet this horizontal line does not follow the scatter plot at all. The positive and negative residuals cancel out: **this criterion is a bad one.**

      **Sum of the distances.** It is ~2~ for $D_1$ and ~2.8~ for $D_2$. This time, $D_1$ wins: **the "best" line depends on the criterion chosen.** Squares heavily penalise large residuals. We shall see that they also give a single line and a simple calculation.

2. We write ~m~ for the mean of the numbers $u_i$, so $u_1+\ldots+u_n=nm$. We expand each square, $(u_1-b)^2=u_1^2-2u_1\times b+b^2$, then we add them:

   $$nb^2-2nmb+\left(u_1^2+\ldots+u_n^2\right)$$

   This is a quadratic in ~b~, and ~n>0~: it has a minimum, reached at

   $$b=\dfrac{2nm}{2n}=m$$

   **The sum is smallest when ~b~ is the mean of the $u_i$.** Now $u_i=y_i-ax_i$, so this mean is $\overline{y}-a\overline{x}$. The best line with gradient ~a~ has equation $y=ax+\overline{y}-a\overline{x}$. For $x=\overline{x}$, we obtain $y=\overline{y}$: **it passes through ~G~.**

3.
   a. A line with gradient ~a~ passing through ~G~ has equation $y=ax+\overline{y}-a\overline{x}$. So the residual of a point is:

      $$y_i-ax_i-\overline{y}+a\overline{x}=Y_i-aX_i$$

      Its square is $Y_i^2-2a\times X_i\times Y_i+a^2X_i^2$. We add them:

      $$T(a)=Pa^2-2Qa+R$$

      The values of ~x~ are not all equal: at least one $X_i$ is not zero, so ~P>0~. The quadratic then has a single minimum, reached at

      $$a=\dfrac{2Q}{2P}=\dfrac{Q}{P}$$

      **So there is only one least squares line:** the one that passes through ~G~ and has gradient $\dfrac{Q}{P}$.
   b. The mean point is $G(2.5\,;6)$. We calculate:

      | $i$ | $X_i$ | $Y_i$ | $X_i^2$ | $X_i\times Y_i$ | $Y_i^2$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $-1.5$ | $-4$ | $2.25$ | $6$ | $16$ |
      | $2$ | $-0.5$ | $-1$ | $0.25$ | $0.5$ | $1$ |
      | $3$ | $0.5$ | $0$ | $0.25$ | $0$ | $0$ |
      | $4$ | $1.5$ | $5$ | $2.25$ | $7.5$ | $25$ |

      The sums are ~P=5~, ~Q=14~ and ~R=42~. So:

      $$a=\dfrac{14}{5}=2.8$$

      $$b=6-2.5\times2.8=-1$$

      **The least squares line has equation $y=2.8x-1$: it is $D_2$.**

      ```nuage
      titre: The four points and the line D₂
      nom x: x
      nom y: y
      x: 1 ; 2 ; 3 ; 4
      y: 2 ; 5 ; 6 ; 11
      origine: oui
      ajustement: affine
      indicateurs: point moyen
      description: The line passes between the four points and through the mean point.
      ```

4. We replace ~a~ with $\dfrac{Q}{P}$:

   $$\begin{align*} T\left(\dfrac{Q}{P}\right) &= \dfrac{Q^2}{P}-\dfrac{2Q^2}{P}+R \\ &= R-\dfrac{Q^2}{P} \end{align*}$$

   Now $r^2=\dfrac{Q^2}{P\times R}$, so $\dfrac{Q^2}{P}=R\times r^2$. **The minimum is $R(1-r^2)$.** For the four points, $r=\dfrac{14}{\sqrt{210}}\approx0.966$, and this minimum is $42\left(1-\dfrac{196}{210}\right)=2.8$.

   It is a sum of squares, so $R(1-r^2)\geqslant0$. The values of ~y~ are not all equal, so ~R>0~. Then $1-r^2\geqslant0$, that is, **$r^2\leqslant1$**. We have $r^2=1$ exactly when the minimum is zero, that is, when all the residuals are zero. **So we have ~r=1~ or ~r=-1~ exactly when the points lie on a line.**

5. The mean point becomes $(2.5\,;11)$. The $X_i$ do not change, so ~P=5~. The $Y_i$ become ~-9~, ~-6~, ~-5~ and ~20~:

   $$Q=13.5+3-2.5+30=44$$

   $$a=\dfrac{44}{5}=8.8$$

   $$b=11-2.5\times8.8=-11$$

   **The line becomes $y=8.8x-11$: a single point has more than tripled the gradient.** This is the downside of squares: a large residual, once squared, carries a lot of weight. **So we must always look at the scatter plot before trusting the line.**
