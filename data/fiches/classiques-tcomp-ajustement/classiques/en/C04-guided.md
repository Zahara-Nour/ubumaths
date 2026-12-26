In 1886, the English scientist Francis Galton publishes the heights of ~928~ adult children and of their parents. To compare men and women, he multiplies the heights of women by ~1.08~. We write ~x~ for the mean height of the two parents and ~y~ for the height of the child, in cm.

The table groups the families: for each value of ~x~, it gives the mean height of the children. The calculator gives the least squares lines and the correlation coefficients ~r~.

| Parents $x$ (cm) | Children, on average (cm) |
| --- | --- |
| $163.8$ | $166.1$ |
| $166.4$ | $169.4$ |
| $168.9$ | $170.3$ |
| $171.5$ | $171.7$ |
| $174.0$ | $172.8$ |
| $176.5$ | $174.5$ |
| $179.1$ | $176.8$ |
| $181.6$ | $178.0$ |
| $184.2$ | $182.6$ |

```nuage
titre: Heights of parents and children
nom x: parents (cm)
nom y: children, on average (cm)
x: 163.8 ; 166.4 ; 168.9 ; 171.5 ; 174.0 ; 176.5 ; 179.1 ; 181.6 ; 184.2
y: 166.1 ; 169.4 ; 170.3 ; 171.7 ; 172.8 ; 174.5 ; 176.8 ; 178.0 ; 182.6
description: Nine points, one for each row of the table.
```

1. Reading the table.
   a. On average, do the tallest parents have the tallest children?
   b. Row by row, compare the height of the parents with that of the children. What do you notice?
2. Two coefficients for the same families.
   a. For the nine points of the table, calculate the coordinates of the mean point (to one decimal place). With a calculator, find the least squares line (gradient to three decimal places, intercept to one decimal place) and ~r~ (to two decimal places).
   b. With the ~928~ children taken one by one, we find the line $y=0.646x+60.8$ and $r\approx0.459$. Among the children whose parents are ~171.5~ cm tall, the standard deviation of the heights is ~5.5~ cm. Why are the two values of ~r~ so different?
3. Regression to the mean. From now on, we use the line $y=0.646x+60.8$: it gives the predicted height of the child.
   a. For which height of the parents, to one decimal place, is the predicted child as tall as they are?
   b. Show that $y-171.8\approx0.646(x-171.8)$. Interpret the number ~0.646~.
   c. Some parents are ~185~ cm tall. What is the predicted height of their child? Galton calls this phenomenon "regression": we still say "regression line".
4. All the same in a few centuries? Someone claims: "With each generation, the difference from ~171.8~ cm is multiplied by ~0.646~. Soon, everyone will have almost the same height."
   a. According to this reasoning, what does a difference of ~10~ cm become after five generations?
   b. The standard deviation of the heights of the ~928~ children is ~6.4~ cm, and it does not decrease from one generation to the next. Where is the mistake in the reasoning?
5. The same calculation the other way round. To predict the height of the parents from that of the child, the least squares line is $x=0.326y+117.2$.
   a. A child is ~185~ cm tall. What height do we predict for the parents? Is there a "force" that brings children back towards the mean?
   b. For ~n~ points $(x_1\,;y_1)$, …, $(x_n\,;y_n)$, with mean point $(\overline{x}\,;\overline{y})$, we let:

      $$P=(x_1-\overline{x})^2+\ldots+(x_n-\overline{x})^2$$

      $$R=(y_1-\overline{y})^2+\ldots+(y_n-\overline{y})^2$$

      $$\begin{align*} Q &= (x_1-\overline{x})(y_1-\overline{y})+\ldots \\ &\ \ +(x_n-\overline{x})(y_n-\overline{y}) \end{align*}$$

      Recall that the gradient of the line of ~y~ on ~x~ is $\dfrac{Q}{P}$, that the gradient of the line of ~x~ on ~y~ is $\dfrac{Q}{R}$, and that $r=\dfrac{Q}{\sqrt{P\times R}}$. Prove that the product of the two gradients is $r^2$. Check this on Galton's data.
6. A common trap. A school gives extra lessons to the ~20~ weakest students in a first test. In the second test, their mean mark goes up. Can we conclude that the extra lessons work? What should be done to find out?
