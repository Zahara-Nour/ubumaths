The inhabitants of metropolitan France are ranked from the least to the most well-off, then divided into ten groups of equal size, called tenths. So the 1st tenth is made up of the least well-off ~10~% of the population. The table gives the average annual standard of living of each tenth in 2024. A person's standard of living depends on the income of their household and on the number of people living in it.

| Tenth | Average standard of living (in €) |
| --- | --- |
| 1st | $9\,960$ |
| 2nd | $15\,890$ |
| 3rd | $19\,400$ |
| 4th | $22\,430$ |
| 5th | $25\,310$ |
| 6th | $28\,290$ |
| 7th | $31\,670$ |
| 8th | $36\,040$ |
| 9th | $43\,010$ |
| 10th | $76\,970$ |

Source: Insee, “Niveau de vie moyen par décile”, Revenus fiscaux et sociaux survey.

The **Lorenz curve** shows how the total of the standards of living is shared out. With a share ~x~ of the population, made up of the least well-off, it associates the share ~y~ of this total that these people hold. The numbers ~x~ and ~y~ are in $[0\,;1]$.

Example: the sum of the ten numbers in the table is $308\,970$. The tenths are of equal size, so the 1st tenth holds the share $\dfrac{9\,960}{308\,970}\approx0.032$. The point $(0.1\,;0.032)$ is on the curve.

1. Drawing the curve.
   a. Calculate ~y~, rounded to 3 decimal places, for ~x~ equal to ~0.2~, ~0.4~, ~0.5~, ~0.6~, ~0.8~ and ~0.9~. What is ~y~ for ~x=0~ and for ~x=1~?
   b. What share of the total does the least well-off half hold? And the most well-off tenth?
   c. Two more points are given: $(0.3\,;0.146)$ and $(0.7\,;0.495)$. Plot all the points, including the one in the example, on a set of axes and join each point to the next one with a line segment.
   d. What would the curve be if all the inhabitants had the same standard of living?
2. Understanding its shape. The line drawn has ten segments, one for each tenth.
   a. Calculate the mean of the ten standards of living in the table. Show that the gradient of the segment of a tenth is the quotient of the average standard of living of this tenth by this mean.
   b. Calculate the gradient of the first segment, then that of the last one, to 2 decimal places. What do these two numbers mean?
   c. Explain why the gradients increase from one segment to the next. What can be said about the shape of the curve?
   d. Which is the first tenth whose segment has a gradient greater than ~1~? Interpret.
3. A model. The line is replaced by the curve of the function ~L~ defined on $[0\,;1]$ by ~L(x)=x e^(x-1)~.
   a. Calculate ~L(0)~ and ~L(1)~. Why are these two values necessary for a Lorenz curve?
   b. Calculate $L'(x)$ and $L''(x)$. Deduce that ~L~ is strictly increasing and convex on $[0\,;1]$.
   c. Let $O(0\,;0)$ and $A(1\,;1)$. Using the segment $[OA]$, show that ~L(x)<=x~ for every ~x~ in $[0\,;1]$. Interpret. Is the result still true for every convex function that is equal to ~0~ at ~0~ and to ~1~ at ~1~?
   d. Calculate ~L(0.2)~, ~L(0.5)~, ~L(0.6)~, ~L(0.8)~ and ~L(0.9)~ to 3 decimal places. Compare with the data. For which part of the population does the model fit badly?
4. Who is above the mean? The rank of a person is the share of the population that is less well-off than they are. We extend the result of question 2) a): we accept that $L'(x)$ is the quotient of the standard of living of the person of rank ~x~ by the mean standard of living.
   a. Show that the equation $L'(x)=1$ has a unique solution ~c~ in $[0\,;1]$.
   b. With a calculator, find two bounds for ~c~ that are ~0.001~ apart. Interpret.
   c. For ~x~ in $[0\,;1]$, let ~d(x)=x-L(x)~ be the gap between the situation of equality and the model. Study the variations of ~d~. For which value of ~x~ is the gap greatest?
   d. Show that $d(c)=\dfrac{c^2}{c+1}$ and give its value to 2 decimal places. What share of the total of the standards of living would have to be transferred from the most well-off to the others for everyone to have the same standard of living?
5. Comparing countries. One distribution is more unequal than another if, for each ~x~, the least well-off hold a smaller or equal share in it.
   a. Let ~h~ be the function defined on $\mathbb{R}$ by ~h(x)=e^(x-1)~. Find the tangent line to the curve of ~h~ at the point with ~x~-coordinate ~1~. Deduce that ~e^(x-1)>=x~ for every real number ~x~.
   b. In a country B, the Lorenz curve is that of the function ~M~ defined on $[0\,;1]$ by ~M(x)=x^2~. Compare ~L(x)~ and ~M(x)~. Of the distributions given by ~L~ and by ~M~, which is the more unequal?
   c. In a country C, it is that of the function ~N~ defined on $[0\,;1]$ by $N(x)=\dfrac{x+x^4}{2}$. Check that ~N(0)=0~, that ~N(1)=1~ and that ~N~ is increasing and convex. Show that $N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$.
   d. Study the sign of ~N(x)-M(x)~ on $[0\,;1]$. Compare, in countries B and C, the share of the least well-off half, then that of the most well-off tenth. Can we say which of the two countries is the more unequal?
