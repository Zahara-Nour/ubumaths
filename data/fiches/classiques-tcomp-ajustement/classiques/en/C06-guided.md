Which line passes "as close as possible" to a set of points? Legendre publishes the method of least squares in 1805. Gauss, who applies it to the position of an asteroid, publishes his version in 1809.

We study the points $A_1(1\,;2)$, $A_2(2\,;5)$, $A_3(3\,;6)$ and $A_4(4\,;11)$. The **residual** of a point $(x_i\,;y_i)$ for the line with equation ~y=ax+b~ is the number $y_i-(ax_i+b)$, measured vertically. We write $S(a\,;b)$ for the sum of the squares of the four residuals.

```nuage
titre: The four points
nom x: x
nom y: y
x: 1 ; 2 ; 3 ; 4
y: 2 ; 5 ; 6 ; 11
origine: oui
description: Four points: (1, 2), (2, 5), (3, 6) and (4, 11).
```

1. Comparing two lines.
   a. Let $D_1$ be the line with equation ~y=3x-1~. Which points does it pass through? Calculate the four residuals, then $S(3\,;-1)$.
   b. Let $D_2$ be the line with equation $y=2.8x-1$. Calculate the four residuals, then $S(2.8\,;-1)$. Which of the two lines has the smaller sum of squares?
2. Why squares?
   a. We try adding the residuals themselves. Calculate this sum for $D_2$, then for the line with equation ~y=6~. Is this a good criterion?
   b. We try adding the distances, that is, the residuals without their signs. Calculate this sum for $D_1$ and for $D_2$. What do you notice?
3. Finding the height. We fix the gradient ~a~ and look for the best ~b~. Let $u_i=y_i-ax_i$: so the residual of the point $A_i$ is $u_i-b$. We write ~m~ for the mean of $u_1$, $u_2$, $u_3$ and $u_4$.
   a. Show that $m=6-2.5a$.
   b. The sum of the squares of the residuals is:

      $$(u_1-b)^2+(u_2-b)^2+(u_3-b)^2+(u_4-b)^2$$

      Expand it. Show that this quadratic in ~b~ is smallest for ~b=m~.

   c. Deduce that the best line with gradient ~a~ passes through the mean point $G(2.5\,;6)$.
4. Finding the gradient. Let $X_i=x_i-2.5$ and $Y_i=y_i-6$. For a line with gradient ~a~ passing through ~G~, we accept that the residual of the point $A_i$ is $Y_i-aX_i$. We write $T(a)$ for the sum of the squares of these residuals.
   a. Calculate the $X_i$ and the $Y_i$. Show that $T(a)=5a^2-28a+42$.
   b. Find the value of ~a~ that makes $T(a)$ smallest, this minimum, then ~b~. Conclude.
5. The general case. We consider ~n~ points, whose values of ~x~ are not all equal and whose values of ~y~ are not all equal. As above, the best line passes through the mean point. $X_i$ and $Y_i$ are the differences between the coordinates of a point and those of the mean point. We let:

   $$\begin{align*} P &= X_1^2+\ldots+X_n^2 \\ Q &= X_1\times Y_1+\ldots+X_n\times Y_n \\ R &= Y_1^2+\ldots+Y_n^2 \end{align*}$$

   a. Show that $T(a)=Pa^2-2Qa+R$. Deduce that there is only one least squares line, with gradient $\dfrac{Q}{P}$.
   b. Recall that $r=\dfrac{Q}{\sqrt{P\times R}}$. Show that the minimum of $T(a)$ is equal to $R(1-r^2)$.
   c. Deduce that $r^2\leqslant1$. In which case do we have ~r=1~ or ~r=-1~?
6. A program.
   a. Complete this function: it takes the lists `x` and `y` of the coordinates and returns ~a~ and ~b~.

      ```python
      def least_squares(x, y):
          n = len(x)
          mx = sum(x) / n
          my = sum(y) / n
          P = 0
          Q = 0
          for i in range(n):
              P = P + (x[i] - mx)**2
              Q = Q + .........
          a = .........
          b = .........
          return a, b
      ```

   b. Test the function on the four points. A typing error replaces $A_4$ with the point $(4\,;31)$: what happens to the line? Comment.
