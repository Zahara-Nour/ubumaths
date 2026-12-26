In 1973, the statistician Francis Anscombe published four data sets of eleven points. They are called **Anscombe's quartet**. Data sets I, II and III have the same x-coordinates ~x~; their y-coordinates are $y_1$, $y_2$ and $y_3$. Data set IV has x-coordinates $x_4$ and y-coordinates $y_4$.

| $x$ | $y_1$ | $y_2$ | $y_3$ | $x_4$ | $y_4$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $8.04$ | $9.14$ | $7.46$ | $8$ | $6.58$ |
| $8$ | $6.95$ | $8.14$ | $6.77$ | $8$ | $5.76$ |
| $13$ | $7.58$ | $8.74$ | $12.74$ | $8$ | $7.71$ |
| $9$ | $8.81$ | $8.77$ | $7.11$ | $8$ | $8.84$ |
| $11$ | $8.33$ | $9.26$ | $7.81$ | $8$ | $8.47$ |
| $14$ | $9.96$ | $8.10$ | $8.84$ | $8$ | $7.04$ |
| $6$ | $7.24$ | $6.13$ | $6.08$ | $8$ | $5.25$ |
| $4$ | $4.26$ | $3.10$ | $5.39$ | $19$ | $12.50$ |
| $12$ | $10.84$ | $9.13$ | $8.15$ | $8$ | $5.56$ |
| $7$ | $4.82$ | $7.26$ | $6.42$ | $8$ | $7.91$ |
| $5$ | $5.68$ | $4.74$ | $5.73$ | $8$ | $6.89$ |

Reminder: the standard deviation is the square root of the mean of the squared deviations from the mean.

1. The x-coordinates, by hand.
   a. Work out the mean of the data set ~x~.
   b. Work out the sum of the squared deviations from the mean, then the standard deviation of the data set ~x~. Give the exact value, then round to two decimal places.
   c. In the same way, work out the mean and the standard deviation of the data set $x_4$.
   d. Find the median of each of the two data sets. Do these two data sets look alike?
2. The y-coordinates, with a machine. In the Python function below, `serie` is a set of numbers, `len(serie)` is how many there are and `sum(serie)` is the sum of its values. The loop `for v in serie` takes the values of the data set one after another.

   ```python
   from math import sqrt

   def ecart_type(serie):
       m = sum(serie) / len(serie)
       s = 0
       for v in serie:
           s = s + (v - m) ** 2
       return sqrt(s / len(serie))
   ```

   a. What does the line `m = ...` work out? What does `s` contain at the end of the loop? What does the last line work out?
   b. What does the function return for the data set ~x~, to two decimal places?
   c. With a calculator, give the mean and the standard deviation of $y_1$, $y_2$, $y_3$ and $y_4$, to two decimal places. What do you notice?
   d. Find the median of $y_1$, $y_2$, $y_3$ and $y_4$. Can we guess the shape of the data sets from these numbers?
3. Drawing. A **scatter graph** is a graph in which each pair $(x\,;y)$ of the data set is shown by a point.
   a. Draw four sets of axes, one for each data set: ~x~ goes from ~0~ to ~20~ and ~y~ from ~0~ to ~14~. On each one, plot the eleven points. You may use a spreadsheet.
   b. On each set of axes, draw the line with equation ~y=0.5x+3~.
   c. Describe the shape of each scatter graph in one sentence.
4. The part played by a single point.
   a. In data set III, the point $(13\,;12.74)$ is removed. Work out the mean and the standard deviation of the ten remaining y-coordinates, to two decimal places. Compare with question 2) c).
   b. Consider the line with equation ~y=0.345x+4.01~. Work out ~y~ for ~x=4~, ~x=9~ and ~x=14~. Compare with the points of data set III.
   c. In data set IV, the point $(19\,;12.50)$ is removed. What is the standard deviation of the ten remaining x-coordinates? What is the mean of the ten y-coordinates, to two decimal places?
5. Making data sets that look alike. Data set P is ~9~ ; ~9~ ; ~9~ ; ~11~ ; ~11~ ; ~11~. Data set Q is ~9~ ; ~9~ ; ~10~ ; ~10~ ; ~10~ ; ~12~.
   a. Work out the mean, the median, the standard deviation and the range of each data set.
   b. Each value ~v~ is replaced by ~3v-18~. Write the two new data sets. Work out their mean and their standard deviation.
   c. Explain these results from the original mean and standard deviation.
   d. Each original value ~v~ is now replaced by ~av+b~, with ~a>0~. Find ~a~ and ~b~ so that the mean is ~100~ and the standard deviation is ~15~.
   e. What should we always do before comparing two data sets by their mean and their standard deviation?
