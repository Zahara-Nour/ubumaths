The idea: the mean and the standard deviation summarise a data set with two numbers. Very different data sets can have the same summary, and only the graph shows their shape.

1.
   a. The sum of the eleven values is ~99~, and ~99/11=9~. **The mean of the data set ~x~ is ~9~.**
   b. In the order of the table, the deviations from the mean are ~1~, ~-1~, ~4~, ~0~, ~2~, ~5~, ~-3~, ~-5~, ~3~, ~-2~ and ~-4~. The sum of their squares is:

      $$\begin{align*} 1+1+16+0+4+25 &= 47 \\ 9+25+9+4+16 &= 63 \\ 47+63 &= 110 \end{align*}$$

      The mean of these squares is ~110/11=10~. **The standard deviation is $\sqrt{10}$, that is about ~3.16~.**

   c. The data set $x_4$ contains ten times ~8~ and once ~19~. Its sum is ~10*8+19=99~, so its mean is ~99/11=9~. Ten deviations are equal to ~-1~ and one deviation is ~10~. The sum of their squares is ~10*1+100=110~. **The mean is ~9~ and the standard deviation is $\sqrt{10}$, as for the data set ~x~.**
   d. Each data set has ~11~ values: the median is the sixth one of the ordered data set. **The median of ~x~ is ~9~, the median of $x_4$ is ~8~.** The two data sets do not look alike. The values of ~x~ are all different, from ~4~ to ~14~. In $x_4$, ten values out of eleven are equal.

2.
   a. **The line `m = ...` works out the mean**, that is the sum divided by the number of values. In the loop, we add to `s` the square of the deviation of each value from the mean: at the end, **`s` contains the sum of the squared deviations**. The last line divides this sum by the number of values, then takes the square root: **it works out the standard deviation**.
   b. It is the standard deviation of the data set ~x~. **The function returns about ~3.16~.**
   c. The calculator gives these values, rounded to two decimal places.

      | Data set | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Mean | $7.50$ | $7.50$ | $7.50$ | $7.50$ |
      | Standard deviation | $1.94$ | $1.94$ | $1.94$ | $1.94$ |

      **To two decimal places, the four data sets have the same mean and the same standard deviation.**

   d. The median is the sixth value of each ordered data set.

      | Data set | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Median | $7.58$ | $8.14$ | $7.11$ | $7.04$ |

      The medians are slightly different. **But none of these numbers lets us guess the shape of the data sets.**

3.
   a. See the four graphs below.
   b. The line passes through the points $(0\,;3)$ and $(20\,;13)$, because ~0.5*20+3=13~.

      Data set I:

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Data set I: eleven points spread around the line with equation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 8.04, couleur="bleu")
      point(8, 6.95, couleur="bleu")
      point(13, 7.58, couleur="bleu")
      point(9, 8.81, couleur="bleu")
      point(11, 8.33, couleur="bleu")
      point(14, 9.96, couleur="bleu")
      point(6, 7.24, couleur="bleu")
      point(4, 4.26, couleur="bleu")
      point(12, 10.84, couleur="bleu")
      point(7, 4.82, couleur="bleu")
      point(5, 5.68, couleur="bleu")
      ```

      Data set II:

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Data set II: eleven points on a regular arc, which rises then falls slightly, and the line with equation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 9.14, couleur="bleu")
      point(8, 8.14, couleur="bleu")
      point(13, 8.74, couleur="bleu")
      point(9, 8.77, couleur="bleu")
      point(11, 9.26, couleur="bleu")
      point(14, 8.10, couleur="bleu")
      point(6, 6.13, couleur="bleu")
      point(4, 3.10, couleur="bleu")
      point(12, 9.13, couleur="bleu")
      point(7, 7.26, couleur="bleu")
      point(5, 4.74, couleur="bleu")
      ```

      Data set III:

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Data set III: ten almost aligned points, one higher point, (13 ; 12.74), and the line with equation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 7.46, couleur="bleu")
      point(8, 6.77, couleur="bleu")
      point(13, 12.74, couleur="bleu")
      point(9, 7.11, couleur="bleu")
      point(11, 7.81, couleur="bleu")
      point(14, 8.84, couleur="bleu")
      point(6, 6.08, couleur="bleu")
      point(4, 5.39, couleur="bleu")
      point(12, 8.15, couleur="bleu")
      point(7, 6.42, couleur="bleu")
      point(5, 5.73, couleur="bleu")
      ```

      Data set IV:

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Data set IV: ten points with x-coordinate 8, one isolated point, (19 ; 12.50), and the line with equation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(8, 6.58, couleur="bleu")
      point(8, 5.76, couleur="bleu")
      point(8, 7.71, couleur="bleu")
      point(8, 8.84, couleur="bleu")
      point(8, 8.47, couleur="bleu")
      point(8, 7.04, couleur="bleu")
      point(8, 5.25, couleur="bleu")
      point(19, 12.50, couleur="bleu")
      point(8, 5.56, couleur="bleu")
      point(8, 7.91, couleur="bleu")
      point(8, 6.89, couleur="bleu")
      ```

   c. **Data set I:** the points are spread around the line.

      **Data set II:** the points lie on a regular arc, like a piece of a parabola.

      **Data set III:** ten points are almost aligned on another line, and one point is set apart, $(13\,;12.74)$.

      **Data set IV:** ten points have the same x-coordinate ~8~, and one point is isolated, $(19\,;12.50)$.

      The four summaries are almost identical, but the four drawings do not look alike at all.

