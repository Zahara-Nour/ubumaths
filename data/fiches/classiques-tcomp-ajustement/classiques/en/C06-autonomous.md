Which line passes "as close as possible" to a set of points? Legendre publishes the method of least squares in 1805. Gauss, who applies it to the position of an asteroid, publishes his version in 1809.

We study the points $A_1(1\,;2)$, $A_2(2\,;5)$, $A_3(3\,;6)$ and $A_4(4\,;11)$. The **residual** of a point $(x_i\,;y_i)$ for the line with equation ~y=ax+b~ is the number $y_i-(ax_i+b)$, measured vertically.

```nuage
titre: The four points
nom x: x
nom y: y
x: 1 ; 2 ; 3 ; 4
y: 2 ; 5 ; 6 ; 11
origine: oui
description: Four points: (1, 2), (2, 5), (3, 6) and (4, 11).
```

1. We compare the line $D_1$ with equation ~y=3x-1~ and the line $D_2$ with equation $y=2.8x-1$.
   a. Which one has the smaller sum of the squares of the residuals?
   b. What happens if we add the residuals themselves? You may also try the line with equation ~y=6~. And if we add the distances, that is, the residuals without their signs?
2. We now consider ~n~ points $(x_1\,;y_1)$, …, $(x_n\,;y_n)$, whose values of ~x~ are not all equal and whose values of ~y~ are not all equal. Their mean point is $G(\overline{x}\,;\overline{y})$. We fix the gradient ~a~ and let $u_i=y_i-ax_i$. Show that the sum $(u_1-b)^2+\ldots+(u_n-b)^2$ is smallest when ~b~ is the mean of the numbers $u_i$. Deduce that the best line with gradient ~a~ passes through ~G~.
3. Let $X_i=x_i-\overline{x}$ and $Y_i=y_i-\overline{y}$, then:

   $$\begin{align*} P &= X_1^2+\ldots+X_n^2 \\ Q &= X_1\times Y_1+\ldots+X_n\times Y_n \\ R &= Y_1^2+\ldots+Y_n^2 \end{align*}$$

   a. For a line with gradient ~a~ passing through ~G~, express the sum $T(a)$ of the squares of the residuals in terms of ~a~, ~P~, ~Q~ and ~R~. Deduce that there is only one least squares line, and give its gradient.
   b. Find this line for the four points $A_1$, $A_2$, $A_3$ and $A_4$.
4. Recall that $r=\dfrac{Q}{\sqrt{P\times R}}$. Express the minimum of $T(a)$ in terms of ~R~ and ~r~. Deduce that $r^2\leqslant1$, and state in which case ~r=1~ or ~r=-1~.
5. A typing error replaces $A_4$ with the point $(4\,;31)$. What happens to the least squares line? Which weakness of the method does this show?
