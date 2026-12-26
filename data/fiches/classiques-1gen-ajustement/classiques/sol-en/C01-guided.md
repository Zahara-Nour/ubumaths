The idea: a line only summarises the data we give it. If we forget some of the flights, we may miss the danger.

1.
   a. The sum of the seven temperatures is ~123~ and the sum of the damaged joints is ~10~:

      $$\dfrac{123}{7}\approx17.6$$

      $$\dfrac{10}{7}\approx1.4$$

      **The mean point has coordinates $(17.6\,;1.4)$ approximately.**
   b. The calculator gives $a\approx-0.0387$ and $b\approx2.109$. **The equation of the line is ~y=-0.04x+2.1~.**
   c. We replace ~x~ with ~-1~:

      $$-0.04\times(-1)+2.1=2.14$$

      **The line predicts about ~2~ damaged joints**, no more than for the flight at ~24~ °C. From these seven flights, the cold seems to change almost nothing.

2.
   a. We read the rows of the table where there are flights with ~0~ damaged joints. **These sixteen flights all took place at ~19~ °C or above**, between ~19~ °C and ~27~ °C.
   b. Below ~18~ °C, there are ~4~ flights, and all ~4~ have at least one damaged joint: **~100~%**.

      At ~19~ °C or above, there are ~19~ flights. Three have at least one damaged joint, two at ~21~ °C and one at ~24~ °C:

      $$\dfrac{3}{19}\approx0.16$$

      **That is about ~16~%.**
   c. **The flights with no damaged joint carry information.** In mild weather, almost everything goes well. In cold weather, there is no flight without a damaged joint. If we remove the sixteen flights without incident, this difference can no longer be seen.

3.
   a. Cold group: the temperatures are ~12~, ~14~, ~14~ and ~17~, and the numbers of damaged joints ~3~, ~1~, ~1~ and ~1~.

      $$\dfrac{12+14+14+17}{4}=\dfrac{57}{4}=14.25$$

      $$\dfrac{3+1+1+1}{4}=\dfrac{6}{4}=1.5$$

      Mild group: there are ~1+1+2=4~ damaged joints in total for ~19~ flights.

      $$\dfrac{421}{19}\approx22.2$$

      $$\dfrac{4}{19}\approx0.2$$

      **The mean points are $G_1(14.25\,;1.5)$ and $G_2(22.2\,;0.2)$.**
   b. We calculate the gradient:

      $$a=\dfrac{0.2-1.5}{22.2-14.25}=\dfrac{-1.3}{7.95}\approx-0.16$$

      The line passes through $G_1$, so ~b~ is equal to $1.5-a\times14.25$:

      $$b\approx1.5+0.16\times14.25=3.78$$

      **The equation of the line is ~y=-0.16x+3.8~.**
   c. We replace ~x~ with ~-1~:

      $$-0.16\times(-1)+3.8=3.96$$

      **The line predicts about ~4~ damaged joints out of ~6~.** This is almost double the first prediction, which was ~2.14~.

      In the figure, $P$ and $Q$ are the two predictions at ~-1~ °C. The dotted line comes from the seven flights of question 1), the other one from all the flights.

      ```courbe
      x: -4 ; 32
      y: -1 ; 5
      grille: 4 ; 1
      axes: x = °C ; y = Damaged joints
      f(x) = -0.04*x+2.1   orange pointillé
      g(x) = -0.16*x+3.8   rouge
      u(n) = 3 pour n de 12 à 12   bleu
      v(n) = 1 pour n de 14 à 14   bleu
      w(n) = 1 pour n de 17 à 17   bleu
      p(n) = 1 pour n de 21 à 21   bleu
      q(n) = 2 pour n de 24 à 24   bleu
      r(n) = 0 pour n de 19 à 24   bleu
      s(n) = 0 pour n de 26 à 27   bleu
      points: P(-1 ; 2.14), Q(-1 ; 3.96)
      description: Scatter plot of the 23 flights and two lines. The line of the seven flights, dotted, is almost horizontal and gives 2.14 at -1 °C. Mayer's line for the 23 flights goes down clearly and gives 3.96 at -1 °C.
      ```

4.
   a. We replace ~x~ with ~12~, then with ~27~:

      $$-0.16\times12+3.8=1.88$$

      $$-0.16\times27+3.8=-0.52$$

      At ~12~ °C, the line gives about ~2~ joints, whereas ~3~ were damaged. At ~27~ °C, it gives a negative number, which is impossible. **The line describes the data poorly.** It only shows a trend.
   b. The coldest flight took place at ~12~ °C. The temperature ~-1~ °C is outside the data: **it is an extrapolation**. The gap is ~13~ degrees. No flight tells us what happens in such cold: there may be fewer damaged joints than predicted, or more.
   c. **Not knowing is not a reason to launch.** The data do not prove that the cold is safe either. On the contrary, they are worrying: all the flights below ~18~ °C had at least one damaged joint, and the line predicts even more damaged joints at ~-1~ °C.

      The commission of inquiry concluded that, the day before the launch, only the flights with incidents had been compared.

      Source: report of the Presidential Commission on the Challenger accident (Rogers Commission), 1986.
