The idea: a line assumes that the rise always keeps the same pace. If the rise speeds up, the line ends up giving values that are too low.

1.
   a. We calculate the mean of the x-coordinates, then the mean of the y-coordinates. For 1960 and 1970:

      $$\dfrac{0+10}{2}=5$$

      $$\dfrac{316.9+325.7}{2}=321.3$$

      For 1980 and 1990:

      $$\dfrac{20+30}{2}=25$$

      $$\dfrac{338.8+354.5}{2}=346.65$$

      **The mean points are $G_1(5\,;321.3)$ and $G_2(25\,;346.65)$.**
   b. We calculate the gradient:

      $$a=\dfrac{346.65-321.3}{25-5}=\dfrac{25.35}{20}\approx1.27$$

      The line passes through $G_1$, so ~b~ is equal to $321.3-a\times5$:

      $$b\approx321.3-1.27\times5=314.95$$

      **The equation of the line is ~y=1.27x+315~.** The number ~a~ is the average rise per year: **CO₂ increases by about ~1.27~ ppm every year.**
   c. In 2025, ~x=65~:

      $$1.27\times65+315=397.55$$

      **The line predicts ~397.55~ ppm for 2025.**

2.
   a. We calculate the difference:

      $$427.4-397.55=29.85$$

      **The measurement is about ~30~ ppm above the prediction.** The prediction was much too low.
   b. We calculate the three increases:

      $$\begin{align*} 325.7-316.9 &= 8.8 \\ 354.5-338.8 &= 15.7 \\ 414.2-390.1 &= 24.1 \end{align*}$$

      In ten years, the increase was ~8.8~ ppm, then ~15.7~ ppm, then ~24.1~ ppm. **The rise is speeding up**, whereas the line always keeps the same pace. In the figure, the scatter plot curves upwards and moves away from the 1990 line.

      ```courbe
      x: 0 ; 75
      y: 300 ; 440
      grille: 10 ; 20
      axes: x = x ; y = CO₂ (ppm)
      f(x) = 1.27*x+315   orange
      u(n) = 316.9 pour n de 0 à 0   bleu
      v(n) = 325.7 pour n de 10 à 10   bleu
      w(n) = 338.8 pour n de 20 à 20   bleu
      p(n) = 354.5 pour n de 30 à 30   bleu
      q(n) = 369.7 pour n de 40 à 40   bleu
      r(n) = 380 pour n de 45 à 45   bleu
      s(n) = 390.1 pour n de 50 à 50   bleu
      k(n) = 401 pour n de 55 à 55   bleu
      m(n) = 414.2 pour n de 60 à 60   bleu
      z(n) = 427.4 pour n de 65 à 65   bleu
      description: The ten measurements from 1960 to 2025 and the 1990 line. The first four points are close to the line, the next ones are further and further above it.
      ```

3.
   a. The calculator gives $a\approx2.297$ and $b\approx276.47$. **The equation of the line is ~y=2.3x+276.5~.**
   b. In 2012, ~x=52~:

      $$2.3\times52+276.5=396.1$$

      **The line gives ~396.1~ ppm**, which is ~2~ ppm more than the measurement. The difference is small. It is an interpolation: the year 2012 is between 2000 and 2025.
   c. We look for ~x~ such that the line gives ~450~:

      $$\begin{align*} 2.3x+276.5 &= 450 \\ 2.3x &= 173.5 \\ x &= \dfrac{173.5}{2.3} \end{align*}$$

      We find $x\approx75.4$, and ~1960+75.4=2035.4~. **We would reach ~450~ ppm during 2035.**

      **It is an extrapolation: it is only good if the rise goes on at the same pace.** This depends on human emissions. It will be sooner if the rise speeds up again, later if emissions fall.

4.
   a. The calculator gives $a\approx1.4747$ and $b\approx-525.99$. **The equation of the line is ~s=1.47c-526~.**
   b. We replace ~c~ with ~450~:

      $$1.47\times450-526=135.5$$

      **The line predicts ~135.5~ mm, that is, about ~14~ cm above the 1993 level.**
   c. **No, not on its own.** Two quantities that increase with time often give almost aligned points, even with no link between them.

      Here, the cause is established in another way, by physics. CO₂ traps heat. Heated water expands and the ice on land melts: the sea rises.

5.
   a. In 2100, ~t=110~:

      $$3.2\times110-12.1=339.9$$

      **The line predicts ~339.9~ mm, that is, about ~34~ cm above the 1993 level.**
   b. The line assumes a rise of ~3.2~ mm per year, always the same. Yet the sea was already rising by ~4.1~ mm per year from 2016 to 2025, and the rise is speeding up. **If this goes on, the prediction is too low.** It is the same error as with the 1990 line.

      Depending on emissions, the climate scientists of the IPCC expect a rise of about ~30~ cm to ~1~ m in 2100.

      Source: IPCC, Sixth Assessment Report, 2021.
