We look for the line that makes a sum of squares as small as possible. We proceed in two steps: first the height of the line, then its gradient. Each time, we only have to find the minimum of a quadratic.

1.
   a. For ~x=1~, ~2~, ~3~ and ~4~, the line $D_1$ gives ~2~, ~5~, ~8~ and ~11~. **It passes through $A_1$, $A_2$ and $A_4$.** The residuals are ~0~, ~0~, ~6-8=-2~ and ~0~:

      $$S(3\,;-1)=0^2+0^2+(-2)^2+0^2=4$$

   b. The line $D_2$ gives ~1.8~, ~4.6~, ~7.4~ and ~10.2~. The residuals are ~0.2~, ~0.4~, ~-1.4~ and ~0.8~:

      $$\begin{align*} S(2.8\,;-1) &= 0.2^2+0.4^2 \\ &\ \ +(-1.4)^2+0.8^2 \\ &= 2.8 \end{align*}$$

      **The line $D_2$ has the smaller sum of squares.** Yet it does not pass through any of the four points, whereas $D_1$ passes through three of them.

2.
   a. For $D_2$: $0.2+0.4-1.4+0.8=0$. For the line with equation ~y=6~, the residuals are ~-4~, ~-1~, ~0~ and ~5~, and their sum is also ~0~. Yet this horizontal line does not follow the scatter plot at all. The positive and negative residuals cancel out. **This criterion is a bad one: it does not tell a good line from a bad one.**
   b. For $D_1$: ~0+0+2+0=2~. For $D_2$: $0.2+0.4+1.4+0.8=2.8$. **With this criterion, $D_1$ wins: the "best" line depends on the criterion chosen.** Squares heavily penalise large residuals. We shall see that they also give a single line and a simple calculation.

3.
   a. The numbers $u_i$ are ~2-a~, ~5-2a~, ~6-3a~ and ~11-4a~. Their sum is ~24-10a~, so:

      $$m=\dfrac{24-10a}{4}=6-2.5a$$

   b. We expand each square: $(u_1-b)^2=u_1^2-2u_1\times b+b^2$, and similarly for the others. We add them, using $u_1+u_2+u_3+u_4=4m$:

      $$4b^2-8mb+\left(u_1^2+u_2^2+u_3^2+u_4^2\right)$$

      The coefficient of $b^2$ is positive: this quadratic has a minimum, reached at

      $$b=\dfrac{8m}{2\times4}=m$$

      **The sum of squares is smallest for ~b=m~.**
   c. The best line with gradient ~a~ has equation $y=ax+6-2.5a$. For ~x=2.5~, we obtain ~y=6~. **So it passes through $G(2.5\,;6)$,** whatever the gradient ~a~.

4.
   a. We calculate:

      | $i$ | $X_i$ | $Y_i$ | $X_i^2$ | $X_i\times Y_i$ | $Y_i^2$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $-1.5$ | $-4$ | $2.25$ | $6$ | $16$ |
      | $2$ | $-0.5$ | $-1$ | $0.25$ | $0.5$ | $1$ |
      | $3$ | $0.5$ | $0$ | $0.25$ | $0$ | $0$ |
      | $4$ | $1.5$ | $5$ | $2.25$ | $7.5$ | $25$ |

      The sums of the last three columns are ~5~, ~14~ and ~42~. Now $(Y_i-aX_i)^2=Y_i^2-2a\times X_i\times Y_i+a^2X_i^2$. We add the four rows:

      $$T(a)=42-2a\times14+5a^2$$

      **So $T(a)=5a^2-28a+42$.**
   b. The minimum of this quadratic is reached at $a=\dfrac{28}{2\times5}=2.8$. Then:

      $$T(2.8)=39.2-78.4+42=2.8$$

      $$b=6-2.5\times2.8=-1$$

      **The least squares line has equation $y=2.8x-1$: it is $D_2$.** No other line has a sum of squares as small as ~2.8~.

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

5.
   a. We expand as in question 4) a), then we add the ~n~ rows:

      $$T(a)=R-2a\times Q+a^2\times P$$

      **So $T(a)=Pa^2-2Qa+R$.** The values of ~x~ are not all equal: at least one $X_i$ is not zero, so ~P>0~. The quadratic then has a single minimum, reached at

      $$a=\dfrac{2Q}{2P}=\dfrac{Q}{P}$$

      **So there is only one least squares line:** the one that passes through the mean point and has this gradient.
   b. We replace ~a~ with $\dfrac{Q}{P}$:

      $$\begin{align*} T\left(\dfrac{Q}{P}\right) &= \dfrac{Q^2}{P}-\dfrac{2Q^2}{P}+R \\ &= R-\dfrac{Q^2}{P} \end{align*}$$

      Now $r^2=\dfrac{Q^2}{P\times R}$, so $\dfrac{Q^2}{P}=R\times r^2$. **The minimum is $R-R\times r^2=R(1-r^2)$.** For the four points, $r=\dfrac{14}{\sqrt{210}}\approx0.966$, and we find again:

      $$42\left(1-\dfrac{196}{210}\right)=2.8$$

   c. This minimum is a sum of squares: $R(1-r^2)\geqslant0$. The values of ~y~ are not all equal, so ~R>0~. Then $1-r^2\geqslant0$, that is, **$r^2\leqslant1$**. We have $r^2=1$ exactly when the minimum is zero, that is, when all the residuals are zero. **So we have ~r=1~ or ~r=-1~ exactly when the points lie on a line.**

6.
   a. The variable `Q` adds the products $X_i\times Y_i$. The gradient is $\dfrac{Q}{P}$, and the line passes through the mean point:

      ```python
      def least_squares(x, y):
          n = len(x)
          mx = sum(x) / n
          my = sum(y) / n
          P = 0
          Q = 0
          for i in range(n):
              P = P + (x[i] - mx)**2
              Q = Q + (x[i] - mx) * (y[i] - my)
          a = Q / P
          b = my - a * mx
          return a, b

      print(least_squares([1, 2, 3, 4], [2, 5, 6, 11]))
      print(least_squares([1, 2, 3, 4], [2, 5, 6, 31]))
      ```

   b. The first output is `(2.8, -1.0)`: we find $D_2$ again. The second is `(8.8, -11.0)`. **The line becomes $y=8.8x-11$: a single point has more than tripled the gradient.** This is the downside of squares: a large residual, once squared, carries a lot of weight. **So we must always look at the scatter plot before trusting the line.**
