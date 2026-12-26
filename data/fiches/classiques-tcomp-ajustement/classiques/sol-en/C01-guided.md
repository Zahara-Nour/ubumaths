From year to year, the number of transistors is multiplied, rather than increased by a fixed amount. The logarithm turns these multiplications into additions: it straightens the scatter plot.

1. From 1965 to 1975, the number doubles ~10~ times:

   $$64\times2^{10}=64\times1\,024=65\,536$$

   **We find again the $65\,000$ or so components predicted by Moore.**

2.
   a. The calculator gives **$y=881.4x-7\,587.8$** and **$r\approx0.652$**.
   b. In 1971, ~x=1~:

      $$881.4\times1-7\,587.8=-6\,706.4$$

      The line gives about $-6\,706$ thousand transistors: a negative number, which is absurd. Moreover, the scatter plot does not have the shape of a line: it stays almost flat, then rises suddenly. **This model is not suitable.**

3.
   a. We obtain:

      | $x$ | $y$ | $z$ |
      | --- | --- | --- |
      | $1$ | $2.25$ | $0.81$ |
      | $4$ | $6$ | $1.79$ |
      | $8$ | $29$ | $3.37$ |
      | $12$ | $134$ | $4.90$ |
      | $15$ | $275$ | $5.62$ |
      | $19$ | $1\,180$ | $7.07$ |
      | $23$ | $3\,100$ | $8.04$ |
      | $27$ | $7\,500$ | $8.92$ |
      | $30$ | $42\,000$ | $10.65$ |

   b. The sum of the values of ~x~ is ~139~ and the sum of the values of ~z~ is ~51.17~:

      $$\dfrac{139}{9}\approx15.44$$

      $$\dfrac{51.17}{9}\approx5.69$$

      **The mean point has coordinates $(15.44\,;5.69)$ approximately.**
   c. The calculator gives **$z=0.325x+0.664$** and **$r\approx0.997$**.

      ```nuage
      titre: Scatter plot of (x, z) and its line
      nom x: x
      nom y: z
      x: 1 ; 4 ; 8 ; 12 ; 15 ; 19 ; 23 ; 27 ; 30
      y: 2.25 ; 6 ; 29 ; 134 ; 275 ; 1180 ; 3100 ; 7500 ; 42000
      ajustement: z = ln(y)
      nuage: z
      indicateurs: r
      description: The nine points lie almost on the increasing line.
      ```

      **The points are almost aligned: a line summarises the scatter plot of $(x\,;z)$ well.** The value of ~r~, close to ~1~, points the same way. It does not prove that the model will remain valid later.

4.
   a. We have $\ln(y)=0.325x+0.664$, so:

      $$\begin{align*} y &= e^{0.325x+0.664} \\ &= e^{0.664}\times e^{0.325x} \end{align*}$$

      Now $e^{0.664}\approx1.94$, so **$y\approx1.94\,e^{0.325x}$**.
   b. When ~x~ increases by ~1~, ~y~ is multiplied by $e^{0.325}\approx1.384$. **The number of transistors increases by about ~38~% per year.**
   c. We look for the time ~T~ such that $e^{0.325T}=2$:

      $$T=\dfrac{\ln(2)}{0.325}\approx2.13$$

      **The number of transistors doubles about every ~2.13~ years.** This is close to the two years stated in 1975, and far from the yearly doubling of 1965.

5.
   a. In 2010, ~x=40~:

      $$z=0.325\times40+0.664=13.664$$

      $$y=e^{13.664}\approx859\,000$$

      **The model predicts about $859\,000$ thousand, that is, ~0.86~ billion transistors.** The real processor has ~1.17~ billion. The order of magnitude is right. Yet this is an extrapolation: the data stop in 2000.
   b. In 2024, ~x=54~:

      $$z=0.325\times54+0.664=18.214$$

      $$y=e^{18.214}\approx81\,300\,000$$

      **The model predicts about ~81~ billion transistors**, almost three times as many as the M4 chip. For ~28~ billion, that is, $28\,000\,000$ thousand:

      $$x=\dfrac{\ln(28\,000\,000)-0.664}{0.325}\approx50.7$$

      The model reached this number towards the end of 2020. **So the 2024 chip is about ~3.3~ years behind the model**, since $54-50.7=3.3$. We must remain cautious: we are comparing chips with different sizes and uses.

6.
   a. Each transistor takes up at least ~1~ nm². **The chip holds at most $10^{14}$ of them, that is, $10^{11}$ thousand.**
   b. We solve $0.325x+0.664=\ln(10^{11})$:

      $$x=\dfrac{\ln(10^{11})-0.664}{0.325}\approx75.9$$

      **The model reaches the limit around 2046**, since $1970+75.9\approx2046$. So the doubling cannot last for ever. **Moore's "law" is an observed regularity, not a law of nature.**
