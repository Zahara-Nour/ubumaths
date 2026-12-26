The idea: the mean and the standard deviation summarise a data set with two numbers. Very different data sets can have the same summary, and only the graph shows their shape.

1. **Data set ~x~.** The sum is ~99~, so the mean is ~99/11=9~. In the order of the table, the deviations from the mean are ~1~, ~-1~, ~4~, ~0~, ~2~, ~5~, ~-3~, ~-5~, ~3~, ~-2~ and ~-4~. The sum of their squares is:

   $$\begin{align*} 1+1+16+0+4+25 &= 47 \\ 9+25+9+4+16 &= 63 \\ 47+63 &= 110 \end{align*}$$

   The mean of these squares is ~110/11=10~, so the standard deviation is $\sqrt{10}$, that is about ~3.16~. The median is the sixth of the eleven ordered values, ~9~.

   **Data set $x_4$.** It contains ten times ~8~ and once ~19~. The sum is ~10*8+19=99~, so the mean is ~99/11=9~. The sum of the squared deviations is ~10*1+100=110~, so the standard deviation is again $\sqrt{10}$. The median is ~8~.

   **The two data sets have the same mean and the same standard deviation, but they do not look alike.** The values of ~x~ are all different, from ~4~ to ~14~. In $x_4$, ten values out of eleven are equal.

2.
   a. The calculator gives these values, rounded to two decimal places.

      | Data set | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Mean | $7.50$ | $7.50$ | $7.50$ | $7.50$ |
      | Standard deviation | $1.94$ | $1.94$ | $1.94$ | $1.94$ |

      **To two decimal places, the four data sets have the same mean and the same standard deviation.**

   b. The line passes through the points $(0\,;3)$ and $(20\,;13)$, because ~0.5*20+3=13~.

      **Data set I:** the points are spread around the line.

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

      **Data set II:** the points lie on a regular arc, like a piece of a parabola.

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

      **Data set III:** ten points are almost aligned on another line, and one point is set apart, $(13\,;12.74)$.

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

      **Data set IV:** ten points have the same x-coordinate ~8~, and one point is isolated, $(19\,;12.50)$.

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

      The summaries are almost identical, but the four drawings do not look alike at all.

3. **Data set III.** The sum of the remaining x-coordinates is ~99-13=86~, so their mean is ~8.6~. The sum of the y-coordinates of data set III is ~82.50~. We take away ~12.74~:

   $$\dfrac{82.50-12.74}{10}=\dfrac{69.76}{10}=6.976$$

   The mean of the y-coordinates is about ~6.98~. The calculator gives the standard deviations: about ~3.04~ for the x-coordinates and about ~1.05~ for the y-coordinates. **With the removed point, the standard deviation of the y-coordinates was ~1.94~: this single point was greatly increasing the spread.** The ten other points are almost aligned.

   **Data set IV.** The ten remaining x-coordinates are all equal to ~8~. Their mean is ~8~ and their standard deviation is ~0~. The sum of the y-coordinates was ~82.51~:

   $$\dfrac{82.51-12.50}{10}=\dfrac{70.01}{10}=7.001$$

   The mean of the y-coordinates is about ~7.00~, and their standard deviation is about ~1.17~. **All the spread of the x-coordinates came from the removed point.**

4.
   a. Data set P: the sum is ~60~, so the mean is ~60/6=10~. The median is ~(9+11)/2=10~. The sum of the squared deviations is ~1+1+1+1+1+1=6~, so the standard deviation is $\sqrt{\dfrac{6}{6}}=1$.

      Data set Q: the sum is ~60~, so the mean is ~60/6=10~. The median is ~(10+10)/2=10~. The sum of the squared deviations is ~1+1+0+0+0+4=6~, so the standard deviation is $\sqrt{\dfrac{6}{6}}=1$.

      **Both data sets have mean ~10~, median ~10~ and standard deviation ~1~.** Their ranges are ~11-9=2~ and ~12-9=3~: **they do not have the same range**.

   b. By linearity of the mean, the new mean is ~10a+b~. When we add ~b~ everywhere, the deviations from the mean do not change. When we multiply by ~a~, each deviation is multiplied by ~a~, and its square by ~a^2~. Since ~a>0~, the standard deviation is multiplied by ~a~: it is ~a*1=a~.

      We want ~a=15~ and ~10a+b=100~, so ~150+b=100~. **We get ~a=15~ and ~b=-50~.**

      We can give a data set, without changing its shape, any mean we want and any non-zero standard deviation we want. The only condition is that its values are not all equal at the start. **So before comparing data sets, we should always look at their graphs.**
