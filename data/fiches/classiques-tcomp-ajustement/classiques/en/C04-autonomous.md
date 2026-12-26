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

1. For the nine points of the table, find the least squares line (gradient to three decimal places, intercept to one decimal place) and ~r~ (to two decimal places). With the ~928~ children taken one by one, we find $y=0.646x+60.8$ and $r\approx0.459$. Why are the two values of ~r~ so different?
2. From now on, we use the line $y=0.646x+60.8$: it gives the predicted height of the child.
   a. Interpret the sign and the value of the gradient. For which height of the parents, to one decimal place, is the predicted child as tall as they are?
   b. Show that, according to this line, the difference from this height is multiplied by about ~0.646~ when we go from the parents to the child.
3. Someone deduces: "In a few centuries, everyone will have almost the same height." According to this reasoning, what does a difference of ~10~ cm become after five generations? But the standard deviation of the heights of the ~928~ children is ~6.4~ cm, and it does not decrease from one generation to the next. Where is the mistake?
4. To predict the height of the parents from that of the child, the least squares line is $x=0.326y+117.2$. What height do we predict for the parents of a child who is ~185~ cm tall? Compare with the predicted height of a child whose parents are ~185~ cm tall. Is there a "force" that brings children back towards the mean?
5. A school gives extra lessons to the ~20~ weakest students in a first test. In the second test, their mean mark goes up. Can we conclude that the extra lessons work? What should be done to find out?