4.
   a. The sum of the y-coordinates of data set III is ~82.50~. We take away ~12.74~:

      $$\dfrac{82.50-12.74}{10}=\dfrac{69.76}{10}=6.976$$

      **The mean is about ~6.98~.** The calculator gives **a standard deviation of about ~1.05~, instead of ~1.94~**. A single point was greatly increasing the spread.

   b. We work out:

      $$\begin{align*} 0.345\times4+4.01 &= 5.39 \\ 0.345\times9+4.01 &= 7.115 \\ 0.345\times14+4.01 &= 8.84 \end{align*}$$

      The y-coordinates of data set III are ~5.39~, ~7.11~ and ~8.84~. **These three points are on the line, or almost.** This is also the case for the seven other remaining points.

   c. The ten remaining x-coordinates are all equal to ~8~: all the deviations from the mean are zero. **The standard deviation of the x-coordinates is ~0~.** The sum of the y-coordinates was ~82.51~:

      $$\dfrac{82.51-12.50}{10}=\dfrac{70.01}{10}=7.001$$

      **The mean of the y-coordinates is about ~7.00~.** So the standard deviation of the x-coordinates, $\sqrt{10}$, came from a single point.

5.
   a. Data set P: the sum is ~60~, so the mean is ~60/6=10~. The median is ~(9+11)/2=10~. The six deviations are ~-1~ or ~1~, so the sum of their squares is ~6~. The standard deviation is $\sqrt{\dfrac{6}{6}}=1$. The range is ~11-9=2~.

      Data set Q: the sum is ~60~, so the mean is ~60/6=10~. The median is ~(10+10)/2=10~. The sum of the squared deviations is ~1+1+0+0+0+4=6~. The standard deviation is $\sqrt{\dfrac{6}{6}}=1$. The range is ~12-9=3~.

      **Both data sets have mean ~10~, median ~10~ and standard deviation ~1~. Only their ranges are different: ~2~ and ~3~.**

   b. Data set P becomes ~9~ ; ~9~ ; ~9~ ; ~15~ ; ~15~ ; ~15~. Data set Q becomes ~9~ ; ~9~ ; ~12~ ; ~12~ ; ~12~ ; ~18~. Both sums are equal to ~72~, and ~72/6=12~. The sums of the squared deviations are:

      $$\begin{align*} 9+9+9+9+9+9 &= 54 \\ 9+9+0+0+0+36 &= 54 \end{align*}$$

      Now ~54/6=9~ and $\sqrt{9}=3$. **Both new data sets have mean ~12~ and standard deviation ~3~.**

   c. By linearity of the mean, the new mean is ~3*10-18=12~. When we subtract ~18~ everywhere, the deviations from the mean do not change. When we multiply by ~3~, each deviation is multiplied by ~3~, and its square by ~9~. So the mean of the squares is multiplied by ~9~, and **the standard deviation by ~3~**.
   d. The new mean is ~10a+b~. Since ~a>0~, the new standard deviation is ~a*1=a~. We want ~a=15~ and ~10a+b=100~, so ~150+b=100~. **We get ~a=15~ and ~b=-50~.**
   e. We can give a data set, without changing its shape, any mean we want and any non-zero standard deviation we want. The only condition is that its values are not all equal at the start. So the mean and the standard deviation say nothing about the shape. **We should always look at the graph.**
